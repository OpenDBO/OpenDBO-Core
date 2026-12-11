# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLightObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLightObject.cpp` (1021 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RwWorld import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
RwReal CNtlPLLightObject.s_fPLLightObjectIpTimeIn = 0.01
RwReal CNtlPLLightObject.s_fPLLightObjectIpTimeOut = 0.01
# #else
RwReal CNtlPLLightObject.s_fPLLightObjectIpTimeIn = 0.5
RwReal CNtlPLLightObject.s_fPLLightObjectIpTimeOut = 0.25
# #endif

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fInterpolationTime(-999.0f)
    ,m_eFadeType(0)
,m_rpLightType(rpNALIGHTTYPE)
,m_bRealLight(False)
,m_pLight(None)
,m_fAngle(0.0)
,m_bWorldLight(False)
,m_pNtlPLDecal(None)
    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pAtomicCtlPt = None
    m_bRealLightColor = False
    m_fRealLightColorTime = 0.5
    # #endif
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_NOT_VISIBLE)
    SetLayer(PLENTITY_LAYER_LIGHT)
    SetClassType(PLENTITY_LIGHT_OBJECT)

    m_fRadius[0] = m_fRadius[1] = m_fRadius[2] = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightObject::SetProperty")

    NTL_RETURN(True)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightObject::Create")

    pCreateParam = (pParam)

    m_pLight = RpLightCreate(pCreateParam.rpLightType)
    DBO_ASSERT(m_pLight, "Light create failed.")

    RwMatrixSetIdentity(m_matParant)

    SetRadius(pCreateParam.fRadius)
    SetAngle(pCreateParam.fAngle)
    SetColor(pCreateParam.rgbafColor)

    pFrame = RwFrameCreate()
    DBO_ASSERT(pFrame, "Frame create failed.")

    RwFrameSetIdentity(pFrame)
    RpLightSetFrame(m_pLight, pFrame)

    SetPosition(pCreateParam.pPos)
    SetRotate(pCreateParam.vRotate.x, pCreateParam.vRotate.y, pCreateParam.vRotate.z)

    m_rpLightType = pCreateParam.rpLightType
    m_bRealLight = pCreateParam.bRealLight
    m_bWorldLight = pCreateParam.bWorldLight

    #CNtlWorldRpLightManager::GetInstance()->RequestCreateRpLight(m_pLight, this);
    SetRealLight(pCreateParam.bRealLight)  # SetRealLight 에서 위의 이벤트를 호출한다.

    if pCreateParam.bDecal and pCreateParam.bRealLight:
        CreateDecal()

    # #ifdef dNTL_WORLD_TOOL_MODE
    match m_rpLightType:
        case rpLIGHTDIRECTIONAL:
            m_pAtomicCtlPt = API_PL_LoadAtomic("object\\mesh\\ud6_c_f1_light_001.dff", "")
        break
        case rpLIGHTPOINT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("object\\mesh\\ud6_c_f1_light_001.dff", "")
        break
        case rpLIGHTSPOT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("object\\mesh\\world_light_box.dff", "")
        break
        case rpLIGHTSPOTSOFT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("object\\mesh\\world_light_sphere.dff", "")
        break
    DBO_ASSERT(m_pAtomicCtlPt, "Resource load failed.")
    # #endif

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLLightObject::Destroy")

    if m_pLight:
        CNtlWorldRpLightManager.GetInstance().RequestDestroyRpLight(m_pLight)

        # #ifdef dNTL_WORLD_TOOL_MODE
        if m_pAtomicCtlPt:
            API_PL_DeleteAtomic(m_pAtomicCtlPt)
            m_pAtomicCtlPt = None
        # #endif
        pFrame = RpLightGetFrame(m_pLight)
        RpLightSetFrame(m_pLight, None)
        if pFrame:
            RwFrameDestroy(pFrame)
        RpLightDestroy(m_pLight)
        m_pLight = None

    DeleteDecal()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightObject::Update")

    NTL_RETURN(True)

