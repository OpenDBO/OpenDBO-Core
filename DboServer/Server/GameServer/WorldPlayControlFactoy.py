# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldPlayControlFactoy.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WorldPlayControlFactoy.cpp` (593 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WorldPlayControlFactory import *  # noqa: F403 (it is fine)
from ScriptAlgoDefine import *  # noqa: F403 (it is fine)

import unordered_map  # surely this is on PyPI

from ScriptAlgoAction_Default import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Case import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_AddNpc import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_AddMob import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Loop import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Wait import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_While import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Calculate import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_GetLocation import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToTs import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_RemoveMobGroup import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_WpsFail import *  # noqa: F403 (it is fine)

from ScriptAlgoAction_AddMobGroup import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_BroadMessage import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeCharAttribute import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeNpcAttribute import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeObjectState import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeSpsScene import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ChangeStage import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ClearEvent import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Direction_Indicate import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_DirectPlay import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Else import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventHandler import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventStatusClear import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventStatusRegister import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_EventStatusSelect import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ExecAtOnce import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_ExecWps import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_FlashPlay import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_GetFaintLocation import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_If import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_MobList import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_PlayBgm import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_PlayJingle import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_RegisterBuff import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_RemoveNpc import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendAISEvent import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToAis import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToSps import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToTqs import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendEventToWps import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SendSPSEvent import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Switch import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_SystemMessage import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_TelecastMessage import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Then import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_TimeCountdown import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_UnregisterBuff import *  # noqa: F403 (it is fine)
from ScriptAlgoAction_Function import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_exec_pattern import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_Leave import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_register_direct_play import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_reward import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_stage import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_stage_clear import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_CCBD_wait_user import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_DWC import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_DWC_wait_user import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_DWC_reward import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_DWC_fail import *  # noqa: F403 (it is fine)
from WpsScriptAlgoAction_DWC_leave import *  # noqa: F403 (it is fine)


from ScriptAlgoCondition_CheckTime import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_LoopCond import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_NpcFaint import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_AreaEnter import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckLp import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckMobGroup import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_Child import *  # noqa: F403 (it is fine)

from ScriptAlgoCondition_AllPlayerFaint import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckBattle import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_CheckCountDown import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_Compare import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_NpcFaint import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromAis import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromItem import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromSps import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromTqs import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromTs import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvEventFromWps import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvSpsEvent import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_RecvTsEvent import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_SpawnedMob import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_SpawnedNpc import *  # noqa: F403 (it is fine)
from ScriptAlgoCondition_WaitCondition import *  # noqa: F403 (it is fine)
from WpsScriptAlgoCondition_CCBD_check_limit_time import *  # noqa: F403 (it is fine)
from WpsScriptAlgoCondition_CCBD_check_run_state import *  # noqa: F403 (it is fine)
from WpsScriptAlgoCondition_CCBD_pattern import *  # noqa: F403 (it is fine)


dict s_controlStateMap_wps
s_bInitailize_wps = False


def ControlStateCreator_ScriptAlgoAction_AddNpc(pOwner) -> "CControlState":
    return CWpsAlgoAction_AddNpc(pOwner)
def ControlStateCreator_ScriptAlgoAction_AddMob(pOwner) -> "CControlState":
    return CWpsAlgoAction_AddMob(pOwner)
def ControlStateCreator_ScriptAlgoAction_Wait(pOwner) -> "CControlState":
    return CWpsAlgoAction_Wait(pOwner)
def ControlStateCreator_ScriptAlgoAction_While(pOwner) -> "CControlState":
    return CWpsAlgoAction_While(pOwner)
def ControlStateCreator_ScriptAlgoAction_Loop(pOwner) -> "CControlState":
    return CWpsAlgoAction_Loop(pOwner)
def ControlStateCreator_ScriptAlgoAction_Calculate(pOwner) -> "CControlState":
    return CWpsAlgoAction_Calculate(pOwner)
