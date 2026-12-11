# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActObjConv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActObjConv.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOBJCONV_H_  (preprocessor? i barely know her)
_DBO_TSACTOBJCONV_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Object conversation action


class CDboTSActObjConv(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiWorldTblIdx: "int" = None
    self.m_uiObjIdx: "int" = None
    self.m_eObjConvType: "eOBJCONV_TYPE" = None
    self.m_uiObjConv: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OBJCONV

    def GetWorldTblIdx(self) -> "int": ...
    def SetWorldTblIdx(self, uiWorldTblIdx) -> None: ...

    def GetObjIdx(self) -> "int": ...
    def SetObjIdx(self, uiObjIdx) -> None: ...

    def GetObjConvType(self) -> "eOBJCONV_TYPE": ...
    def SetObjConvType(self, eObjConvType) -> None: ...

    def GetObjConv(self) -> "int": ...
    def SetObjConv(self, uiObjConv) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetWorldTblIdx(self) -> "int":
    return m_uiWorldTblIdx

def GetObjIdx(self) -> "int":
    return m_uiObjIdx

def GetObjConvType(self) -> "eOBJCONV_TYPE":
    return m_eObjConvType

def GetObjConv(self) -> "int":
    return m_uiObjConv


# #endif
