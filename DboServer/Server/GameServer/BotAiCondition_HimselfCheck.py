# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiCondition_HimselfCheck.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiCondition_HimselfCheck.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiCondition_HimselfCheck import *  # noqa: F403 (it is fine)
from AISNodeCondition_HimselfCheck import *  # noqa: F403 (it is fine)
from AIScriptControlFactoy import *  # noqa: F403 (it is fine)
from EndCondition_HimSelf_LPCheck import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiCondition(pBot, BOTCONTROL_CONDITION_HIMSELFCHECK, "BOTCONTROL_CONDITION_HIMSELFCHECK")
    m_eCheckType = CAISNodeCondition_HimselfCheck.INVALID_AIS_HIMSELF_CHECKTYPE
    m_eValueType = CAISNodeCondition_HimselfCheck.INVALID_AIS_HIMSELF_VALUETYPE
    m_fVal = 0.0
    m_dwTime = 0
    m_scriptnodeID = INVALID_DWORD
    memset(m_tblidxSkill, INVALID_TBLIDX, len(m_tblidxSkill))
    m_byTblidxSkillCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pCond = CAISNodeCondition_HimselfCheck(pControlScriptNode)
    if pCond:
        m_scriptnodeID = pControlScriptNode.GetNodeIndex()
        m_eCheckType = pCond.m_eCheckType
        m_eValueType = pCond.m_eValueType
        memcpy(m_tblidxSkill, pCond.m_tblidxSkill, len(m_tblidxSkill))
        m_eValueType = pCond.m_eValueType
        m_byTblidxSkillCount = pCond.m_byTblidxSkillCount

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CAISNodeCondition_HimselfCheck", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pCond = CBotAiCondition_HimselfCheck(pTo)
    if pCond:
        pCond.m_eCheckType = m_eCheckType
        pCond.m_eValueType = m_eValueType
        pCond.m_fVal = m_fVal
        pCond.m_dwTime = m_dwTime
        pCond.m_scriptnodeID = m_scriptnodeID
        memcpy(pCond.m_tblidxSkill, m_tblidxSkill, len(m_tblidxSkill))
        pCond.m_byTblidxSkillCount = m_byTblidxSkillCount

def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnHalt(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_dwTime = UnsignedSafeIncrease<DWORD>(m_dwTime, dwTickDiff)
    if m_dwTime < 1000:
        return m_status

    m_dwTime = 0

    match m_eCheckType:
        case CAISNodeCondition_HimselfCheck::
            AIS_EVENT_VALUETYPE_PERCENT:
                pass  # TODO(snake): port the rest of this
            return Handle_LP()
        case CAISNodeCondition_HimselfCheck::
            AIS_EVENT_VALUETYPE_SKILLTBLIDX:
                pass  # TODO(snake): port the rest of this
            return Handle_SkillHit()

        case _:
            m_status = FAILED

    return m_status


def Handle_LP(self) -> "int":
    if GetBot().GetBotController().GetCheckupEndCondition().GetEndCondition(m_scriptnodeID):
        return m_status

    if GetBot().ConsiderLPLow(m_fVal):
        CAIScriptControlFactoy factory(GetBot())

        if not GetBot().GetControlStateManager().CopySubControl(m_scriptnodeID, self, GetBot().GetBotController().GetCurrentState(), factory):
            m_status = FAILED
            return m_status

        pEndCondition = CEndCondition_HimSelf_LPCheck(GetBot(), m_eValueType, m_fVal)
        if pEndCondition:
            if not GetBot().GetBotController().GetCheckupEndCondition().AddEndCondition(m_scriptnodeID, pEndCondition):
                ERR_LOG(LOG_BOTAI, "fail : false == AddEndCondition()")
                m_status = FAILED
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pEndCondition")
            m_status = FAILED

    return m_status

def Handle_SkillHit(self) -> "int":
    if GetBot().GetHitBySkillContainer().Empty():
        return m_status

    if m_byTblidxSkillCount == INVALID_BYTE:
        ERR_LOG(LOG_BOTAI, "fail : INVALID_BYTE == m_byTblidxSkillCount")
        m_status = FAILED
        return m_status

    skillTblidx = INVALID_TBLIDX

    nLoopCount = 0

    while True:
        nLoopCount += 1
        if nLoopCount > 1000:
            ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

        skillTblidx = GetBot().GetHitBySkillContainer().PopHitBySkill()

        if skillTblidx == INVALID_TBLIDX:
            break

        for i in range(0, m_byTblidxSkillCount):
            if m_tblidxSkill[i] == skillTblidx:
                CAIScriptControlFactoy factory(GetBot())

                if not GetBot().GetControlStateManager().CopySubControl(m_scriptnodeID, self, GetBot().GetBotController().GetCurrentState(), factory):
                    m_status = FAILED

                return m_status

    return m_status