def OnUpdate(self, pLight, fElapsed) -> None:
    if m_pLight:
        vCameraPos = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        vLightPos = *RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(m_pLight)))
        vLightAt = *RwMatrixGetAt(RwFrameGetMatrix(RpLightGetFrame(m_pLight)))
        fDistFar = 90000.0;/*(RwReal(dGET_WORLD_PARAM().WorldSectorSize) * 2.0) * *RwReal(dGET_WORLD_PARAM().WorldSectorSize) * 2.0)*/
        vDist = vCameraPos - vLightPos
        fDist = CNtlMath.MathRwV3dSquaredLength(vDist)
        if fDistFar > fDist:
            fRadius = GetRadius() * GetRadius()
            if GetLightType() == rpLIGHTSPOT or GetLightType() == rpLIGHTSPOTSOFT:
                RwV3d v1, v2
                RwV3dNormalize(v1, vDist)
                RwV3dNormalize(v2, vLightAt)

                fAngle = (acosf(RwV3dDotProduct(v1, v2))) * (180.0 / D3DX_PI)
                fRadius = (m_fAngle - fAngle) / m_fAngle * fRadius
            SetLightValue(fDist - fRadius)

            # #ifdef dNTL_WORLD_TOOL_MODE
            if s_pPLLightObjectSelected == self:
                SetLightValue(RwRealMINVAL)
            # #endif
            CNtlWorldRpLightManager.GetInstance().RequestAddRpLight(m_pLight, self)
        else:
            CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLight)

        if m_fInterpolationTime >= 0.0:
            m_fInterpolationTime -= fElapsed
            if m_fInterpolationTime < 0.0:
                m_fInterpolationTime = -999.0
                m_fRadius[0] = (m_eFadeType == 1 ? GetRadius() : 0.0)
                if m_fRadius[0] == 0.0:
                    CNtlWorldRpLightManager.GetInstance().RequestRemoveRpLight(m_pLight)
            else:
                if m_eFadeType == 1:  # FADE IN
                    m_fRadius[0] = RpNtlWorldRealPropLerp(m_fRadius[1], GetRadius(), m_fInterpolationTime, s_fPLLightObjectIpTimeIn)
                elif m_eFadeType == 2:  # FADE OUT
                    m_fRadius[0] = RpNtlWorldRealPropLerp(m_fRadius[1], 0.0, m_fInterpolationTime, s_fPLLightObjectIpTimeOut)
            RpLightSetRadius(m_pLight, m_fRadius[0])

        TFactor = -RwReal(dGET_WORLD_PARAM().ClrDayAndNight & 0x000000ff) / 255.0

        rgbaLight = m_rgbafColor
        .API_PL_1BColorClamp(rgbaLight.red, TFactor)
        .API_PL_1BColorClamp(rgbaLight.green, TFactor)
        .API_PL_1BColorClamp(rgbaLight.blue, TFactor)
        RpLightSetColor(m_pLight, rgbaLight)

def OnAddRpLight(self, pRpLight) -> None:
    if m_bRealLight:
        if m_eFadeType != 1:
            m_fRadius[1] = m_fRadius[0]
            m_eFadeType = 1
            m_fInterpolationTime= s_fPLLightObjectIpTimeIn

def OnRemoveRpLight(self, pRpLight) -> None:
    if m_bRealLight:
        m_fRadius[0] = 0.0
        m_eFadeType = 2
        m_fInterpolationTime= -999.0

        if m_pLight:
            RpLightSetRadius(m_pLight, m_fRadius[0])

def OnRequestRemoveRpLight(self, pRpLight) -> None:
    if m_bRealLight:
        if m_eFadeType != 2:
            m_fRadius[1] = m_fRadius[0]
            m_eFadeType = 2
            m_fInterpolationTime= s_fPLLightObjectIpTimeOut

def SetMatrix(self, matWorld) -> None:
    RwMatrixCopy(m_matParant, matWorld)
    SetTransform()

def GetMatrix(self) -> "RwMatrix":
    if m_pLight:
        return *RwFrameGetMatrix(RpLightGetFrame(m_pLight))

    return CNtlPLGlobal.m_matIden


