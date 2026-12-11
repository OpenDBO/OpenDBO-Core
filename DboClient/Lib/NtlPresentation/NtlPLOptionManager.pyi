# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLOptionManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLOptionManager.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#|-------------------------------------------------------------------------------------------------------------------
#|	Topic	| CNtlPLOptionManager
#|---------|---------------------------------------------------------------------------------------------------------
#|	Content | Visual Option Test를 위한 Class
#|---------|---------------------------------------------------------------------------------------------------------
#|	Author	| Cz
#|-------------------------------------------------------------------------------------------------------------------

class CNtlPLOptionManager:
    # private:  (we are all consenting adults here)
    self.g_pOptionManager: "CNtlPLOptionManager" = None

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPLOptionManager":
        return g_pOptionManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, pCameram, fElapsed) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    # Object 가시거리
    def SetObjectFar(self, fFar) -> None: ...
    def GetObjectFar(self) -> "RwReal": ...

    # Terrain 가시거리
    def SetTerrainFar(self, fFar) -> None: ...
    def GetTerrainFar(self) -> "RwReal": ...

    # Terrain Shadow Render 유무
    def SetTerrainShadow(self, bRender) -> None: ...
    def GetTerrainShadow(self) -> "RwBool": ...

    def SetWaterSpecular(self, bRender) -> None: ...
    def GetWaterSpecular(self) -> "RwBool": ...

    # 날씨 세부 묘사
    def SetWeatherLevel(self, uiLevel) -> None: ...
    def GetWeatherLevel(self) -> "RwUInt32": ...

    # 풀 가시거리
    def SetPlantClipDist(self, fDist) -> None: ...
    def GetPlantClipDist(self) -> "RwReal": ...

    # 아지랑이 유무
    def SetHeatHaze(self, bUse) -> None: ...
    def GetHeatHaze(self) -> "RwBool": ...

    # 텍스쳐 레벨 // 낮을수록 높음. 0 == 원본.
    def SetTextureQuality(self, uiQualityLevel) -> None: ...
    def GetTextureQuality(self) -> "RwUInt32": ...

    # #ifdef dNTL_WORLD_COMBINE  (preprocessor? i barely know her)
    # Terrain Texture Combine // I will not use it.
    def SetTerrainTextrueCombine(self, bUse) -> None: ...
    def GetTerrainTextrueCombine(self) -> "RwBool": ...
    # #endif

    # private:  (we are all consenting adults here)
    self.m_fFarObject: "RwReal" = None
    self.m_fFarTerrain: "RwReal" = None

    self.m_bWaterSpecular: "RwBool" = None

    self.m_uiWeatherLevel: "RwUInt32" = None

    # #ifdef dNTL_WORLD_COMBINE
    self.m_bTerrainCombine: "RwBool" = None
    # #endif

def GetNtlPLOptionManager() -> "CNtlPLOptionManager":
    return CNtlPLOptionManager.GetInstance()
