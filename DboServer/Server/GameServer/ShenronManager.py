# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ShenronManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ShenronManager.cpp` (263 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)


def __init__(self):
    dwLastShenronLoop = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def TickProcess(self, dwTickDiff, fMultiple) -> None:
    app = g_pApp

    if GetTickCount() >= dwLastShenronLoop + 1000:
        nInfiniteLoop = 0

        for d in :map<HOBJECT, sCOLLECT_BRIEF>.iterator it = m_map_Shenron.begin(); it != m_map_Shenron.end();:
            nInfiniteLoop += 1
            if nInfiniteLoop > 1000:
                ERR_LOG(LOG_SYSTEM, "INFINITE LOOP DETECTED")

            shenron = it.second
            if &shenron:
                shenron.dwTick += GetTickCount() - self.dwLastShenronLoop

                if shenron.byState == COLLECT_STATE_DB_UI_OK and shenron.dwTick >= DBO_MAX_TIMER_DB_UI_OK + 3000:  #When shenron timer end
                    summoner = g_pObjectManager.FindByChar(shenron.charId)
                    if summoner:
                        #As PENALTY remove only one dragon ball.
                        item = summoner.GetPlayerItemContainer().GetItem(shenron.asData[0].hItem)
                        if item:
                            if item.GetTblidx() < 200041 and item.GetTblidx() > 200047:  #dont do penalty if it is the scramble ball
                                item.SetCount(item.GetCount() - 1, True, True)

                            summoner.SetShenronID(INVALID_HOBJECT)

                            CNtlPacket packet(len(sGU_DRAGONBALL_REWARD_RES))
                            res = packet.GetPacketData()
                            res.wOpCode = GU_DRAGONBALL_REWARD_RES
                            res.hObject = it.first
                            res.wResultCode = GAME_SUCCESS
                            packet.SetPacketLen(len(sGU_DRAGONBALL_REWARD_RES))
                            g_pApp.Send(summoner.GetClientSessionID(), packet)

                            CNtlPacket packet2(len(sGU_DRAGONBALL_COLLECT_NFY))
                            res2 = packet2.GetPacketData()
                            res2.wOpCode = GU_DRAGONBALL_COLLECT_NFY
                            res2.hObject = it.first
                            res2.wResultCode = GAME_SUCCESS
                            packet2.SetPacketLen(len(sGU_DRAGONBALL_COLLECT_NFY))
                            g_pApp.Send(summoner.GetClientSessionID(), packet2)
                        else:
                            ERR_LOG(LOG_USER, "ERROR: USER %u COULD NOT FIND DRAGONBALL.", summoner.GetCharID())

                    shenron.byState = COLLECT_STATE_DRAGON_OUT
                    shenron.dwTick = 0
                elif shenron.byState == COLLECT_STATE_DRAGON_OUT and shenron.dwTick > DBO_MAX_TIMER_DRAGON_DESPAWN:
                    pShenron = g_pObjectManager.GetNpc(shenron.hDragon)
                    if pShenron:
                        pShenron.SendCharStateDespawning(TELEPORT_TYPE_DEFAULT)

                        shenron.byState = COLLECT_STATE_DRAGON_DESPAWN
                        shenron.dwTick = 0

                        pWorldZone = pShenron.GetCurWorldZone()
                        pWorldZone.UpdateZoneInfo(False)

                        summoner = g_pObjectManager.FindByChar(shenron.charId)
                        if summoner:
                            for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
                                item = summoner.GetPlayerItemContainer().GetItem(shenron.asData[i].hItem)
                                if item:
                                    item.SetLocked(False)
                elif shenron.byState == COLLECT_STATE_DRAGON_DESPAWN and shenron.dwTick > DBO_MAX_TIMER_DRAGON_OUT:
                    pShenron = g_pObjectManager.GetNpc(shenron.hDragon)
                    if pShenron:
                        app.GetGameMain().GetWorldManager().LeaveObject(pShenron)
                        g_pObjectManager.DestroyCharacter(pShenron)

                    m_mapUsedAltar.erase(shenron.hAltar)

                    it = m_map_Shenron.erase(it)
                    continue
            else:
                ERR_LOG(LOG_GENERAL, "ERROR Shenron is null.")
                it = m_map_Shenron.erase(it)
                continue

            it += 1

        dwLastShenronLoop = GetTickCount()



