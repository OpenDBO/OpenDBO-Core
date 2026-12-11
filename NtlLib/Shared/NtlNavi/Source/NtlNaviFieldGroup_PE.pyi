# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_PE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldGroup_PE.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_FIELD_GROUP_PE_H_  (preprocessor? i barely know her)
_NTL_NAVI_FIELD_GROUP_PE_H_ = True


from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviEntity import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)

iShape = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorldGroup_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviFieldGroup_PE(CNtlNaviEntity_PE):
    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_AgentList = dict

    @dataclass  # was a struct
    class sFILE_CHUNK_INFO:
        def __init__(self):
            pass  # TODO(snake): port the rest of this

        def __init__(self, lChunkSize, pChunk):
            self.lChunkSize = lChunkSize
            self.pChunk = pChunk

        self.lChunkSize: "long" = None
        self.pChunk: "char" = None


    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pParent: "CNtlNaviWorldGroup_PE" = None

    self.m_uiGroupID: "int" = None

    self.m_defAgentList: "mapdef_AgentList" = None

    self.m_pMesh: "iMesh" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def GetParent(self) -> "CNtlNaviWorldGroup_PE": ...
    def SetParent(self, pParent) -> None: ...

    def GetGroupID(self) -> "int": ...
    def SetGroupID(self, uiGroupID) -> None: ...

    def AttachAgent(self, lRadius, pShape) -> None: ...
    def ClearAgent(self) -> None: ...

    def ImportPathData(self, pPath, byLoadFlags) -> "bool": ...

    def GetHeight(self, fX, fZ) -> "float": ...
    def FindNearestPos(self, lAgentRadius, vSourcePos) -> "bool": ...
    def CollisionTest(self, lAgentRadius, vSourcePos, vTargetPos) -> "eCOL_TEST_RESULT": ...
    def FindPath(self, lAgentRadius, vSourcePos, vTargetPos, defNaviPosList) -> "bool": ...


    # Implementations
    # protected:  (we are all consenting adults here)
    def Destroy(self) -> None: ...

    def LoadFileChunk(self, pFileName) -> "sFILE_CHUNK_INFO": ...
    def UnloadFileChunk(self, sFileChunkInfo) -> None: ...


# #endif
