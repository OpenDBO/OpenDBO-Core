# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillBot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillBot.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __BOT_SKILL__  (preprocessor? i barely know her)
__BOT_SKILL__ = True

from Skill import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")


class CSkillBot(CSkill):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pSkillDataRef, pOwnerRef, skillIndex) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def UseSkill(self, byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode) -> "bool": ...

    def OnAffected(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pBotRef: "CNpc" = None



# #endif