def SetTransform(self) -> "VOID":
    if not m_pLight:
        return

    pFrame = RpLightGetFrame(m_pLight)
    pMatrix = RwFrameGetMatrix(pFrame)
    Matrix: "RwMatrix" = None
    RwV3d Front, Left, Up

    RwMatrixRotate(Matrix, CNtlPLGlobal.m_vYAxisV3, m_vRotate.y, rwCOMBINEREPLACE)
    RwV3dTransformVector(Front, CNtlPLGlobal.m_vZAxisV3, Matrix)
    RwV3dTransformVector(Left, CNtlPLGlobal.m_vXAxisV3, Matrix)

    RwMatrixRotate(Matrix, Left, m_vRotate.x, rwCOMBINEREPLACE)
    RwV3dTransformVector(Front, Front, Matrix)
    RwV3dTransformVector(Up, CNtlPLGlobal.m_vYAxisV3, Matrix)

    RwMatrixRotate(Matrix, CNtlPLGlobal.m_vZAxisV3, m_vRotate.z, rwCOMBINEREPLACE)
    RwV3dTransformVector(Left, Left, Matrix)
    RwV3dTransformVector(Front, Front, Matrix)

    RwMatrixRotate(Matrix, CNtlPLGlobal.m_vYAxisV3, m_vRotate.y, rwCOMBINEREPLACE)
    RwMatrixRotate(Matrix, Left, m_vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(Matrix, Front, m_vRotate.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(Matrix, m_vPosition, rwCOMBINEPOSTCONCAT)

    if GetAttachParent():
        RwMatrixMultiply(pMatrix, Matrix, m_matParant)
    else:
        RwMatrixCopy(pMatrix, Matrix)

    RwFrameUpdateObjects(pFrame)
    UpdateDecal()

def SetPosition(self, pPos) -> None:
    m_vPosition = *pPos

    SetTransform()

def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None:
    m_vRotate.x = fXAngle
    m_vRotate.y = fYAngle
    m_vRotate.z = fZAngle

    SetTransform()

def SetRealLight(self, bBool) -> "VOID":
    if m_pLight:
        CNtlWorldRpLightManager.GetInstance().RequestDestroyRpLight(m_pLight)
        if bBool:
            RpLightSetFlags(m_pLight, (rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS))
        else:
            DeleteDecal()

            m_bWorldLight = False

            RpLightSetFlags(m_pLight, 0)

            RpLightSetRadius(m_pLight, GetRadius())
        CNtlWorldRpLightManager.GetInstance().RequestCreateRpLight(m_pLight, self)
    m_bRealLight = bBool

def SetRadius(self, fRadius) -> "VOID":
    m_fRadius[1] = m_fRadius[0]
    m_fRadius[2] = fRadius
    if m_pLight:
        RpLightSetRadius(m_pLight, m_fRadius[2])

def SetAngle(self, fAngle) -> "VOID":
    m_fAngle = fAngle
    if m_pLight:
        RpLightSetConeAngle(m_pLight, m_fAngle / 180.0 * rwPI)

def SetColor(self, rgbafColor) -> "VOID":
    m_rgbafColor = rgbafColor

    if m_pLight:
        RpLightSetColor(m_pLight, m_rgbafColor)
    if m_pNtlPLDecal:
        m_pNtlPLDecal.SetColor(RwUInt8(m_rgbafColor.red * 255.0), RwUInt8(m_rgbafColor.green * 255.0), RwUInt8(m_rgbafColor.blue * 255.0))

def CreateDecal(self) -> None:
    if m_pNtlPLDecal:
        GetSceneManager().DeleteEntity(m_pNtlPLDecal)
        m_pNtlPLDecal = None

    if m_rpLightType == rpLIGHTPOINT or m_rpLightType == rpLIGHTSPOT or m_rpLightType == rpLIGHTSPOTSOFT:
        createParam: "SPLDecalCreateParam" = None
        createParam.fIntersectionRadius = 1.0
        createParam.fScale = 1.0
        createParam.fVisibleSquaredDist = 90000.0
        createParam.pTexName = "light_decal.png"
        createParam.pTexPath = ".\\texture\\ntlwe\\light\\"
        createParam.fYOffset = 0.01
        createParam.eDecalType = DECAL_TERRAIN
        createParam.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD

        # 		if (m_rpLightType == rpLIGHTSPOT)
        # 		{
        # 			RpLightSetFlags(m_pLight, 0);
        #  			createParam.nFlagEffect					= E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_RENDER_WORLD;
        # 		}
        # 		else
        # 		{
        # 			createParam.nFlagEffect					= E_FLAG_DECAL_RENDER_WORLD;
        # 		}

        m_pNtlPLDecal = CNtlPLDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", createParam))
        DBO_ASSERT(m_pNtlPLDecal, "entity create failed.")

        m_pNtlPLDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
        m_pNtlPLDecal.SetColor(RwUInt8(m_rgbafColor.red * 255.0), RwUInt8(m_rgbafColor.green * 255.0), RwUInt8(m_rgbafColor.blue * 255.0))

def DeleteDecal(self) -> None:
    if m_pNtlPLDecal:
        GetSceneManager().DeleteEntity(m_pNtlPLDecal)
        m_pNtlPLDecal = None

def UpdateDecal(self) -> None:
    if m_pNtlPLDecal and m_pLight:
        if RpLightGetWorld(m_pLight):
            match m_rpLightType:
                case rpLIGHTPOINT:
                    UpdateDecalPoint()
                break
                case rpLIGHTSPOT:
                    UpdateDecalSpot()
                break
                case rpLIGHTSPOTSOFT:
                    UpdateDecalSoftSpot()
                break
        else:
            m_pNtlPLDecal.SetVisible(False)


def UpdateDecalPoint(self) -> None:
    pmat = RwFrameGetMatrix(RpLightGetFrame(m_pLight))

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    fRadius = RpLightGetRadius(m_pLight)

    vPoint: "RwV3d" = None
    vPoint.x = pvPos.x
    vPoint.y = pvPos.y - fRadius
    vPoint.z = pvPos.z

    vColl: "RwV3d" = None
    if GetSceneManager().GetWorld().Pick(*pvPos, vPoint, vColl):
        m_pNtlPLDecal.SetVisible(True)
        m_pNtlPLDecal.SetPosition(vColl)

        fRadius = fRadius - (vPoint.y - vColl.y)
        m_pNtlPLDecal.SetSize(fRadius * 2.0, fRadius * 2.0)
    else:
        m_pNtlPLDecal.SetVisible(False)

def UpdateDecalSpot(self) -> None:
    UpdateDecalSoftSpot()

def UpdateDecalSoftSpot(self) -> None:
    pmat = RwFrameGetMatrix(RpLightGetFrame(m_pLight))

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None
    RwReal fCosValue, fSinValue
    RwV3d vdRight, vdUp, vdAt

    fConAngle = RpLightGetConeAngle(m_pLight)
    fConeAngleD = RwCos(fConAngle)

    fRadius = RpLightGetRadius(m_pLight)

    iGenDecal = 0
    bboxDecal: "RwBBox" = None

    iCollCount = 6
    for i in range(0, iCollCount):
        fCosValue = (RwCos(i * 2 * rwPI / iCollCount) * RwSin(fConAngle))
        fSinValue = (RwSin(i * 2 * rwPI / iCollCount) * RwSin(fConAngle))

        RwV3dScale(vdUp, pvUp, fSinValue * fRadius)
        RwV3dScale(vdRight, pvRight, fCosValue * fRadius)
        RwV3dScale(vdAt, pvAt, fConeAngleD * fRadius)

        vPoint.x = pvPos.x + vdAt.x + vdUp.x + vdRight.x
        vPoint.y = pvPos.y + vdAt.y + vdUp.y + vdRight.y
        vPoint.z = pvPos.z + vdAt.z + vdUp.z + vdRight.z

        vColl: "RwV3d" = None
        if GetSceneManager().GetWorld().Pick(*pvPos, vPoint, vColl):
            if iGenDecal == 0:
                RwBBoxInitialize(bboxDecal, vColl)
            else:
                RwBBoxAddPoint(bboxDecal, vColl)
            iGenDecal += 1

    if iGenDecal == iCollCount:
        vPoint.x = (bboxDecal.sup.x + bboxDecal.inf.x) * 0.5
        vPoint.y = (bboxDecal.sup.y + bboxDecal.inf.y) * 0.5
        vPoint.z = (bboxDecal.sup.z + bboxDecal.inf.z) * 0.5

        m_pNtlPLDecal.SetVisible(True)
        m_pNtlPLDecal.SetPosition(vPoint)

        fSizeX = bboxDecal.sup.x - bboxDecal.inf.x
        fSizeZ = bboxDecal.sup.z - bboxDecal.inf.z

        m_pNtlPLDecal.SetSize(bboxDecal.sup.x - bboxDecal.inf.x, bboxDecal.sup.z - bboxDecal.inf.z)
    else:
        m_pNtlPLDecal.SetVisible(False)

def IsEnabledDecal(self) -> "RwBool":
    if m_pNtlPLDecal:
        return True
    return False

def IsEnabledWorldLight(self) -> "RwBool":
    return m_bWorldLight

def GetWorldLightColorf(self, pvPos, pclrfOut, pUserData) -> "RwBool":
    if m_pLight and m_bWorldLight:
        if RpLightGetWorld(m_pLight):
            vLightPos = *RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(m_pLight)))
            vLightAt = *RwMatrixGetAt(RwFrameGetMatrix(RpLightGetFrame(m_pLight)))

            fDist = RwV3dLength(&(vLightPos - *pvPos))
            if fDist > GetRadius():
                return False

            if m_rpLightType == rpLIGHTPOINT or m_rpLightType == rpLIGHTSPOT or m_rpLightType == rpLIGHTSPOTSOFT:
                if m_rpLightType == rpLIGHTSPOT or m_rpLightType == rpLIGHTSPOTSOFT:
                    vDist = *pvPos - vLightPos

                    RwV3d v1, v2
                    RwV3dNormalize(v1, vDist)
                    RwV3dNormalize(v2, vLightAt)

                    fDot = acosf(RwV3dDotProduct(v1, v2))
                    fAngle = RpLightGetConeAngle(m_pLight)

                    if fAngle < fDot:
                        return False
                pClrf = pUserData

                fDelta = 0.0
                #if (m_rpLightType == rpLIGHTSPOTSOFT)
                if True:  # scoped block (python does not have those, so here is an if)
                    fDelta = fDist / GetRadius()

                pclrfOut.red = m_rgbafColor.red + (fDelta * (pClrf.red - m_rgbafColor.red))
                pclrfOut.green = m_rgbafColor.green + (fDelta * (pClrf.green - m_rgbafColor.green))
                pclrfOut.blue = m_rgbafColor.blue + (fDelta * (pClrf.blue - m_rgbafColor.blue))

                CLAMP(pclrfOut.red, 0.0, 1.0)
                CLAMP(pclrfOut.green, 0.0, 1.0)
                CLAMP(pclrfOut.blue, 0.0, 1.0)

                return True

    return False


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# #ifdef dNTL_WORLD_TOOL_MODE
CNtlPLLightObject* CNtlPLLightObject.s_pPLLightObjectSelected = None
RwBool CNtlPLLightObject.s_bVisibleLine = True
RwBool CNtlPLLightObject.s_bVisiblePlane = False
RwReal CNtlPLLightObject.s_fDummyScale = 1.0


