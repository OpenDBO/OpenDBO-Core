# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/player_event.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/player_event.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from freebattle import *  # noqa: F403 (it is fine)
from EventMgr import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)


def HasEventType(self, eventType) -> "bool":
    return g_pEventMgr.HasEvent(self, eventType)


def StartFreeBattleEvent(self) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_FREEBATTLE):
        return

    SetOutsideFreeBattle(True)

    CNtlPacket packet(len(sGU_FREEBATTLE_OUTSIDE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_FREEBATTLE_OUTSIDE_NFY
    packet.SetPacketLen(len(sGU_FREEBATTLE_OUTSIDE_NFY))
    SendPacket(packet)

    g_pEventMgr.AddEvent(self, CPlayer.event_FreeBattleEvent, EVENT_FREEBATTLE, DBO_FREEBATTLE_OUTSIDE_ALLOW_MILLITIME, 1, 0)
def EndFreeBattleEvent(self) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_FREEBATTLE) == False or self.IsInitialized() == False:
        return

    g_pEventMgr.RemoveEvents(self, EVENT_FREEBATTLE)

    SetOutsideFreeBattle(False)

    CNtlPacket packet(len(sGU_FREEBATTLE_INSIDE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_FREEBATTLE_INSIDE_NFY
    packet.SetPacketLen(len(sGU_FREEBATTLE_INSIDE_NFY))
    SendPacket(packet)

def event_FreeBattleEvent(self) -> None:
    if self.IsInitialized():
        g_pFreeBattleManager.EndFreeBattle(self.GetFreeBattleID(), self.GetFreeBattleTarget())

def TickProcessCombatMode(self, dwTickDiff) -> None:
    if m_dwCombatModeTickCount > 0:
        m_dwCombatModeTickCount = UnsignedSafeDecrease<DWORD>(m_dwCombatModeTickCount, dwTickDiff)

        if m_dwCombatModeTickCount == 0:
            UpdateBattleCombatMode(False)


def DisableTriggerSystem(self, dwTime) -> None:
    if g_pEventMgr.HasEvent(self, EVENT_PLAYER_DISABLE_TRIGGER):
        g_pEventMgr.ModifyEventTimeLeft(self, EVENT_PLAYER_DISABLE_TRIGGER, dwTime)
        return

    CNtlPacket packet(len(sGU_TRIGGER_SYSTEM_DISABLED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRIGGER_SYSTEM_DISABLED_NFY
    packet.SetPacketLen(len(sGU_TRIGGER_SYSTEM_DISABLED_NFY))
    SendPacket(packet)

    g_pEventMgr.AddEvent(self, CPlayer.EnableTriggerSystem, EVENT_PLAYER_DISABLE_TRIGGER, dwTime, 1, 0)
def EnableTriggerSystem(self) -> None:
    if self.IsInitialized() == False:
        return

    g_pEventMgr.RemoveEvents(self, EVENT_PLAYER_DISABLE_TRIGGER)

    CNtlPacket packet(len(sGU_TRIGGER_SYSTEM_ENABLED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRIGGER_SYSTEM_ENABLED_NFY
    packet.SetPacketLen(len(sGU_TRIGGER_SYSTEM_ENABLED_NFY))
    SendPacket(packet)


def StartTeleportProposal(self, pSummoner, wTime, byTeleportType, byTeleportIndex, worldTblidx, worldId, destLoc, destDir) -> "bool":
    if g_pEventMgr.HasEvent(self, EVENT_TELEPORT_PROPOSAL):
        return False

    if GetCurWorld() == None or GetCurWorld().GetTbldat().bDynamic == True:  # return if dont have world or player is in a dynamic world
        return False


    CNtlPacket packet(len(sGU_TELEPORT_PROPOSAL_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_TELEPORT_PROPOSAL_NFY

    if pSummoner:
        m_hTeleportProposalRequestor = pSummoner.GetID()

        wcscpy_s(res.wszSummonnerName, NTL_MAX_SIZE_CHAR_NAME + 1, pSummoner.GetCharName())
    else:
        m_hTeleportProposalRequestor = INVALID_HOBJECT

    res.worldTblidx = worldTblidx
    res.byTeleportType = byTeleportType
    res.byInfoIndex = byTeleportIndex
    res.wWaitTime = wTime
    packet.SetPacketLen(len(sGU_TELEPORT_PROPOSAL_NFY))
    SendPacket(packet)

    m_vTeleportProposalLoc = destLoc
    m_vTeleportProposalDir = destDir
    m_teleportProposalWorldID = worldId
    m_byTeleportProposalType = byTeleportType

    g_pEventMgr.AddEvent(self, CPlayer.event_TeleportProposal, EVENT_TELEPORT_PROPOSAL, wTime * 1000, 1, 0)

    return True

def event_TeleportProposal(self) -> None:
    #time end
    if GetCurWorld() and GetCurWorld().GetRuleType() != GAMERULE_RANKBATTLE and GetRankBattleRoomId() != INVALID_ROOMID:
        g_pRankbattleManager.CancelTeleport(self)

    m_sServerTeleportInfo.Init()

    m_hTeleportProposalRequestor = INVALID_HOBJECT
    m_vTeleportProposalLoc.Reset()
    m_vTeleportProposalDir.Reset()
    m_teleportProposalWorldID = INVALID_WORLDID
    m_byTeleportProposalType = INVALID_BYTE


#--------------------------------------------------------------------------------------//
# ON LAVA RECEIVE DAMAGE EVENT
#--------------------------------------------------------------------------------------//
def event_LavaDamage(self) -> None:
    if not IsInitialized() or IsFainting() or IsTeleporting() or IsDespawning():
        return

    nDecreaseLP = (GetMaxLP() * 0.10)

    #printf("receive lava damage. Dmg %i Cur Life %i Max Life %i \n", nDecreaseLP, GetCurLP(), GetMaxLP());

    UpdateCurLP(nDecreaseLP, False, False)

    if GetCurLP() <= 0:
        Faint(None, FAINT_REASON_HIT)
