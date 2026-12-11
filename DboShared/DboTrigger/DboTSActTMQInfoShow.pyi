# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTMQInfoShow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActTMQInfoShow.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTTMQINFOSHOW_H_  (preprocessor? i barely know her)
_DBO_TSACTTMQINFOSHOW_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTimeQuest import *  # noqa: F403 (it is fine)


class CDboTSActTMQInfoShow(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_eInfoType: "eTIMEQUEST_INFORMATION_TYPE" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_TMQINFOTYPE

    def GetTMQInfoType(self) -> "eTIMEQUEST_INFORMATION_TYPE": ...
    def SetTMQInfoType(self, eInfoType) -> None: ...



    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetTMQInfoType(self) -> "eTIMEQUEST_INFORMATION_TYPE":
    return m_eInfoType


# #endif
