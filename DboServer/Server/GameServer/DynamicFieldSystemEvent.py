# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DynamicFieldSystemEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DynamicFieldSystemEvent.cpp` (536 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from DynamicFieldSystemEvent import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    # defaults, overridden by the EVENT_SYSTEM_TYPE_COUNTING / EVENT_SYSTEM_ACTION_WPS row of Table_Event_System_Dynamic_Data
    DYNAMIC_FIELD_DEFAULT_WPS_TBLIDX = 80002  # WPS script which spawns the field bosses
    DYNAMIC_FIELD_DEFAULT_MAX_COUNT = 20000
    DYNAMIC_FIELD_DEFAULT_EVENT_TIME = DBO_DYNAMIC_FIELD_EVENT_TIME

    DYNAMIC_FIELD_BOSS_COUNT = 12  # amount of bosses spawned by the WPS script
    DYNAMIC_FIELD_MIN_MOB_LEVEL = 40  # event table rows only apply to monsters with at least this level
    DYNAMIC_FIELD_COUNTING_FLUSH = 10  # send kills to the query server at X pending kills ...
    DYNAMIC_FIELD_COUNTING_INTERVAL = 10000  # ... or every X ms, whatever comes first
    DYNAMIC_FIELD_STATUS_INTERVAL = 60000  # broadcast event status every X ms while the event runs


def __init__(self):
    Init()


def __del__(self):
    Destroy()


def Init(self) -> None:
    m_nAddCount = 0
    m_dwCurCount = 0
    m_byBossCount = 0
    m_dwMaxCount = DYNAMIC_FIELD_DEFAULT_MAX_COUNT
    m_dwEventTimeSecs = DYNAMIC_FIELD_DEFAULT_EVENT_TIME
    m_wpsTblidx = DYNAMIC_FIELD_DEFAULT_WPS_TBLIDX
    m_dwNextCountingFlush = DYNAMIC_FIELD_COUNTING_INTERVAL
    m_bEventActive = False
    m_dwEventStartTick = 0
    m_dwNextStatusUpdate = 0


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Create(self) -> None:
    LoadSettings()

    # request the current count from the query server
    SendCountingReq(0)


def LoadSettings(self) -> None:
    for P in :iterator it = g_pTableContainer.GetDynamicFieldSystemTable().DynamicFieldBegin(); it != g_pTableContainer.GetDynamicFieldSystemTable().DynamicFieldEnd(); it += 1:
        pField = it.second

        if pField.byType == EVENT_SYSTEM_TYPE_COUNTING and pField.byAction == EVENT_SYSTEM_ACTION_WPS:
            if pField.adwSetting[0] > 0 and pField.adwSetting[0] != INVALID_DWORD:
                m_dwMaxCount = pField.adwSetting[0]

            if pField.adwSetting[1] > 0 and pField.adwSetting[1] != INVALID_DWORD:
                m_dwEventTimeSecs = pField.adwSetting[1]

            if pField.aIndex != INVALID_TBLIDX:
                m_wpsTblidx = pField.aIndex

            break

    ERR_LOG(LOG_GENERAL, "DynamicFieldSystem: required kills %u, event time %u sec, wps %u", m_dwMaxCount, m_dwEventTimeSecs, m_wpsTblidx)


def AddCount(self, dwCount) -> "bool":
    if m_bEventActive or dwCount == 0:
        return False

    # nAddCount is an int in the packet
    if dwCount > INT_MAX - m_nAddCount:
        dwCount = INT_MAX - m_nAddCount

    m_nAddCount += dwCount
    FlushCounting()

    return True


def ForceStartEvent(self) -> "bool":
    if m_bEventActive:
        return False

    StartEvent(GetTickCount())

    return m_bEventActive


def ForceEndEvent(self) -> "bool":
    if m_bEventActive == False:
        return False

    EndEvent()

    return True


def FlushCounting(self) -> None:
    if m_nAddCount <= 0:
        return

    SendCountingReq(m_nAddCount)
    m_nAddCount = 0


