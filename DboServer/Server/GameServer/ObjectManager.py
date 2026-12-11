# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ObjectManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ObjectManager.cpp` (604 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from MobServerTable import *  # noqa: F403 (it is fine)
from NpcServerTable import *  # noqa: F403 (it is fine)
from SummonPet import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)


TIME_DELETE_DELAY = 1000


def __init__(self):
    uiSerialId = MAX_GAME_OBJECT + 1
    memset(m_objectArray, None, len(m_objectArray))
    m_dwLpEpEventId = 100
    m_vecTickSleep.assign(MAX_GAME_OBJECT, 0)
    m_vecTickSkipped.assign(MAX_GAME_OBJECT, 0)
    m_dwTickSlice = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SpawnNpcAndMob(self) -> None:
    app = g_pApp
    pWorld = g_pTableContainer.GetWorldTable()

    #dont spawn anything on dojo channel
    if app.IsDojoChannel():
        return

    for e in :TABLEIT itpWorld = pWorld.Begin(); itpWorld != pWorld.End(); itpWorld += 1:
        bySpawnFlag = 0
        BIT_FLAG_SET(bySpawnFlag, SPAWN_FUNC_FLAG_RESPAWN)
        BIT_FLAG_SET(bySpawnFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)

        pWorldTblData = itpWorld.second
        pNPCSpawnTbl = g_pTableContainer.GetNpcSpawnTable(pWorldTblData.tblidx)
        pMOBSpawnTbl = g_pTableContainer.GetMobSpawnTable(pWorldTblData.tblidx)

        if pWorldTblData.bDynamic == True:  #only summon in normal worlds
            continue

        if app.GetGameMain().GetWorldManager().FindWorld(pWorldTblData.tblidx) == None:
            return

        #spawn npc
        if pNPCSpawnTbl != None:
            for e in :TABLEIT itNPCSpawn = pNPCSpawnTbl.Begin(); itNPCSpawn != pNPCSpawnTbl.End(); itNPCSpawn += 1:
                pNPCSpwnTblData = itNPCSpawn.second

                if pNPCSpwnTblData.spawnGroupId != INVALID_SPAWNGROUPID:
                    continue

                pNPCTblData = g_pTableContainer.GetNpcTable().FindData(pNPCSpwnTblData.mob_Tblidx)
                if pNPCTblData:
                    pNpcSrv = g_pTableContainer.GetNpcServerTable().FindData(pNPCTblData.tblidx)
                    if pNpcSrv:
                        if pNPCTblData.bValidity_Able == True and pNpcSrv.bValidity_Able == True:
                            pNpc = CreateCharacter(OBJTYPE_NPC)
                            if pNpc:
                                if not pNpc.CreateDataAndSpawn(pWorldTblData.tblidx, pNPCTblData, pNPCSpwnTblData, True, bySpawnFlag):
                                    ERR_LOG(LOG_SYSTEM, "Failed to create monster on server start. Tblidx %u World %u spawn location %f %f %f", pNPCTblData.tblidx, pWorldTblData.tblidx, pNPCSpwnTblData.vSpawn_Loc.x, pNPCSpwnTblData.vSpawn_Loc.y, pNPCSpwnTblData.vSpawn_Loc.z)
                                    m_map_CharByUID.erase(pNpc.GetID())
                                    m_objectArray[pNpc.GetID() - MAX_GAME_OBJECT] = None
                                    del pNpc

        #spawn mob
        if pMOBSpawnTbl != None:
            bySpawnFlag = 0
            BIT_FLAG_SET(bySpawnFlag, SPAWN_FUNC_FLAG_RESPAWN)
            BIT_FLAG_SET(bySpawnFlag, SPAWN_FUNC_FLAG_NO_SPAWN_WAIT)

            for e in :TABLEIT itMOBSpawn = pMOBSpawnTbl.Begin(); itMOBSpawn != pMOBSpawnTbl.End(); itMOBSpawn += 1:
                pMOBSpwnTblData = itMOBSpawn.second

                if pMOBSpwnTblData.spawnGroupId != INVALID_SPAWNGROUPID:
                    continue

                pMOBTblData = g_pTableContainer.GetMobTable().FindData(pMOBSpwnTblData.mob_Tblidx)
                if pMOBTblData:
                    pMobSrv = g_pTableContainer.GetMobServerTable().FindData(pMOBTblData.tblidx)
                    if pMobSrv:
                        if pMOBTblData.bValidity_Able == True and pMobSrv.bValidity_Able == True:
                            pMob = CreateCharacter(OBJTYPE_MOB)
                            if pMob:

                                if not pMob.CreateDataAndSpawn(pWorldTblData.tblidx, pMOBTblData, pMOBSpwnTblData, True, bySpawnFlag):
                                    ERR_LOG(LOG_SYSTEM, "Failed to create monster on server start. Tblidx %u World %u spawn location %f %f %f", pMOBTblData.tblidx, pWorldTblData.tblidx, pMOBSpwnTblData.vSpawn_Loc.x, pMOBSpwnTblData.vSpawn_Loc.y, pMOBSpwnTblData.vSpawn_Loc.z)

                                    m_map_CharByUID.erase(pMob.GetID())
                                    m_objectArray[pMob.GetID() - MAX_GAME_OBJECT] = None
                                    del pMob



