# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLGameProperty.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLGameProperty.cpp` (244 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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
from NtlWorldBlockManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLGameProperty import *  # noqa: F403 (it is fine)

# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
CNtlPLGameProperty* CNtlPLGameProperty.s_pPLGamePropertySelected = None
# #endif

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eShapeType(ENTL_PL_GAME_PROPERTY_SHAPE_NONE)
    # #ifdef dNTL_WORLD_TOOL_MODE
    SetLayer(PLENTITY_LAYER_TOOL)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED)

    # #else
    SetLayer(PLENTITY_LAYER_NONE)
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_NOT_VISIBLE)
    # #endif

    SetClassType(PLENTITY_GAME_PROPERTY)

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pAtomicCtlPt = None
    # #endif

    m_uiProperty = 0x00000000
    m_vPos.x = m_vPos.y = m_vPos.z = m_vSize.x = m_vSize.y = m_vSize.z = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLGameProperty::SetProperty")

    NTL_RETURN(True)

def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLGameProperty::Create")

    pCreateParam = (pParam)

    SetShapeType(pCreateParam.eShapeType)
    SetPosition(pCreateParam.pPos)
    SetSize(pCreateParam.vSize)

    # #ifdef dNTL_WORLD_TOOL_MODE
    m_pAtomicCtlPt = API_PL_LoadAtomic("tool/saber/mesh/Light_Diamond.dff", "")
    DBO_ASSERT(m_pAtomicCtlPt, "Resource load failed.")
    # #endif

    NTL_RETURN(False)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLGameProperty::Destroy")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if m_pAtomicCtlPt:
        API_PL_DeleteAtomic(m_pAtomicCtlPt)
        m_pAtomicCtlPt = None
    # #endif

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLGameProperty::Update")

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLGameProperty::Render")

    # #ifdef dNTL_WORLD_TOOL_MODE
    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        NTL_RETURN(True)

    if dGET_CUR_PALETTE() != ePM_GAMEPROPERTY:
        NTL_RETURN(True)

    rgbaColor: "RwRGBA" = None
    rgbaColor.alpha = 255
    rgbaColor.red = 255
    rgbaColor.green = 255
    rgbaColor.blue = 255
    if s_pPLGamePropertySelected == self:
        rgbaColor.red = 255
        rgbaColor.green = 0
        rgbaColor.blue = 0

    pWFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

    iBlockIdx = pWFMgr.GetWorldBlockManager().GetBlockIdx(m_vPos)

    vCheck = [None] * 4  # was RwV3d[4]
    vCheck[0].x = m_vPos.x - m_vSize.x
    vCheck[0].y = m_vPos.y
    vCheck[0].z = m_vPos.z - m_vSize.z

    vCheck[1].x = m_vPos.x - m_vSize.x
    vCheck[1].y = m_vPos.y
    vCheck[1].z = m_vPos.z + m_vSize.z

    vCheck[2].x = m_vPos.x + m_vSize.x
    vCheck[2].y = m_vPos.y
    vCheck[2].z = m_vPos.z + m_vSize.z

    vCheck[3].x = m_vPos.x + m_vSize.x
    vCheck[3].y = m_vPos.y
    vCheck[3].z = m_vPos.z - m_vSize.z

    for i in range(0, 4):
        if iBlockIdx != pWFMgr.GetWorldBlockManager().GetBlockIdx(vCheck[i]):
            rgbaColor.red = 255
            rgbaColor.green = 255
            rgbaColor.blue = 0
            break

    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    mat: "RwMatrix" = None
    vPos = m_vPos
    vPos.y += 0.1
    RwMatrixTranslate(mat, vPos, rwCOMBINEREPLACE)
    if m_eShapeType == ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
        RenderGeometrySpherePlane(mat, rgbaColor, m_vSize.x)
    elif m_eShapeType == ENTL_PL_GAME_PROPERTY_SHAPE_PLANE:
        RenderGeometryQuadPlane(mat, rgbaColor, m_vSize.x, m_vSize.z)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    EndLightState()
    EndFogState()


    # #endif

    NTL_RETURN(True)

# #ifdef dNTL_WORLD_TOOL_MODE
def Pick(self, fDist) -> "RwBool":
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

    vVertex = [None] * 4  # was RwV3d[4]
    vVertex[0].x = m_vPos.x - m_vSize.x
    vVertex[0].y = m_vPos.y
    vVertex[0].z = m_vPos.z - m_vSize.z

    vVertex[1].x = m_vPos.x - m_vSize.x
    vVertex[1].y = m_vPos.y
    vVertex[1].z = m_vPos.z + m_vSize.z

    vVertex[2].x = m_vPos.x + m_vSize.x
    vVertex[2].y = m_vPos.y
    vVertex[2].z = m_vPos.z + m_vSize.z

    vVertex[3].x = m_vPos.x + m_vSize.x
    vVertex[3].y = m_vPos.y
    vVertex[3].z = m_vPos.z - m_vSize.z

    if RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, vVertex[0], vVertex[1], vVertex[2], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, vVertex[0], vVertex[2], vVertex[3], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, vVertex[2], vVertex[1], vVertex[0], fTemp):
        bPicked = True
    elif RtIntersectionLineTriangle(rayCamera.start, vRayDeltha, vVertex[3], vVertex[2], vVertex[0], fTemp):
        bPicked = True

    if bPicked and m_eShapeType == ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
        vDist = rayCamera.start + (vRayDeltha * fTemp) - m_vPos
        if m_vSize.x < RwV3dLength(vDist):
            bPicked = False

    if bPicked:
        fDist = fTemp
    return bPicked
# #endif
