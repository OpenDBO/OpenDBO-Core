# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldShadowManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldShadowManager.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI
using list


CNtlWorldShadow = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


dTEXEL_OFFSET = (0.5)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# #pragma pack(1)

@dataclass  # was a struct
class sNTL_WORLD_SHADOW_PARAM:
    self._AntiAlias: "RwBool" = None
    self._Fade: "RwBool" = None
    self._LightDir: "RwInt32" = None
    self._BlurPass: "RwInt32" = None
    self._TexSize: "RwInt32" = None
    self._RGBA: "RwRGBA" = None


    def __init__(self):
        _AntiAlias = True
        _Fade = False
        _LightDir = 3
        _BlurPass = 0
        _TexSize = 128
        _RGBA.red = 128
        _RGBA.green = 128
        _RGBA.blue = 128
        _RGBA.alpha = 100

# #pragma pack()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlWorldShadowManager:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def GetInst(self) -> "CNtlWorldShadowManager": ...

    # public:  (we are all consenting adults here)
    self.m_pCam: "RwCamera" = None
    self.m_pIPCam: "RwCamera" = None
    self.m_pR2S: "RwTexture" = None
    self.m_pShadowCameraRaster: "RwRaster" = None
    self.m_pShadowCameraRasterAA: "RwRaster" = None
    self.m_pShadowCameraRasterBlur: "RwRaster" = None

    # private:  (we are all consenting adults here)
    # projection shadow map, brush
    self.m_pPSTexBrush: "RwTexture" = None
    self.m_PSTexBrush = [None] * 4  # was RwIm2DVertex[4]
    self.m_UITex = [None] * 4  # was RwIm2DVertex[4]

    vector<CNtlPLObject*> m_vecShadowDoodads

    # public:  (we are all consenting adults here)
    self.m_BrushRadius: "RwReal" = None
    self.m_Opacity: "RwReal" = None
    self.m_matShadowProp: "RwMatrix" = None

    # private:  (we are all consenting adults here)
    def CreateUITex(self) -> None: ...
    def CreateCamViewWindow(self) -> None: ...
    def CreateShadowCamera(self, _TexSize) -> "RwCamera": ...
    def CreateShadowCameraIP(self, _TexSize) -> "RwCamera": ...
    def CreateAA(self, _pDstRaster, _pSrcRaster, _pCam) -> "RwBool": ...
    def CreateShadowRasterBlur(self, _pShadowRaster, _pTempRaster, _pCam, _NumPass) -> "RwBool": ...
    def DeleteShadowCamera(self, pShadowCamera) -> None: ...

    def SetShadowCameraDir(self, _MatLight) -> None: ...
    def SetShadowCameraFrustum(self, _Radius) -> None: ...
    def SetShadowCameraCenter(self, Center) -> None: ...
    def GetNeighborSecMap(self, _Pos, _pNWFManager, _pNeighborSecMap) -> None: ...

    def RenderIm2DRenderQuad(self, x1, y1, x2, y2, z, recipCamZ, uvOffset) -> "RwBool": ...
    def RenderAtR2S(self, _Pos, _NtlWorldShadowParam, _pNWFManager, _pDoodadPSObj=None) -> None: ...
    def RenderRasterFade(self, camera, raster, fadeDist, objectRadius, enableFading, Color) -> "RwBool": ...

    def IsCollidedInTex(self) -> "RwBool": ...

    def CreateDoodadSPS(self, _pNPObj, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def UpdateParam(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...

    def CreateShadowProp(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def DeleteShadowProp(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def CreateDoodadShadow(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def DeleteDoodadShadow(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def Create(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def Delete(self, _Pos, _NtlWorldShadowParam, _pNWFManager) -> "RwBool": ...
    def DeleteShadowObj(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def RenderTexPanel(self, vecSectors, _pNWFManager) -> None: ...
    def UpdateSectorPSTex(self, vecSectors, _pNWFManager) -> None: ...

    def SetShadowProp(self, vTilePos, bIsShadow, _pNWFManager) -> None: ...
    def CheckShadowFilter(self, pTexture, iIdx, iSize, rgbaShadow, fShadowPer=1.0) -> "RwBool": ...  # iIdx(0) = Left Top

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
