# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsAlgoObject.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsAlgoObject.cpp` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ScriptAlgoBase import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self, tblidx, pWorldPlayTbldat, dwHandle):
    def CScriptAlgoObject(tblidx, dwHandle, arg2):
        m_pWorldPlayTbldat = pWorldPlayTbldat

        Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    m_byCCBDStage = 1
    m_bCCBDTimeLimit = False
    m_bCCBDFail = False
    m_byCCBDStartStage = m_byCCBDStage


def Start(self) -> None:
    m_scriptAlgoController.ChangeControlStage_Stage(0, SSD_SCRIPT_TYPE_WPS)

    CScriptAlgoObject.Start()

def Stop(self, bEnterFailStage=False*/, bRemoveFromWorld=True*/) -> None:
    if bEnterFailStage:
        GetController().ChangeControlStage_Failed()
        return

    CScriptAlgoObject.Stop(bEnterFailStage, bRemoveFromWorld)


def OnUpdate(self, dwTickDiff) -> "int":
    nStatus = CScriptAlgoObject.OnUpdate(dwTickDiff)

    UpdateEventStatusMobCount()

    if nStatus == CComplexState.FAILED or nStatus == CComplexState.SYSTEMERROR:
        #	printf("CWpsAlgoObject::OnUpdate STOP! reason SYSTEMERROR\n");
        GetController().ChangeControlStage_Failed()

    return nStatus


def NotifyPlayerLeave(self, hPlayer, bRemoveScriptFromPlayer=True*/) -> "bool":
    if CScriptAlgoObject.NotifyPlayerLeave(hPlayer, bRemoveScriptFromPlayer) == False:
        return False

    if m_setPlayers.size() == 0 and (GetExecuterType() == WORLDPLAY_EXECUTER_TS or GetExecuterType() == WORLDPLAY_EXECUTER_ITEM_USE_BY_LOCATION):
        #	printf("stop script \n");
        Stop(True)

    return True

def SendToPlayers(self, pPacket) -> None:
    pPlayer = GetPlayersFirst()
    while pPlayer:
        if GetWorld() and pPlayer.GetWorldID() == GetWorld().GetID():
            pPlayer.SendPacket(pPacket)

        pPlayer = GetPlayersNext()


def GetDwcDungeon(self) -> "CDwcDungeon":
    pPlayer = GetPlayersFirst()
    while pPlayer:
        if pPlayer.GetDWC() and GetWorld() and pPlayer.GetWorldID() == GetWorld().GetID():
            return pPlayer.GetDWC()

        pPlayer = GetPlayersNext()

    return None


def RegisterEventStatusMobCount(self, byGroup, byIndex, spawnGroupId, wMaxCount) -> None:
    UnregisterEventStatus(byGroup, byIndex)

    sMobCount: "sEVENTSTATUS_MOB_COUNT" = None
    sMobCount.byGroup = byGroup
    sMobCount.byIndex = byIndex
    sMobCount.spawnGroupId = spawnGroupId
    sMobCount.wMaxCount = wMaxCount
    sMobCount.wCount = 0

    m_vecEventStatusMobCount.push_back(sMobCount)


def UnregisterEventStatus(self, byGroup, byIndex) -> None:
    for d in :vector<sEVENTSTATUS_MOB_COUNT>.iterator it = m_vecEventStatusMobCount.begin(); it != m_vecEventStatusMobCount.end();:
        if it.byGroup == byGroup and it.byIndex == byIndex:
            it = m_vecEventStatusMobCount.erase(it)
        else:
            it += 1


def UnregisterEventStatusGroup(self, byGroup) -> None:
    for d in :vector<sEVENTSTATUS_MOB_COUNT>.iterator it = m_vecEventStatusMobCount.begin(); it != m_vecEventStatusMobCount.end();:
        if it.byGroup == byGroup:
            it = m_vecEventStatusMobCount.erase(it)
        else:
            it += 1


# kill counts of the mob count event status shown in the client
def UpdateEventStatusMobCount(self) -> None:
    for d in :vector<sEVENTSTATUS_MOB_COUNT>.iterator it = m_vecEventStatusMobCount.begin(); it != m_vecEventStatusMobCount.end(); it += 1:
        dwKilled = GetSharedRemovedSpawnGroupCount(it.spawnGroupId)
        wCount = (dwKilled > it.wMaxCount ? it.wMaxCount : dwKilled)

        if wCount == it.wCount:
            continue

        it.wCount = wCount

        CNtlPacket packet(len(sGU_SERVERSCRIPT_EVENTSTATUS_UPDATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_SERVERSCRIPT_EVENTSTATUS_UPDATE_NFY
        res.byGroup = it.byGroup
        res.byIndex = it.byIndex
        res.wCount = wCount
        packet.SetPacketLen(len(sGU_SERVERSCRIPT_EVENTSTATUS_UPDATE_NFY))
        SendToPlayers(packet)