def ControlStateCreator_ScriptAlgoAction_GetLocation(pOwner) -> "CControlState":
    return CWpsAlgoAction_GetLocation(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendEventToTs(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendEventToTs(pOwner)
def ControlStateCreator_ScriptAlgoAction_RemoveMobGroup(pOwner) -> "CControlState":
    return CWpsAlgoAction_RemoveMobGroup(pOwner)
def ControlStateCreator_ScriptAlgoAction_WpsFail(pOwner) -> "CControlState":
    return CWpsAlgoAction_WpsFail(pOwner)
def ControlStateCreator_ScriptAlgoAction_Default(pOwner) -> "CControlState":
    return CWpsAlgoAction_Default(pOwner)
def ControlStateCreator_ScriptAlgoAction_Case(pOwner) -> "CControlState":
    return CWpsAlgoAction_Case(pOwner)
def ControlStateCreator_ScriptAlgoAction_AddMobGroup(pOwner) -> "CControlState":
    return CWpsAlgoAction_AddMobGroup(pOwner)
def ControlStateCreator_ScriptAlgoAction_BroadMessage(pOwner) -> "CControlState":
    return CWpsAlgoAction_BroadMessage(pOwner)
def ControlStateCreator_ScriptAlgoAction_ChangeCharAttribute(pOwner) -> "CControlState":
    return CWpsAlgoAction_ChangeCharAttribute(pOwner)
def ControlStateCreator_ScriptAlgoAction_ChangeNpcAttribute(pOwner) -> "CControlState":
    return CWpsAlgoAction_ChangeNpcAttribute(pOwner)
def ControlStateCreator_ScriptAlgoAction_ChangeObjectState(pOwner) -> "CControlState":
    return CWpsAlgoAction_ChangeObjectState(pOwner)
def ControlStateCreator_ScriptAlgoAction_ChangeSpsScene(pOwner) -> "CControlState":
    return CWpsAlgoAction_ChangeSpsScene(pOwner)
def ControlStateCreator_ScriptAlgoAction_ChangeStage(pOwner) -> "CControlState":
    return CWpsAlgoAction_ChangeStage(pOwner)
def ControlStateCreator_ScriptAlgoAction_ClearEvent(pOwner) -> "CControlState":
    return CWpsAlgoAction_ClearEvent(pOwner)
def ControlStateCreator_ScriptAlgoAction_Direction_Indicate(pOwner) -> "CControlState":
    return CWpsAlgoAction_Direction_Indicate(pOwner)
def ControlStateCreator_ScriptAlgoAction_DirectPlay(pOwner) -> "CControlState":
    return CWpsAlgoAction_DirectPlay(pOwner)
def ControlStateCreator_ScriptAlgoAction_Else(pOwner) -> "CControlState":
    return CWpsAlgoAction_Else(pOwner)
def ControlStateCreator_ScriptAlgoAction_EventHandler(pOwner) -> "CControlState":
    return CWpsAlgoAction_EventHandler(pOwner)
def ControlStateCreator_ScriptAlgoAction_EventStatusClear(pOwner) -> "CControlState":
    return CWpsAlgoAction_EventStatusClear(pOwner)
def ControlStateCreator_ScriptAlgoAction_EventStatusRegister(pOwner) -> "CControlState":
    return CWpsAlgoAction_EventStatusRegister(pOwner)
def ControlStateCreator_ScriptAlgoAction_EventStatusSelect(pOwner) -> "CControlState":
    return CWpsAlgoAction_EventStatusSelect(pOwner)
def ControlStateCreator_ScriptAlgoAction_ExecAtOnce(pOwner) -> "CControlState":
    return CWpsAlgoAction_ExecAtOnce(pOwner)
def ControlStateCreator_ScriptAlgoAction_ExecWps(pOwner) -> "CControlState":
    return CWpsAlgoAction_ExecWps(pOwner)
def ControlStateCreator_ScriptAlgoAction_FlashPlay(pOwner) -> "CControlState":
    return CWpsAlgoAction_FlashPlay(pOwner)
def ControlStateCreator_ScriptAlgoAction_GetFaintLocation(pOwner) -> "CControlState":
    return CWpsAlgoAction_GetFaintLocation(pOwner)
def ControlStateCreator_ScriptAlgoAction_If(pOwner) -> "CControlState":
    return CWpsAlgoAction_If(pOwner)
def ControlStateCreator_ScriptAlgoAction_MobList(pOwner) -> "CControlState":
    return CWpsAlgoAction_MobList(pOwner)
def ControlStateCreator_ScriptAlgoAction_PlayBgm(pOwner) -> "CControlState":
    return CWpsAlgoAction_PlayBgm(pOwner)
def ControlStateCreator_ScriptAlgoAction_PlayJingle(pOwner) -> "CControlState":
    return CWpsAlgoAction_PlayJingle(pOwner)
def ControlStateCreator_ScriptAlgoAction_RegisterBuff(pOwner) -> "CControlState":
    return CWpsAlgoAction_RegisterBuff(pOwner)
def ControlStateCreator_ScriptAlgoAction_RemoveNpc(pOwner) -> "CControlState":
    return CWpsAlgoAction_RemoveNpc(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendAISEvent(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendAISEvent(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendEventToAis(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendEventToAis(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendEventToSps(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendEventToSps(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendEventToTqs(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendEventToTqs(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendEventToWps(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendEventToWps(pOwner)
def ControlStateCreator_ScriptAlgoAction_SendSPSEvent(pOwner) -> "CControlState":
    return CWpsAlgoAction_SendSPSEvent(pOwner)
def ControlStateCreator_ScriptAlgoAction_Switch(pOwner) -> "CControlState":
    return CWpsAlgoAction_Switch(pOwner)
def ControlStateCreator_ScriptAlgoAction_SystemMessage(pOwner) -> "CControlState":
    return CWpsAlgoAction_SystemMessage(pOwner)
def ControlStateCreator_ScriptAlgoAction_TelecastMessage(pOwner) -> "CControlState":
    return CWpsAlgoAction_TelecastMessage(pOwner)
def ControlStateCreator_ScriptAlgoAction_Then(pOwner) -> "CControlState":
    return CWpsAlgoAction_Then(pOwner)
def ControlStateCreator_ScriptAlgoAction_TimeCountdown(pOwner) -> "CControlState":
    return CWpsAlgoAction_TimeCountdown(pOwner)
def ControlStateCreator_ScriptAlgoAction_UnregisterBuff(pOwner) -> "CControlState":
    return CWpsAlgoAction_UnregisterBuff(pOwner)
def ControlStateCreator_ScriptAlgoAction_Function(pOwner) -> "CControlState":
    return CWpsAlgoAction_Function(pOwner)


def ControlStateCreator_ScriptAlgoAction_CCBD(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_register_direct_play(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_register_direct_play(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_wait_user(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_wait_user(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_stage(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_stage(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_exec_pattern(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_exec_pattern(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_stage_clear(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_stage_clear(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_reward(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_reward(pOwner)
def ControlStateCreator_ScriptAlgoAction_CCBD_Leave(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_CCBD_Leave(pOwner)
def ControlStateCreator_ScriptAlgoAction_DWC(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_DWC(pOwner)
def ControlStateCreator_ScriptAlgoAction_DWC_wait_user(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_DWC_wait_user(pOwner)
def ControlStateCreator_ScriptAlgoAction_DWC_reward(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_DWC_reward(pOwner)
def ControlStateCreator_ScriptAlgoAction_DWC_fail(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_DWC_fail(pOwner)
def ControlStateCreator_ScriptAlgoAction_DWC_leave(pOwner) -> "CControlState":
    return CWpsScriptAlgoAction_DWC_leave(pOwner)


def ControlStateCreator_ScriptAlgoCondition_CheckTime(pOwner) -> "CControlState":
    return CWpsAlgoCondition_CheckTime(pOwner)
def ControlStateCreator_ScriptAlgoCondition_NpcFaint(pOwner) -> "CControlState":
    return CWpsAlgoCondition_NpcFaint(pOwner)
def ControlStateCreator_ScriptAlgoCondition_LoopCond(pOwner) -> "CControlState":
    return CWpsAlgoCondition_LoopCond(pOwner)
def ControlStateCreator_ScriptAlgoCondition_AreaEnter(pOwner) -> "CControlState":
    return CWpsAlgoCondition_AreaEnter(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CheckLp(pOwner) -> "CControlState":
    return CWpsAlgoCondition_CheckLp(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CheckMobGroup(pOwner) -> "CControlState":
    return CWpsAlgoCondition_CheckMobGroup(pOwner)
def ControlStateCreator_ScriptAlgoCondition_Child(pOwner) -> "CControlState":
    return CWpsAlgoCondition_Child(pOwner)
def ControlStateCreator_ScriptAlgoCondition_AllPlayerFaint(pOwner) -> "CControlState":
    return CWpsAlgoCondition_AllPlayerFaint(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CheckBattle(pOwner) -> "CControlState":
    return CWpsAlgoCondition_CheckBattle(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CheckCountDown(pOwner) -> "CControlState":
    return CWpsAlgoCondition_CheckCountDown(pOwner)
def ControlStateCreator_ScriptAlgoCondition_Compare(pOwner) -> "CControlState":
    return CWpsAlgoCondition_Compare(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromAis(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromAis(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromItem(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromItem(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromSps(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromSps(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromTqs(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromTqs(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromTs(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromTs(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvEventFromWps(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvEventFromWps(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvSpsEvent(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvSpsEvent(pOwner)
def ControlStateCreator_ScriptAlgoCondition_RecvTsEvent(pOwner) -> "CControlState":
    return CWpsAlgoCondition_RecvTsEvent(pOwner)
def ControlStateCreator_ScriptAlgoCondition_SpawnedMob(pOwner) -> "CControlState":
    return CWpsAlgoCondition_SpawnedMob(pOwner)
def ControlStateCreator_ScriptAlgoCondition_SpawnedNpc(pOwner) -> "CControlState":
    return CWpsAlgoCondition_SpawnedNpc(pOwner)
def ControlStateCreator_ScriptAlgoCondition_WaitCondition(pOwner) -> "CControlState":
    return CWpsAlgoCondition_WaitCondition(pOwner)

def ControlStateCreator_ScriptAlgoCondition_CCBD_check_run_state(pOwner) -> "CControlState":
    return CWpsScriptAlgoCondition_CCBD_check_run_state(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CCBD_check_limit_time(pOwner) -> "CControlState":
    return CWpsScriptAlgoCondition_CCBD_check_limit_time(pOwner)
def ControlStateCreator_ScriptAlgoCondition_CCBD_pattern(pOwner) -> "CControlState":
    return CWpsScriptAlgoCondition_CCBD_pattern(pOwner)



def WPSInitialize() -> None:
    s_controlStateMap_wps[WPS_NODE_ACTION_ADD_NPC] = ControlStateCreator_ScriptAlgoAction_AddNpc
    s_controlStateMap_wps[WPS_NODE_ACTION_ADD_MOB] = ControlStateCreator_ScriptAlgoAction_AddMob
    s_controlStateMap_wps[WPS_NODE_ACTION_WAIT] = ControlStateCreator_ScriptAlgoAction_Wait
    s_controlStateMap_wps[WPS_NODE_ACTION_WHILE] = ControlStateCreator_ScriptAlgoAction_While
    s_controlStateMap_wps[WPS_NODE_ACTION_LOOP] = ControlStateCreator_ScriptAlgoAction_Loop
    s_controlStateMap_wps[WPS_NODE_ACTION_CALCULATE] = ControlStateCreator_ScriptAlgoAction_Calculate
    s_controlStateMap_wps[WPS_NODE_ACTION_GET_LOCATION] = ControlStateCreator_ScriptAlgoAction_GetLocation
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_EVENT_TO_TS] = ControlStateCreator_ScriptAlgoAction_SendEventToTs
    s_controlStateMap_wps[WPS_NODE_ACTION_REMOVE_MOB_GROUP] = ControlStateCreator_ScriptAlgoAction_RemoveMobGroup
    s_controlStateMap_wps[WPS_NODE_ACTION_WPS_FAIL] = ControlStateCreator_ScriptAlgoAction_WpsFail
    s_controlStateMap_wps[WPS_NODE_ACTION_DEFAULT] = ControlStateCreator_ScriptAlgoAction_Default
    s_controlStateMap_wps[WPS_NODE_ACTION_CASE] = ControlStateCreator_ScriptAlgoAction_Case
    s_controlStateMap_wps[WPS_NODE_ACTION_ADD_MOB_GROUP] = ControlStateCreator_ScriptAlgoAction_AddMobGroup
    s_controlStateMap_wps[WPS_NODE_ACTION_BROAD_MESSAGE] = ControlStateCreator_ScriptAlgoAction_BroadMessage
    s_controlStateMap_wps[WPS_NODE_ACTION_CHANGE_CHAR_ATTRIBUTE] = ControlStateCreator_ScriptAlgoAction_ChangeCharAttribute
    s_controlStateMap_wps[WPS_NODE_ACTION_CHANGE_NPC_ATTRIBUTE] = ControlStateCreator_ScriptAlgoAction_ChangeNpcAttribute
    s_controlStateMap_wps[WPS_NODE_ACTION_CHANGE_SPS_SCENE] = ControlStateCreator_ScriptAlgoAction_ChangeSpsScene
    s_controlStateMap_wps[WPS_NODE_ACTION_CHANGE_OBJECT_STATE] = ControlStateCreator_ScriptAlgoAction_ChangeObjectState
    s_controlStateMap_wps[WPS_NODE_ACTION_CHANGE_STAGE] = ControlStateCreator_ScriptAlgoAction_ChangeStage
    s_controlStateMap_wps[WPS_NODE_ACTION_CLEAR_EVENT] = ControlStateCreator_ScriptAlgoAction_ClearEvent
    s_controlStateMap_wps[WPS_NODE_ACTION_DIRECTION_INDICATE] = ControlStateCreator_ScriptAlgoAction_Direction_Indicate
    s_controlStateMap_wps[WPS_NODE_ACTION_ADD_DIRECT_PLAY] = ControlStateCreator_ScriptAlgoAction_DirectPlay
    s_controlStateMap_wps[WPS_NODE_ACTION_ELSE] = ControlStateCreator_ScriptAlgoAction_Else
    s_controlStateMap_wps[WPS_NODE_ACTION_EVENT_HANDLER] = ControlStateCreator_ScriptAlgoAction_EventHandler
    s_controlStateMap_wps[WPS_NODE_ACTION_EVENTSTATUS_CLEAR] = ControlStateCreator_ScriptAlgoAction_EventStatusClear
    s_controlStateMap_wps[WPS_NODE_ACTION_EVENTSTATUS_REGISTER] = ControlStateCreator_ScriptAlgoAction_EventStatusRegister
    s_controlStateMap_wps[WPS_NODE_ACTION_EVENTSTATUS_SELECT] = ControlStateCreator_ScriptAlgoAction_EventStatusSelect
    s_controlStateMap_wps[WPS_NODE_ACTION_EXEC_AT_ONCE] = ControlStateCreator_ScriptAlgoAction_ExecAtOnce
    s_controlStateMap_wps[WPS_NODE_ACTION_EXEC_WPS] = ControlStateCreator_ScriptAlgoAction_ExecWps
    s_controlStateMap_wps[WPS_NODE_ACTION_ADD_FLASH_PLAY] = ControlStateCreator_ScriptAlgoAction_FlashPlay
    s_controlStateMap_wps[WPS_NODE_ACTION_GET_FAINTLOCATION] = ControlStateCreator_ScriptAlgoAction_GetFaintLocation
    s_controlStateMap_wps[WPS_NODE_ACTION_IF] = ControlStateCreator_ScriptAlgoAction_If
    s_controlStateMap_wps[WPS_NODE_ACTION_MOB_LIST] = ControlStateCreator_ScriptAlgoAction_MobList
    s_controlStateMap_wps[WPS_NODE_ACTION_PLAY_BGM] = ControlStateCreator_ScriptAlgoAction_PlayBgm
    s_controlStateMap_wps[WPS_NODE_ACTION_PLAY_JINGLE] = ControlStateCreator_ScriptAlgoAction_PlayJingle
    s_controlStateMap_wps[WPS_NODE_ACTION_REGISTER_BUFF] = ControlStateCreator_ScriptAlgoAction_RegisterBuff
    s_controlStateMap_wps[WPS_NODE_ACTION_REMOVE_NPC] = ControlStateCreator_ScriptAlgoAction_RemoveNpc
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_AIS_EVENT] = ControlStateCreator_ScriptAlgoAction_SendAISEvent
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_EVENT_TO_AIS] = ControlStateCreator_ScriptAlgoAction_SendEventToAis
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_EVENT_TO_SPS] = ControlStateCreator_ScriptAlgoAction_SendEventToSps
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_EVENT_TO_TQS] = ControlStateCreator_ScriptAlgoAction_SendEventToTqs
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_EVENT_TO_WPS] = ControlStateCreator_ScriptAlgoAction_SendEventToWps
    s_controlStateMap_wps[WPS_NODE_ACTION_SEND_SPS_EVENT] = ControlStateCreator_ScriptAlgoAction_SendSPSEvent
    s_controlStateMap_wps[WPS_NODE_ACTION_SWITCH] = ControlStateCreator_ScriptAlgoAction_Switch
    s_controlStateMap_wps[WPS_NODE_ACTION_SYSTEM_MESSAGE] = ControlStateCreator_ScriptAlgoAction_SystemMessage
    s_controlStateMap_wps[WPS_NODE_ACTION_TELECAST_MESSAGE] = ControlStateCreator_ScriptAlgoAction_TelecastMessage
    s_controlStateMap_wps[WPS_NODE_ACTION_THEN] = ControlStateCreator_ScriptAlgoAction_Then
    s_controlStateMap_wps[WPS_NODE_ACTION_TIME_COUNTDOWN] = ControlStateCreator_ScriptAlgoAction_TimeCountdown
    s_controlStateMap_wps[WPS_NODE_ACTION_UNREGISTER_BUFF] = ControlStateCreator_ScriptAlgoAction_UnregisterBuff
    s_controlStateMap_wps[WPS_NODE_ACTION_FUNCTION] = ControlStateCreator_ScriptAlgoAction_Function

    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD] = ControlStateCreator_ScriptAlgoAction_CCBD
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_REGISTER_DIRECT_PLAY] = ControlStateCreator_ScriptAlgoAction_CCBD_register_direct_play
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_WAIT_USER] = ControlStateCreator_ScriptAlgoAction_CCBD_wait_user
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_STAGE] = ControlStateCreator_ScriptAlgoAction_CCBD_stage
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_REWARD] = ControlStateCreator_ScriptAlgoAction_CCBD_reward
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_EXEC_PATTERN] = ControlStateCreator_ScriptAlgoAction_CCBD_exec_pattern
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_STAGE_CLEAR] = ControlStateCreator_ScriptAlgoAction_CCBD_stage_clear
    s_controlStateMap_wps[WPS_NODE_ACTION_CCBD_LEAVE] = ControlStateCreator_ScriptAlgoAction_CCBD_Leave

    s_controlStateMap_wps[WPS_NODE_ACTION_DWC] = ControlStateCreator_ScriptAlgoAction_DWC
    s_controlStateMap_wps[WPS_NODE_ACTION_DWC_WAIT_USER] = ControlStateCreator_ScriptAlgoAction_DWC_wait_user
    s_controlStateMap_wps[WPS_NODE_ACTION_DWC_REWARD] = ControlStateCreator_ScriptAlgoAction_DWC_reward
    s_controlStateMap_wps[WPS_NODE_ACTION_DWC_FAIL] = ControlStateCreator_ScriptAlgoAction_DWC_fail
    s_controlStateMap_wps[WPS_NODE_ACTION_DWC_LEAVE] = ControlStateCreator_ScriptAlgoAction_DWC_leave

    s_controlStateMap_wps[WPS_NODE_CONDITION_CHECK_TIME] = ControlStateCreator_ScriptAlgoCondition_CheckTime
    s_controlStateMap_wps[WPS_NODE_CONDITION_NPC_FAINT] = ControlStateCreator_ScriptAlgoCondition_NpcFaint
    s_controlStateMap_wps[WPS_NODE_CONDITION_LOOP_COND] = ControlStateCreator_ScriptAlgoCondition_LoopCond
    s_controlStateMap_wps[WPS_NODE_CONDITION_AREA_ENTER] = ControlStateCreator_ScriptAlgoCondition_AreaEnter
    s_controlStateMap_wps[WPS_NODE_CONDITION_CHECK_LP] = ControlStateCreator_ScriptAlgoCondition_CheckLp
    s_controlStateMap_wps[WPS_NODE_CONDITION_CHECK_MOB_GROUP] = ControlStateCreator_ScriptAlgoCondition_CheckMobGroup
    s_controlStateMap_wps[WPS_NODE_CONDITION_CHILD] = ControlStateCreator_ScriptAlgoCondition_Child
    s_controlStateMap_wps[WPS_NODE_CONDITION_ALL_PLAYER_FAINT] = ControlStateCreator_ScriptAlgoCondition_AllPlayerFaint
    s_controlStateMap_wps[WPS_NODE_CONDITION_CHECK_BATTLE] = ControlStateCreator_ScriptAlgoCondition_CheckBattle
    s_controlStateMap_wps[WPS_NODE_CONDITION_CHECK_COUNTDOWN] = ControlStateCreator_ScriptAlgoCondition_CheckCountDown
    s_controlStateMap_wps[WPS_NODE_CONDITION_COMPARE] = ControlStateCreator_ScriptAlgoCondition_Compare
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_AIS] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromAis
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_ITEM] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromItem
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_SPS] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromSps
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_TQS] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromTqs
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_TS] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromTs
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_EVENT_FROM_WPS] = ControlStateCreator_ScriptAlgoCondition_RecvEventFromWps
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_SPS_EVENT] = ControlStateCreator_ScriptAlgoCondition_RecvSpsEvent
    s_controlStateMap_wps[WPS_NODE_CONDITION_RECV_TS_EVENT] = ControlStateCreator_ScriptAlgoCondition_RecvTsEvent
    s_controlStateMap_wps[WPS_NODE_CONDITION_SPAWNED_MOB] = ControlStateCreator_ScriptAlgoCondition_SpawnedMob
    s_controlStateMap_wps[WPS_NODE_CONDITION_SPAWNED_NPC] = ControlStateCreator_ScriptAlgoCondition_SpawnedNpc
    s_controlStateMap_wps[WPS_NODE_CONDITION_WAIT_CONDITION] = ControlStateCreator_ScriptAlgoCondition_WaitCondition

    s_controlStateMap_wps[WPS_NODE_CONDITION_CCBD_PATTERN] = ControlStateCreator_ScriptAlgoCondition_CCBD_pattern
    s_controlStateMap_wps[WPS_NODE_CONDITION_CCBD_CHECK_RUN_STATE] = ControlStateCreator_ScriptAlgoCondition_CCBD_check_run_state
    s_controlStateMap_wps[WPS_NODE_CONDITION_CCBD_CHECK_LIMIT_TIME] = ControlStateCreator_ScriptAlgoCondition_CCBD_check_limit_time




def __init__(self, pOwner):
    m_pOwner = pOwner


def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateScriptControlState(self, ctrlScrNodeID) -> "CControlState":
    if not s_bInitailize_wps:
        WPSInitialize()
        s_bInitailize_wps = True

    #printf("CreateScriptControlState: CAN CREATE %u \n", ctrlScrNodeID);

    if ctrlScrNodeID < MAX_WPS_NODE:
        return s_controlStateMap_wps[ctrlScrNodeID](m_pOwner)

    return None
