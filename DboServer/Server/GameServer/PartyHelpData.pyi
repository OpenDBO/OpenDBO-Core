# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PartyHelpData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/PartyHelpData.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_NPC_PARTY_HELPDATA_H__  (preprocessor? i barely know her)
__INC_DBOG_NPC_PARTY_HELPDATA_H__ = True

from NtlSharedDef import *  # noqa: F403 (it is fine)

class CPartyHelpData:

    # public:  (we are all consenting adults here)

    CALLOBJ_MAP = dict
    CALLOBJ_VAL = CALLOBJ_MAP.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def IsSaveCallObj(self, hCallObj) -> "bool": ...
    def IsEmpty(self) -> "bool":
        return mapCallObj.size() == 0
    def AddCallObj(self, hCallObj) -> None: ...
    def DeleteCallObj(self, hCallObj) -> None: ...

    self.hTarget: "HOBJECT" = None
    self.dwAggroPoint: "DWORD" = None

    # private:  (we are all consenting adults here)

    self.mapCallObj: "CALLOBJ_MAP" = None


# #endif
