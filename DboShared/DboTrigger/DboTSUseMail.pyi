# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSUseMail.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSUseMail.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSUSEMAIL_H_  (preprocessor? i barely know her)
_DBO_TSUSEMAIL_H_ = True


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Use mail event


class CDboTSUseMail(CNtlTSEvent):
    NTL_TS_DECLARE_RTTI

    # Constructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetEntityType(self) -> "int":
        return DBO_EVENT_TYPE_ID_USERMAIL

    # Implementations
    # protected:  (we are all consenting adults here)
    # 스크립트로 부터 컴포넌트 객체의 데이터를 로딩 및 입력 시키기 위한 함수
    def ApplyScriptDataForScript(self, clProperty) -> None: ...
    def TakeScriptDataForScript(self, clProperty) -> None: ...


# #endif
