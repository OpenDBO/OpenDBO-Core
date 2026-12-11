# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDecalVolume.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDecalVolume.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)

dPL_DECAL_VOLUME_BUFFER_SIZE = (1024)
dPL_DECAL_TEXTURE_NAME_LEN = (128)

class EPL_DECAL_VOLUME_FLAG(IntEnum):
    EPL_DECAL_VOLUME_FLAG_TERRAIN = 0x00000001
    EPL_DECAL_VOLUME_FLAG_OBJECT = 0x00000002

@dataclass  # was a struct
class SPLDecalVolumeCreateParam(SPLEntityCreateParam):
    self.acTextureName = [None] * dPL_DECAL_TEXTURE_NAME_LEN  # was RwChar[dPL_DECAL_TEXTURE_NAME_LEN]
    self.vRotation: "RwV3d" = None
    self.vScale: "RwV3d" = None
    self.clrDiffuse: "RwRGBA" = None
    self.fAppendOffset: "RwReal" = None
    self.fVisibleDist: "RwReal" = None
    self.uiDecalVolumeFlags: "RwUInt32" = None

class CNtlPLDecalVolume(CNtlPLEntity):
    class AnonymousEnum2757(IntEnum):
        EDECAL_FADE_IN_ING = auto()
        EDECAL_FADE_IN = auto()
        EDECAL_FADE_OUT_ING = auto()
        EDECAL_FADE_OUT = auto()
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SetProperty(self, pData) -> "RwBool": ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetScale(self, pScale) -> None: ...
    def GetScale(self) -> "RwV3d": ...

    def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None: ...
    def GetRotate(self) -> "RwV3d": ...

    def SetColor(self, pClr) -> None: ...
    def GetColor(self) -> "RwRGBA": ...

    def SetDecalVolumeFlags(self, uiFlags) -> None: ...
    def GetDecalVolumeFlags(self) -> "RwUInt32": ...

    def SetAppendOffset(self, fAppendOffset) -> None: ...
    def GetAppendOffset(self) -> "RwReal": ...

    def SetVisibleDist(self, fVisibleDist) -> None: ...
    def GetVisibleDist(self) -> "RwReal": ...

    def GetTextureName(self) -> "RwChar":
        return m_acTextureName
    def GetTexture(self) -> "RwTexture":
        return m_pTexture

    def UpdateDecal(self) -> None: ...
    def UpdateDecalVertice(self) -> None: ...
    def UpdateDecalColor(self, pRwRGBA) -> None: ...

    def Pick(self, fDist) -> "RwBool": ...
    def RotatePickPlane(self) -> None: ...
    def GetDecalBBox(self, pBBox) -> None: ...

    # public:  (we are all consenting adults here)
    self.s_pNtlPLDecalVolumeTool: "CNtlPLDecalVolume" = None
    def SetToolUI(self, pNtlPLDecalVolume) -> None:
        s_pNtlPLDecalVolumeTool = pNtlPLDecalVolume

    # protected:  (we are all consenting adults here)
    def RunableFade(self, eFadeState, fTime) -> None: ...
    def UpdateFade(self, fElapsed) -> None: ...

    self.m_eFadeState: "RwUInt32" = None
    self.m_fTimeFadeCur: "RwReal" = None
    self.m_fTimeFade: "RwReal" = None

    # protected:  (we are all consenting adults here)
    self.m_vPos: "RwV3d" = None
    self.m_vRot: "RwV3d" = None
    self.m_vScale: "RwV3d" = None
    self.m_clrDiffuse: "RwRGBA" = None

    self.m_uiDecalVolumeFlags: "RwUInt32" = None

    self.m_fAppendOffset: "RwReal" = None
    self.m_fVisibleDist: "RwReal" = None

    self.m_pVertices: "RwIm3DVertex" = None
    self.m_uiVerticesCnt: "RwUInt32" = None
    self.m_fRadius: "RwReal" = None

    self.m_pTexture: "RwTexture" = None
    self.m_acTextureName = [None] * dPL_DECAL_TEXTURE_NAME_LEN  # was RwChar[dPL_DECAL_TEXTURE_NAME_LEN]
