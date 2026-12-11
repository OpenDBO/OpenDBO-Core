# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldLTManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldLTManager.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)


@dataclass  # was a struct
class sSWAP_PLOBJ_INFO:
    self._Name = [None] * 64  # was RwChar[64]
    self._SRT = [None] * 3  # was RwV3d[3]


dAUTO_SAVE_TIME = (60.0 * 30.0)


class CNtlWorldLTManager:
    # protected:  (we are all consenting adults here)
    self.g_pNtlWorldLTManager: "CNtlWorldLTManager" = None

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_LocalLightMapDensity: "RwReal" = None
    static vector<CNtlPLEntity*> m_vecEntities4UVReset
    static vector<RwTexture*> m_vecBSPTextures

    # protected:  (we are all consenting adults here)
    self.m_LightingSession: "RtLtMapLightingSession" = None

    # creation modifiers
    self.m_LightMapSize: "RwUInt32" = None  # should be square, a power of 2 in length, PNG and linear sampling
    self.m_LightMapPrefix = [None] * 32  # was RwChar[32]  # prefix for texture name generation
    self.m_LightMapDensity: "RwReal" = None  # Number of lightmap texels
    self.m_LightMapScale: "RwInt32" = None  # lightmap material sample density
    self.m_RenderStyle: "RpLtMapStyle" = None

    # state flags
    self.m_bCreatingLightMaps: "RwBool" = None
    self.m_bClearingLightMaps: "RwBool" = None
    self.m_bLightingWorld: "RwBool" = None
    self.m_bLightProgress: "RwReal" = None
    self.m_bResetLighting: "RwBool" = None
    self.m_bLightingProgress: "RwReal" = None
    self.m_bFullSceneLighting: "RwBool" = None

    # auto save
    self.m_bAutoSaving: "RwBool" = None
    self.m_AutoSaveTime: "RwReal" = None
    self.m_bAutoSaveTextUI: "RwBool" = None

    # protected:  (we are all consenting adults here)
    # illumination callbacks
    def SectorSetupCB(self, _pSector, _pData) -> "RpWorldSector": ...
    def SetupMaterialsCB(self, _pMat, _pData) -> "RpMaterial": ...
    def ScaleMaterialsDensityCB(self, _pMat, _pData) -> "RpMaterial": ...
    def SectorPreLightClearCB(self, _pSector, _pData) -> "RpWorldSector": ...
    def ClumpPreLightClearAll128CB(self, _pClump, _pData) -> "RpClump": ...
    def ClumpPreLightClearLMappedBlackCB(self, _pClump, _pData) -> "RpClump": ...
    def AtomicPreLightClearAll128CB(self, _pAtomic, _data) -> "RpAtomic": ...
    def AtomicPreLightClearLMappedBlackCB(self, _pAtomic, _pData) -> "RpAtomic": ...
    def LightToggleCB(self, _pLight, _pData) -> "RpLight": ...
    def DisableLightmapsAtomicCB(self, _pAtomic, _pData) -> "RpAtomic": ...
    def GetBSPTex4Sector(self, _pSector, _pData) -> "RpWorldSector": ...
    def GetBSPTex4Mesh(self, _pAtomic, _pData) -> "RpAtomic": ...
    def TexDictDestroyCB(self, texDict, __RWUNUSED__) -> "RwTexDictionary": ...
    def FindEntities4UVReset(self, _pAtomic, _pData) -> "RpAtomic": ...

    # illumination methods
    def CreateLightMaps(self) -> None: ...
    def ClearLightMaps(self) -> None: ...
    def DestroyLightmaps(self, _DestroyAll=False) -> None: ...
    def LightScene(self) -> None: ...
    def ResetPLObjUV(self) -> None: ...

    # auto save
    def UpdateAutoSave(self, _ElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlWorldLTManager":
        return g_pNtlWorldLTManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...


    def Create(self) -> None: ...
    def Update(self, _ElapsedTime) -> None: ...
    def Destroy(self) -> None: ...
    def Restore(self) -> None: ...
    def SetAutoSave(self, _Flag) -> None: ...
    def GetAutoSave(self) -> "RwBool":
        return m_bAutoSaving
    def SaveLightmap(self, _pLightmap, _pszPLObjUID) -> "RwBool": ...
    def SaveBSP(self) -> "RwBool": ...
    def SaveBSPLightmap(self) -> "RwBool": ...
    def DeleteLightmapTextureFile(self, _PathName) -> "RwBool": ...
    def RenderUIText(self, pRtCharSet, LenWindowWidth, LenWindowHeight) -> "RwBool": ...

    def SetLightMapScale(self, iLightMapScale) -> None:
        m_LightMapScale = iLightMapScale
    def GetLightMapScale(self) -> "RwInt32":
        return m_LightMapScale
    def ToggleLightMapVisibility(self, _VisibilityFlag) -> None: ...