def SpawnShenron(self, byBallType, hAltar, pkSummoner, sData) -> None:
    app = g_pApp

    obj = pkSummoner.GetCurWorld().FindStaticObject(hAltar)
    if obj:
        pDragonballTbldat = g_pTableContainer.GetDragonBallTable().GetDBTbldatByGroupAndType(obj.GetContent(), byBallType)
        if pDragonballTbldat:
            pNPCTblData = g_pTableContainer.GetNpcTable().FindData(pDragonballTbldat.dragonNPCTblidx)
            if pNPCTblData:
                #spawn shenron
                pShenron = g_pObjectManager.CreateCharacter(OBJTYPE_NPC)
                if pShenron.CreateShenron(pNPCTblData, obj.GetCurLoc(), pDragonballTbldat.fDir):
                    ERR_LOG(LOG_GENERAL, "Player %u summon shenron. byBallType = %u, hAltar = %u", pkSummoner.GetCharID(), byBallType, hAltar)
                    m_mapUsedAltar.insert(

                    #set zone night
                    pWorldZone = pkSummoner.GetCurWorldZone()
                    pWorldZone.UpdateZoneInfo(True)

                    #summon
                    app.GetGameMain().GetWorldManager().EnterObject(pShenron, pkSummoner.GetWorldID())
                    pShenron.GetBotController().ChangeControlState_Enter()

                    sBrief: "sCOLLECT_BRIEF" = None
                    sBrief.charId = pkSummoner.GetCharID()
                    sBrief.byState = COLLECT_STATE_DB_UI_OK
                    sBrief.hDragon = pShenron.GetID()
                    sBrief.dwTick = 0
                    sBrief.hAltar = hAltar
                    sBrief.byBallType = byBallType

                    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
                        sBrief.asData[i].byPlace = sData[i].byPlace
                        sBrief.asData[i].byPos = sData[i].byPos
                        sBrief.asData[i].hItem = sData[i].hItem

                        item = pkSummoner.GetPlayerItemContainer().GetItem(sData[i].hItem)
                        item.SetLocked(True)

                    m_map_Shenron.insert(
                    pkSummoner.SetShenronID(pShenron.GetID())

                    pShenron.GetStateManager().ChangeCharState(CHARSTATE_STANDING, None, False)
                else:
                    ERR_LOG(LOG_GENERAL, "Create Shenron failed")
                    g_pObjectManager.DestroyCharacter(pShenron)
            else:
                ERR_LOG(LOG_GENERAL, "pNPCTblData is null. db->dragonNPCTblidx %d", pDragonballTbldat.dragonNPCTblidx)
        else:
            ERR_LOG(LOG_GENERAL, "db is null. obj->GetContent() %d, byBallType %d", obj.GetContent(), byBallType)
    else:
        ERR_LOG(LOG_GENERAL, "obj is null. hAltar %d \n", hAltar)


def DespawnShenron(self, pkSummoner, bRemoveBalls=True*/) -> None:
    for d in :map<HOBJECT, sCOLLECT_BRIEF>.iterator it = m_map_Shenron.begin(); it != m_map_Shenron.end(); it += 1:
        shenron = it.second
        if &shenron:
            if shenron.charId == pkSummoner.GetCharID() and shenron.byState == COLLECT_STATE_DB_UI_OK:  #only update state if not already despawning
                shenron.byState = COLLECT_STATE_DRAGON_OUT
                shenron.dwTick = 0

                if shenron.byBallType == DRAGON_BALL_TYPE_BATTLE:  #check if scramble balls
                    g_pDragonballScramble.EndEvent()  #here we will remove items
                else:
                    if bRemoveBalls and pkSummoner.IsInitialized():  #only remove when player is not logging out
                        for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
                            item = pkSummoner.GetPlayerItemContainer().GetItem(shenron.asData[i].hItem)
                            if item:
                                item.SetCount(item.GetCount() - 1, True, True)

                pkSummoner.SetShenronID(INVALID_HOBJECT)

                break

def GetBallType(self, charid) -> "BYTE":
    for d in :map<HOBJECT, sCOLLECT_BRIEF>.iterator it = m_map_Shenron.begin(); it != m_map_Shenron.end(); it += 1:
        shenron = it.second
        if &shenron:
            if shenron.charId == charid and shenron.byState == COLLECT_STATE_DB_UI_OK:  #only update state if not already despawning
                return shenron.byBallType

    return INVALID_BYTE



def CanSummonShenron(self, hAltar) -> "bool":
    return m_mapUsedAltar.find(hAltar) == m_mapUsedAltar.end()
