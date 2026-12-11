# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ApplyAiFunc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ApplyAiFunc.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Npc import *  # noqa: F403 (it is fine)
from AIScriptManager import *  # noqa: F403 (it is fine)
from BotAiCondition_ScanTarget import *  # noqa: F403 (it is fine)
from AIScriptControlFactoy import *  # noqa: F403 (it is fine)
from BotAiCondition_AllianceHelpMe import *  # noqa: F403 (it is fine)
from BotAiCondition_Defend import *  # noqa: F403 (it is fine)
from BotAiCondition_Flee import *  # noqa: F403 (it is fine)
from BotAiCondition_Retreat import *  # noqa: F403 (it is fine)




def ApplyAiFunc_OffenceType(pBot, pAiState) -> "bool":
    if pBot:
        if pBot.IsSummonPet():
            return True

        if pAiState:
            if pAiState.GetControlStateID() == BOTCONTROL_IDLE:
                if pBot.HasAIFunction(AI_FUNC_FLAG_OFFENSIVE):
                    pScanTarget = CBotAiCondition_ScanTarget(pBot, CBotAiCondition_ScanTarget.BOTAI_SMARTSCAN_NORMAL, 0)
                    if not pAiState.AddSubControlList(pScanTarget, False):
                        return False
                elif pBot.HasAIFunction(AI_FUNC_FLAG_SMART_OFFENSIVE):
                    pScanTarget = CBotAiCondition_ScanTarget(pBot, CBotAiCondition_ScanTarget.BOTAI_SMARTSCAN_UNDER, 1)
                    if not pAiState.AddSubControlList(pScanTarget, False):
                        return False
            return True

    return False

def ApplyAiFunc_HelpType(pBot, pAiState) -> "bool":
    if pBot:
        if pAiState:
            if pBot.HasAIFunction(AI_FUNC_FLAG_ALLIANCE_HELP) and pBot.GetAllianceID() != INVALID_ALLIANCEID:  #not sure if need to do alianceid check.. but some mobs have invalid alianceid
                if not pAiState.AddSubControlList(CBotAiCondition_AllianceHelpMe(pBot), False):
                    return False

            if pBot.HasAIFunction(AI_FUNC_FLAG_DEFEND) and pBot.GetAllianceID() != INVALID_ALLIANCEID:  #not sure if need to do alianceid check.. but some mobs have invalid alianceid
                if not pAiState.AddSubControlList(CBotAiCondition_Defend(pBot, 5000), False):
                    return False

            return True

    return False

def ApplyAiFunc_FleeType(pBot, pAiState) -> "bool":
    if pBot:
        if pAiState:
            if pBot.IsFleeAble():
                if not pAiState.AddSubControlList(CBotAiCondition_Flee(pBot, 30.0), False):
                    return False

            if not pBot.IsRetreat() and pBot.HasAIFunction(AI_FUNC_FLAG_RETREAT):
                if not pAiState.AddSubControlList(CBotAiCondition_Retreat(pBot), False):
                    return False

            return True

    return False

def AttachAIS_State(pBot, pBotAiState, eAttachAisNode) -> "bool":
    bRet = False

    if pBot:
        if pBotAiState:
            if pBot.GetAiScript() != INVALID_TBLIDX:
                CAIScriptControlFactoy factory(pBot)

                if not g_pAiScriptManager.AttachScript(pBotAiState, factory, pBot.GetAiScript(), pBot.GetAiScriptScene(), eAttachAisNode):
                    return False

            bRet = True
        else:
            ERR_LOG(LOG_BOTAI, "fail : NULL == pControlState_Bot. eAttachAisNode %u", eAttachAisNode)
            bRet = False
    else:
        ERR_LOG(LOG_BOTAI, "NULL == pBot. eAttachAisNode %u", eAttachAisNode)
        bRet = False

    return bRet
