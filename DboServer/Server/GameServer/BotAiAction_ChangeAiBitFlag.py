# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_ChangeAiBitFlag.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_ChangeAiBitFlag.cpp` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BotAiAction_ChangeAiBitFlag import *  # noqa: F403 (it is fine)
from SPSNodeAction_ChangeAiBitFlag import *  # noqa: F403 (it is fine)


def __init__(self, pBot):
    super().__init__()  # was a C++ initializer list: CBotAiAction(pBot, BOTCONTROL_ACTION_CHANGEAIBITFLAG, "BOTCONTROL_ACTION_CHANGEAIBITFLAG")
    m_scriptnodeID = INVALID_DWORD
    m_dwAi_Bit_Mask = 0
    m_dwAi_Bit_Flag = 0
    m_eScriptType = CSPSNodeAction_ChangeAiBitFlag.INVALID_SCRIPTYPE


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnEnter(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnExit(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnUpdate(self, dwTickDiff, fMultiple) -> "int":
    match m_eScriptType:
        case CSPSNodeAction_ChangeAiBitFlag::
            eAIS:
                pass  # TODO(snake): port the rest of this
            GetBot().GetBotController().ChangeControlState_Idle()

            SetBitFlag(AI_FUNC_FLAG_DEFENSIVE)
            SetBitFlag(AI_FUNC_FLAG_TIMID)
            SetBitFlag(AI_FUNC_FLAG_OFFENSIVE)
            SetBitFlag(AI_FUNC_FLAG_SMART_OFFENSIVE)
            SetBitFlag(AI_FUNC_FLAG_ONLYSKILL)
            SetBitFlag(AI_FUNC_FLAG_DESPERATION)
            SetBitFlag(AI_FUNC_FLAG_FLEE)
            SetBitFlag(AI_FUNC_FLAG_RETREAT)
            SetBitFlag(AI_FUNC_FLAG_REVENGE)
            SetBitFlag(AI_FUNC_FLAG_FOCUS)
            SetBitFlag(AI_FUNC_FLAG_MEAN)
            SetBitFlag(AI_FUNC_FLAG_BRAVE)
            SetBitFlag(AI_FUNC_FLAG_ALLIANCE_HELP)
            SetBitFlag(AI_FUNC_FLAG_DEFEND)
            SetBitFlag(AI_FUNC_FLAG_NOT_CHASE)
            SetBitFlag(AI_FUNC_FLAG_NOT_MOVE)

            m_status = COMPLETED
        break

        case CSPSNodeAction_ChangeAiBitFlag::
            eSPS:
                pass  # TODO(snake): port the rest of this
            pAiState = GetBot().GetBotController().GetCurrentState()
            if pAiState:
                if AttackType(pAiState) == FAILED:
                    return m_status

                elif FleeType(pAiState) == FAILED:
                    return m_status

                elif HelpType(pAiState) == FAILED:
                    return m_status

                elif OnlySkill(pAiState) == FAILED:
                    return m_status

                elif TargettingType(pAiState) == FAILED:
                    return m_status

                elif MoveType(pAiState) == FAILED:
                    return m_status

                else:
                    m_status = COMPLETED
            else:
                return ACTIVATED
        break

        case _:
            ERR_LOG(LOG_BOTAI, "fail : m_eScriptType(%d)", m_eScriptType)
            m_status = FAILED
        break

    return m_status

def AttachControlScriptNode(self, pControlScriptNode) -> "bool":
    pAction = CSPSNodeAction_ChangeAiBitFlag(pControlScriptNode)
    if pAction:
        m_scriptnodeID = pControlScriptNode.GetNodeIndex()
        m_dwAi_Bit_Mask = pAction.m_dwAi_Bit_Mask
        m_dwAi_Bit_Flag = pAction.m_dwAi_Bit_Flag
        m_eScriptType = pAction.m_eScriptType

        return True

    ERR_LOG(LOG_BOTAI, "fail : Can't dynamic_cast from CControlScriptNode[%X] to CSPSNodeAction_ChangeAiBitFlag", pControlScriptNode)
    return False

def CopyTo(self, pTo) -> None:
    pAction = CBotAiAction_ChangeAiBitFlag(pTo)
    if pAction:
        pAction.m_scriptnodeID = m_scriptnodeID
        pAction.m_dwAi_Bit_Mask = m_dwAi_Bit_Mask
        pAction.m_dwAi_Bit_Flag = m_dwAi_Bit_Flag
        pAction.m_eScriptType = m_eScriptType


def SetBitFlag(self, dwFlag) -> None:
    if BIT_FLAG_TEST(dwFlag, m_dwAi_Bit_Mask):
        if BIT_FLAG_TEST(dwFlag, m_dwAi_Bit_Flag):
            BIT_FLAG_SET(*GetBot().GetAiBitFlag(), dwFlag)
        else:
            BIT_FLAG_UNSET(*GetBot().GetAiBitFlag(), dwFlag)


def AttackType(self, pAiState) -> "int":
    return None

def FleeType(self, pAiState) -> "int":
    return None

def TargettingType(self, pAiState) -> "int":
    return None

def HelpType(self, pAiState) -> "int":
    return None

def MoveType(self, pAiState) -> "int":
    bHasChaseMask = BIT_FLAG_TEST(m_dwAi_Bit_Mask, 0x100000)
    bHasMoveMask = BIT_FLAG_TEST(m_dwAi_Bit_Mask, 0x200000)

    if bHasChaseMask or bHasMoveMask:
        SetBitFlag(0x100000)
        SetBitFlag(0x200000)

    return m_status

def OnlySkill(self, pAiState) -> "int":
    return None
