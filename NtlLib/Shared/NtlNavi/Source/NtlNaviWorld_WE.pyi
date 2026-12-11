# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_WE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_WE.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_WE_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_WE_H_ = True


from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)


CNtlNaviWorldProp_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldGroup_WE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorld_WE(CNtlNaviEntity_WE):
    # Declarations
    # public:  (we are all consenting adults here)
    listdef_AgentList = list


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldID: "int" = None

    self.m_WorldRgn: "CNaviAABB" = None

    self.m_fWorldTileSize: "float" = None

    self.m_nGroupSize: "int" = None

    self.m_fGroupOverlap: "float" = None

    self.m_defAgentList: "listdef_AgentList" = None

    self.m_pWorldProp: "CNtlNaviWorldProp_WE" = None

    self.m_pFieldGroup: "CNtlNaviFieldGroup_WE" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetWorldID(self) -> "int": ...
    def SetWorldID(self, uiWorldID) -> None: ...

    def GetWorldRgn(self) -> "CNaviAABB": ...
    def SetWorldRgn(self, clPos1, clPos2) -> None: ...

    def GetWorldTileSize(self) -> "float": ...
    def SetWorldTileSize(self, fWorldTileSize) -> None: ...

    def GetGroupSize(self) -> "int": ...
    def SetGroupSize(self, nGroupSize) -> None: ...

    def GetGroupOverlap(self) -> "float": ...
    def SetGroupOverlap(self, fGroupOverlap) -> None: ...

    def AttachAgent(self, lRadius) -> None: ...
    def ClearAgentList(self) -> None: ...

    def GetWorldProperty(self) -> "CNtlNaviWorldProp_WE": ...
    def SetWorldProperty(self, pWorldProp) -> None: ...

    def GetFieldGroup(self) -> "CNtlNaviFieldGroup_WE": ...
    def SetFieldGroup(self, pFieldGroup) -> None: ...

    def ImportWorldData(self, pPath) -> "bool": ...
    def ExportPathData(self, pPath) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
