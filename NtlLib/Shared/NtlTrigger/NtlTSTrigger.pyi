# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSTrigger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSTrigger.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSTRIGGER_H_  (preprocessor? i barely know her)
_NTL_TSTRIGGER_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)


CNtlTSGroup = object  # forward declaration (python: "what is a forward declaration")


#
# Trigger entity


class CNtlTSTrigger(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    hashdef_GroupList = dict

    #NEW
    self.m_GroupList: "hashdef_GroupList" = None
    self.m_itGroupList: "hashdef_GroupList.iterator" = None

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tID: "NTL_TS_T_ID" = None

    self.m_bCanRepeat: "bool" = None
    self.m_bCanShare: "bool" = None
    self.m_bOutStateMsg: "bool" = None

    #	hashdef_GroupList					m_GroupList;
    #	hashdef_GroupList::iterator			m_itGroupList;

    self.m_uiTitle: "int" = None  # 트리거의 제목

    self.m_uiQuestCategory: "int" = None  # new unknown

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_TRIGGER_BEGIN

    # Trigger id
    def GetID(self) -> "NTL_TS_T_ID": ...
    def SetID(self, tID) -> "NTL_TS_T_ID": ...

    # 반복 퀘스트
    def IsRepeatQuest(self) -> "bool": ...
    def SetRepeatQuest(self, bCanRepeat) -> None: ...

    # 공유 가능 퀘스트
    def IsShareQuest(self) -> "bool": ...
    def SetShareQuest(self, bCanShare) -> None: ...

    # Status messages output
    def IsOutStateMsg(self) -> "bool": ...
    def SetOutStateMsg(self, bOutStateMsg) -> None: ...

    # Group
    def GetGroup(self, tgId) -> "CNtlTSGroup": ...
    def AttachGroup(self, pGroup) -> None: ...

    # Title
    def GetTitle(self) -> "int": ...
    def SetTitle(self, uiTitle) -> None: ...

    # QC
    def GetQC(self) -> "int": ...
    def SetQC(self, intQC) -> None: ...

    # Navigation and run for themselves and child Entity
    def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...
    def SearchTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    def RunTarget(self, tgID, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Child-related functions that are used in the script
    def BeginChildForScript(self) -> "CNtlTSScrObject": ...
    def NextChildForScript(self) -> "CNtlTSScrObject": ...
    def AttachChildForScript(self, pChild) -> None: ...

    # A function for loading and input from the data of the component object to the script
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    # public:  (we are all consenting adults here)
    def MakeAllObjectList(self, defObjList) -> None: ...


def GetID(self) -> "NTL_TS_T_ID":
    return m_tID

def IsShareQuest(self) -> "bool":
    return m_bCanShare

def IsRepeatQuest(self) -> "bool":
    return m_bCanRepeat

def IsOutStateMsg(self) -> "bool":
    return m_bOutStateMsg

def GetTitle(self) -> "int":
    return m_uiTitle

def GetQC(self) -> "int":
    return m_uiQuestCategory

# #endif
