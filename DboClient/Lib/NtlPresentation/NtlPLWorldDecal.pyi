# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldDecal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldDecal.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PL_WORLD_DECAL_H__  (preprocessor? i barely know her)
__NTL_PL_WORLD_DECAL_H__ = True


from NtlDebug import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)


# #pragma pack(1)

# Parameters using properties
@dataclass  # was a struct
class sDECAL_PROP_PARAM:
    self._TexNameLen: "RwInt32" = None
    self._TexName = [None] * 128  # was RwChar[128]
    self._TexAngle: "RwReal" = None
    self._TexScale: "RwReal" = None
    self._SizeX: "RwReal" = None
    self._SizeZ: "RwReal" = None
    self._VisibilityDist: "RwReal" = None
    self._UVAniSpeed: "RwReal" = None
    self._UVAniOffset: "RwReal" = None
    self._UVAniPatternIdx: "RwInt32" = None
    self._UVAniCheck: "RwBool" = None
    self._DecalMode: "RwInt32" = None
    self._RGBA: "RwRGBA" = None
    self._Pos: "RwV3d" = None

    # public:  (we are all consenting adults here)
    inline void operator = (sDECAL_PROP_PARAM& _DecalPropParam)
        _TexNameLen = _DecalPropParam._TexNameLen
        strcpy_s(_TexName, _DecalPropParam._TexName)

        _RGBA = _DecalPropParam._RGBA
        _TexAngle = _DecalPropParam._TexAngle
        _TexScale = _DecalPropParam._TexScale
        _SizeX = _DecalPropParam._SizeX
        _SizeZ = _DecalPropParam._SizeZ
        _VisibilityDist = _DecalPropParam._VisibilityDist
        _UVAniSpeed = _DecalPropParam._UVAniSpeed
        _UVAniOffset = _DecalPropParam._UVAniOffset
        _UVAniPatternIdx = _DecalPropParam._UVAniPatternIdx
        _UVAniCheck = _DecalPropParam._UVAniCheck
        _DecalMode = _DecalPropParam._DecalMode

# #pragma pack()

class CNtlPLWorldDecal(CNtlPLDecal):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def GetProp(self, _DecalPropParam) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def Load(self, _DecalPropParam, pFile) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def SaveIntoFile(self, pFile) -> "RwBool": ...
    def SkipToFile(self, pFile) -> "RwInt32": ...

    def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None) -> "BYTE": ...
    def SkipToFileMem(self, pFileMem) -> "BYTE": ...

# #endif __NTL_PL_WORLD_DECAL_H__
