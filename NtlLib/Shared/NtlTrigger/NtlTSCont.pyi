# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCont.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCont.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCONT_H_  (preprocessor? i barely know her)
_NTL_TSCONT_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI


CNtlTSRecv = object  # forward declaration (python: "what is a forward declaration")
CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")


#
# Container entity


class CNtlTSCont(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Declarations
    # public:  (we are all consenting adults here)
    vecdef_EntityList = list
    listdef_ContList = list

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tcID: "NTL_TS_TC_ID" = None  # 자신의 고유 아이디 값

    # 자신이 실행 할 수 있는 자식 Entity 리스트
    # CTSEvent, CTSCondition, CTSAction에서 상속 받은 객체만이
    # Container의 자식이 될 수 있다
    self.m_defChildEntityList: "vecdef_EntityList" = None
    self.m_itChildEntityList: "vecdef_EntityList.iterator" = None

    self.m_defPrevLink: "listdef_ContList" = None  # 이전 링크
    self.m_itLink: "listdef_ContList.iterator" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_CONT_BEGIN

    # Container id
    def GetID(self) -> "NTL_TS_TC_ID": ...
    def SetID(self, tcID) -> "NTL_TS_TC_ID": ...

    # Child entity
    def GetNumOfChildEntity(self) -> "int": ...
    def GetChildEntity(self, nIdx) -> "CNtlTSEntity": ...
    def FindChildEntity(self, taId) -> "CNtlTSEntity": ...
    def GetEventEntity(self) -> "CNtlTSEntity": ...
    def AttachChildEntity(self, pEntity) -> "bool": ...
    def DetachChildEntity(self, pEntity) -> None: ...

    # Previous link container
    def GetNumOfPrevLink(self) -> "int": ...
    def BeginPrevLink(self) -> "NTL_TS_TC_ID": ...
    def NextPrevLink(self) -> "NTL_TS_TC_ID": ...
    def AttachPrevLink(self, tcId) -> "bool": ...
    def DetachPrevLink(self, tcId) -> None: ...

    # 자신 및 자식 Entity들에 대한 탐색 및 실행
    def SearchAll(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...
    def RunAll(self, pTSRecv, pParam) -> "NTL_TSRESULT": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트에서 사용되는 자식 관련 함수들
    def BeginChildForScript(self) -> "CNtlTSScrObject": ...
    def NextChildForScript(self) -> "CNtlTSScrObject": ...
    def AttachChildForScript(self, pChild) -> None: ...

    # public:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...

    # public:  (we are all consenting adults here)
    def MakeAllObjectList(self, defObjList) -> None: ...
    def ParsingLinkInfo(self, strContents) -> "bool": ...


def GetID(self) -> "NTL_TS_TC_ID":
    return m_tcID

def GetNumOfChildEntity(self) -> "int":
    return m_defChildEntityList.size()

def GetChildEntity(self, nIdx) -> "CNtlTSEntity":
    return m_defChildEntityList[nIdx]

def GetNumOfPrevLink(self) -> "int":
    return m_defPrevLink.size()


# #endif
