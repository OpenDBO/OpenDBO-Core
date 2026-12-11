# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlant.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlant.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PL_PLANT_H__  (preprocessor? i barely know her)
__NTL_PL_PLANT_H__ = True

import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)

CNtlPLPlantProperty = object  # forward declaration (python: "what is a forward declaration")

class CNtlPLPlant(CNtlPLEntity, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...
    def RenderSector(self, pSector) -> "RwBool": ...

    def SetProperty(self, pProperty) -> "RwBool": ...

    def OnLoad(self, pSector) -> None: ...
    def OnUnload(self, pSector) -> None: ...

    # World Editor에서 사용하기 위한 함수.
    # #ifdef dNTL_WORLD_TOOL_MODE
    def OnCreate(self, pSector, iTileIdx, iSetIdx) -> None: ...
    def OnDelete(self, pSector, iTileIdx) -> None: ...
    def OnObjectCount(self, pSector, iCount) -> None: ...
    # #endif

    def SetClipDistance(self, fClipDistance) -> None:
        m_fClipDistance = fClipDistance
    def GetClipDistance(self) -> "RwReal":
        return m_fClipDistance

    # protected:  (we are all consenting adults here)
    def OnGenerator(self, pSector, pPlantSet, pPlantObj) -> None: ...

    def LoadResourceSet(self, iSetIdx) -> None: ...
    def UnloadResourceSet(self, iSetIdx) -> None: ...


    def PlantFrustumTestSphere(self, pSphere) -> "RwBool": ...
    def PlantFrustumTestSector(self, pSector) -> "RwBool": ...


    def GetPlantSetAttrFromSector(self, pSector, iSetIdx) -> "sSECTOR_PLANT_SET_ATTR": ...
    def GetPlantObjFromPlantSet(self, pPlantSet, iTileIdx) -> "sSECTOR_PLANT_SET_ATTR.sSECTOR_PLANT_OBJ_ATTR": ...

    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sNTLPLPlantResource:
        self.iRef: "RwInt32" = None
        self.pPLResource: "CNtlPLResource" = None

        def __init__(self, NULL):
            pass

    RES_MAP = dict
    RES_MAP_IT = RES_MAP.iterator

    TRANSFORM_VEC = list
    TRANSFORM_VEC_IT = TRANSFORM_VEC.iterator

    RENDER_OBJ_MAP = dict
    RENDER_OBJ_MAP_IT = RENDER_OBJ_MAP.iterator

    SECTOR_MAP = dict
    SECTOR_MAP_IT = SECTOR_MAP.iterator


    self.m_pProperty: "CNtlPLPlantProperty" = None
    self.m_planeCilp: "CNtlPlane" = None
    self.m_mapResource: "RES_MAP" = None
    self.m_mapSector: "SECTOR_MAP" = None
    self.m_fClipDistance: "RwReal" = None



# #endif
