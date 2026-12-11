# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActOutMsg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActOutMsg.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTOUTMSG_H_  (preprocessor? i barely know her)
_DBO_TSACTOUTMSG_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Out msg action


class CDboTSActOutMsg(CNtlTSAction):
    NTL_TS_DECLARE_RTTI

    # Member variables
    # protected:  (we are all consenting adults here)

    self.m_uiIdx: "int" = None
    self.m_TaIdx: "NTL_TS_TA_ID" = None

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_ACT_TYPE_ID_ACT_OUT_MSG


    def GetIdx(self) -> "int": ...
    def GetTaIdx(self) -> "NTL_TS_TA_ID": ...

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


def GetIdx(self) -> "int":
    return m_uiIdx

def GetTaIdx(self) -> "NTL_TS_TA_ID":
    return m_TaIdx


# #endif
