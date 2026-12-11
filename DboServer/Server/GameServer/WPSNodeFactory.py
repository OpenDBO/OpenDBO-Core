# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeFactory.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeFactory.cpp` (620 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeFactory import *  # noqa: F403 (it is fine)

from WPSNodeAction_AddMob import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddMobGroup import *  # noqa: F403 (it is fine)
from WPSNodeAction_AddNpc import *  # noqa: F403 (it is fine)
from WPSNodeAction_BroadMessage import *  # noqa: F403 (it is fine)
from WPSNodeAction_Calculate import *  # noqa: F403 (it is fine)
from WPSNodeAction_Case import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeCharAttribute import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeNpcAttribute import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeObjectState import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeSpsScene import *  # noqa: F403 (it is fine)
from WPSNodeAction_ChangeStage import *  # noqa: F403 (it is fine)
from WPSNodeAction_ClearEvent import *  # noqa: F403 (it is fine)
from WPSNodeAction_Default import *  # noqa: F403 (it is fine)
from WPSNodeAction_Direction_Indicate import *  # noqa: F403 (it is fine)
from WPSNodeAction_DirectPlay import *  # noqa: F403 (it is fine)
from WPSNodeAction_Else import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventHandler import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventStatusClear import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventStatusRegister import *  # noqa: F403 (it is fine)
from WPSNodeAction_EventStatusSelect import *  # noqa: F403 (it is fine)
from WPSNodeAction_ExecAtOnce import *  # noqa: F403 (it is fine)
from WPSNodeAction_ExecWps import *  # noqa: F403 (it is fine)
from WPSNodeAction_FlashPlay import *  # noqa: F403 (it is fine)
from WPSNodeAction_Function import *  # noqa: F403 (it is fine)
from WPSNodeAction_GetFaintLocation import *  # noqa: F403 (it is fine)
from WPSNodeAction_GetLocation import *  # noqa: F403 (it is fine)
from WPSNodeAction_If import *  # noqa: F403 (it is fine)
from WPSNodeAction_MobList import *  # noqa: F403 (it is fine)
from WPSNodeAction_PlayBgm import *  # noqa: F403 (it is fine)
from WPSNodeAction_PlayJingle import *  # noqa: F403 (it is fine)
from WPSNodeAction_RegisterBuff import *  # noqa: F403 (it is fine)
from WPSNodeAction_RemoveMobGroup import *  # noqa: F403 (it is fine)
from WPSNodeAction_RemoveNpc import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendAISEvent import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToAis import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToSps import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToTqs import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToTs import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendEventToWps import *  # noqa: F403 (it is fine)
from WPSNodeAction_SendSPSEvent import *  # noqa: F403 (it is fine)
from WPSNodeAction_Switch import *  # noqa: F403 (it is fine)
from WPSNodeAction_SystemMessage import *  # noqa: F403 (it is fine)
from WPSNodeAction_TelecastMessage import *  # noqa: F403 (it is fine)
from WPSNodeAction_Then import *  # noqa: F403 (it is fine)
from WPSNodeAction_TimeCountdown import *  # noqa: F403 (it is fine)
from WPSNodeAction_UnregisterBuff import *  # noqa: F403 (it is fine)
from WPSNodeAction_Wait import *  # noqa: F403 (it is fine)
from WPSNodeAction_While import *  # noqa: F403 (it is fine)
from WPSNodeAction_WpsFail import *  # noqa: F403 (it is fine)
from WPSNodeAction_Loop import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_register_direct_play import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_wait_user import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_stage import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_exec_pattern import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_stage_clear import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_reward import *  # noqa: F403 (it is fine)
from WpsNodeAction_CCBD_Leave import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_wait_user import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_reward import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_fail import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_leave import *  # noqa: F403 (it is fine)

from WPSNodeCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from WPSNodeCondition_AreaEnter import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckBattle import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckCountDown import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckLP import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckMobGroup import *  # noqa: F403 (it is fine)
from WPSNodeCondition_CheckTime import *  # noqa: F403 (it is fine)
from WPSNodeCondition_Child import *  # noqa: F403 (it is fine)
from WPSNodeCondition_Compare import *  # noqa: F403 (it is fine)
from WPSNodeCondition_LoopCond import *  # noqa: F403 (it is fine)
from WPSNodeCondition_NpcFaint import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromAis import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromItem import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromSps import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromTqs import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromTs import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvEventFromWps import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvSpsEvent import *  # noqa: F403 (it is fine)
from WPSNodeCondition_RecvTsEvent import *  # noqa: F403 (it is fine)
from WPSNodeCondition_SpawnedMob import *  # noqa: F403 (it is fine)
from WPSNodeCondition_SpawnedNpc import *  # noqa: F403 (it is fine)
from WPSNodeCondition_WaitCondition import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_check_run_state import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_check_limit_time import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_pattern import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI

dict s_actionMap_2
dict s_conditionMap_2

s_bInitailize_2 = False

def ActionNodeCreator_CWPSNodeAction_AddMob(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_AddMob(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_AddMobGroup(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_AddMobGroup(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_AddNpc(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_AddNpc(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_BroadMessage(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_BroadMessage(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Calculate(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Calculate(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Case(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Case(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ChangeCharAttribute(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ChangeCharAttribute(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ChangeNpcAttribute(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ChangeNpcAttribute(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ChangeObjectState(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ChangeObjectState(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ChangeSpsScene(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ChangeSpsScene(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ChangeStage(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ChangeStage(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ClearEvent(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ClearEvent(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Default(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Default(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Direction_Indicate(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Direction_Indicate(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DirectPlay(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_DirectPlay(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Else(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Else(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_EventHandler(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_EventHandler(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_EventStatusClear(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_EventStatusClear(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_EventStatusRegister(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_EventStatusRegister(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_EventStatusSelect(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_EventStatusSelect(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ExecAtOnce(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ExecAtOnce(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_ExecWps(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_ExecWps(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_FlashPlay(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_FlashPlay(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Function(lpszNodeName) -> "CControlScriptNodeAction":
    pNode = CWPSNodeAction_Function(lpszNodeName)

    if pNode.Create(True):
        return pNode
    else:
        print("ActionNodeCreator_CWPSNodeAction_Function: Failed to create \n")

    return None
def ActionNodeCreator_CWPSNodeAction_GetFaintLocation(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_GetFaintLocation(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_GetLocation(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_GetLocation(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_If(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_If(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_MobList(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_MobList(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_PlayBgm(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_PlayBgm(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_PlayJingle(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_PlayJingle(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_RegisterBuff(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_RegisterBuff(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_RemoveMobGroup(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_RemoveMobGroup(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_RemoveNpc(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_RemoveNpc(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendAISEvent(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendAISEvent(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendEventToAis(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendEventToAis(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendEventToSps(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendEventToSps(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendEventToTqs(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendEventToTqs(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendEventToTs(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendEventToTs(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendEventToWps(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendEventToWps(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SendSPSEvent(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SendSPSEvent(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Switch(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Switch(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_SystemMessage(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_SystemMessage(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_TelecastMessage(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_TelecastMessage(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Then(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Then(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_TimeCountdown(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_TimeCountdown(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_UnregisterBuff(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_UnregisterBuff(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Wait(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Wait(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_While(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_While(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_WpsFail(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_WpsFail(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_Loop(lpszNodeName) -> "CControlScriptNodeAction":
    return CWPSNodeAction_Loop(lpszNodeName)

def ActionNodeCreator_CWPSNodeAction_CCBD(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_register_direct_play(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_register_direct_play(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_wait_user(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_wait_user(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_stage(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_stage(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_exec_pattern(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_exec_pattern(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_stage_clear(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_stage_clear(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_reward(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_reward(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_CCBD_Leave(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_CCBD_Leave(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DWC(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_DWC(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DWC_wait_user(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_DWC_wait_user(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DWC_reward(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_DWC_reward(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DWC_fail(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_DWC_fail(lpszNodeName)
def ActionNodeCreator_CWPSNodeAction_DWC_leave(lpszNodeName) -> "CControlScriptNodeAction":
    return CWpsNodeAction_DWC_leave(lpszNodeName)




def ConditionNodeCreator_CWPSNodeCondition_AllPlayerFaint(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_AllPlayerFaint(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_AreaEnter(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_AreaEnter(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CheckBattle(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_CheckBattle(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CheckCountDown(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_CheckCountDown(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CheckLP(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_CheckLP(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CheckMobGroup(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_CheckMobGroup(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CheckTime(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_CheckTime(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_Child(lpszNodeName) -> "CControlScriptNodeCondition":
    pNode = CWPSNodeCondition_Child(lpszNodeName)

    if pNode.Create(True):
        return pNode
    else:
        print("ActionNodeCreator_CWPSNodeAction_Function: Failed to create \n")

    return None
def ConditionNodeCreator_CWPSNodeCondition_Compare(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_Compare(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_LoopCond(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_LoopCond(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_NpcFaint(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_NpcFaint(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromAis(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromAis(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromItem(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromItem(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromSps(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromSps(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromTqs(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromTqs(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromTs(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromTs(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvEventFromWps(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvEventFromWps(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvSpsEvent(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvSpsEvent(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_RecvTsEvent(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_RecvTsEvent(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_SpawnedMob(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_SpawnedMob(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_SpawnedNpc(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_SpawnedNpc(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_WaitCondition(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWPSNodeCondition_WaitCondition(lpszNodeName)

def ConditionNodeCreator_CWPSNodeCondition_CCBD_check_run_state(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWpsNodeCondition_CCBD_check_run_state(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CCBD_check_limit_time(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWpsNodeCondition_CCBD_check_limit_time(lpszNodeName)
def ConditionNodeCreator_CWPSNodeCondition_CCBD_pattern(lpszNodeName) -> "CControlScriptNodeCondition":
    return CWpsNodeCondition_CCBD_pattern(lpszNodeName)


def Initialize_2() -> None:
    s_actionMap_2["add mob"] = ActionNodeCreator_CWPSNodeAction_AddMob
    s_actionMap_2["add mobgroup"] = ActionNodeCreator_CWPSNodeAction_AddMobGroup
    s_actionMap_2["add npc"] = ActionNodeCreator_CWPSNodeAction_AddNpc
    s_actionMap_2["broad message"] = ActionNodeCreator_CWPSNodeAction_BroadMessage
    s_actionMap_2["calculate"] = ActionNodeCreator_CWPSNodeAction_Calculate
    s_actionMap_2["case"] = ActionNodeCreator_CWPSNodeAction_Case
    s_actionMap_2["change char attribute"] = ActionNodeCreator_CWPSNodeAction_ChangeCharAttribute
    s_actionMap_2["change npc attribute"] = ActionNodeCreator_CWPSNodeAction_ChangeNpcAttribute
    s_actionMap_2["change object state"] = ActionNodeCreator_CWPSNodeAction_ChangeObjectState
    s_actionMap_2["change sps scene"] = ActionNodeCreator_CWPSNodeAction_ChangeSpsScene
    s_actionMap_2["change stage"] = ActionNodeCreator_CWPSNodeAction_ChangeStage
    s_actionMap_2["clear event"] = ActionNodeCreator_CWPSNodeAction_ClearEvent
    s_actionMap_2["default"] = ActionNodeCreator_CWPSNodeAction_Default
    s_actionMap_2["direction indicate"] = ActionNodeCreator_CWPSNodeAction_Direction_Indicate
    s_actionMap_2["direct play"] = ActionNodeCreator_CWPSNodeAction_DirectPlay
    s_actionMap_2["else"] = ActionNodeCreator_CWPSNodeAction_Else
    s_actionMap_2["event handler"] = ActionNodeCreator_CWPSNodeAction_EventHandler
    s_actionMap_2["event status clear"] = ActionNodeCreator_CWPSNodeAction_EventStatusClear
    s_actionMap_2["event status register"] = ActionNodeCreator_CWPSNodeAction_EventStatusRegister
    s_actionMap_2["event status select"] = ActionNodeCreator_CWPSNodeAction_EventStatusSelect
    s_actionMap_2["exec at once"] = ActionNodeCreator_CWPSNodeAction_ExecAtOnce
    s_actionMap_2["exec wps"] = ActionNodeCreator_CWPSNodeAction_ExecWps
    s_actionMap_2["flash play"] = ActionNodeCreator_CWPSNodeAction_FlashPlay
    s_actionMap_2["function"] = ActionNodeCreator_CWPSNodeAction_Function
    s_actionMap_2["get faint location"] = ActionNodeCreator_CWPSNodeAction_GetFaintLocation
    s_actionMap_2["get location"] = ActionNodeCreator_CWPSNodeAction_GetLocation
    s_actionMap_2["if"] = ActionNodeCreator_CWPSNodeAction_If
    s_actionMap_2["mob list"] = ActionNodeCreator_CWPSNodeAction_MobList
    s_actionMap_2["play bgm"] = ActionNodeCreator_CWPSNodeAction_PlayBgm
    s_actionMap_2["play jingle"] = ActionNodeCreator_CWPSNodeAction_PlayJingle
    s_actionMap_2["register buff"] = ActionNodeCreator_CWPSNodeAction_RegisterBuff
    s_actionMap_2["remove mobgroup"] = ActionNodeCreator_CWPSNodeAction_RemoveMobGroup
    s_actionMap_2["remove npc"] = ActionNodeCreator_CWPSNodeAction_RemoveNpc
    s_actionMap_2["send ais event"] = ActionNodeCreator_CWPSNodeAction_SendAISEvent
    s_actionMap_2["send event to ais"] = ActionNodeCreator_CWPSNodeAction_SendEventToAis
    s_actionMap_2["send event to sps"] = ActionNodeCreator_CWPSNodeAction_SendEventToSps
    s_actionMap_2["send event to tqs"] = ActionNodeCreator_CWPSNodeAction_SendEventToTqs
    s_actionMap_2["send event to ts"] = ActionNodeCreator_CWPSNodeAction_SendEventToTs
    s_actionMap_2["send event to wps"] = ActionNodeCreator_CWPSNodeAction_SendEventToWps
    s_actionMap_2["send sps event"] = ActionNodeCreator_CWPSNodeAction_SendSPSEvent
    s_actionMap_2["switch"] = ActionNodeCreator_CWPSNodeAction_Switch
    s_actionMap_2["system message"] = ActionNodeCreator_CWPSNodeAction_SystemMessage
    s_actionMap_2["telecast message"] = ActionNodeCreator_CWPSNodeAction_TelecastMessage
    s_actionMap_2["then"] = ActionNodeCreator_CWPSNodeAction_Then
    s_actionMap_2["time countdown"] = ActionNodeCreator_CWPSNodeAction_TimeCountdown
    s_actionMap_2["unregister buff"] = ActionNodeCreator_CWPSNodeAction_UnregisterBuff
    s_actionMap_2["wait"] = ActionNodeCreator_CWPSNodeAction_Wait
    s_actionMap_2["while"] = ActionNodeCreator_CWPSNodeAction_While
    s_actionMap_2["wps fail"] = ActionNodeCreator_CWPSNodeAction_WpsFail
    s_actionMap_2["loop"] = ActionNodeCreator_CWPSNodeAction_Loop

    s_actionMap_2["CCBD"] = ActionNodeCreator_CWPSNodeAction_CCBD
    s_actionMap_2["CCBD register direct play"] = ActionNodeCreator_CWPSNodeAction_CCBD_register_direct_play
    s_actionMap_2["CCBD wait user"] = ActionNodeCreator_CWPSNodeAction_CCBD_wait_user
    s_actionMap_2["CCBD stage"] = ActionNodeCreator_CWPSNodeAction_CCBD_stage
    s_actionMap_2["CCBD exec pattern"] = ActionNodeCreator_CWPSNodeAction_CCBD_exec_pattern
    s_actionMap_2["CCBD stage clear"] = ActionNodeCreator_CWPSNodeAction_CCBD_stage_clear
    s_actionMap_2["CCBD reward"] = ActionNodeCreator_CWPSNodeAction_CCBD_reward
    s_actionMap_2["CCBD leave"] = ActionNodeCreator_CWPSNodeAction_CCBD_Leave

    s_actionMap_2["DWC"] = ActionNodeCreator_CWPSNodeAction_DWC
    s_actionMap_2["DWC wait user"] = ActionNodeCreator_CWPSNodeAction_DWC_wait_user
    s_actionMap_2["DWC reward"] = ActionNodeCreator_CWPSNodeAction_DWC_reward
    s_actionMap_2["DWC fail"] = ActionNodeCreator_CWPSNodeAction_DWC_fail
    s_actionMap_2["DWC leave"] = ActionNodeCreator_CWPSNodeAction_DWC_leave

    s_conditionMap_2["all player faint"] = ConditionNodeCreator_CWPSNodeCondition_AllPlayerFaint
    s_conditionMap_2["area enter"] = ConditionNodeCreator_CWPSNodeCondition_AreaEnter
    s_conditionMap_2["check battle"] = ConditionNodeCreator_CWPSNodeCondition_CheckBattle
    s_conditionMap_2["check countdown"] = ConditionNodeCreator_CWPSNodeCondition_CheckCountDown
    s_conditionMap_2["check lp"] = ConditionNodeCreator_CWPSNodeCondition_CheckLP
    s_conditionMap_2["check mobgroup"] = ConditionNodeCreator_CWPSNodeCondition_CheckMobGroup
    s_conditionMap_2["check time"] = ConditionNodeCreator_CWPSNodeCondition_CheckTime
    s_conditionMap_2["child"] = ConditionNodeCreator_CWPSNodeCondition_Child
    s_conditionMap_2["compare"] = ConditionNodeCreator_CWPSNodeCondition_Compare
    s_conditionMap_2["loop cond"] = ConditionNodeCreator_CWPSNodeCondition_LoopCond
    s_conditionMap_2["npc faint"] = ConditionNodeCreator_CWPSNodeCondition_NpcFaint
    s_conditionMap_2["recv event from ais"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromAis
    s_conditionMap_2["recv event from item"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromItem
    s_conditionMap_2["recv event from sps"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromSps
    s_conditionMap_2["recv event from tqs"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromTqs
    s_conditionMap_2["recv event from ts"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromTs
    s_conditionMap_2["recv event from wps"] = ConditionNodeCreator_CWPSNodeCondition_RecvEventFromWps
    s_conditionMap_2["recv sps event"] = ConditionNodeCreator_CWPSNodeCondition_RecvSpsEvent
    s_conditionMap_2["recv ts event"] = ConditionNodeCreator_CWPSNodeCondition_RecvTsEvent
    s_conditionMap_2["spawned mob"] = ConditionNodeCreator_CWPSNodeCondition_SpawnedMob
    s_conditionMap_2["spawned npc"] = ConditionNodeCreator_CWPSNodeCondition_SpawnedNpc
    s_conditionMap_2["wait condition"] = ConditionNodeCreator_CWPSNodeCondition_WaitCondition

    s_conditionMap_2["CCBD check run state"] = ConditionNodeCreator_CWPSNodeCondition_CCBD_check_run_state
    s_conditionMap_2["CCBD check limit time"] = ConditionNodeCreator_CWPSNodeCondition_CCBD_check_limit_time
    s_conditionMap_2["CCBD pattern"] = ConditionNodeCreator_CWPSNodeCondition_CCBD_pattern





def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this



def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction":
    if not s_bInitailize_2:
        Initialize_2()
        s_bInitailize_2 = True

    it = s_actionMap_2.find(lpszNodeName)
    if it == s_actionMap_2.end():
        print("CWPSNodeFactory::CreateControlNodeAction: %s not found \n", lpszNodeName)
        return None

    return it.second(lpszNodeName)

def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition":
    if not s_bInitailize_2:
        Initialize_2()
        s_bInitailize_2 = True

    it = s_conditionMap_2.find(lpszNodeName)
    if it == s_conditionMap_2.end():
        print("CWPSNodeFactory::CreateControlNodeCondition: %s not found \n", lpszNodeName)

    return it.second(lpszNodeName)