def Create(self) -> "bool":

    SpawnNpcAndMob()

    return True


def Destroy(self) -> None:
    for it in range(m_map_CharByUID.begin(), m_map_CharByUID.end()):
        SAFE_DELETE(it.second)

    m_map_CharByUID.clear()
    m_map_pkChrByPID.clear()
    m_map_DelayDelete.clear()
    m_map_Respawn.clear()


#--------------------------------------------------------------------------------------//
#		UPDATE
#--------------------------------------------------------------------------------------//
# Idle mob tick slicing.
# A mob with no player in its cell or the 8 cells around it, out of combat, without a target and at full LP marks itself
# idle (CMonster::TickProcess). An idle mob is ticked once every N object ticks with the time of the ticks it skipped,
# so it does the same work in the same game time, only in fewer, larger steps. A player entering the area wakes the
# mobs at once (CWorldCell::UpdateNearbyPlayerCount_Enter), so aggro is not delayed.
# [FEATURES] TickSleepSlices = N in GameServer.ini (power of two, 2..256; 0 or absent = off, the default).
s_dwTickSleepMask = 0  # N - 1, 0 = off

def SetTickSleepSlices(self, nSlices) -> None:
    if nSlices < 2:
        s_dwTickSleepMask = 0
        return
    if nSlices > 256:
        nSlices = 256
    dwPow2 = 1
    while (dwPow2 << 1) <= nSlices:  # round down to a power of two: the slice test is a mask
        dwPow2 <<= 1
    s_dwTickSleepMask = dwPow2 - 1

def IsTickSlicingEnabled(self) -> "bool":
    return s_dwTickSleepMask != 0

def SetTickSleeping(self, hHandle, bSleeping) -> None:
    idx = hHandle - MAX_GAME_OBJECT
    if idx < m_vecTickSleep.size():
        m_vecTickSleep[idx] = bSleeping ? 1 : 0

def TickProcess(self, dwTickDiff, fMultiple) -> None:
    dwMask = s_dwTickSleepMask
    dwSlice = dwMask ? ((m_dwTickSlice += 1) & dwMask) : 0

    for it in range(m_map_CharByUID.begin(), m_map_CharByUID.end()):
        pGameObject = it.second
        if pGameObject:
            dwElapsed = dwTickDiff
            idx = it.first - MAX_GAME_OBJECT
            if idx < m_vecTickSleep.size():
                if dwMask and m_vecTickSleep[idx] and (idx & dwMask) != dwSlice:
                    m_vecTickSkipped[idx] = UnsignedSafeIncrease<DWORD>(m_vecTickSkipped[idx], dwTickDiff)
                    continue
                dwElapsed = UnsignedSafeIncrease<DWORD>(m_vecTickSkipped[idx], dwTickDiff)
                m_vecTickSkipped[idx] = 0

            pGameObject.TickProcess(dwElapsed, fMultiple)
        else:
            ERR_LOG(LOG_GENERAL, "ERROR pGameObject is null hObject %u !", it.first)

    #Delayed deletion
    ProcessDelayDeleteMap()

    #BOT RESPAWN
    ProcessRespawn()


def CreateUID(self) -> "HOBJECT":
    hUniqueID = INVALID_HOBJECT

    if m_vSerialVec.size() > 0:
        hUniqueID = m_vSerialVec.front()
        m_vSerialVec.pop_front()
    else:
        hUniqueID = uiSerialId += 1

    return hUniqueID

def DeleteUID(self, hHandle) -> None:
    m_vSerialVec.push_back(hHandle)

