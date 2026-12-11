# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldGroup_PE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldGroup_PE.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_WORLD_GROUP_PE_H_  (preprocessor? i barely know her)
_NTL_NAVI_WORLD_GROUP_PE_H_ = True


from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)


iShape = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorld_PE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldGroup_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviWorldGroup_PE(CNtlNaviEntity_PE):
    # Declarations
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sAGENT:
        self.lRadius: "long" = None
        self.pShape: "iShape" = None

    mapdef_AgentList = dict


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorld_PE" = None

    self.m_nGroupSize: "int" = None

    self.m_fGroupOverlap: "float" = None

    self.m_defAgentList: "mapdef_AgentList" = None

    self.m_uiGroupCnt: "int" = None

    self.m_ppFieldGroupList: "CNtlNaviFieldGroup_PE" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorld_PE": ...
    def SetParent(self, pParent) -> None: ...

    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...

    def CanSupportAgent(self, lAgentRadius) -> "bool": ...

    def GetHeight(self, fX, fZ) -> "float": ...
    def FindNearestPos(self, lAgentRadius, vSourcePos) -> "bool": ...
    def CollisionTest(self, lAgentRadius, vSourcePos, vTargetPos) -> "eCOL_TEST_RESULT": ...
    def FindPath(self, lAgentRadius, vSourcePos, vTargetPos, defNaviPosList) -> "bool": ...

    def Destroy(self) -> None: ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def AttachAgent(self, lRadius) -> "bool": ...
    def ClearAgent(self) -> None: ...
    def IsSameGroup(self, vSourcePos, vDestPos) -> "bool": ...


# #endif
