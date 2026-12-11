# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCond.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCond.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCOND_H_  (preprocessor? i barely know her)
_NTL_TSCOND_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)


#
# Condition entity

class CNtlTSCond(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_COND_BEGIN

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, CNtlTSScrProperty) -> None:
        return
    def TakeScriptDataForScript(self, arg1) -> None:
        return


# #endif
