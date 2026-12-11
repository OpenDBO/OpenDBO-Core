# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLHeatHaze.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLHeatHaze.cpp` (838 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlWorldSector import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

def __init__(self, _ScrWidth, _ScrHeight):
    m_pVertices = None
    m_pIndices = None
    m_VertexGridDensity = 30
    m_AccumulatedTime = 0
    m_EnableFlag = True
    m_ScrWidth = RwReal(_ScrWidth)
    m_ScrHeight = RwReal(_ScrHeight)

    m_bUpdateInterpolation = False

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    m_pToolHeatHaze = None
    # #endif
    m_pObjHeatHaze = None

    Create()

def __del__(self):
    Destroy()

def ReleaseHandler(self) -> None:
    Destroy()

def RestoreHandler(self, _pRenderTargetCam) -> None:
    Create()

def Create(self) -> "RwBool":
    if m_pVertices and m_pIndices:
        Destroy()

    m_pVertices = NTL_NEW RwIm2DVertex [m_VertexGridDensity * m_VertexGridDensity]
    m_pIndices = NTL_NEW RwImVertexIndex [(m_VertexGridDensity - 1) * (m_VertexGridDensity - 1) * 6]

    pIndices = m_pIndices

    for x in range(0, m_VertexGridDensity - 1):
        for y in range(0, m_VertexGridDensity - 1):
            *pIndices = (y * m_VertexGridDensity + x)
            *pIndices += 1
            *pIndices = (( y + 1) * m_VertexGridDensity + x)
            *pIndices += 1
            *pIndices = (y * m_VertexGridDensity + x + 1)
            *pIndices += 1

            *pIndices = (( y + 1 ) * m_VertexGridDensity + x)
            *pIndices += 1
            *pIndices = (( y + 1 ) * m_VertexGridDensity + x + 1)
            *pIndices += 1
            *pIndices = (y * m_VertexGridDensity + x + 1)
            *pIndices += 1

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED, 0)
    LinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED, 0)

    return True

def HandleEvents(self, pMsg) -> None:
    if CheckEventsWorldEffectChanged(pMsg):
        pNtlFieldProp = sNTL_FIELD_PROP(pMsg.pData)

        m_FieldHeatHaze = pNtlFieldProp._NtlHeatHaze
        m_bUpdateInterpolation = Interpolation(m_FieldHeatHaze)

def ResizeGrid(self, iNum) -> None:
    Destroy()

    m_VertexGridDensity = iNum

    Create()

def Destroy(self) -> None:
    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_BLOCK_CHANGED)
    UnLinkMsg(NPEI_IS_ANOTHER_OBJECT_CHANGED)

    if m_pVertices:
        NTL_ARRAY_DELETE(m_pVertices)

    if m_pIndices:
        NTL_ARRAY_DELETE(m_pIndices)


def GetFirstHeatHazeObject(pWorldSector, data) -> "RpWorldSector":
    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        pNtlSector = dNTL_WORLD_LOCAL(pWorldSector, pNtlSector)
        if pNtlSector and pNtlSector.pNtlWorldSector:
            pOut = sNTL_HEATHAZE(data)
            for i in range(0, pNtlSector.pNtlWorldSector.m_vecNtlPLEntityHeatHaze.size()):
                pHeatHaze = CNtlPLHeatHazeObject(pNtlSector.pNtlWorldSector.m_vecNtlPLEntityHeatHaze[i])
                if pHeatHaze.FrustumTest():
                    *pOut = pHeatHaze.HeatHazeData()
                    return None
    elif GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
        pOut = sNTL_HEATHAZE(data)
        for j in range(0, pMgr.GetRenderSector().size()):
            pNtlWorldSector = pMgr.GetRenderSector().at(j)

            for i in range(0, pNtlWorldSector.m_vecNtlPLEntityHeatHaze.size()):
                pHeatHaze = CNtlPLHeatHazeObject(pNtlWorldSector.m_vecNtlPLEntityHeatHaze[i])
                if pHeatHaze.FrustumTest():
                    *pOut = pHeatHaze.HeatHazeData()
                    return None
        return None
    return pWorldSector