def CreateCharacter(self, objtype, CharID) -> "CGameObject":
    hHandle = CreateUID()

    ch = None

    match objtype:
        case OBJTYPE_PC:
            ch = CPlayer
        case OBJTYPE_NPC:
            ch = CNpc
        case OBJTYPE_MOB:
            ch = CMonster
        case OBJTYPE_SUMMON_PET:
            ch = CSummonPet
        case OBJTYPE_TOBJECT:
            pass
        case OBJTYPE_DYNAMIC:
            pass

        case _:
            ERR_LOG(LOG_SYSTEM, "ERROR Object type %d not available", objtype)
            return None

    uiArrayID = UnsignedSafeDecrease<UINT32>(hHandle, MAX_GAME_OBJECT)
    if uiArrayID == 0 or hHandle - MAX_GAME_OBJECT >= MAX_GAME_OBJECT:
        ERR_LOG(LOG_GENERAL, "Create OBJ arrayID is null hHandle is %u. id inside obj array %u . Objtype %u \n", hHandle, hHandle - MAX_GAME_OBJECT, objtype)
        return None

    ch.SetID(hHandle)

    m_map_CharByUID.insert(std.make_pair(hHandle, ch))

    if objtype == OBJTYPE_PC:
        m_map_pkChrByPID.insert(std.make_pair(CharID, CPlayer(ch)))

        #	ERR_LOG(LOG_GENERAL, "Create player hHandle %u. id inside obj array %u \n", hHandle, hHandle - MAX_GAME_OBJECT);

    if m_objectArray[uiArrayID]:
        ERR_LOG(LOG_GENERAL, "ERROR!!! The uiArrayID %u already exists in objectArray !!", uiArrayID)
        return None

    m_objectArray[uiArrayID] = ch
    m_vecTickSleep[uiArrayID] = 0  # a recycled handle must not inherit the idle state of its previous object
    m_vecTickSkipped[uiArrayID] = 0

    return ch


def GetObjectA(self, hHandle) -> "CGameObject":
    if hHandle - MAX_GAME_OBJECT < MAX_GAME_OBJECT:
        return m_objectArray[hHandle - MAX_GAME_OBJECT]

    return None

def GetCharacterObject(self, hHandle) -> "CCharacterObject":
    return CCharacterObject(GetObjectA(hHandle))

def GetChar(self, hHandle) -> "CCharacter":
    return CCharacter(GetObjectA(hHandle))

def GetChar(self, eObjType, hHandle) -> "CCharacter":
    match eObjType:
        case OBJTYPE_PC:
            return GetPC(hHandle)
        break
        case OBJTYPE_NPC:
            return GetNpc(hHandle)
        break
        case OBJTYPE_MOB:
            return GetMob(hHandle)
        break
        case OBJTYPE_SUMMON_PET:
            return GetSummonPet(hHandle)
        break

        case _:
            ERR_LOG(LOG_SYSTEM, "fail : eObjType(%d), handle(%d)", eObjType, hHandle)
        break

    return None

def GetPC(self, hHandle) -> "CPlayer":
    pPlayer = CPlayer(GetObjectA(hHandle))

    if pPlayer and pPlayer.IsLoggedOut():  #if player is logged out then return null.
        return None

    return pPlayer

def GetNpc(self, hHandle) -> "CNpc":
    return CNpc(GetObjectA(hHandle))

def GetMob(self, hHandle) -> "CMonster":
    return CMonster(GetObjectA(hHandle))

def GetSummonPet(self, hHandle) -> "CSummonPet":
    return CSummonPet(GetObjectA(hHandle))

def FindByAccount(self, uiAccId) -> "CPlayer":
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        found = it.second
        if found:
            if found.GetAccountID() == uiAccId and found.GetClientSession():
                return found

    return None

def FindByChar(self, uiCharId) -> "CPlayer":
    it = m_map_pkChrByPID.find(uiCharId)

    if m_map_pkChrByPID.end() == it:
        return None

    return it.second

def FindByName(self, wszCharName) -> "CPlayer":
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        found = it.second
        if found:
            if _wcsicmp(found.GetCharName(), wszCharName) == 0 and found.GetClientSession():
                return found
    return None
def FindByName(self, wszCharName) -> "CPlayer":
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        found = it.second
        if found and found.IsInitialized():
            if _wcsicmp(found.GetCharName(), wszCharName) == 0:
                return found
    return None

def DestroyCharacter(self, ch) -> None:
    if ch.IsPC():
        plr = CPlayer(ch)
        m_map_pkChrByPID.erase(plr.GetCharID())
        plr.LeaveGame()

    m_objectArray[ch.GetID() - MAX_GAME_OBJECT] = None  #remove from array so we cant get it

    m_map_DelayDelete.insert(std.make_pair(ch, GetTickCount()))


