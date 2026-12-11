# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillPc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillPc.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PC_SKILL__  (preprocessor? i barely know her)
__PC_SKILL__ = True

from Skill import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
CSkillCondition = object  # forward declaration (python: "what is a forward declaration")

class CSkillPc(CSkill):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pSkillDataRef, pOwnerRef, skillIndex, dwTimeRemaining, nExp, byRpBonusType, bIsRpBonusAuto) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def UseSkill(self, byRpBonusType, hAppointTargetHandle, rvFinalSubjectLoc, rvFinalLoc, byApplyTargetCount, ahApplyTarget, rwResultCode) -> "bool": ...

    def CastSkill(self, hAppointTargetHandle, byApplyTargetCount, ahApplyTarget, bSetData=True) -> None: ...


    # public:  (we are all consenting adults here)

    def OnLearnSkill(self) -> None: ...

    def UpdateRpSetting(self, byRpBonusType, bIsRpBonusAuto, rwResultCode) -> None: ...

    def UpgradeSkill(self, rwResultCode, pNewSkillTbldat) -> "bool": ...

    def CanResetSkill(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def CopyToData(self, pSkillData) -> "int": ...
    def CopyToInfo(self, pSkillInfo) -> "int": ...

    def IsRpBonusAuto(self) -> "bool":
        return m_bIsRpBonusAuto
    def GetRpBonusType(self) -> "BYTE":
        return m_byRpBonusType

    def GetUsedRpBonus(self) -> "BYTE":
        return m_byUseRpBonusType

    # private:  (we are all consenting adults here)

    self.m_nExp: "int" = None

    self.m_byRpBonusType: "BYTE" = None

    self.m_bIsRpBonusAuto: "bool" = None

    self.m_pPlayerRef: "CPlayer" = None


# #endif