def Update(self, fElapsedTime, _pRenderTargetCam) -> "RwBool":
    pCurHeatHaze = None

    RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, GetFirstHeatHazeObject, pCurHeatHaze)
    if pCurHeatHaze:
        m_pObjHeatHaze = pCurHeatHaze

        m_bUpdateInterpolation = Interpolation(*m_pObjHeatHaze)
    elif m_pObjHeatHaze:
        m_pObjHeatHaze = None

        m_bUpdateInterpolation = Interpolation(m_FieldHeatHaze)

    pCurHeatHaze = m_CurHeatHaze
    if m_bUpdateInterpolation:
        m_bUpdateInterpolation = UpdateInterpolation(fElapsedTime)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pToolHeatHaze:
        pCurHeatHaze = m_pToolHeatHaze
    # #endif

    if pCurHeatHaze and (pCurHeatHaze._HeatHazeExistence or m_bUpdateInterpolation):
        TmpVert: "RwIm2DVertex" = None
        pCurVert = m_pVertices
        line = 2.0
        factor = 0.0
        pi = 45.0
        increase = 1.0
        recipCameraZ = 1.0 / RwCameraGetNearClipPlane(_pRenderTargetCam)
        ExtentResult: "RwReal" = None

        # 0.07f
        m_AccumulatedTime += fElapsedTime * pCurHeatHaze._MetersPerSec

        for y in range(0, m_VertexGridDensity):
            ExtentResult = pCurHeatHaze._Extent + NtlRandomNumber(-pCurHeatHaze._Extent_Rand, pCurHeatHaze._Extent_Rand)
            for x in range(0, m_VertexGridDensity):
                # pi : m_VertexGridDensity = x : y
                factor = pi * y / m_VertexGridDensity

                RwIm2DVertexSetScreenX(TmpVert, x * (m_ScrWidth / (m_VertexGridDensity - 1)))
                RwIm2DVertexSetScreenY(TmpVert, y * (m_ScrHeight / (m_VertexGridDensity - 1)))
                RwIm2DVertexSetScreenZ(TmpVert, RwIm2DGetNearScreenZ())
                RwIm2DVertexSetRecipCameraZ(TmpVert, recipCameraZ)
                RwIm2DVertexSetU(TmpVert, (x) / (m_VertexGridDensity - 1), recipCameraZ)
                RwIm2DVertexSetV(TmpVert, (y) / (m_VertexGridDensity - 1), recipCameraZ)
                RwIm2DVertexSetIntRGBA(TmpVert, 255, 255, 255, 255)

                if x != 0 and x != m_VertexGridDensity - 1/* and y != 0 and y != m_VertexGridDensity - 1*/:
                    tU = (cosf(factor)) *(((m_VertexGridDensity - 1) - y) * ExtentResult) * cosf(m_AccumulatedTime * ((m_VertexGridDensity - 1) - y)) * ((m_VertexGridDensity - 1) - y) * pCurHeatHaze._Scale * _pRenderTargetCam.recipViewWindow.x
                    tV = TmpVert.v
                    TmpVert.x += tU
                    TmpVert.y += tV

                *pCurVert += 1 = TmpVert
        return True

    # RwSphere sphereTarget;
    #
    # RwV3d&	vTargetPos = sphereTarget.center; vTargetPos.x = 4589.0f; vTargetPos.y = -38.0f; vTargetPos.z = 4076.0f;
    # RwReal& fTargetRad = sphereTarget.radius; fTargetRad = 100.0f;
    #
    # RwLine	ray;
    # RwV2d	vCur; vCur.x = vCur.y = 0.0f;
    # RwV3d	vDirRay;
    #
    # for(int y = 0; y < m_VertexGridDensity; y++)
    # {
    # for(int x = 0; x < m_VertexGridDensity; x++)
    # {
    # vCur.x = x * (static_cast<RwReal>(m_ScrWidth) / static_cast<RwReal>(m_VertexGridDensity - 1));
    # vCur.y = y * (static_cast<RwReal>(m_ScrHeight) / static_cast<RwReal>(m_VertexGridDensity - 1));
    # RwIm2DVertexSetScreenX(&TmpVert, vCur.x);
    # RwIm2DVertexSetScreenY(&TmpVert, vCur.y);
    # RwIm2DVertexSetScreenZ(&TmpVert, RwIm2DGetNearScreenZ());
    # RwIm2DVertexSetRecipCameraZ(&TmpVert, 0.0f);
    # RwIm2DVertexSetU(&TmpVert, static_cast<RwReal>(x) / static_cast<RwReal>(m_VertexGridDensity - 1), recipCameraZ);
    # RwIm2DVertexSetV(&TmpVert, static_cast<RwReal>(y) / static_cast<RwReal>(m_VertexGridDensity - 1), recipCameraZ);
    # RwIm2DVertexSetIntRGBA(&TmpVert, 255, 255, 255, 255);
    #
    #
    # RwCameraCalcPixelRay(CNtlPLGlobal::m_RwCamera, &ray, &vCur);
    #
    # RwV3dSubMacro(&vDirRay, &ray.end, &ray.start);
    #
    # RwV3dNormalize(&vDirRay, &vDirRay);
    #
    # RwV3d	vLength;
    # RwReal	fLength;
    # vLength = vTargetPos - ray.start;
    # vLength = (vLength - (RwV3dDotProduct(&vDirRay, &vLength) * vDirRay));
    # fLength = RwV3dDotProduct(&vLength, &vLength);
    #
    # if(x != 0 && x != m_VertexGridDensity - 1 && y != 0 && y != m_VertexGridDensity - 1)
    # {
    # if (fLength <= fTargetRad)
    # {
    # // 방향 * 크기 * 속도
    # RwReal tU = ((fTargetRad - fLength) / fTargetRad * 4.0f) * cosf(m_AccumulatedTime * static_cast<RwReal>(y));
    # RwReal tV = ((fTargetRad - fLength) / fTargetRad * 4.0f) * cosf(m_AccumulatedTime * static_cast<RwReal>(x));
    # TmpVert.x += tU;
    # TmpVert.y += tV;
    # }
    # }
    #
    # pCurVert++ = TmpVert;
    # }
    # }
    #



    return False