def AddRespawn(self, pBot) -> None:
    m_map_Respawn.insert(std.make_pair(pBot, GetTickCount()))

def RemoveSpawn(self, hHandle) -> None:
    for it in range(m_map_Respawn.begin(), m_map_Respawn.end()):
        pBot = it.first
        if pBot:
            if pBot.GetID() == hHandle:
                m_map_Respawn.erase(it)
                ERR_LOG(LOG_GENERAL, "Handle %u successfully removed", hHandle)
                return

#--------------------------------------------------------------------------------------//
#	respawn process
#--------------------------------------------------------------------------------------//
def ProcessRespawn(self) -> None:
    if m_map_Respawn.size() > 0:
        dwCurTick = GetTickCount()
        while True:  # was: for(auto it = m_map_Respawn.begin(); it != m_map_Respawn.end();)  TODO(snake): figure out what this loop does
            pBot = it.first
            if pBot:
                if dwCurTick > it.second + (pBot.GetSpawnTime() * 1000):
                    if BIT_FLAG_TEST(pBot.GetSpawnFuncFlag(), SPAWN_FUNC_FLAG_RESPAWN):  #Check if can spawn
                        pBot.Spawn(False)
                    else:
                        ERR_LOG(LOG_SYSTEM, "INFO: Obj without respawn flag inside respawn map.")
                        DestroyCharacter(pBot)

                    it = m_map_Respawn.erase(it)
                    continue
                it += 1
            else:
                ERR_LOG(LOG_SYSTEM, "BOT does not exist anymore.")
                it = m_map_Respawn.erase(it)

#--------------------------------------------------------------------------------------//
#	delayed deletion
#--------------------------------------------------------------------------------------//
def ProcessDelayDeleteMap(self) -> None:
    if m_map_DelayDelete.size() > 0:
        dwCurTick = GetTickCount()
        while True:  # was: for(auto it = m_map_DelayDelete.begin(); it != m_map_DelayDelete.end();)  TODO(snake): figure out what this loop does
            if dwCurTick > it.second + TIME_DELETE_DELAY:
                ch = it.first

                if ch.IsNPC() or ch.IsMonster():
                    pNpc = ch

                    if pNpc.IsInRespawn():
                        ERR_LOG(LOG_GENERAL, "ObjType %u, Handle %u, Tblidx %u is in respawn progress. Removing from respawn map..", pNpc.GetObjType(), pNpc.GetID(), pNpc.GetTblidx())
                        RemoveSpawn(pNpc.GetID())
                    elif pNpc.IsInitialized():
                        ERR_LOG(LOG_GENERAL, "ERROR: ObjType %u, Handle %u, Tblidx %u is respawned while in delete map !!!", pNpc.GetObjType(), pNpc.GetID(), pNpc.GetTblidx())
                        it = m_map_DelayDelete.erase(it)
                        pNpc.SetSpawnFuncFlag(0)
                        pNpc.LeaveGame()
                        continue

                #	ERR_LOG(LOG_GENERAL, "Delete object type %u id %u", ch->GetObjType(), ch->GetID());
                m_map_CharByUID.erase(ch.GetID())
                DeleteUID(ch.GetID())

                it = m_map_DelayDelete.erase(it)
                SAFE_DELETE(ch)
                continue

            it += 1

#--------------------------------------------------------------------------------------//
#		SEND PACKET TO ALL PLAYERS
#--------------------------------------------------------------------------------------//
def SendPacketToAll(self, pPacket) -> None:
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        ch = it.second
        if ch and ch.IsInitialized():
            ch.SendPacket(pPacket)

#--------------------------------------------------------------------------------------//
#		remove all players
#--------------------------------------------------------------------------------------//
def DisconnectAll(self) -> "bool":
    ch = None
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        ch = it.second
        if ch.GetClientSession():
            ch.GetClientSession().Disconnect(False)

    return True

#--------------------------------------------------------------------------------------//
#		SEND PACKET TO ALL PLAYERS IN ZONE
#--------------------------------------------------------------------------------------//
def SendToAllInZone(self, zoneId, pPacket) -> None:
    for it in range(m_map_pkChrByPID.begin(), m_map_pkChrByPID.end()):
        ch = it.second
        if ch and ch.IsInitialized():
            if ch.GetMapNameTblidx() / 1000 == zoneId:
                ch.SendPacket(pPacket)
