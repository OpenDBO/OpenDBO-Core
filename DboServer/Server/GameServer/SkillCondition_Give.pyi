# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillCondition_Give.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillCondition_Give.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_SKILL_CONDITION_GIVE__  (preprocessor? i barely know her)
__DBOG_SKILL_CONDITION_GIVE__ = True

from SkillCondition import *  # noqa: F403 (it is fine)

CSkillBot = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")

class CSkillCondition_Give(CSkillCondition):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pPartyMemberLowLP(NULL)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickTime) -> "CSkillBot": ...

    def AppointTargetSelf_ApplyTargetParty(self, rTargetList) -> None: ...

    def AppointTargetTarget_ApplyTargetParty(self, hTarget, rTargetList) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pPartyMemberLowLP: "CNpc" = None



def OnUpdate(self, dwTickTime) -> "CSkillBot":
    pSkill = CSkillCondition.OnUpdate(dwTickTime)
    if pSkill:
        if m_wUse_Skill_LP == INVALID_WORD:
            ERR_LOG(LOG_GENERAL, "fail : INVALID_WORD == m_wUse_Skill_LP")
            return None
        else:
            pParty = GetBot().GetNpcParty()
            if pParty:
                m_pPartyMemberLowLP = pParty.GetMember_LowLP()
                if m_pPartyMemberLowLP:
                    if m_pPartyMemberLowLP.ConsiderLPLow(m_wUse_Skill_LP):
                        return pSkill

    return None


def AppointTargetSelf_ApplyTargetParty(self, rTargetList) -> None:
    if GetApplyRangeType() and GetTargetMaxCount() != 1:
        GetTarget_ApplyRange_Party_LPLow(m_pPartyMemberLowLP, rTargetList, GetTargetMaxCount())
    else:
        rTargetList.Init()
        rTargetList.AddTarget(m_pPartyMemberLowLP.GetID())


def AppointTargetTarget_ApplyTargetParty(self, hTarget, rTargetList) -> None:
    hTarget = m_pPartyMemberLowLP.GetID()

    if GetApplyRangeType() and GetTargetMaxCount() != 1:
        GetTarget_ApplyRange_Party_LPLow(m_pPartyMemberLowLP, rTargetList, GetTargetMaxCount())
    else:
        rTargetList.Init()
        rTargetList.AddTarget(m_pPartyMemberLowLP.GetID())



# #endif
