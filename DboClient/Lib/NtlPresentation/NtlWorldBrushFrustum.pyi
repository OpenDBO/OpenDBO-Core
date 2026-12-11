# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushFrustum.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushFrustum.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////


from NtlWorldBrushController import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////////

# template <class CBObjClass>  (duck typing has entered the chat)
class CNTLWB_Frustum(CNtlWorldBrushController):
    # private:  (we are all consenting adults here)
    self.m_pObj: "CBObjClass" = None
    def RwReal(self, Pos): ...

    # public:  (we are all consenting adults here)
    def __init__(self, ID, pObj): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetPosS(self, vPos) -> None: ...
    def SetPosE(self, vPos) -> None: ...

    def GetPosS(self) -> "RwV2d": ...
    def GetPosE(self) -> "RwV2d": ...

    # public:  (we are all consenting adults here)
    def Render(self) -> None: ...

    def CalcFrustumData(self) -> None: ...
    def FrustumTest(self, vPos) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    RwV2d m_vPosS, m_vPosE
    self.m_bboxFrustum: "RwBBox" = None

# template <class CBObjClass>  (duck typing has entered the chat)
CNTLWB_Frustum<CBObjClass>.~CNTLWB_Frustum()

# template <class CBObjClass>  (duck typing has entered the chat)
CNTLWB_Frustum<CBObjClass>.CNTLWB_Frustum(eNTL_BRUSH_TYPE ID, CBObjClass* pObj)
    m_pObj = pObj
    m_ID = ID
    m_vPosS.x = m_vPosS.y = m_vPosE.x = m_vPosE.y = 0.0

# template <class CBObjClass>  (duck typing has entered the chat)
RwV2d& CNTLWB_Frustum<CBObjClass>.GetPosS()
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::GetPosS")

    NTL_RETURN(m_vPosS)

# template <class CBObjClass>  (duck typing has entered the chat)
RwV2d& CNTLWB_Frustum<CBObjClass>.GetPosE()
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::GetPosE")

    NTL_RETURN(m_vPosE)

# template <class CBObjClass>  (duck typing has entered the chat)
void CNTLWB_Frustum<CBObjClass>.SetPosS(RwV2d& vPos)
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::SetPosS")

    m_vPosS = vPos

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNTLWB_Frustum<CBObjClass>.SetPosE(RwV2d& vPos)
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::SetPosE")

    m_vPosE = vPos

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
void CNTLWB_Frustum<CBObjClass>.CalcFrustumData()
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::CalcFrustumData")

    rayTemp: "RwLine" = None
    acTemp = [None] * 2  # was RwV3d[2]

    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayTemp, m_vPosS)
    RwV3dTransformPoint(acTemp[0], rayTemp.start, CNtlPLGlobal.m_RwCamera.viewMatrix)
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, rayTemp, m_vPosE)
    RwV3dTransformPoint(acTemp[1], rayTemp.start, CNtlPLGlobal.m_RwCamera.viewMatrix)

    if RwCameraGetProjection(CNtlPLGlobal.m_RwCamera) == rwPERSPECTIVE:
        acTemp[0].x = acTemp[0].x / acTemp[0].z
        acTemp[0].y = acTemp[0].y / acTemp[0].z
        acTemp[0].z = acTemp[0].z / acTemp[0].z
        acTemp[1].x = acTemp[1].x / acTemp[1].z
        acTemp[1].y = acTemp[1].y / acTemp[1].z
        acTemp[1].z = acTemp[1].z / acTemp[1].z

    RwBBoxCalculate(m_bboxFrustum, acTemp, 2)

    NTL_RETURNVOID()

# template <class CBObjClass>  (duck typing has entered the chat)
RwBool CNTLWB_Frustum<CBObjClass>.FrustumTest(RwV3d& vPos)
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::FrustumTest")

    vTemp: "RwV3d" = None
    RwV3dTransformPoint(vTemp, vPos, CNtlPLGlobal.m_RwCamera.viewMatrix)

    if vTemp.z < 0.0:
        return False

    if RwCameraGetProjection(CNtlPLGlobal.m_RwCamera) == rwPERSPECTIVE:
        vTemp.x = vTemp.x / vTemp.z
        vTemp.y = vTemp.y / vTemp.z
        vTemp.z = vTemp.z / vTemp.z

    if m_bboxFrustum.inf.x < vTemp.x and m_bboxFrustum.inf.y < vTemp.y and m_bboxFrustum.sup.x > vTemp.x and m_bboxFrustum.sup.y > vTemp.y:
        return True

    return False

# template <class CBObjClass>  (duck typing has entered the chat)
void CNTLWB_Frustum<CBObjClass>.Render()
    NTL_FUNCTION("CNTLWB_Frustum<CBObjClass>::Render")

    aIm2DVertex = [None] * 4  # was RwIm2DVertex[4]

    BeginFogState(False)
    BeginLightState(False)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    RwD3D9SetTexture(None, 0)

    RwIm2DVertexSetScreenX(aIm2DVertex[0], m_vPosS.x)
    RwIm2DVertexSetScreenX(aIm2DVertex[1], m_vPosS.x)
    RwIm2DVertexSetScreenX(aIm2DVertex[2], m_vPosE.x)
    RwIm2DVertexSetScreenX(aIm2DVertex[3], m_vPosE.x)

    RwIm2DVertexSetScreenY(aIm2DVertex[0], m_vPosS.y)
    RwIm2DVertexSetScreenY(aIm2DVertex[1], m_vPosE.y)
    RwIm2DVertexSetScreenY(aIm2DVertex[2], m_vPosE.y)
    RwIm2DVertexSetScreenY(aIm2DVertex[3], m_vPosS.y)

    RwIm2DVertexSetScreenZ(aIm2DVertex[0], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetScreenZ(aIm2DVertex[1], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetScreenZ(aIm2DVertex[2], RwIm2DGetNearScreenZ())
    RwIm2DVertexSetScreenZ(aIm2DVertex[3], RwIm2DGetNearScreenZ())

    recipCameraZ = 1.0 / RwCameraGetNearClipPlane(CNtlPLGlobal.m_RwCamera)

    RwIm2DVertexSetRecipCameraZ(aIm2DVertex[0], recipCameraZ)
    RwIm2DVertexSetRecipCameraZ(aIm2DVertex[1], recipCameraZ)
    RwIm2DVertexSetRecipCameraZ(aIm2DVertex[2], recipCameraZ)
    RwIm2DVertexSetRecipCameraZ(aIm2DVertex[3], recipCameraZ)

    RwIm2DVertexSetIntRGBA(aIm2DVertex[0], 255, 255, 255, 255)
    RwIm2DVertexSetIntRGBA(aIm2DVertex[1], 255, 255, 255, 255)
    RwIm2DVertexSetIntRGBA(aIm2DVertex[2], 255, 255, 255, 255)
    RwIm2DVertexSetIntRGBA(aIm2DVertex[3], 255, 255, 255, 255)

    RwIm2DRenderLine(aIm2DVertex, 4, 0, 1)
    RwIm2DRenderLine(aIm2DVertex, 4, 1, 2)
    RwIm2DRenderLine(aIm2DVertex, 4, 2, 3)
    RwIm2DRenderLine(aIm2DVertex, 4, 3, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    EndLightState()
    EndFogState()

    NTL_RETURNVOID()
