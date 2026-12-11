# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_PE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_PE.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_PE_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_PE_H_ = True


from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)


CNtlNaviWorldProp_PE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorldGroup_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorld_PE(CNtlNaviEntity_PE):
    # Declarations
    # public:  (we are all consenting adults here)


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldID: "int" = None

    self.m_WorldRgn: "CNaviAABB" = None

    self.m_pWorldProp: "CNtlNaviWorldProp_PE" = None

    self.m_pWorldGroup: "CNtlNaviWorldGroup_PE" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetWorldID(self) -> "int": ...

    def GetWorldRgn(self) -> "CNaviAABB": ...

    def PreLoad(self, pPath) -> "bool": ...

    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...

    def IsLoadedWorldGroup(self) -> "bool": ...

    def CanSupportAgent(self, lAgentRadius) -> "bool": ...

    def GetAttribute(self, x, z) -> "int": ...
    def GetTextAllIndex(self, x, z) -> "int": ...
    def GetZoneIndex(self, x, z) -> "int": ...

    def GetHeight(self, fX, fZ) -> "float": ...
    def FindNearestPos(self, lAgentRadius, vSourcePos) -> "bool": ...
    def CollisionTest(self, lAgentRadius, vSourcePos, vTargetPos) -> "eCOL_TEST_RESULT": ...
    def FindPath(self, lAgentRadius, vSourcePos, vTargetPos, defNaviPosList) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...


# #endif