def SetToolUI(self, pPLLightObject) -> None:
    s_pPLLightObjectSelected = pPLLightObject

def SetVisibleUI(self, bLine, bPlane) -> None:
    s_bVisibleLine = bLine
    s_bVisiblePlane = bPlane

def GetVisibleUI(self, bLine, bPlane) -> None:
    bLine = s_bVisibleLine
    bPlane = s_bVisiblePlane

def SetDummyScale(self, fScale) -> None:
    s_fDummyScale = fScale

def GetDummyScale(self) -> "RwReal":
    return s_fDummyScale
# #endif

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightObject::Render")

    NTL_RETURN(True)

def OnRender(self, pLight) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE

    rgbaColor: "RwRGBA" = None
    # 	if (GetAttachParent())
    # 	{
    # 		RwRenderStateSet(rwRENDERSTATEZTESTENABLE, (void *) FALSE);
    # 		RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, (void *) FALSE);
    #
    # 		rgbaColor.alpha = 255; rgbaColor.red = 0; rgbaColor.green = 0; rgbaColor.blue = 255;
    #
    # 		RenderGeometryBillboardSphere(&m_matParant, &rgbaColor, 1.0f, CNtlPLGlobal::m_RwCamera, TRUE);
    #
    # 		RwIm3DVertex	aImLine[2];
    # 		RwV3d*			pvPosLine = NULL;
    #
    # 		pvPosLine = RwMatrixGetPos(&m_matParant);
    # 		RwIm3DVertexSetRGBA(&(aImLine[0]), rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha);
    # 		RwIm3DVertexSetPos(&(aImLine[0]), pvPosLine->x, pvPosLine->y, pvPosLine->z);
    #
    # 		pvPosLine = RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(m_pLight)));
    # 		RwIm3DVertexSetRGBA(&(aImLine[1]), rgbaColor.red, rgbaColor.green, rgbaColor.blue, rgbaColor.alpha);
    # 		RwIm3DVertexSetPos(&(aImLine[1]), pvPosLine->x, pvPosLine->y, pvPosLine->z);
    #
    # 		RwD3D9SetTexture(NULL, 0);
    # 		if(RwIm3DTransform(aImLine, 2, NULL, rwIM3D_ALLOPAQUE))
    # 		{
    # 			RwIm3DRenderPrimitive(rwPRIMTYPELINELIST);
    # 			RwIm3DEnd();
    # 		}
    #
    # 		RwRenderStateSet(rwRENDERSTATEZTESTENABLE, (void *) TRUE);
    # 		RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, (void *) FALSE);
    # 	}

    BeginLightState(False)
    BeginFogState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    RwRGBAFromRwRGBAReal(rgbaColor, m_rgbafColor)
    rgbaColor.alpha = 128

    if s_bVisibleLine and RpLightGetWorld(m_pLight):
        match m_rpLightType:
            case rpLIGHTDIRECTIONAL:
                RenderGeometryArrow(RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rgbaColor, GetRadius(), False)
            break
            case rpLIGHTPOINT:
                RenderGeometryBillboardSphere(RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rgbaColor, GetRadius(), CNtlPLGlobal.m_RwCamera, not (s_bVisiblePlane and s_pPLLightObjectSelected == self))
            break
            case rpLIGHTSPOT:
                case rpLIGHTSPOTSOFT:
                    RenderGeometryCone(RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rgbaColor, RpLightGetConeAngle(m_pLight), GetRadius(), not (s_bVisiblePlane and s_pPLLightObjectSelected == self))
            break

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    rgbaColor.alpha = 255
    if m_bRealLight:
        if m_fRealLightColorTime < 0.0:
            m_bRealLightColor = not m_bRealLightColor
            m_fRealLightColorTime = 0.5
        else:
            m_fRealLightColorTime -= g_GetElapsedTime()

        if not m_bRealLightColor:
            rgbaColor.red = rgbaColor.blue = rgbaColor.green = 100
    pGeometry = RpAtomicGetGeometry(m_pAtomicCtlPt)
    for i in range(0, RpGeometryGetNumMaterials(pGeometry)):
        pMaterial = RpGeometryGetMaterial(pGeometry, i)
        RpMaterialSetColor(pMaterial, rgbaColor)

    #RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rwCOMBINEREPLACE);

    vScaleDummy: "RwV3d" = None
    vScaleDummy.x = vScaleDummy.y = vScaleDummy.z = s_fDummyScale
    RwMatrixScale(RwFrameGetMatrix(RpAtomicGetFrame(m_pAtomicCtlPt)), vScaleDummy, rwCOMBINEREPLACE)
    RwMatrixTranslate(RwFrameGetMatrix(RpAtomicGetFrame(m_pAtomicCtlPt)), RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(m_pLight))), rwCOMBINEPOSTCONCAT)
    RwFrameUpdateObjects(RpAtomicGetFrame(m_pAtomicCtlPt))

    uiFlags = RpGeometryGetFlags(pGeometry)
    RpGeometrySetFlags(pGeometry, ((uiFlags | rpGEOMETRYMODULATEMATERIALCOLOR) & ~(rpGEOMETRYLIGHT)))
    RpAtomicRender(m_pAtomicCtlPt)

    if s_pPLLightObjectSelected == self:
        rgbaColor.red = 0
        rgbaColor.green = 0
        rgbaColor.blue = 0
        API_PL_RenderWireMesh(m_pAtomicCtlPt, rgbaColor)

    RpGeometrySetFlags(pGeometry, uiFlags)

    EndLightState()
    EndFogState()

    # #endif

