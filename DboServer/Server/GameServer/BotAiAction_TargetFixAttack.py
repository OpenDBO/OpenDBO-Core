# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_TargetFixAttack.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_TargetFixAttack.cpp` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_TargetFixAttack import *  # noqa: F403 (it is fine)
from SPSNodeAction_TargetFixAttack import *  # noqa: F403 (it is fine)
from EndCondition_TargetFixAttack import *  # noqa: F403 (it is fine)



def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_TARGETFIXATTACK, "BOTCONTROL_ACTION_TARGETFIXATTACK")
    m_scriptnodeID = INVALID_DWORD
    m_eObjType = INVALID_OBJTYPE
    m_tblidxBot = INVALID_TBLIDX
    m_fScanRange = INVALID_FLOAT
    m_fEndValue_Percent_Target_LP = INVALID_FLOAT
    m_eEndType = CSPSNodeAction_TargetFixAttack.INVALID_ENDTYPE
    m_dwTime = 0
    m_hTarget = INVALID_HOBJECT


def __del__(self):
    pass  # TODO(snake): port the rest of this


def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_TargetFixAttack(pControlScriptNode)
    if pAction:
        m_scriptnodeID = pControlScriptNode.GetNodeIndex()
        m_eObjType = pAction.m_eObjType

        if m_eObjType >= OBJTYPE_PC and m_eObjType <= OBJTYPE_MOB:
            if m_eObjType != OBJTYPE_PC:
                m_tblidxBot = pAction.m_tblidxBot

            m_fScanRange = pAction.m_fScanRange
            m_eEndType = pAction.m_eEndType

            if m_eEndType == CSPSNodeAction_TargetFixAttack.ePERCENT_TARGET_LP:
                m_fEndValue_Percent_Target_LP = pAction.m_fEndValue_Percent_Target_LP
            else:
                ERR_LOG(LOG_SCRIPT, "fail : m_eEndType( %d )", m_eEndType)
                return False
        else:
            ERR_LOG(LOG_SCRIPT, "fail : m_eEndType( %d )", m_eEndType)
            return False

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_TargetFixAttack", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pAction = CBotAiAction_TargetFixAttack(pTo)
    if pAction:
        pAction.m_scriptnodeID = m_scriptnodeID
        pAction.m_eObjType = m_eObjType
        pAction.m_tblidxBot = m_tblidxBot
        pAction.m_fScanRange = m_fScanRange
        pAction.m_fEndValue_Percent_Target_LP = m_fEndValue_Percent_Target_LP
        pAction.m_eEndType = m_eEndType
        pAction.m_dwTime = m_dwTime
        pAction.m_hTarget = m_hTarget

def OnEnter(self) -> None:
    if GetBot().GetObjType() != OBJTYPE_NPC and GetBot().GetObjType() != OBJTYPE_MOB:
        ERR_LOG(LOG_BOTAI, "fail : Not Npc or Mob")
        m_status = FAILED
        return

    if m_eObjType == OBJTYPE_PC:
        m_hTarget = GetBot().ConsiderScanTargetFixedPc(floor(m_fScanRange))
        if m_hTarget == INVALID_HOBJECT:
            return
    elif m_eObjType == OBJTYPE_NPC or m_eObjType == OBJTYPE_MOB:
        m_hTarget = GetBot().ConsiderScanObject(m_tblidxBot, floor(m_fScanRange))
        if m_hTarget == INVALID_HOBJECT:
            return
    else:
        ERR_LOG(LOG_BOTAI, "fail : m_eObjType( %d )", m_eObjType)
        m_status = FAILED
        return

    pTarget = g_pObjectManager.GetChar(m_eObjType, m_hTarget)
    if pTarget and pTarget.IsInitialized():
        GetBot().SetFixedTarget(m_hTarget)

        pEndCondition = CEndCondition_TargetFixAttack(GetBot(), m_hTarget, m_eObjType, m_eEndType, m_fEndValue_Percent_Target_LP)
        if pEndCondition:
            if not GetBot().GetBotController().GetCheckupEndCondition().AddEndCondition(m_scriptnodeID, pEndCondition):
                GetBot().SetFixedTarget(INVALID_HOBJECT)
                m_status = FAILED
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pEndCondition")
            GetBot().SetFixedTarget(INVALID_HOBJECT)
            m_status = FAILED

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    m_status = COMPLETED
    return m_status
