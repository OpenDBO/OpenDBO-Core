# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActDir.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActDir.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTDIR_H_  (preprocessor? i barely know her)
_DBO_TSACTDIR_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Direction action
# 용도 : Client quest, client trigger, Server quest, server trigger pc
# 설명 : 서버는 클라이언트에게 연출 상태로 바꾸라는 메시지를 내려준다.
# 클라이언트, 서버의 TS에서 m_tcJump의 동작 처리를 해준다


class CDboTSActDir(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fRange: "float" = None
    self.m_byDirectionType: "char" = None
    self.m_uiDirectionTblIdx: "int" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_DIR

    def GetRange(self) -> "float": ...
    def SetRange(self, fRange) -> None: ...

    def GetDirectionType(self) -> "char": ...
    def SetDirectionType(self, byDirectionType) -> None: ...

    def GetDirectionTblIdx(self) -> "int": ...
    def SetDirectionTblIdx(self, TblIdx) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetRange(self) -> "float":
    return m_fRange


def GetDirectionType(self) -> "char":
    return m_byDirectionType


def GetDirectionTblIdx(self) -> "int":
    return m_uiDirectionTblIdx


# #endif
