# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/EscortManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/EscortManager.cpp` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Npc.h_.._char.h___escortmanager import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pBot) -> "bool":
    m_pParent = pBot
    return True


def TickProcess(self, dwTickTime, fMultiple) -> None:
    pass  # TODO(snake): port the rest of this


def AddTarget(self, bShared, eEscortType, handle, charId, partyID, byTriggerType, tid, pwResultCode) -> "bool":
    if m_byEscortTargetCount >= 5:
        if pwResultCode:
            *pwResultCode = GAME_TS_WARNING_ESCORT_EXCEED_MEMBER
        return False

    if m_tid == INVALID_WORD:
        m_bShared = bShared
        m_eEscortType = eEscortType
        m_escortPartyID = partyID
        m_byTriggerType = byTriggerType
        m_tid = tid
        raise GotoError('LABEL_26')  # python does not do goto. we are sorry.

    if m_bShared:
        if byTriggerType == m_byTriggerType:
            if tid == m_tid:
                if partyID == m_escortPartyID:
                    LABEL_26:
                        pass  # TODO(snake): port the rest of this

                    if FindTarget(handle) == INVALID_BYTE:
                        m_ahEscortTarget[m_byEscortTargetCount].hPc = handle
                        m_ahEscortTarget[m_byEscortTargetCount += 1].charId = charId
                        return True
                    else:
                        if pwResultCode:
                            *pwResultCode = GAME_TS_WARNING_ESCORT_ALREADY_EXIST
                else:
                    if pwResultCode:
                        *pwResultCode = GAME_TS_WARNING_ESCORT_PARTY_WRONG
            else:
                if pwResultCode:
                    *pwResultCode = GAME_TS_WARNING_ESCORT_TRIGGER_ID_WRONG
        else:
            if pwResultCode:
                *pwResultCode = GAME_TS_WARNING_ESCORT_TRIGGER_TYPE_WRONG
    else:
        if pwResultCode:
            *pwResultCode = GAME_TS_WARNING_ESCORT_NOT_SHARED

    return False

def RemoveTarget(self, handle) -> None:
    for j in range(0, m_byEscortTargetCount):
        if m_ahEscortTarget[j].hPc == handle:
            RemoveMemberWithSlot(j)
            return


def Clear(self) -> None:
    m_bShared = False
    m_eEscortType = INVALID_ESCORT_TYPE
    m_byEscortTargetCount = 0
    memset(m_ahEscortTarget, INVALID_HOBJECT, len(m_ahEscortTarget))
    m_escortPartyID = INVALID_PARTYID
    m_byTriggerType = INVALID_BYTE
    m_tid = INVALID_WORD
    m_byCurrentTargetSlot = 0


def GetCurrentTarget(self) -> "CCharacter":
    if m_byCurrentTargetSlot != INVALID_BYTE:
        bySlot = m_byCurrentTargetSlot
        for i in range(0, m_byEscortTargetCount):
            if bySlot == m_byEscortTargetCount:
                bySlot = 0

            pTarget = g_pObjectManager.GetChar(m_ahEscortTarget[bySlot].hPc)
            if pTarget:
                m_byCurrentTargetSlot = bySlot
                return pTarget
            else:
                RemoveMemberWithSlot(bySlot)

    return None

def GetTargetCount(self) -> "BYTE":
    return m_byEscortTargetCount

def GetTargetWithSlot(self, byPos) -> "HOBJECT":
    if byPos < m_byEscortTargetCount:
        return m_ahEscortTarget[byPos].hPc

    return INVALID_HOBJECT

def GetTargetIdWithSlot(self, byPos) -> "CHARACTERID":
    if byPos < m_byEscortTargetCount:
        return m_ahEscortTarget[byPos].charId

    return INVALID_CHARACTERID


def SendEvent(self, byEventType, byTriggerType, dwEventID) -> None:
    #send event to players which connected to escort npc

    for j in range(0, m_byEscortTargetCount):
        handle = GetTargetWithSlot(j)
        if handle != INVALID_HOBJECT:
            if CPlayer* pPlayer = g_pObjectManager.GetPC(handle):
                if pPlayer.IsInitialized():
                    CNtlPacket packet(len(sGU_TS_UPDATE_EVENT_NFY))
                    res = packet.GetPacketData()
                    res.wOpCode = GU_TS_UPDATE_EVENT_NFY
                    res.byTsType = byTriggerType
                    res.teid = dwEventID
                    packet.SetPacketLen(len(sGU_TS_UPDATE_EVENT_NFY))

                    match byEventType:
                        case TS_EVENT_SEND_TYPE_PARTY:
                            if pPlayer.GetParty():
                                pPlayer.GetParty().AddEventIdToAll(dwEventID)
                                pPlayer.GetParty().SendMsgToParty(packet)
                            else:
                                pPlayer.GetQuests().GetEventMap().OnEventReceived(dwEventID)

                                pPlayer.SendPacket(packet)
                        break
                        case TS_EVENT_SEND_TYPE_PC:
                            pPlayer.GetQuests().GetEventMap().OnEventReceived(dwEventID)

                            pPlayer.SendPacket(packet)
                        break


def IsEscortRun(self) -> "bool":
    return False


def Init(self) -> None:
    Clear()

def RemoveMemberWithSlot(self, byPos) -> None:
    if byPos <= m_byEscortTargetCount:
        self.m_ahEscortTarget[byPos].hPc = m_ahEscortTarget[m_byEscortTargetCount - 1].hPc
        self.m_ahEscortTarget[byPos].charId = m_ahEscortTarget[m_byEscortTargetCount - 1].charId
        self.m_ahEscortTarget[m_byEscortTargetCount - 1].hPc = INVALID_HOBJECT
        self.m_ahEscortTarget[m_byEscortTargetCount -= 1 - 1].charId = INVALID_CHARACTERID

def FindTarget(self, handle) -> "BYTE":
    for j in range(0, m_byEscortTargetCount):
        if handle == m_ahEscortTarget[j].hPc:
            return j
    return INVALID_BYTE
