# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWater.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWater.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PL_WATER_H__  (preprocessor? i barely know her)
__NTL_PL_WATER_H__ = True


import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)


using dict
import map  # surely this is on PyPI


CNtlPLWaterProp = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")


@dataclass  # was a struct
class sWATER:
    def __init__(self):
        _ppTexPack = None
        _ppTexSpecular = None
    def __del__(self):
        for i in range(0, _NumFrame):
            if _ppTexPack[i]:
                RwTextureDestroy(_ppTexPack[i])
            if _ppTexSpecular[i]:
                RwTextureDestroy(_ppTexSpecular[i])
        NTL_ARRAY_DELETE(_ppTexPack)
        NTL_ARRAY_DELETE(_ppTexSpecular)

    self._ppTexPack: "RwTexture" = None
    self._ppTexSpecular: "RwTexture" = None
    self._IdxElement: "RwInt32" = None
    self._NumFrame: "RwInt32" = None
    self._IdxFrame: "RwInt32" = None
    self._FPS: "RwReal" = None
    self._AccumulatedTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    def Update(self, fElapsed) -> None: ...


dWATER_DEFAULT_HEIGHT_FROM_TERRAIN = (10.0)


class CNtlPLWater(CNtlPLEntity, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    WATER_MAP = dict
    WATER_ITER = WATER_MAP.iterator

    # public:  (we are all consenting adults here)
    self.m_pWaterProp: "CNtlPLWaterProp" = None
    self.m_mapWater: "WATER_MAP" = None

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def Draw(self, pInstancedData, pResEntryHeader, DepthMapEnable) -> None: ...

    def SetProperty(self, pProperty) -> "RwBool": ...
    def GetWaterPackName(self, Idx) -> "string": ...

    def OnMove(self, pNtlWorldSector, Append, ReplaceFlag=False) -> "RwBool": ...
    def OnCreate(self, pNtlWorldSector, SectorWaterAttr) -> "RwBool": ...
    def OnDelete(self, pNtlWorldSector) -> "RwBool": ...
    def OnRender(self, pNtlWorldSector, pInstancedData, pResEntryHeader) -> "RwBool": ...

    def BlendingWater(self, pSectorWaterAttr, fNear, fFar) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.s_pWaterFrame: "RwFrame" = None
    self.m_iWaterFrameRef: "RwInt32" = None


# #endif //__NTL_PLSKY_H__
