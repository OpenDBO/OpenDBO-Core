# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCompleteQInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCompleteQInfo.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCOMPLETEQINFO_H_  (preprocessor? i barely know her)
_DBO_TSCOMPLETEQINFO_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Completion quest info


class CDboTSCompleteQInfo:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_stCQInfo: "sCOMPLETE_QUEST_INFO" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetCompletedQInfo(self) -> "sCOMPLETE_QUEST_INFO": ...

    def SetCompletedQInfo(self, stCQInfo) -> None: ...

    def GetCompletedQBitInfo(self, nPos) -> "sCOMPLETE_QUEST_BIT_INFO": ...

    def GetCompletedQBitPosition(self, tId) -> "BYTE":
        return (tId / eCOMPLETE_QUEST_QUEST_PER_STRUCT)

    def HasBeenClearQuest(self, tId) -> "bool": ...
    def SetClearQuest(self, tId, bOn) -> None: ...

    def SetAllFlagsClear(self, tId) -> None: ...

    # Start Id <= ??? < End Id : 반계 범위 사용
    def InitQuest(self, tStartId, tEndId) -> None: ...


def GetCompletedQInfo(self) -> "sCOMPLETE_QUEST_INFO":
    return m_stCQInfo


# #endif
