# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillCondition_RingRange.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillCondition_RingRange.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SKILL_CONDITION_RINGRANGE__  (preprocessor? i barely know her)
__DBOG_SKILL_CONDITION_RINGRANGE__ = True

from SkillCondition import *  # noqa: F403 (it is fine)
from BotAiState_Fight import *  # noqa: F403 (it is fine)

CSkillBot = object  # forward declaration (python: "what is a forward declaration")

class CSkillCondition_RingRange(CSkillCondition):
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime) -> "CSkillBot": ...



def OnUpdate(self, dwTickTime) -> "CSkillBot":
    pCurState = GetBot().GetBotController().GetCurrentState()
    if pCurState:
        if pCurState.GetControlStateID() == BOTCONTROL_FIGHT:
            pFight = pCurState

            if pFight.GetCompulsionTarget() == INVALID_HOBJECT:
                pSkill = CSkillCondition.OnUpdate(dwTickTime)
                if pSkill:
                    hProvoker = IsObjectInApplyRingRange()
                    if hProvoker != INVALID_HOBJECT:
                        if GetBot().GetTargetListManager():
                            GetBot().GetTargetListManager().ChangeAggroDirectly(hProvoker, DBO_AGGRO_CHANGE_TYPE_HIGHEST, 10)
                            GetBot().ChangeTarget(hProvoker)
                            return pSkill
                        else:
                            ERR_LOG(LOG_BOTAI, "fail : NULL == GetChar()->GetTargetListManager() : GetChar() Info { ObjType(%d) Handle(%d) Tblidx(%u)", GetBot().GetObjType(), GetBot().GetID(), GetBot().GetTblidx())

    return None

# #endif