def Render(self, _pCurSceneTex, _pRWCam) -> "RwBool":
    bgColor = [0, 0, 0, 0]
    if RwCameraClear(_pRWCam, bgColor, rwCAMERACLEARIMAGE):
        if RwCameraBeginUpdate(_pRWCam):
            BeginFogState(False)

            iBreakIndex = 9999

            iNumIndices = (m_VertexGridDensity - 1) * (m_VertexGridDensity - 1) * 2 * 3
            pIndices = m_pIndices

            RwD3D9SetTexture(_pCurSceneTex, 0)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if iNumIndices >= iBreakIndex:
                    RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, m_pVertices, m_VertexGridDensity * m_VertexGridDensity, pIndices, iBreakIndex)

                    iNumIndices -= iBreakIndex
                    pIndices += iBreakIndex
                else:
                    RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, m_pVertices, m_VertexGridDensity * m_VertexGridDensity, pIndices, iNumIndices)
                    break

            if not (iNumIndices > 0): break  # end of do-while
            RwD3D9SetTexture(None, 0)

            EndFogState()

            RwCameraEndUpdate(_pRWCam)

    return True

def Interpolation(self, sNtlHeatHaze) -> "RwBool":
    if m_CurHeatHaze.Compare(sNtlHeatHaze) or (not m_CurHeatHaze._HeatHazeExistence and not sNtlHeatHaze._HeatHazeExistence):
        return False

    m_OldHeatHaze = m_CurHeatHaze
    if sNtlHeatHaze._HeatHazeExistence:
        m_NewHeatHaze = sNtlHeatHaze
    else:
        m_NewHeatHaze = sNTL_HEATHAZE()

    m_fInterpolationTime = dNTL_PL_HEATHAZE_INTERPOLATION_TIME

    return True

