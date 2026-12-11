# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HitBySkillContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/HitBySkillContainer.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_HITBYSKILLCONTAINER__  (preprocessor? i barely know her)
__DBOG_HITBYSKILLCONTAINER__ = True


from NtlSharedType import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI


class CHitBySkillContainer:
    HITBYSKILLTBLIDX_LIST = list
    HITBYSKILLTBLIDX_VALUE = HITBYSKILLTBLIDX_LIST.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def PushHitBySkill(self, tblidxSkill) -> "bool": ...

    def PopHitBySkill(self) -> "TBLIDX": ...

    def AllDeleteHitBySkill(self) -> None: ...

    def Empty(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_lstHitBySkill: "list" = None

    self.m_bIsLock: "bool" = None



# #endif
