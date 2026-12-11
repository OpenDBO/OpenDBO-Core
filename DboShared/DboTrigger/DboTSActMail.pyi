# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActMail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActMail.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTMAIL_H_  (preprocessor? i barely know her)
_DBO_TSACTMAIL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# mail action


class CDboTSActMail(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_uiZeni: "int" = None
    self.m_byItemCount: "char" = None
    self.m_uiItemTblidx: "int" = None
    self.m_taId: "NTL_TS_TA_ID" = None
    self.m_dtIdx: "int" = None
    self.m_stIdx: "int" = None


    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_MAIL


    def GetZeni(self) -> "int": ...
    def GetItemCount(self) -> "char": ...
    def GetItemTblidx(self) -> "int": ...
    def GetTaIdx(self) -> "NTL_TS_TA_ID": ...
    def GetDtIdx(self) -> "int": ...
    def GetStIdx(self) -> "int": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...



def GetZeni(self) -> "int":
    return m_uiZeni

def GetItemCount(self) -> "char":
    return m_byItemCount

def GetItemTblidx(self) -> "int":
    return m_uiItemTblidx

def GetTaIdx(self) -> "NTL_TS_TA_ID":
    return m_taId

def GetDtIdx(self) -> "int":
    return m_dtIdx

def GetStIdx(self) -> "int":
    return m_stIdx


# #endif
