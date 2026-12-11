# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSGroup.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSGROUP_H_  (preprocessor? i barely know her)
_NTL_TSGROUP_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")
CNtlTSCont = object  # forward declaration (python: "what is a forward declaration")


#
# Group entity


class CNtlTSGroup(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    mapdef_ContList = dict

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tgID: "NTL_TS_TG_ID" = None

    self.m_defChildContList: "mapdef_ContList" = None
    self.m_itChildContList: "mapdef_ContList.iterator" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_GROUP_BEGIN

    # Group id
    def GetID(self) -> "NTL_TS_TG_ID": ...
    def SetID(self, uID) -> "NTL_TS_TG_ID": ...

    # Child container
    def GetNumOfChildCont(self) -> "int": ...
    def GetChildCont(self, tcID) -> "CNtlTSCont": ...
    def GetBeginChildCont(self) -> "CNtlTSCont": ...
    def GetNextChildCont(self) -> "CNtlTSCont": ...
    def AttachChildCont(self, pChildCont) -> None: ...
    def DetachChildCont(self, tcID) -> "CNtlTSCont": ...
    def DetachChildCont(self, pChildCont) -> "CNtlTSCont": ...

    # Navigation and run against his and child Entity
    def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...
    def SearchTarget(self, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    def RunTarget(self, tcID, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # Child-related functions used in the script
    def BeginChildForScript(self) -> "CNtlTSScrObject": ...
    def NextChildForScript(self) -> "CNtlTSScrObject": ...
    def AttachChildForScript(self, pChild) -> None: ...

    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    # public:  (we are all consenting adults here)
    def MakeAllObjectList(self, defObjList) -> None: ...


def GetID(self) -> "NTL_TS_TG_ID":
    return m_tgID

def GetNumOfChildCont(self) -> "int":
    return m_defChildContList.size()


# #endif