def TickProcess(self, dwTickDiff) -> None:
    dwCurTick = GetTickCount()

    if m_bEventActive == False:
        m_dwNextCountingFlush = UnsignedSafeDecrease<DWORD>(m_dwNextCountingFlush, dwTickDiff)
        if m_dwNextCountingFlush == 0:
            FlushCounting()
            m_dwNextCountingFlush = DYNAMIC_FIELD_COUNTING_INTERVAL

        # counter reached. Start the event from the main thread (WPS objects must only be created/stopped here)
        if m_dwCurCount >= m_dwMaxCount:
            StartEvent(dwCurTick)

        return

    # unsigned subtraction keeps working when GetTickCount wraps around
    if dwCurTick - m_dwEventStartTick >= m_dwEventTimeSecs * 1000:
        EndEvent()
        return

    m_dwNextStatusUpdate = UnsignedSafeDecrease<DWORD>(m_dwNextStatusUpdate, dwTickDiff)
    if m_dwNextStatusUpdate == 0:
        m_byBossCount = CountAliveBosses()
        BroadcastCountNfy(dwCurTick)

        m_dwNextStatusUpdate = DYNAMIC_FIELD_STATUS_INTERVAL


def StartEvent(self, dwCurTick) -> None:
    ERR_LOG(LOG_GENERAL, "Start DynamicFieldSystem Event")

    app = g_pApp
    pMainWorld = app.GetGameMain().GetWorldManager().GetDefaultWorld()
    if pMainWorld == None:
        ERR_LOG(LOG_GENERAL, "DynamicFieldSystem: default world not found. Event not started")
        return

    bStart = False
    pWps = g_pScriptAlgoManager.CreateWpsObject(m_wpsTblidx, bStart)
    if pWps == None:
        ERR_LOG(LOG_GENERAL, "DynamicFieldSystem: could not create wps %u. Event not started", m_wpsTblidx)
        return

    pWps.SetWorld(pMainWorld)
    pMainWorld.AddScript(pWps)
    pWps.Start()

    m_bEventActive = True
    m_dwEventStartTick = dwCurTick
    m_dwNextStatusUpdate = DYNAMIC_FIELD_STATUS_INTERVAL
    m_nAddCount = 0
    m_dwCurCount = m_dwMaxCount
    m_byBossCount = DYNAMIC_FIELD_BOSS_COUNT  # mobs are spawned by the wps on its next update

    BroadcastCountNfy(dwCurTick)
    BroadcastSystemText(NTL_W("The World Bosses have appeared! Open the world map to find their locations."))


def EndEvent(self) -> None:
    ERR_LOG(LOG_GENERAL, "Reset DynamicFieldSystem Event")

    # remove remaining bosses and reward npcs
    pWps = GetEventWps()
    if pWps and pWps.IsStopped() == False:
        pWps.Stop()

    m_bEventActive = False
    m_dwEventStartTick = 0
    m_dwNextStatusUpdate = 0
    m_nAddCount = 0
    m_dwCurCount = 0
    m_byBossCount = 0

    BroadcastCountNfy(GetTickCount())
    BroadcastSystemText(NTL_W("The World Boss event has ended."))

    # re-sync with the stored progress (it may not be 0 if the event was started by a GM)
    SendCountingReq(0)


def GetEventWps(self) -> "CWpsAlgoObject":
    return g_pScriptAlgoManager.GetWpsObject(m_wpsTblidx)


def CountAliveBosses(self) -> "BYTE":
    pWps = GetEventWps()
    if pWps == None or pWps.IsStopped():
        return 0

    byCount = 0

    for t in :SPAWNGROUP_IT it = pWps.GetMobSpawnBegin(); it != pWps.GetMobSpawnEnd() and byCount < NTL_MAX_DYNAMIC_BOSS; it += 1:
        pMob = g_pObjectManager.GetMob(it.second)
        if pMob and pMob.IsInitialized() and pMob.IsFainting() == False:
            byCount += 1

    return byCount


def GetRemainingEventTime(self, dwCurTick) -> "DBOTIME":
    if m_bEventActive == False:
        return 0

    dwElapsedSecs = (dwCurTick - m_dwEventStartTick) / 1000

    return UnsignedSafeDecrease<DWORD>(m_dwEventTimeSecs, dwElapsedSecs)


def BuildCountNfy(self, rPacket, dwCurTick) -> None:
    res = rPacket.GetPacketData()
    res.wOpCode = GU_DYNAMIC_FIELD_COUNT_NFY
    res.byBossCount = m_bEventActive ? m_byBossCount : 0
    res.dwMaxCount = m_dwMaxCount
    res.dwCurCount = m_bEventActive ? m_dwMaxCount : m_dwCurCount
    res.nEventTime = GetRemainingEventTime(dwCurTick)  # remaining seconds. 0 = no event in progress
    rPacket.SetPacketLen(len(sGU_DYNAMIC_FIELD_COUNT_NFY))


