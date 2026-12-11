# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUDwc.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUDwc.cpp` (335 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUDwc.cpp
# Abstract		: Dragon World Challenge, achievement and server script packet handles
#
# Desc         : port of the tw 1.57.51 client handlers

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# shared
from NtlDWC import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectProxy import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)


def PacketHandler_GUDwcWorldCountInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DWC_WORLDCOUNT_INFO_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DWC_WORLDCOUNT_INFO_RES"), True)
        Logic_CancelNpcFacing()
        return

    GetNtlSLGlobal().GetDwcInfo().byRemainCount = pResult.byLimitCount

    CDboEventGenerator.DwcNotify(DWC_EVENT_WORLDCOUNT_INFO, pResult.hNpc, INVALID_TBLIDX, pResult.byLimitCount, False, pResult)

def PacketHandler_GUDwcEnterRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DWC_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DWC_ENTER_RES"), True)

def PacketHandler_GUDwcEnterProposalNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetDwcInfo().byRemainCount = pResult.byDWCLimitCount
    CDboEventGenerator.DwcNotify(DWC_EVENT_LIMIT_COUNT, INVALID_SERIAL_ID, pResult.dwcTblidx, pResult.byDWCLimitCount)

    # every party member answers, the box answers no when the wait time runs out
    GetMsgBoxManager().DeleteMsgBox("DST_DWC_ENTER_CONFIRM")
    GetAlarmManager().FormattedAlarmMessage("DST_DWC_ENTER_CONFIRM", False, (pResult.dwWaitTime / 1000), None, pResult.byDWCLimitCount)

def PacketHandler_GUDwcEnterConfirmRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_DWC_ENTER_CONFIRM_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DWC_ENTER_CONFIRM_RES"), True)
        return

    CDboEventGenerator.DwcNotify(DWC_EVENT_ENTER_CONFIRM, INVALID_SERIAL_ID, INVALID_TBLIDX, 0, pResult.bEnter)

def PacketHandler_GUDwcEnterCanceledNfy(pPacket) -> None:
    pResult = pPacket

    GetMsgBoxManager().DeleteMsgBox("DST_DWC_ENTER_CONFIRM")

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_DWC_ENTER_CANCELED_NFY"), True)

# tw CNtlSobManager::DWCEnterNotify (0x473250): the statue next to the dwc npc (npc table contentsTblidx, a DWC_C_STATUE_001
# trigger object) goes to main state 1 and plays its animation 2 once, then loops animation 1 again
def DwcPlayStatueDirection(hNpc) -> None:
    pSob = GetNtlSobManager().GetSobObject(hNpc)
    if pSob == None or pSob.GetClassID() != SLCLASS_NPC:
        return

    pNpcTbldat = CNtlSobNpcAttr(pSob.GetSobAttr()).GetNpcTbl()
    if pNpcTbldat == None or pNpcTbldat.contentsTblidx == INVALID_TBLIDX:
        return

    pGroup = GetNtlSobManager().GetSobGroup(SLCLASS_TRIGGER_OBJECT)
    if pGroup == None:
        return

    for p in :MapObject_Iter it = pGroup.Begin(); it != pGroup.End(); it += 1:
        pObject = it.second
        pObjectTbldat = CNtlSobTriggerObjectAttr(pObject.GetSobAttr()).GetTriggerObjectTbl()
        if pObjectTbldat == None or pObjectTbldat.tblidx != pNpcTbldat.contentsTblidx:
            continue

        listAnim: "CNtlSobTriggerObjectProxy.ANIMATION_CHAIN" = None
        listAnim.push_back(2)
        listAnim.push_back(1)

        CNtlSobTriggerObjectProxy(pObject.GetSobProxy()).PlayAnimChain(1, listAnim)
        return

def PacketHandler_GUDwcEnterDirectionNfy(pPacket) -> None:
    pResult = pPacket

    GetMsgBoxManager().DeleteMsgBox("DST_DWC_ENTER_CONFIRM")

    if pResult.hNpc != INVALID_HOBJECT:
        DwcPlayStatueDirection(pResult.hNpc)

    CDboEventGenerator.DwcNotify(DWC_EVENT_ENTER_DIRECTION, pResult.hNpc, pResult.dwcTblidx)

def PacketHandler_GUDwcMissionRewardNfy(pPacket) -> None:
    pResult = pPacket

    # the mission table index is 1-based inside the scenario, find the slot of the mission
    pDwcInfo = GetNtlSLGlobal().GetDwcInfo()
    pScenario = pDwcInfo.AddScenario(pResult.dwcTblidx)

    pDwcTbldat = API_GetTableContainer().GetDwcTable().FindData(pResult.dwcTblidx)
    if pScenario and pDwcTbldat:
        for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
            if pDwcTbldat.aMissionTblidx[i] != pResult.dwcMissionTblidx:
                continue

            pScenario.asMission[i].byRewardGrade = pResult.byRewardGrade
            pScenario.asMission[i].wClearCount = pResult.wClearCount
            break

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCENARIO_INFO, INVALID_SERIAL_ID, pResult.dwcTblidx)
    CDboEventGenerator.DwcNotify(DWC_EVENT_MISSION_REWARD, INVALID_SERIAL_ID, pResult.dwcTblidx, pResult.dwcMissionTblidx, pResult.bIsBasicReward, pResult)

def PacketHandler_GUDwcScenarioInfoRes(pPacket) -> None:
    pResult = pPacket

    pDwcInfo = GetNtlSLGlobal().GetDwcInfo()
    pDwcInfo.byScenarioCount = 0

    for i in range(0, pResult.byScenarioCount and i < MAX_DWC_COUNT):
        if sDWC_SCENARIO_INFO* pScenario = pDwcInfo.AddScenario(pResult.asScenarioInfo[i].dwcTblidx):
            memcpy(pScenario, pResult.asScenarioInfo[i], len(sDWC_SCENARIO_INFO))

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCENARIO_INFO, INVALID_SERIAL_ID, INVALID_TBLIDX, 0, True)

