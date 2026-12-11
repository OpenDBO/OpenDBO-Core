# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillCondition_Time.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillCondition_Time.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SKILL_CONDITION_TIME__  (preprocessor? i barely know her)
__DBOG_SKILL_CONDITION_TIME__ = True

from SkillCondition import *  # noqa: F403 (it is fine)

CSkillBot = object  # forward declaration (python: "what is a forward declaration")

class CSkillCondition_Time(CSkillCondition):
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime) -> "CSkillBot": ...



def OnUpdate(self, dwTickTime) -> "CSkillBot":
    if Dbo_CheckProbability(m_wUse_Skill_LP):
        return CSkillCondition.OnUpdate(dwTickTime)

    return None

# #endif
