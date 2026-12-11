# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillManagerBot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillManagerBot.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __BOT_SKILL_MANAGER__  (preprocessor? i barely know her)
__BOT_SKILL_MANAGER__ = True

from SkillManager import *  # noqa: F403 (it is fine)
from SkillBot import *  # noqa: F403 (it is fine)


CCharacterObject = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CSkillCondition = object  # forward declaration (python: "what is a forward declaration")
CMonster = object  # forward declaration (python: "what is a forward declaration")

class CSkillManagerBot(CSkillManager):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, dwMaxNumberOfSkill) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def RemoveSkillAll(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def AddSkill(self, byCount, pBot, pSkill, Skill_Tblidx, byUse_Skill_Basis, wUse_Skill_LP, wUse_Skill_Time) -> "bool": ...

    def GetSkill(self) -> "CSkill": ...

    def GetOwnerCharacter(self) -> "CCharacter": ...

    def GetSkill(self, apSkillCondition, nSkillConditionCount, dwTickTime) -> "CSkillCondition": ...

    def GetSkill(self, dwTickTime) -> "CSkillCondition": ...

    def FindSkillCondition(self, bySkillIdx) -> "CSkillCondition": ...

    def FindSkillCondition(self, skillTblidx) -> "CSkillCondition": ...

    def GetCurSkillCondition(self) -> "CSkillCondition": ...

    def SetCurSkillConditionIdx(self, byCurSkillConditionIdx) -> None: ...

    def IsSkillUseLock(self) -> "bool":
        return m_bIsSkillUseLock

    def SetSkillUse_Lock(self) -> None:
        m_bIsSkillUseLock = True

    def SetSkillUse_Unlock(self) -> None:
        m_bIsSkillUseLock = False

    def IsSkill(self) -> "bool":
        return m_bySkillAllCount > 0

    def FillPetSkillInfo(self, pSkillInfo) -> "BYTE": ...

    def SetCanUseSkill(self, skillIdx, bFlag) -> None: ...


    # public:  (we are all consenting adults here)

    def FinishCasting(self) -> None: ...

    def CancelCasting(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_bySkillAllCount: "BYTE" = None

    self.m_bySkillCondition_LP: "BYTE" = None
    self.m_bySkillCondition_Give: "BYTE" = None
    self.m_bySkillCondition_Time: "BYTE" = None
    self.m_bySkillCondition_RingRange: "BYTE" = None
    self.m_bySkillCondition_OnlyLP: "BYTE" = None


    self.m_apSkillCondition_All = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]
    self.m_apSkillCondition_LP = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]
    self.m_apSkillCondition_Give = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]
    self.m_apSkillCondition_Time = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]
    self.m_apSkillCondition_RingRange = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]
    self.m_apSkillCondition_OnlyLP = [None] * NTL_MAX_NPC_HAVE_SKILL  # was CSkillCondition[NTL_MAX_NPC_HAVE_SKILL]

    self.m_byCurSkillConditionIdx: "BYTE" = None

    self.m_bIsSkillUseLock: "bool" = None



# #endif
