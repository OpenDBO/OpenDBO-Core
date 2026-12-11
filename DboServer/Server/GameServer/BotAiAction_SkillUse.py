# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_SkillUse.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_SkillUse.cpp` (172 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_SkillUse import *  # noqa: F403 (it is fine)
from SPSNodeAction_SkillUse import *  # noqa: F403 (it is fine)
from BotAiState_Fight import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from SkillCondition import *  # noqa: F403 (it is fine)
from BotAiAction_Chase import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SKILL_USE, "BOTCONTROL_ACTION_SKILL_USE")
    m_bySkillIndex = INVALID_BYTE

def __init__(self, pBot, bySkillIndex):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_SKILL_USE, "BOTCONTROL_ACTION_SKILL_USE")
    m_bySkillIndex = bySkillIndex

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_SkillUse(pControlScriptNode)
    if pAction:
        m_bySkillIndex = pAction.m_bySkillIndex

        if GetBot().GetSkillManager().IsSkillUseLock():
            return False

        if GetBot().GetSkillManager().GetNumberOfSkill() == 0:
            return False

        if not GetBot().GetSkillManager().FindSkillCondition(m_bySkillIndex):
            return False

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_SkillUse", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pSkillUse = check_cast<CBotAiAction_SkillUse*, CControlState*>(pTo)
    if pSkillUse:
        pSkillUse.m_bySkillIndex = m_bySkillIndex
    else:
        ERR_LOG(LOG_BOTAI, "fail : NULL == pTo")

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pFight = GetBot().GetBotController().GetFightState()
    if pFight:  #check if is initialized.. OnExit could be called when destroying BOT.
        pFight.SetCompulsionTarget(INVALID_HOBJECT)


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    pSkillManager = GetBot().GetSkillManager()
    if not pSkillManager:
        m_status = COMPLETED
        return m_status

    pSkillCond = pSkillManager.FindSkillCondition(m_bySkillIndex)
    if not pSkillCond:
        m_status = COMPLETED
        return m_status

    if UpdateSubControlQueue(dwTickDiff, fMultiple) != COMPLETED:
        return m_status

    if pSkillManager.IsSkillUseLock():
        m_status = COMPLETED
        return m_status

    pTarget = g_pObjectManager.GetChar(GetBot().GetTargetHandle())
    if pTarget == None:
        m_status = COMPLETED
        return m_status

    bChase = False
    rlistCollisionPos: "list" = None

    if pSkillCond.GetSkill().GetOriginalTableData().byApply_Target != DBO_SKILL_APPLY_TARGET_SELF:  #check if we dont use skill on ourself
        if GetBot().ConsiderRange(pSkillCond.GetSkill().GetOriginalTableData().fUse_Range_Max, 30.0 / 100.0) == False:
            if GetBot().IsReachable(pTarget, rlistCollisionPos) == False:
                if rlistCollisionPos.size() > 0:
                    CNtlVector rLoc(rlistCollisionPos.back())
                    if GetBot().IsInRange(rLoc, 1.0):
                        bChase = False
                else:
                    bChase = False
            else:
                bChase = True

    if bChase == False:
        hTarget = INVALID_HOBJECT
        targetList: "sSKILL_TARGET_LIST" = None

        pSkillCond.GetTarget(hTarget, targetList)

        if hTarget == INVALID_HOBJECT:
            m_status = COMPLETED
            return m_status
        else:
            GetBot().GetTargetListManager().SetAggroLastUpdateTime()

            pSkillManager.SetCurSkillTblidx(pSkillCond.GetSkillTblidx())
            pSkillManager.SetCurSkillConditionIdx(m_bySkillIndex)
            pSkillManager.SetSkillUse_Lock()

            wTemp: "WORD" = None
            vFinalSubjectLoc: "CNtlVector" = None
            pSkillCond.GetSkill().UseSkill(INVALID_BYTE, hTarget, vFinalSubjectLoc, GetBot().GetCurLoc(), targetList.byTargetCount, targetList.ahTarget, wTemp)

            if wTemp != 500:
                pSkillManager.SetCurSkillTblidx(INVALID_TBLIDX)
                pSkillManager.SetCurSkillConditionIdx(INVALID_BYTE)
                pSkillManager.SetSkillUse_Unlock()

            m_status = COMPLETED
            return m_status
    else:
        pChase = CBotAiAction_Chase(GetBot(), CBotAiAction_Chase.ATTACKTYPE_SKILL, pSkillCond.GetSkill().GetOriginalTableData().fUse_Range_Max)
        if not AddSubControlQueue(pChase, True):
            m_status = FAILED

    return m_status
