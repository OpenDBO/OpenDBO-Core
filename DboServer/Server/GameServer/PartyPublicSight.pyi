# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PartyPublicSight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PartyPublicSight.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_NPC_PARTY_PUBLICSIGHT_H__  (preprocessor? i barely know her)
__INC_DBOG_NPC_PARTY_PUBLICSIGHT_H__ = True


CPartyHelpData = object  # forward declaration (python: "what is a forward declaration")
from NtlSharedDef import *  # noqa: F403 (it is fine)

class CPartyPublicSight:

    # public:  (we are all consenting adults here)

    PARTYHELPDATA_MAP = dict
    PARTYHELPDATA_VALUE = PARTYHELPDATA_MAP.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AddHelpList(self, hCallObj, hTarget, dwAggroPoint) -> None: ...
    def DeleteHelpList(self, hCallObj) -> None: ...
    def DeleteHelpList(self, hTarget, hCallObj) -> None: ...
    def AllDeleteHelpList(self) -> None: ...
    def IsHelpTarget(self, hTarget) -> "bool": ...

    def IsEmpty(self) -> "bool":
        return m_mapPartyHelpList.size() == 0

    # private:  (we are all consenting adults here)

    self.m_mapPartyHelpList: "PARTYHELPDATA_MAP" = None
    self.m_bIsDestroy: "bool" = None


# #endif
