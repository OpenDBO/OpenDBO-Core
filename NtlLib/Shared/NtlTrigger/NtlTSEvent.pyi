# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEvent.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSEVENT_H_  (preprocessor? i barely know her)
_NTL_TSEVENT_H_ = True


from NtlTSEntity import *  # noqa: F403 (it is fine)


#
# Event entity


class CNtlTSEvent(CNtlTSEntity):
    NTL_TS_DECLARE_RTTI

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return NTL_TSENTITY_TYPE_EVENT_BEGIN

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, CNtlTSScrProperty) -> None:
        return
    def TakeScriptDataForScript(self, arg1) -> None:
        return


# #endif