def UpdateInterpolation(self, fElapsed) -> "RwBool":
    m_fInterpolationTime -= fElapsed
    if m_fInterpolationTime < 0.0:
        m_CurHeatHaze = m_OldHeatHaze = m_NewHeatHaze

        return False

    fDelta = m_fInterpolationTime / dNTL_PL_HEATHAZE_INTERPOLATION_TIME

    m_CurHeatHaze._MetersPerSec = CNtlMath.Interpolation(m_NewHeatHaze._MetersPerSec, m_OldHeatHaze._MetersPerSec, fDelta)
    m_CurHeatHaze._Extent = CNtlMath.Interpolation(m_NewHeatHaze._Extent, m_OldHeatHaze._Extent, fDelta)
    m_CurHeatHaze._Extent_Rand = CNtlMath.Interpolation(m_NewHeatHaze._Extent_Rand, m_OldHeatHaze._Extent_Rand, fDelta)
    m_CurHeatHaze._Scale = CNtlMath.Interpolation(m_NewHeatHaze._Scale, m_OldHeatHaze._Scale, fDelta)

    return True

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    # #ifdef dNTL_WORLD_TOOL_MODE
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)
    # #else
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOT_VISIBLE)
    # #endif

    SetLayer(PLENTITY_LAYER_HEATHAZE)
    SetClassType(PLENTITY_HEATHAZE)

    for i in range(0, 4):
        m_vVertex[i].x = 0.0
        m_vVertex[i].y = 0.0
        m_vVertex[i].z = 0.0

    m_Sphere.center.x = 0.0
    m_Sphere.center.y = 0.0
    m_Sphere.center.z = 0.0
    m_Sphere.radius = 0.0
    m_fDistance = 300.0

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_HeatHazeObjectSwap.vScale.x = 1.0
    m_HeatHazeObjectSwap.vScale.y = 1.0
    m_HeatHazeObjectSwap.vScale.z = 1.0
    m_HeatHazeObjectSwap.vRotate.x = 0.0
    m_HeatHazeObjectSwap.vRotate.y = 0.0
    m_HeatHazeObjectSwap.vRotate.z = 0.0
    m_HeatHazeObjectSwap.vTrans.x = 0.0
    m_HeatHazeObjectSwap.vTrans.y = 0.0
    m_HeatHazeObjectSwap.vTrans.z = 0.0

    m_bToolUI = False
    # #endif

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLHeatHazeObject::Create")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if pParam.pPos:
        SetPosition(pParam.pPos)
    # #endif

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLHeatHazeObject::Destroy")

    NTL_RETURNVOID()

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLHeatHazeObject::Render")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if dGET_CUR_PALETTE() == ePM_HEATHAZE:
        aIm3DVertex = [None] * 4  # was RwIm3DVertex[4]

        RwIm3DVertexSetPos(aIm3DVertex[0], m_vVertex[0].x, m_vVertex[0].y, m_vVertex[0].z)
        RwIm3DVertexSetPos(aIm3DVertex[1], m_vVertex[1].x, m_vVertex[1].y, m_vVertex[1].z)
        RwIm3DVertexSetPos(aIm3DVertex[2], m_vVertex[3].x, m_vVertex[3].y, m_vVertex[3].z)
        RwIm3DVertexSetPos(aIm3DVertex[3], m_vVertex[2].x, m_vVertex[2].y, m_vVertex[2].z)

        if m_bToolUI:
            RwIm3DVertexSetRGBA(aIm3DVertex[0], 0, 0, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[1], 0, 0, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[2], 0, 0, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[3], 0, 0, 255, 255)
        else:
            RwIm3DVertexSetRGBA(aIm3DVertex[0], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[1], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[2], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(aIm3DVertex[3], 255, 255, 255, 255)

        RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)
        if RwIm3DTransform(aIm3DVertex, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
            RwIm3DEnd()
        RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)
    # #endif

    NTL_RETURN(True)

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLHeatHazeObject::SetProperty")

    NTL_RETURN(True)

def CalcBoundingSphere(self) -> None:
    #
    # 2 1
    # 3 0

    fLB2RT = RwV3dLength(&(m_vVertex[0] - m_vVertex[2]))
    fLT2RB = RwV3dLength(&(m_vVertex[1] - m_vVertex[3]))

    if fLB2RT > fLT2RB:
        m_Sphere.center = CNtlMath.Interpolation(m_vVertex[0], m_vVertex[2], 0.5)
        m_Sphere.radius = fLB2RT * 0.5
    else:
        m_Sphere.center = CNtlMath.Interpolation(m_vVertex[1], m_vVertex[3], 0.5)
        m_Sphere.radius = fLT2RB * 0.5

def FrustumTest(self) -> "RwBool":
    if RpNtlCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, m_Sphere, m_fDistance):
        Sphere: "RwSphere" = None
        Sphere.radius = 0.0
        for i in range(0, 4):
            Sphere.center = m_vVertex[i]
            if RpNtlCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, m_Sphere, m_fDistance):
                return True

    return False


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_TOOL_MODE
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_TOOL_MODE

def Pick(self, pfDist) -> "RwBool":
    ptPickScreen: "RwV2d" = None
    ptPickScreen.x = dGET_MOUSE().GetPosClicked().x
    ptPickScreen.y = dGET_MOUSE().GetPosClicked().y

    rayCamera: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayCamera, ptPickScreen)

    RwV3d vDirRay, vRayDeltha
    RwV3dSubMacro(vDirRay, rayCamera.end, rayCamera.start)
    RwV3dSubMacro(vRayDeltha, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, rayCamera.start)

    RwV3dNormalize(vDirRay, vDirRay)

    bPicked = False
    fTemp = 0.0

    # 뒷면 앞면 모두 픽킹이 가능하다.
    if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[1], m_vVertex[2], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[0], m_vVertex[2], m_vVertex[3], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[2], m_vVertex[1], m_vVertex[0], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, m_vVertex[3], m_vVertex[2], m_vVertex[0], fTemp):
        bPicked = True

    if bPicked:
        *pfDist = fTemp
    return bPicked

