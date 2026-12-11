# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPattern.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ActionPattern.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_ACTIONPATTERN__  (preprocessor? i barely know her)
__SERVER_ACTIONPATTERN__ = True

from NtlActionPattern import *  # noqa: F403 (it is fine)


CCharacter = object  # forward declaration (python: "what is a forward declaration")
CContainerActionPatternUnit = object  # forward declaration (python: "what is a forward declaration")


class CActionPattern:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot, pContainerActionPatternUnit) -> "bool": ...
    def Destroy(self) -> None: ...

    def GetCurActionID(self) -> "eACTIONPATTERNID": ...

    def GetWaitTime(self) -> "DWORD": ...

    def Reset(self) -> None: ...

    def ForwardActionPatternIndex(self) -> None: ...

    def GetActionPatternIndex(self) -> "BYTE": ...

    def SendUnitIdx(self) -> None: ...

    def GetTableIdx(self) -> "TBLIDX": ...

    def IsActionMove(self) -> "bool": ...



    self.m_pContainerActionPatternUnit: "CContainerActionPatternUnit" = None

    # private:  (we are all consenting adults here)

    self.m_actionpatternIdx: "BYTE" = None

    self.m_pOwnerBot: "CCharacter" = None

    self.m_bIsSendSameTimePacket: "bool" = None


# #endif
