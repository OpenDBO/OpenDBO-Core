# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLightIndoor.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLightIndoor.cpp` (649 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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
from NtlPLLightIndoor import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
RwReal CNtlPLLightIndoor.s_fPLLightIndoorIpTimeIn = 0.01
RwReal CNtlPLLightIndoor.s_fPLLightIndoorIpTimeOut = 0.01
# #else
RwReal CNtlPLLightIndoor.s_fPLLightIndoorIpTimeIn = 0.5
RwReal CNtlPLLightIndoor.s_fPLLightIndoorIpTimeOut = 0.25
# #endif

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_fInterpolationTime(-999.0f)
    ,m_eFadeType(0)
,m_rpLightType(rpNALIGHTTYPE)
,m_bRealLight(False)
,m_pLight(None)
,m_fAngle(0.0)
    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pAtomicCtlPt = None
    m_bRealLightColor = False
    m_fRealLightColorTime = 0.5
    # #endif
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_NOT_VISIBLE)
    SetLayer(PLENTITY_LAYER_LIGHT)
    SetClassType(PLENTITY_LIGHT_INDOOR)

    m_fRadius[0] = m_fRadius[1] = m_fRadius[2] = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightIndoor::SetProperty")

    NTL_RETURN(True)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightIndoor::Create")

    pCreateParam = (pParam)

    m_pLight = RpLightCreate(pCreateParam.rpLightType)
    DBO_ASSERT(m_pLight, "Light create failed.")

    SetRadius(pCreateParam.fRadius)
    SetAngle(pCreateParam.fAngle)
    SetColor(pCreateParam.rgbafColor)

    pFrame = RwFrameCreate()
    DBO_ASSERT(pFrame, "Frame create failed.")

    RwFrameSetIdentity(pFrame)
    RpLightSetFrame(m_pLight, pFrame)

    SetPosition(pCreateParam.pPos)
    SetRotate(pCreateParam.vRotate.x, pCreateParam.vRotate.y, pCreateParam.vRotate.z)

    #CNtlWorldRpLightManager::GetInstance()->RequestCreateRpLight(m_pLight, this);
    SetRealLight(pCreateParam.bRealLight)  # SetRealLight 에서 위의 이벤트를 호출한다.


    m_rpLightType = pCreateParam.rpLightType
    m_bRealLight = pCreateParam.bRealLight

    # #ifdef dNTL_WORLD_TOOL_MODE
    match m_rpLightType:
        case rpLIGHTDIRECTIONAL:
            m_pAtomicCtlPt = API_PL_LoadAtomic("tool/saber/mesh/Light_Diamond.dff", "")
        break
        case rpLIGHTPOINT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("tool/saber/mesh/Light_Diamond.dff", "")
        break
        case rpLIGHTSPOT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("tool/saber/mesh/Light_Box.dff", "")
        break
        case rpLIGHTSPOTSOFT:
            m_pAtomicCtlPt = API_PL_LoadAtomic("tool/saber/mesh/Light_Sphere.dff", "")
        break
    DBO_ASSERT(m_pAtomicCtlPt, "Resource load failed.")
    # #endif

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLLightIndoor::Destroy")

    if m_pLight:
        if CNtlWorldRpLightManager.GetInstance():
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

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightIndoor::Update")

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
            if s_pPLLightIndoorSelected == self:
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
                    m_fRadius[0] = RpNtlWorldRealPropLerp(m_fRadius[1], GetRadius(), m_fInterpolationTime, s_fPLLightIndoorIpTimeIn)
                elif m_eFadeType == 2:  # FADE OUT
                    m_fRadius[0] = RpNtlWorldRealPropLerp(m_fRadius[1], 0.0, m_fInterpolationTime, s_fPLLightIndoorIpTimeOut)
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
            m_fInterpolationTime= s_fPLLightIndoorIpTimeIn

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
            m_fInterpolationTime= s_fPLLightIndoorIpTimeOut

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

    RwMatrixSetIdentity(pMatrix)
    RwMatrixRotate(pMatrix, CNtlPLGlobal.m_vYAxisV3, m_vRotate.y, rwCOMBINEREPLACE)
    RwMatrixRotate(pMatrix, Left, m_vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(pMatrix, Front, m_vRotate.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(pMatrix, m_vPosition, rwCOMBINEPOSTCONCAT)

    RwFrameUpdateObjects(pFrame)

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

# #ifdef dNTL_WORLD_TOOL_MODE
CNtlPLLightIndoor* CNtlPLLightIndoor.s_pPLLightIndoorSelected = None
RwBool CNtlPLLightIndoor.s_bVisibleLine = True
RwBool CNtlPLLightIndoor.s_bVisiblePlane = False


def SetToolUI(self, pPLLightIndoor) -> None:
    s_pPLLightIndoorSelected = pPLLightIndoor

def SetVisibleUI(self, bLine, bPlane) -> None:
    s_bVisibleLine = bLine
    s_bVisiblePlane = bPlane

def GetVisibleUI(self, bLine, bPlane) -> None:
    bLine = s_bVisibleLine
    bPlane = s_bVisiblePlane
# #endif

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLLightIndoor::Render")

    NTL_RETURN(True)

def OnRender(self, pLight) -> None:
    # #ifdef dNTL_WORLD_TOOL_MODE
    BeginLightState(False)
    BeginFogState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    rgbaColor: "RwRGBA" = None
    RwRGBAFromRwRGBAReal(rgbaColor, m_rgbafColor)
    rgbaColor.alpha = 128

    if s_bVisibleLine and RpLightGetWorld(m_pLight):
        match m_rpLightType:
            case rpLIGHTDIRECTIONAL:
                RenderGeometryArrow(RwFrameGetLTM(RpLightGetFrame(m_pLight)), rgbaColor, GetRadius(), False)
            break
            case rpLIGHTPOINT:
                RenderGeometryBillboardSphere(RwFrameGetLTM(RpLightGetFrame(m_pLight)), rgbaColor, GetRadius(), CNtlPLGlobal.m_RwCamera, not (s_bVisiblePlane and s_pPLLightIndoorSelected == self))
            break
            case rpLIGHTSPOT:
                case rpLIGHTSPOTSOFT:
                    RenderGeometryCone(RwFrameGetLTM(RpLightGetFrame(m_pLight)), rgbaColor, RpLightGetConeAngle(m_pLight), GetRadius(), not (s_bVisiblePlane and s_pPLLightIndoorSelected == self))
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
    RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rwCOMBINEREPLACE)

    uiFlags = RpGeometryGetFlags(pGeometry)
    RpGeometrySetFlags(pGeometry, ((uiFlags | rpGEOMETRYMODULATEMATERIALCOLOR) & ~(rpGEOMETRYLIGHT)))
    RpAtomicRender(m_pAtomicCtlPt)

    if s_pPLLightIndoorSelected == self:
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

    RwFrameTransform(RpAtomicGetFrame(m_pAtomicCtlPt), RwFrameGetMatrix(RpLightGetFrame(m_pLight)), rwCOMBINEREPLACE)

    fDistTemp = RwRealMAXVAL
    if RpAtomicForAllIntersections(m_pAtomicCtlPt, intersection, RtIntersectionAtomic, fDistTemp):
        if fDistTemp == RwRealMAXVAL:
            return False

        vTemp: "RwV3d" = None
        RwV3dSub( vTemp, intersection.t.line.end, intersection.t.line.start)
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

        iLightIndoorNum = RwInt32(pSector.m_vecNtlPLEntityIndoorLightDummy.size())
        fwrite(iLightIndoorNum, len(RwInt32), 1, pFile)
        for i in range(0, iLightIndoorNum):
            pLightIndoor = pSector.m_vecNtlPLEntityIndoorLightDummy.at(i)

            eType: "RpLightType" = None
            eType = pLightIndoor.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightIndoor.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightIndoor.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightIndoor.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightIndoor.GetColor()
            fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightIndoor.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightIndoor.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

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

        pSector.m_vecNtlPLEntityIndoorLightDummy.clear()

        iLightIndoorNum: "RwInt32" = None
        fread(iLightIndoorNum, len(RwInt32), 1, pFile)

        for i in range(0, iLightIndoorNum):
            CreateParam: "SPLLightIndoorCreateParam" = None

            fread(CreateParam.rpLightType, len(RpLightType), 1, pFile)
            fread(CreateParam.bRealLight, len(RwBool), 1, pFile)

            vPos: "RwV3d" = None
            fread(vPos, len(RwV3d), 1, pFile)
            CreateParam.pPos = vPos

            fread(CreateParam.vRotate, len(RwV3d), 1, pFile)
            fread(CreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
            fread(CreateParam.fRadius, len(RwReal), 1, pFile)
            fread(CreateParam.fAngle, len(RwReal), 1, pFile)

            pNtlPLLightIndoor = CNtlPLLightIndoor(GetSceneManager().CreateEntity(PLENTITY_LIGHT_INDOOR, "NULL", CreateParam))
            DBO_ASSERT(pNtlPLLightIndoor, "Entity create failed.")

            pSector.m_vecNtlPLEntityIndoorLightDummy.push_back(pNtlPLLightIndoor)

        fclose(pFile)
# #endif