def CalcHeatHazeData(self) -> None:
    CLAMP(m_HeatHazeObjectSwap.vScale.x, 1.0, 128.0)
    CLAMP(m_HeatHazeObjectSwap.vScale.y, 1.0, 128.0)
    m_HeatHazeObjectSwap.vScale.z = 1.0

    mat: "RwMatrix" = None
    RwMatrixScale(mat, m_HeatHazeObjectSwap.vScale, rwCOMBINEREPLACE)
    RwMatrixRotate(mat, CNtlPLGlobal.m_vYAxisV3, m_HeatHazeObjectSwap.vRotate.y, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(mat, m_HeatHazeObjectSwap.vTrans, rwCOMBINEPOSTCONCAT)

    # Vertex Index :	2 1
    #					3 0
    vVertex = [  # initializer list, now a list
        ,
        ,
        ,
        ,
        ]

    RwV3dTransformPoints(m_vVertex[0], vVertex[0], 4, mat)

    CalcBoundingSphere()

def SetToolUI(self, bToolUI) -> None:
    m_bToolUI = bToolUI
    if m_bToolUI:
        CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze = m_HeatHaze
    else:
        if CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze == m_HeatHaze:
            CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze = None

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

        if _chdir("hho") == -1:
            _mkdir("hho")
            _chdir("hho")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.hho", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum = RwInt32(pSector.m_vecNtlPLEntityHeatHaze.size())

        fwrite(iNum, len(RwInt32), 1, pFile)
        for i in range(0, iNum):
            pHeatHaze = CNtlPLHeatHazeObject(pSector.m_vecNtlPLEntityHeatHaze.at(i))

            fwrite(pHeatHaze.m_HeatHazeObjectSwap.vScale, len(RwV3d), 1, pFile)
            fwrite(pHeatHaze.m_HeatHazeObjectSwap.vRotate, len(RwV3d), 1, pFile)
            fwrite(pHeatHaze.m_HeatHazeObjectSwap.vTrans, len(RwV3d), 1, pFile)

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
        _chdir("hho")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.hho", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None

        fread(iNum, len(RwInt32), 1, pFile)

        for i in range(0, iNum):
            pHeatHaze = CNtlPLHeatHazeObject(pSector.m_vecNtlPLEntityHeatHaze.at(i))

            fread(pHeatHaze.m_HeatHazeObjectSwap.vScale, len(RwV3d), 1, pFile)
            fread(pHeatHaze.m_HeatHazeObjectSwap.vRotate, len(RwV3d), 1, pFile)
            fread(pHeatHaze.m_HeatHazeObjectSwap.vTrans, len(RwV3d), 1, pFile)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

# #endif
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_TOOL_MODE
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def LoadFromFile(self, pFile) -> "RwBool":
    for i in range(0, 4):
        vVertex: "RwV3d" = None
        fread(vVertex, len(RwV3d), 1, pFile)
        SetVertex(i, vVertex)

    fDistance: "RwReal" = None
    fread(fDistance, len(RwReal), 1, pFile)
    SetDistance(fDistance)

    fread(m_HeatHaze, len(sNTL_HEATHAZE), 1, pFile)
    CalcBoundingSphere()

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    for i in range(0, 4):
        vTemp = *GetVertex(i)
        fwrite(vTemp, len(RwV3d), 1, pFile)

    fDistance = GetDistance()
    fwrite(fDistance, len(RwReal), 1, pFile)

    fwrite(m_HeatHaze, len(sNTL_HEATHAZE), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    SkipRange = len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwReal) + len(sNTL_HEATHAZE)

    .fseek(pFile, SkipRange, SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    for i in range(0, 4):
        vVertex: "RwV3d" = None
        CopyMemory(vVertex, pFileMem, len(RwV3d))
        pFileMem += len(RwV3d)
        if pvOffset:
            vVertex.x += pvOffset.x
            vVertex.y += pvOffset.y
            vVertex.z += pvOffset.z
        .fwrite(vVertex, len(RwV3d), 1, pFile)

    fDistance: "RwReal" = None
    CopyMemory(fDistance, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    .fwrite(fDistance, len(RwReal), 1, pFile)

    HeatHaze: "sNTL_HEATHAZE" = None
    CopyMemory(HeatHaze, pFileMem, len(sNTL_HEATHAZE))
    pFileMem += len(sNTL_HEATHAZE)
    .fwrite(HeatHaze, len(sNTL_HEATHAZE), 1, pFile)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    for i in range(0, 4):
        pFileMem += len(RwV3d)

    pFileMem += len(RwReal)

    pFileMem += len(sNTL_HEATHAZE)

    return pFileMem
