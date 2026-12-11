# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ContainerActionPatternSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ContainerActionPatternSet.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTAINER_ACTIONPATTERN_SET__  (preprocessor? i barely know her)
__SERVER_CONTAINER_ACTIONPATTERN_SET__ = True


from ContainerActionPatternUnit import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


class CContainerActionPatternSet:
    @dataclass  # was a struct
    class sPATTERN_DATA:
        self.mobTblidx: "TBLIDX" = None
        self.actionePatternTblidx: "TBLIDX" = None
        self.pPatternUnit: "CContainerActionPatternUnit" = None

    PATTERN_MAP = dict
    PATTERN_VAL = PATTERN_MAP.value_type

    ACTIONPATTERN_MAP = std.multimap<TBLIDX, sPATTERN_DATA>
    ACTIONPATTERN_VAL = ACTIONPATTERN_MAP.value_type

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def Add(self, pBot, actionPatternTblidx) -> "bool": ...

    def Clear(self) -> None: ...

    def Find(self, mobTblidx, actionPatternTblidx) -> "CContainerActionPatternUnit": ...

    # private:  (we are all consenting adults here)

    def AddPattern(self, pBot) -> "bool": ...

    def FindPattern(self, tblidxBot) -> "CContainerActionPatternUnit": ...

    # public:  (we are all consenting adults here)

    def DeletePattern(self, tblidxBot) -> "bool": ...

    def AllDeletePattern(self) -> None: ...


    # private:  (we are all consenting adults here)
    self.m_bIsDestroy: "bool" = None

    self.m_mapPattern: "PATTERN_MAP" = None

    self.m_mapActionPattern: "ACTIONPATTERN_MAP" = None


# #endif
