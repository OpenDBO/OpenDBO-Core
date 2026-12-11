# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillCondition.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SKILL_CONDITION__  (preprocessor? i barely know her)
__DBOG_SKILL_CONDITION__ = True

from SkillBot import *  # noqa: F403 (it is fine)


CNpc = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CWorldCell = object  # forward declaration (python: "what is a forward declaration")
from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)
CSpellAreaChecker = object  # forward declaration (python: "what is a forward declaration")


class CSkillCondition:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Destroy(self) -> None: ...

    def OnUpdate(self, dwTickTime) -> "CSkillBot": ...

    def GetTarget(self, hTarget, rTargetList) -> "bool": ...

    # private:  (we are all consenting adults here)

    def SkillAppointTargetSelf(self, rTargetList) -> None: ...

    def SkillAppointTargetTarget(self, hTarget, rTargetList) -> None: ...

    def AppointTargetSelf_ApplyTargetSelf(self, rTargetList) -> None: ...

    def AppointTargetSelf_ApplyTargetEnemy(self, rTargetList) -> None: ...

    def AppointTargetSelf_ApplyTargetParty(self, rTargetList) -> None: ...

    def AppointTargetTarget_ApplyTargetSelf(self, hTarget, rTargetList) -> None: ...

    def AppointTargetTarget_ApplyTargetEnemy(self, hTarget, rTargetList) -> None: ...

    def AppointTargetTarget_ApplyTargetParty(self, hTarget, rTargetList) -> None: ...

    # public:  (we are all consenting adults here)

    def GetTargetApplyRange_Cell(self, byObjType, pCell, cSpellAreaChecker, rTargetList, byMaxTargetCount) -> None: ...

    def GetTargetApplyRange_Cell(self, pCell, cSpellAreaChecker, rTargetList, byMaxTargetCount) -> None: ...

    def GetTarget_ApplyRange_PCandNPC(self, pAppointTarget, rTargetList) -> None: ...

    def GetTarget_ApplyRange_Bot(self, pAppointTarget, rTargetList) -> None: ...

    def GetTarget_ApplyRange_Party(self, pAppointTarget, rTargetList, byMaxTargetCount) -> None: ...

    def GetTarget_ApplyRange_Party_LPLow(self, pAppointTarget, rTargetList, byMaxTargetCount) -> None: ...

    def GetApplyRangeType(self) -> "BYTE":
        return m_pSkill.GetOriginalTableData().byApply_Range

    def GetApplyAreaSize1(self) -> "BYTE":
        return m_pSkill.GetOriginalTableData().byApply_Area_Size_1

    def GetApplyAreaSize2(self) -> "BYTE":
        return m_pSkill.GetOriginalTableData().byApply_Area_Size_2

    def GetTargetMaxCount(self) -> "BYTE":
        return m_pSkill.GetOriginalTableData().byApply_Target_Max

    def IsApplyNotMe(self) -> "bool":
        return (m_pSkill.GetOriginalTableData().dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_APPLY_NOT_ME) != 0

    def GetBot(self) -> "CNpc":
        return m_pBot

    def GetSkill(self) -> "CSkillBot":
        return m_pSkill

    def GetSkillTblidx(self) -> "TBLIDX":
        return m_Skill_Tblidx
    def GetSkillBasis(self) -> "BYTE":
        return m_byUse_Skill_Basis
    def GetSkillLP(self) -> "WORD":
        return m_wUse_Skill_LP
    def GetSkillTime(self) -> "WORD":
        return m_wUse_Skill_Time

    def SetBot(self, pBot) -> None:
        m_pBot = pBot

    def SetSkill(self, pSkill) -> None:
        m_pSkill = pSkill

    def SetSkillTblidx(self, skillTblidx) -> None:
        m_Skill_Tblidx = skillTblidx
    def SetSkillBasis(self, byUseSkillBasis) -> None:
        m_byUse_Skill_Basis = byUseSkillBasis
    def SetSkillLP(self, wUseSkillLP) -> None:
        m_wUse_Skill_LP = wUseSkillLP
    def SetSkillTime(self, wUseSkillTime) -> None:
        m_wUse_Skill_Time = wUseSkillTime * 1000

    def SetSkillConditionIdx(self, bySkillConditionIdx) -> None:
        m_bySkillConditionIdx = bySkillConditionIdx
    def GetSkillConditionIdx(self) -> "BYTE":
        return m_bySkillConditionIdx

    def SetCanUseSkill(self, bFlag) -> None:
        m_bCanUse = bFlag
    def GetCanUseSkill(self) -> "bool":
        return m_bCanUse

    # protected:  (we are all consenting adults here)

    def IsObjectInApplyRingRange(self) -> "HOBJECT": ...


    # protected:  (we are all consenting adults here)

    self.m_pBot: "CNpc" = None

    self.m_pSkill: "CSkillBot" = None

    self.m_Skill_Tblidx: "TBLIDX" = None

    self.m_byUse_Skill_Basis: "BYTE" = None

    self.m_wUse_Skill_LP: "WORD" = None

    self.m_wUse_Skill_Time: "WORD" = None

    self.m_dwTime: "DWORD" = None

    self.m_bySkillConditionIdx: "BYTE" = None

    self.m_bCanUse: "bool" = None


# #endif
