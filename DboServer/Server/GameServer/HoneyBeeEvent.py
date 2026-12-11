# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HoneyBeeEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/HoneyBeeEvent.cpp` (270 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from HoneyBeeEvent import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlStringW import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_bOn = False
    m_timeStart = 0
    m_timeEnd = 0
    m_dwNextUpdateTick = 0
    m_nMonsterSummoned = 0


def StartEvent(self, byHours=3*/) -> None:
    if m_bOn:
        return

    app = g_pApp

    m_bOn = True
    m_timeStart = app.GetTime()
    m_timeEnd = m_timeStart + (byHours * 3600)

    msg: "CNtlStringW" = None

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = msg.Format(NTL_W("HoneyBee Event Started. Kill Monsters to summon Bees. You have %u hours time to farm"), byHours)
    res.byDisplayType = SERVER_TEXT_EMERGENCY
    NTL_SAFE_WCSCPY(res.awchMessage, msg.c_str())
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)

def TickProcess(self, dwTick) -> None:
    app = g_pApp

    if dwTick < m_dwNextUpdateTick:
        return

    if m_bOn:
        if app.GetTime() >= m_timeEnd:
            EndEvent()

    m_dwNextUpdateTick = dwTick + 5000  #update again in 5 seconds

def Update(self, pMob, pPlayer) -> None:
    if m_bOn == False:
        return

    if pPlayer.GetCurWorld() == None:
        return
    if pPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL:
        return

    if pMob.GetTblidx() == 2741101:
        pDrop = g_pItemManager.CreateSingleDrop(70., 11160033)
        if pDrop:
            pos: "sVECTOR3" = None
            pos.x = pMob.GetCurLoc().x + RandomRangeF(-2.0, 2.0)
            pos.y = pMob.GetCurLoc().y
            pos.z = pMob.GetCurLoc().z + RandomRangeF(-2.0, 2.0)

            pDrop.SetNeedToIdentify(False)
            pDrop.SetOwnership(pPlayer.GetID(), pPlayer.GetPartyID())
            pDrop.StartDestroyEvent()
            pDrop.AddToGround(pMob.GetWorldID(), pos)

        return
    elif pMob.GetTblidx() == 2741102:
        pDrop = g_pItemManager.CreateSingleDrop(70., 11160034)
        if pDrop:
            pos: "sVECTOR3" = None
            pos.x = pMob.GetCurLoc().x + RandomRangeF(-2.0, 2.0)
            pos.y = pMob.GetCurLoc().y
            pos.z = pMob.GetCurLoc().z + RandomRangeF(-2.0, 2.0)

            pDrop.SetNeedToIdentify(False)
            pDrop.SetOwnership(pPlayer.GetID(), pPlayer.GetPartyID())
            pDrop.StartDestroyEvent()
            pDrop.AddToGround(pMob.GetWorldID(), pos)

        return
    elif pMob.GetTblidx() == 7441101:
        pDrop = g_pItemManager.CreateSingleDrop(70., 11160035)
        if pDrop:
            pos: "sVECTOR3" = None
            pos.x = pMob.GetCurLoc().x + RandomRangeF(-2.0, 2.0)
            pos.y = pMob.GetCurLoc().y
            pos.z = pMob.GetCurLoc().z + RandomRangeF(-2.0, 2.0)

            pDrop.SetNeedToIdentify(False)
            pDrop.SetOwnership(pPlayer.GetID(), pPlayer.GetPartyID())
            pDrop.StartDestroyEvent()
            pDrop.AddToGround(pMob.GetWorldID(), pos)

        return

    if Dbo_CheckProbability(5) == False:
        return

    if pMob.GetLevel() >= 1 and pMob.GetLevel() < 30:
        pTbldat = g_pTableContainer.GetMobTable().FindData(2741101)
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
    elif pMob.GetLevel() >= 30 and pMob.GetLevel() < 50:
        pTbldat = g_pTableContainer.GetMobTable().FindData(2741102)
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
        pTbldat = g_pTableContainer.GetMobTable().FindData(7441101)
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

def EndEvent(self) -> None:
    if m_bOn == False:
        return

    Init()

    msg: "CNtlStringW" = None

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = msg.Format(NTL_W("HoneyBee Event Ended"))
    res.byDisplayType = SERVER_TEXT_EMERGENCY
    NTL_SAFE_WCSCPY(res.awchMessage, msg.c_str())
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)

def LoadEvent(self, hSession) -> None:
    if m_bOn == False:
        return

    msg: "CNtlStringW" = None

    CNtlPacket packetMsg(len(sGU_SYSTEM_DISPLAY_TEXT))
    resMsg = packetMsg.GetPacketData()
    resMsg.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    resMsg.byDisplayType = SERVER_TEXT_EMERGENCY
    resMsg.wMessageLengthInUnicode = msg.Format(NTL_W("HoneyBee Event is currently running!"))
    NTL_SAFE_WCSCPY(resMsg.awchMessage, msg.c_str())
    g_pApp.Send(hSession, packetMsg)