def RtIntersectionAtomic(pIntersection, pCollTriangle, distance, data) -> "RpCollisionTriangle":
    fDist = data
    if *fDist - distance > 0.0001:
        *fDist = distance

    return pCollTriangle

# #ifdef dNTL_WORLD_TOOL_MODE
def Pick(self, fDist) -> "RwBool":
    ScreenPos: "RwV2d" = None
    ScreenPos.x = dGET_MOUSE().GetPosClicked().x
    ScreenPos.y = dGET_MOUSE().GetPosClicked().y

    intersection: "RpIntersection" = None
    intersection.type = rpINTERSECTLINE

    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, intersection.t.line, ScreenPos)

    #RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rwCOMBINEREPLACE);

    vScaleDummy: "RwV3d" = None
    vScaleDummy.x = vScaleDummy.y = vScaleDummy.z = s_fDummyScale
    RwMatrixScale(RwFrameGetMatrix(RpAtomicGetFrame(m_pAtomicCtlPt)), vScaleDummy, rwCOMBINEREPLACE)
    RwMatrixTranslate(RwFrameGetMatrix(RpAtomicGetFrame(m_pAtomicCtlPt)), RwMatrixGetPos(RwFrameGetMatrix(RpLightGetFrame(m_pLight))), rwCOMBINEPOSTCONCAT)
    RwFrameUpdateObjects(RpAtomicGetFrame(m_pAtomicCtlPt))

    fDistTemp = RwRealMAXVAL
    if RpAtomicForAllIntersections(m_pAtomicCtlPt, intersection, RtIntersectionAtomic, fDistTemp):
        if fDistTemp == RwRealMAXVAL:
            return False

        vTemp: "RwV3d" = None
        RwV3dSubMacro( vTemp, intersection.t.line.end, intersection.t.line.start)
        RwV3dScale(vTemp, vTemp, fDistTemp)
        fDistTemp = RwV3dLength(vTemp)
        if fDistTemp < fDist:
            fDist = fDistTemp
            return True

    return False
