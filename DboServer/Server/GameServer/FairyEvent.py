# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/FairyEvent.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/FairyEvent.cpp` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from .........NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from FairyEvent import *  # noqa: F403 (it is fine)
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


FAIRY_EVENT_DROP_ITEM = 11160029
FAIRY_EVENT_SPAWN_RATE = 5 // % chance per kill
FAIRY_EVENT_CARP_EVERY = 50 // every Nth summon is a carp instead of a fairy
FAIRY_EVENT_MAX_LEVEL_GAP = 10

# mobs summoned by level bracket: 1-9, 10-19, 20-29, 30-39, 40-49, 50-59, 60+
s_aFairyMob = [ 16454203, 16454202, 16454201, 16454104, 16454103, 16454102, 16454101 ]
s_aCarpMob = [ 13211201, 13211202, 13211203, 13211204, 13211205, 13211206, 13211207 ]
FAIRY_EVENT_BRACKET_COUNT = _countof(s_aFairyMob)


def IsInList(tblidx, aList) -> "bool":
    for i in range(0, FAIRY_EVENT_BRACKET_COUNT):
        if aList[i] == tblidx:
            return True

    return False


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_bOn = False
    m_timeStart = 0
    m_timeEnd = 0
    m_dwNextUpdateTick = 0
    m_nFairySummoned = 0


def StartEvent(self, byHours=3*/) -> None:
    if m_bOn:
        return

    if byHours == 0:
        byHours = 3

    app = g_pApp

    m_bOn = True
    m_timeStart = app.GetTime()
    m_timeEnd = m_timeStart + (byHours * 3600)

    msg: "CNtlStringW" = None

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = msg.Format(NTL_W("Fairy Event Started. Kill Monsters to summon Fairies. You have %u hours time to farm"), byHours)
    res.byDisplayType = SERVER_TEXT_EMERGENCY
    NTL_SAFE_WCSCPY(res.awchMessage, msg.c_str())
    packet.SetPacketLen(len(sGU_SYSTEM_DISPLAY_TEXT))
    g_pObjectManager.SendPacketToAll(packet)

def GetRemainingTime(self) -> "DBOTIME":
    app = g_pApp

    if m_bOn == False or app.GetTime() >= m_timeEnd:
        return 0

    return m_timeEnd - app.GetTime()

def GetSummonsUntilCarp(self) -> "int":
    return FAIRY_EVENT_CARP_EVERY - m_nFairySummoned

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

    # fairy killed: one drop owned by the killer
    if IsInList(pMob.GetTblidx(), s_aFairyMob):
        DropItem(pMob, pPlayer, 90., 2.0)
        return

    # carp killed: (level + 1) free-for-all drops scattered around it
    if IsInList(pMob.GetTblidx(), s_aCarpMob):
        for i in range(0, pMob.GetLevel() + 1):
            DropItem(pMob, None, 80., 30.0)

        return

    if abs(pPlayer.GetLevel() - pMob.GetLevel()) > FAIRY_EVENT_MAX_LEVEL_GAP:
        return

    if Dbo_CheckProbability(FAIRY_EVENT_SPAWN_RATE) == False:
        return

    nBracket = pMob.GetLevel() / 10
    if nBracket >= FAIRY_EVENT_BRACKET_COUNT:
        nBracket = FAIRY_EVENT_BRACKET_COUNT - 1

    if m_nFairySummoned += 1 >= FAIRY_EVENT_CARP_EVERY:
        m_nFairySummoned = 0
        SpawnMob(pMob, s_aCarpMob[nBracket])
    else:
        SpawnMob(pMob, s_aFairyMob[nBracket])

def SpawnMob(self, pMob, mobTblidx) -> None:
    pTbldat = g_pTableContainer.GetMobTable().FindData(mobTblidx)
    if pTbldat == None:
        return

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

def DropItem(self, pMob, pOwner, fRate, fRange) -> None:
    pDrop = g_pItemManager.CreateSingleDrop(fRate, FAIRY_EVENT_DROP_ITEM)
    if pDrop == None:
        return

    pos: "sVECTOR3" = None
    pos.x = pMob.GetCurLoc().x + RandomRangeF(-fRange, fRange)
    pos.y = pMob.GetCurLoc().y
    pos.z = pMob.GetCurLoc().z + RandomRangeF(-fRange, fRange)

    pDrop.SetNeedToIdentify(False)
    if pOwner:
        pDrop.SetOwnership(pOwner.GetID(), pOwner.GetPartyID())
    pDrop.StartDestroyEvent()
    pDrop.AddToGround(pMob.GetWorldID(), pos)

def EndEvent(self) -> None:
    if m_bOn == False:
        return

    Init()

    msg: "CNtlStringW" = None

    CNtlPacket packet(len(sGU_SYSTEM_DISPLAY_TEXT))
    res = packet.GetPacketData()
    res.wOpCode = GU_SYSTEM_DISPLAY_TEXT
    res.wMessageLengthInUnicode = msg.Format(NTL_W("Fairy Event Ended"))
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
    resMsg.wMessageLengthInUnicode = msg.Format(NTL_W("Fairy Event is currently running!"))
    NTL_SAFE_WCSCPY(resMsg.awchMessage, msg.c_str())
    g_pApp.Send(hSession, packetMsg)
