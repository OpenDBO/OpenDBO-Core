# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BusSystem.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/BusSystem.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from BusSystem import *  # noqa: F403 (it is fine)



def __init__(self):
    dwTime = 500

def __del__(self):
    pass  # TODO(snake): port the rest of this



def TickProcess(self, dwTickCount) -> None:
    dwTime = UnsignedSafeDecrease<DWORD>(dwTime, dwTickCount)

    if dwTime == 0:
        dwTime = 500

        for d in :map<HOBJECT, sBUS*>.iterator it = m_mapBus.begin(); it != m_mapBus.end(); it += 1:
            pNPC = it.second.pNpc

            #	printf("run:%f walk:%f \n", pNPC->GetRunSpeed(), pNPC->GetWalkingSpeed());

            CNtlPacket packet(len(sGU_BUS_LOCATION_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_BUS_LOCATION_NFY
            res.hSubject = pNPC.GetID()
            res.busTblidx = pNPC.GetTblidx()
            res.vCurDir.x = pNPC.GetCurDir().x
            res.vCurDir.y = pNPC.GetCurDir().y
            res.vCurDir.z = pNPC.GetCurDir().z
            res.vCurLoc.x = pNPC.GetCurLoc().x
            res.vCurLoc.y = pNPC.GetCurLoc().y
            res.vCurLoc.z = pNPC.GetCurLoc().z
            packet.SetPacketLen(len(sGU_BUS_LOCATION_NFY))
            # Use stored zone ID — works even when NPC is despawned (GetCurWorldZone() is NULL)
            zoneId = it.second.worldZoneId
            if zoneId != INVALID_ZONEID:
                BroadCast(packet, zoneId)

def AddBus(self, pNpc) -> None:
    bus = sBUS
    bus.pNpc = pNpc
    bus.worldZoneId = pNpc.GetCurWorldZone() ? pNpc.GetCurWorldZone().GetZoneId() : INVALID_ZONEID

    m_mapBus.insert(

def BroadcastBusPosition(self, pNpc) -> None:
    if not pNpc or not pNpc.GetCurWorldZone():
        return

    CNtlPacket packet(len(sGU_BUS_LOCATION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BUS_LOCATION_NFY
    res.hSubject = pNpc.GetID()
    res.busTblidx = pNpc.GetTblidx()
    res.vCurDir.x = pNpc.GetCurDir().x
    res.vCurDir.y = pNpc.GetCurDir().y
    res.vCurDir.z = pNpc.GetCurDir().z
    res.vCurLoc.x = pNpc.GetCurLoc().x
    res.vCurLoc.y = pNpc.GetCurLoc().y
    res.vCurLoc.z = pNpc.GetCurLoc().z
    packet.SetPacketLen(len(sGU_BUS_LOCATION_NFY))
    BroadCast(packet, pNpc.GetCurWorldZone().GetZoneId())

def RemoveBus(self, pNpc) -> None:
    dict.iterator it = m_mapBus.find(pNpc.GetID())
    if it != m_mapBus.end():
        pBus = it.second

        #if player(s) inside bus, remove them!
        for d in :set<HOBJECT>.iterator it2 = pBus.m_setPlayers.begin(); it2 != pBus.m_setPlayers.end(); it2 += 1:
            pPlayer = g_pObjectManager.GetChar(*it2)
            if pPlayer and pPlayer.IsPC():
                pPlayer.SendCharStateStanding()


        if pNpc.GetCurWorldZone():
            CNtlPacket packet(len(sGU_BUS_LOCATION_ERASED_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_BUS_LOCATION_ERASED_NFY
            res.hSubject = pNpc.GetID()
            packet.SetPacketLen(len(sGU_BUS_LOCATION_ERASED_NFY))
            BroadCast(packet, pNpc.GetCurWorldZone().GetZoneId())  #broadcast to people which watch the world map

        del pBus
        m_mapBus.erase(pNpc.GetID())

def AddPlayerSync(self, pPlayer, worldZoneId) -> None:
    m_mapPlayerSync.insert(

def RemovePlayerSync(self, pPlayer) -> None:
    m_mapPlayerSync.erase(pPlayer.GetID())

def AddPlayerToBus(self, hBus, pPlayer) -> "bool":
    dict.iterator it = m_mapBus.find(hBus)
    if it != m_mapBus.end():
        pBus = it.second

        pBus.m_setPlayers.insert(pPlayer.GetID())

        pPlayer.SendCharStateRiding(hBus)
        return True

    return False

def RemovePlayerFromBus(self, pPlayer, hBus, bGoStanding) -> None:
    dict.iterator it = m_mapBus.find(hBus)
    if it != m_mapBus.end():
        pBus = it.second

        pBus.m_setPlayers.erase(pPlayer.GetID())

        if bGoStanding:
            pPlayer.SendCharStateStanding()

def BroadCast(self, pPacket, worldZoneId) -> None:
    for d in :map<HOBJECT, ZONEID>.iterator it = m_mapPlayerSync.begin(); it != m_mapPlayerSync.end(); it += 1:
        pPlayer = g_pObjectManager.GetChar(it.first)
        if pPlayer.IsPC():
            pPlayer.SendPacket(pPacket)
