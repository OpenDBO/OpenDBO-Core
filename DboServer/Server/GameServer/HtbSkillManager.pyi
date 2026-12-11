# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HtbSkillManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/HtbSkillManager.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PC_HTB_SKILL_MANAGER__  (preprocessor? i barely know her)
__PC_HTB_SKILL_MANAGER__ = True

from HtbSkill import *  # noqa: F403 (it is fine)
from NtlLinkArray import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")


class CHtbSkillManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef) -> "bool": ...

    def Destroy(self) -> None: ...

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def LearnHtbSkill(self, skillTblidx, rwResultCode) -> None: ...

    def AddHtbSkill(self, pHtbSkill) -> "bool": ...

    def GetHtbSkill(self, bySlot) -> "CHtbSkill": ...

    def FindHtbSkill(self, tblidx) -> "CHtbSkill": ...

    def CanLearnHtbSkill(self, tblidx, rwResultCode) -> "bool": ...

    def LearnHtb(self, skillTblidx, rwResultCode) -> None: ...

    # public:  (we are all consenting adults here)

    def CopyToInfo(self, pHtbInfo) -> "int": ...
    def CopyToData(self, pHtbData) -> "int": ...

    def _SaveHtbCooldowns(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pPlayerRef: "CPlayer" = None

    self.m_ppHtbSkill: "CHtbSkill" = None

    CNtlLinkArray_Static<CHtbSkill *> m_htbList



# #endif
