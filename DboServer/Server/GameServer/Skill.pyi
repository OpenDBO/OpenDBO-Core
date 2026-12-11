# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Skill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Skill.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SkillTable import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CSkill:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pSkillDataRef, pOwnerRef, skillIndex) -> "bool": ...

    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff) -> None: ...

    def UseSkill(self, byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode) -> "bool": ...

    def CheckCasting(self) -> "bool": ...
    def CastSkill(self, hAppointTargetHandle, byApplyTargetCount, ahApplyTarget, bSetData=True) -> None: ...

    def OnAffected(self) -> None: ...

    def OnAffectingEnd(self) -> None: ...

    def OnAffectedCanceled(self) -> None: ...

    def IsForBlessBuff(self) -> "bool": ...

    def IsForCurseBuff(self) -> "bool": ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def InitSkillUse(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetSkillId(self) -> "TBLIDX":
        return m_pSkillDataRef.tblidx

    def GetCoolTimeRemaining(self) -> "DWORD":
        return m_dwCoolTimeRemaining
    def SetCoolTimeRemaining(self, dwTime) -> None:
        m_dwCoolTimeRemaining = dwTime
    def DecreaseCoolTimeRemaining(self, dwTickDiff) -> None: ...

    def GetAffectingTimeRemaining(self) -> "DWORD":
        return m_dwAffectingTimeRemaining
    def DecreaseAffectingTimeRemaining(self, dwTickDiff) -> None: ...
    def SetAffectingTimeRemaining(self, dwTime) -> None:
        m_dwAffectingTimeRemaining = dwTime

    def IsForBuff(self) -> "bool": ...

    def GetOriginalTableData(self) -> "sSKILL_TBLDAT":
        return m_pSkillDataRef

    def ChangeOriginalTableData(self, pSkillDataRef) -> None: ...

    def GetOwner(self) -> "CCharacter":
        return m_pOwnerRef

    def GetSkillIndex(self) -> "BYTE":
        return m_skillIndex

    def SetSkillIndex(self, skillIndex) -> None:
        m_skillIndex = skillIndex

    def GetEffectCode(self, byPos) -> "eSYSTEM_EFFECT_CODE":
        return m_aeEffectCode[byPos]

    def GetUseRpBonusType(self) -> "BYTE":
        return m_byUseRpBonusType

    # protected:  (we are all consenting adults here)

    self.m_pSkillDataRef: "sSKILL_TBLDAT" = None

    self.m_pOwnerRef: "CCharacter" = None

    self.m_skillIndex: "BYTE" = None

    self.m_dwCoolTimeRemaining: "DWORD" = None

    self.m_dwAffectingTimeRemaining: "DWORD" = None

    self.m_aeEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_SKILL]


    # protected:  (we are all consenting adults here)

    #skill usage
    self.m_hUseAppointedTarget: "HOBJECT" = None
    self.m_byUseRpBonusType: "BYTE" = None
    self.m_byApplyTargetCount: "BYTE" = None
    self.m_ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
    self.m_vFinalLoc: "CNtlVector" = None
    self.m_vFinalSubjectLoc: "CNtlVector" = None


    @dataclass  # was a struct
    class ACTION_SKILL:
        def __init__(self):
            bCanTargetRecoverOnHit = True
            bCanWakeUpTarget = False

        self.bIsSkillHarmful: "bool" = None
        self.bySkillResultCount: "BYTE" = None
        self.aSkillResult = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was sSKILL_RESULT[NTL_MAX_NUMBER_OF_SKILL_TARGET]

        self.bCanTargetRecoverOnHit: "bool" = None
        self.bCanWakeUpTarget: "bool" = None

        self.bySkillResultBuffCount: "BYTE" = None
        sDBO_BUFF_PARAMETER aBuffParameter[NTL_MAX_NUMBER_OF_SKILL_TARGET][NTL_MAX_EFFECT_IN_SKILL]
        self.dwKeepTime = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was DWORD[NTL_MAX_NUMBER_OF_SKILL_TARGET]
