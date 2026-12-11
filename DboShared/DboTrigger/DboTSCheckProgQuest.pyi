# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckProgQuest.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckProgQuest.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCHECKPROGQUEST_H_  (preprocessor? i barely know her)
_DBO_TSCHECKPROGQUEST_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Check progress quest condition


class CDboTSCheckProgQuest(CNtlTSCond):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tQuestID: "NTL_TS_T_ID" = None
    self.m_tNOT: "BOOL" = None  #NEW

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_COND_TYPE_ID_CHECK_PROG_QUEST

    def GetQuestID(self) -> "NTL_TS_T_ID": ...
    def SetQuestID(self, tQID) -> None: ...

    #new unknown
    def GetNOT(self) -> "BOOL": ...
    def SetNOT(self, tNOT) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetQuestID(self) -> "NTL_TS_T_ID":
    return m_tQuestID

def GetNOT(self) -> "BOOL":
    return m_tNOT


# #endif