# #endif

# #ifdef dNTL_WORLD_TOOL_MODE
def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("ld") == -1:
            _mkdir("ld")
            _chdir("ld")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ld", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iLightObjectNum = RwInt32(pSector.m_vecNtlPLEntityLightObjectDummy.size())
        fwrite(iLightObjectNum, len(RwInt32), 1, pFile)
        for i in range(0, iLightObjectNum):
            pLightObject = pSector.m_vecNtlPLEntityLightObjectDummy.at(i)

            eType: "RpLightType" = None
            eType = pLightObject.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightObject.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightObject.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightObject.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightObject.GetColor()
            fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightObject.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightObject.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

            # CZ-LO
            bTemp = pLightObject.IsEnabledDecal()
            fwrite(bTemp, len(RwBool), 1, pFile)

            bTemp = pLightObject.IsEnabledWorldLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("swap")
        _chdir("ld")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ld", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

        pSector.m_vecNtlPLEntityLightObjectDummy.clear()

        iLightObjectNum: "RwInt32" = None
        fread(iLightObjectNum, len(RwInt32), 1, pFile)

        for i in range(0, iLightObjectNum):
            CreateParam: "SPLLightObjectCreateParam" = None

            fread(CreateParam.rpLightType, len(RpLightType), 1, pFile)
            fread(CreateParam.bRealLight, len(RwBool), 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vRotate, len(RwV3d), 1, pFile)
            fread(CreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
            fread(CreateParam.fRadius, len(RwReal), 1, pFile)
            fread(CreateParam.fAngle, len(RwReal), 1, pFile)

            # CZ-LO
            #CreateParam.bDecal		= FALSE;
            #CreateParam.bWorldLight = FALSE;
            fread(CreateParam.bDecal, len(RwBool), 1, pFile)
            fread(CreateParam.bWorldLight, len(RwBool), 1, pFile)

            pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

            pSector.m_vecNtlPLEntityLightObjectDummy.push_back(pNtlPLLightObject)

        fclose(pFile)
# #endif