def PacketHandler_GUDwcScenarioUpdateNfy(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS or pResult.byMissionIndex >= MAX_DWC_MISSION_COUNT_PER_SCENARIO:
        return

    if sDWC_SCENARIO_INFO* pScenario = GetNtlSLGlobal().GetDwcInfo().AddScenario(pResult.dwcTblidx):
        pScenario.asMission[pResult.byMissionIndex].byRewardGrade = pResult.byRewardGrade
        pScenario.asMission[pResult.byMissionIndex].wClearCount = pResult.wClearCount

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCENARIO_INFO, INVALID_SERIAL_ID, pResult.dwcTblidx)

def PacketHandler_GUDwcLimitCountNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetDwcInfo().byRemainCount = pResult.byDWCLimitCount
    CDboEventGenerator.DwcNotify(DWC_EVENT_LIMIT_COUNT, INVALID_SERIAL_ID, INVALID_TBLIDX, pResult.byDWCLimitCount)

def PacketHandler_GUDwcRewardList(pPacket) -> None:
    # rewards are given when a mission is cleared, nothing is listed
    UNREFERENCED_PARAMETER(pPacket)

def PacketHandler_GUDwcGetRewardRes(pPacket) -> None:
    UNREFERENCED_PARAMETER(pPacket)

def PacketHandler_GUAchievementsCompleteInfo(pPacket) -> None:
    pResult = pPacket

    # the dwc admission conditions all fit in the first chunk
    if pResult.byIdx != 0:
        return

    pDwcInfo = GetNtlSLGlobal().GetDwcInfo()
    memcpy(pDwcInfo.abyAchievementComplete, pResult.abyAchievementsCompleteInfo, len(pDwcInfo.abyAchievementComplete))

    # a new avatar, the card progress of the last one is gone
    pDwcInfo.byScenarioCount = 0

    CDboEventGenerator.DwcNotify(DWC_EVENT_ACHIEVEMENT)

def PacketHandler_GUAchievementCompleteNfy(pPacket) -> None:
    pResult = pPacket

    GetNtlSLGlobal().GetDwcInfo().SetAchievementComplete(pResult.nIdxAchievement)

    CDboEventGenerator.DwcNotify(DWC_EVENT_ACHIEVEMENT, INVALID_SERIAL_ID, INVALID_TBLIDX, pResult.nIdxAchievement)

def PacketHandler_GUServerScriptCountdownNfy(pPacket) -> None:
    pResult = pPacket

    # tw 0xE1F640: the time is already in seconds, g_EventCounterDown(bStart, (float)seconds)
    CDboEventGenerator.DwcNotify(DWC_EVENT_COUNTDOWN, INVALID_SERIAL_ID, INVALID_TBLIDX, pResult.dwCountdownTime, pResult.bStart)

def PacketHandler_GUServerScriptEventStatusRegisterNfy(pPacket) -> None:
    pResult = pPacket
    rInfo = pResult.sEventStatusInfo

    pList = GetNtlSLGlobal().GetServerScriptEventStatus()

    pStatus = None
    for S in :iterator it = pList.begin(); it != pList.end(); it += 1:
        if it.byGroup == rInfo.byGroup and it.byIndex == rInfo.byIndex:
            pStatus = &(*it)
            break

    if pStatus == None:
        pList.push_back(SServerScriptEventStatus())
        pStatus = pList.back()

    pStatus.byGroup = rInfo.byGroup
    pStatus.byIndex = rInfo.byIndex
    pStatus.textTblidx = rInfo.textTblidx
    pStatus.byType = rInfo.byType
    pStatus.wCount = 0
    pStatus.bSelected = False

    if rInfo.byType == SERVERSCRIPT_EVENTSTATUS_MOBKILL_COUNT:
        pStatus.wMaxCount = rInfo.sMobKillCount.wMaxKillCount
    elif rInfo.byType == SERVERSCRIPT_EVENTSTATUS_SCRIPTEVENT_COUNT:
        pStatus.wMaxCount = rInfo.sScriptEventCount.wMaxCount
    else:
        pStatus.wMaxCount = 0

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCRIPT_STATUS)

def PacketHandler_GUServerScriptEventStatusUpdateNfy(pPacket) -> None:
    pResult = pPacket

    pList = GetNtlSLGlobal().GetServerScriptEventStatus()
    for S in :iterator it = pList.begin(); it != pList.end(); it += 1:
        if it.byGroup == pResult.byGroup and it.byIndex == pResult.byIndex:
            it.wCount = pResult.wCount

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCRIPT_STATUS)

def PacketHandler_GUServerScriptEventStatusSelectNfy(pPacket) -> None:
    pResult = pPacket

    pList = GetNtlSLGlobal().GetServerScriptEventStatus()
    for S in :iterator it = pList.begin(); it != pList.end(); it += 1:
        if it.byGroup == pResult.byGroup and it.byIndex == pResult.byIndex:
            it.bSelected = True

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCRIPT_STATUS)

def PacketHandler_GUServerScriptEventStatusClearNfy(pPacket) -> None:
    pResult = pPacket

    pList = GetNtlSLGlobal().GetServerScriptEventStatus()
    for S in :iterator it = pList.begin(); it != pList.end();:
        if it.byGroup == pResult.byGroup:
            it = pList.erase(it)
        else:
            it += 1

    CDboEventGenerator.DwcNotify(DWC_EVENT_SCRIPT_STATUS)
