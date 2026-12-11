# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternUnit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternUnit.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_ACTIONPATTERN_UNIT__  (preprocessor? i barely know her)
__SERVER_ACTIONPATTERN_UNIT__ = True

from NtlActionPattern import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CActionPatternUnit:

    # public:  (we are all consenting adults here)

    def __init__(self, eActionPatternID): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    @abstractmethod
    def Create(self, pBot) -> "bool": ...

    def GetActionPatternID(self) -> "eACTIONPATTERNID":
        return self.m_eActionPatternID

    def GetAniTime(self) -> "DWORD":
        return self.m_dwAniPlayTime


    # protected:  (we are all consenting adults here)

    self.m_eActionPatternID: "eACTIONPATTERNID" = None

    self.m_dwAniPlayTime: "DWORD" = None


# #endif