def BroadcastCountNfy(self, dwCurTick) -> None:
    CNtlPacket packet(len(sGU_DYNAMIC_FIELD_COUNT_NFY))
    BuildCountNfy(packet, dwCurTick)
    g_pObjectManager.SendPacketToAll(packet)


def BroadcastSystemText(self, pwszMessage) -> None:
    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.byDisplayType = SERVER_TEXT_SYSNOTICE
    NTL_SAFE_WCSCPY(res.awchMessage, pwszMessage)
    res.wMessageLengthInUnicode = wcslen(res.awchMessage)
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)


def SendCountingReq(self, nAddCount) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_DYNAMIC_FIELD_SYSTEM_COUNTING_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_DYNAMIC_FIELD_SYSTEM_COUNTING_REQ
    res.byChannelId = app.GetGsChannel()
    res.ServerFarmId = app.GetGsServerId()
    res.nAddCount = nAddCount
    res.dwSettingCount = m_dwMaxCount
    res.tblidx = m_wpsTblidx
    packet.SetPacketLen(len(sGQ_DYNAMIC_FIELD_SYSTEM_COUNTING_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)


def LoadDynamicField(self, pPlayer) -> None:
    CNtlPacket packet(len(sGU_DYNAMIC_FIELD_COUNT_NFY))
    BuildCountNfy(packet, GetTickCount())
    pPlayer.SendPacket(packet)

def UpdateDynamicFieldCount(self, dwCount) -> None:
    # while the event runs the counter is frozen. Counter from query server is already reset to 0.
    if m_bEventActive:
        return

    m_dwCurCount = dwCount

    if m_dwCurCount >= m_dwMaxCount:
        m_nAddCount = 0  # event starts on next TickProcess

    BroadcastCountNfy(GetTickCount())


def Update(self, pMob, pPlayer) -> None:
    if pMob.GetLevel() < DYNAMIC_FIELD_MIN_MOB_LEVEL:  #dont do the following if monster below lv 40
        return

    if pPlayer.GetCurWorld() == None:
        return
    if pPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL:
        return

    it = g_pTableContainer.GetDynamicFieldSystemTable().DynamicFieldBegin()

    while True:  # was: for(; it != g_pTableContainer->GetDynamicFieldSystemTable()->DynamicFieldEnd(); it++)  TODO(snake): figure out what this loop does
        pField = it.second

        match pField.byAction:
            case EVENT_SYSTEM_ACTION_ITEM:  #drop item
                if pField.tIndex == pMob.GetTblidx():
                    pDrop = g_pItemManager.CreateSingleDrop(pField.fRate, pField.aIndex)
                    if pDrop:
                        pos: "sVECTOR3" = None
                        pos.x = pMob.GetCurLoc().x + RandomRangeF(-2.0, 2.0)
                        pos.y = pMob.GetCurLoc().y
                        pos.z = pMob.GetCurLoc().z + RandomRangeF(-2.0, 2.0)

                        pDrop.SetOwnership(pPlayer.GetID(), pPlayer.GetPartyID())
                        pDrop.StartDestroyEvent()
                        pDrop.AddToGround(pMob.GetWorldID(), pos)
            break
            case EVENT_SYSTEM_ACTION_MOB:  #summon mob
                if m_bEventActive:  #dont summon sub monsters while the bosses are out
                    break

                if pMob.GetLevel() >= pField.adwSetting[0] and pMob.GetLevel() <= pField.adwSetting[1]:
                    if Dbo_CheckProbabilityF(pField.fRate):  #check percent
                        pTbldat = g_pTableContainer.GetMobTable().FindData(pField.aIndex)
                        if pTbldat:
                            data: "sMOB_DATA" = None
                            InitMobData(data)

                            data.worldID = pMob.GetWorldID()
                            data.worldtblidx = pMob.GetWorldTblidx()

                            data.tblidx = pTbldat.tblidx

                            pMob.GetCurLoc().CopyTo(data.vCurLoc)
                            pMob.GetCurLoc().CopyTo(data.vSpawnLoc)
                            pMob.GetCurDir().CopyTo(data.vCurDir)
                            pMob.GetCurDir().CopyTo(data.vSpawnDir)

                            data.actionpatternTblIdx = 1

                            pNewMob = g_pObjectManager.CreateCharacter(OBJTYPE_MOB)
                            if pNewMob:
                                if pNewMob.CreateDataAndSpawn(data, pTbldat):
                                    pNewMob.SetStandAlone(True)
                        else:
                            ERR_LOG(LOG_SCRIPT, "Could not find MOB-TBLDAT. Tblidx %u", pField.aIndex)
            break
            case EVENT_SYSTEM_ACTION_BUFF:  #give buff
                if pField.bOnOff and pField.tIndex == pMob.GetTblidx():
                    if Dbo_CheckProbabilityF(pField.fRate):
                        pUseItemTbldat = g_pTableContainer.GetUseItemTable().FindData(pField.aIndex)
                        if pUseItemTbldat:
                            buffInfo: "sBUFF_INFO" = None
                            buffInfo.buffIndex = INVALID_BYTE
                            buffInfo.sourceTblidx = pField.aIndex
                            buffInfo.dwTimeRemaining = pUseItemTbldat.dwKeepTimeInMilliSecs
                            buffInfo.dwInitialDuration = pUseItemTbldat.dwKeepTimeInMilliSecs
                            buffInfo.bySourceType = DBO_OBJECT_SOURCE_ITEM

                            effectCode = [None] * NTL_MAX_EFFECT_IN_ITEM  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_ITEM]
                            effectCode[0] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pUseItemTbldat.aSystem_Effect[0])
                            effectCode[1] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pUseItemTbldat.aSystem_Effect[1])

                            for x in range(0, NTL_MAX_EFFECT_IN_ITEM):
                                match effectCode[x]:
                                    case ACTIVE_HEAL_OVER_TIME:
                                        case ACTIVE_EP_OVER_TIME:
                                            buffInfo.aBuffParameter[x].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT
                                            buffInfo.aBuffParameter[x].buffParameter.dwRemainTime = pUseItemTbldat.dwKeepTimeInMilliSecs
                                            buffInfo.aBuffParameter[x].buffParameter.fParameter = pUseItemTbldat.aSystem_Effect_Value[x]
                                    break
                                    case _:
                                        break

                            wTemp: "WORD" = None
                            pPlayer.GetBuffManager().RegisterSubBuff(buffInfo, effectCode, pPlayer.GetID(), pUseItemTbldat.byBuff_Group, wTemp, pUseItemTbldat.abySystem_Effect_Type)
            break
            case EVENT_SYSTEM_ACTION_INVEN_INSERT:  #add item to inventory
            break
            case EVENT_SYSTEM_ACTION_COUNTING:  #mob kill counter. Increase counter at event aIndex
                if m_bEventActive:  #counter is frozen while the bosses are out
                    break

                if pMob.GetTblidx() == pField.tIndex and m_dwCurCount < m_dwMaxCount:
                    m_nAddCount += 1

                    if m_nAddCount >= DYNAMIC_FIELD_COUNTING_FLUSH:
                        FlushCounting()
            break
            case EVENT_SYSTEM_ACTION_WPS:
                pass  # TODO(snake): port the rest of this
            break


def GetBosses(self, pPlayer) -> None:
    if m_bEventActive == False:  #check if event in progress
        return

    CNtlPacket packet(len(sGU_DYNAMIC_FIELD_SYSTEM_BOSS_POSITION_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DYNAMIC_FIELD_SYSTEM_BOSS_POSITION_RES
    res.byBossCount = 0

    pWps = GetEventWps()
    if pWps and not pWps.IsPaused():
        for t in :SPAWNGROUP_IT it = pWps.GetMobSpawnBegin(); it != pWps.GetMobSpawnEnd() and res.byBossCount < NTL_MAX_DYNAMIC_BOSS; it += 1:
            pMob = g_pObjectManager.GetMob(it.second)
            if pMob and pMob.IsInitialized() and pMob.IsFainting() == False:
                rInfo = res.aDynamicFieldBossInfo[res.byBossCount += 1]
                rInfo.handle = pMob.GetID()
                pMob.GetCurLoc().CopyTo(rInfo.vBossPos)

    m_byBossCount = res.byBossCount

    packet.SetPacketLen(len(sGU_DYNAMIC_FIELD_SYSTEM_BOSS_POSITION_RES))
    pPlayer.SendPacket(packet)
