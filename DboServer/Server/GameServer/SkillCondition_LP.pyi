# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillCondition_LP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillCondition_LP.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SKILL_CONDITION_LP__  (preprocessor? i barely know her)
__DBOG_SKILL_CONDITION_LP__ = True

from SkillCondition import *  # noqa: F403 (it is fine)

CSkillBot = object  # forward declaration (python: "what is a forward declaration")

class CSkillCondition_LP(CSkillCondition):
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime) -> "CSkillBot": ...



def OnUpdate(self, dwTickTime) -> "CSkillBot":
    pSkill = CSkillCondition.OnUpdate(dwTickTime)
    if pSkill:
        if m_wUse_Skill_LP == INVALID_WORD:
            ERR_LOG(LOG_GENERAL, "fail : INVALID_WORD == m_wUse_Skill_LP")
            return None
        else:
            if GetBot().ConsiderLPLow(m_wUse_Skill_LP):
                return pSkill

    return None

# #endif
