# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/NpcParty.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/NpcParty.cpp` (243 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)


def __init__(self):
    m_partyId = INVALID_PARTYID
    m_partyPtr = INVALID_NPCPARTY_PTR
    m_hLeader = INVALID_HOBJECT

def __del__(self):
    pass  # TODO(snake): port the rest of this



def Create(self, partyId, partyPtr) -> "bool":
    self.m_partyId = partyId
    self.m_partyPtr = partyPtr

    return True


def AddMember(self, pBot, bLeader) -> "bool":
    if pBot:
        sInfo: "sMEMBER_INFO" = None
        sInfo.bLeader = bLeader
        sInfo.handle = pBot.GetID()
        m_mapMember.insert(MEMBER_VAL(pBot.GetID(), sInfo))

        if bLeader:
            if m_hLeader != INVALID_HOBJECT:
                it = m_mapMember.find(m_hLeader)
                if it != m_mapMember.end():
                    it.second.bLeader = False

            m_hLeader = pBot.GetID()

        return True
    else:
        ERR_LOG(LOG_SYSTEM, "pBot == NULL")

    return False


def RemoveMemberWithHandle(self, hMember) -> None:
    it = m_mapMember.find(hMember)
    if it != m_mapMember.end():
        if it.second.bLeader:
            m_hLeader = False

        m_mapMember.erase(hMember)


def GetLeader(self) -> "CNpc":
    if m_hLeader == INVALID_HOBJECT:
        return None

    return g_pObjectManager.GetNpc(m_hLeader)


def GetMember_LowLP(self) -> "CNpc":
    curLp = 0
    pLowLPBot = None

    for P in :iterator it = Begin(); it != End(); it += 1:
        pBot = g_pObjectManager.GetNpc(it.first)
        if pBot:
            if pLowLPBot:
                if pBot.GetCurLP() < curLp:
                    pLowLPBot = pBot
                    curLp = pBot.GetCurLP()
            else:
                pLowLPBot = pBot
                curLp = pBot.GetCurLP()

    return pLowLPBot


def IsOutOfNest(self) -> "bool":
    for P in :iterator it = Begin(); it != End(); it += 1:
        pBot = g_pObjectManager.GetNpc(it.first)
        if pBot:
            if pBot.GetObjType() == OBJTYPE_NPC or pBot.GetObjType() == OBJTYPE_MOB:
                if pBot.IsActionStatusFlag(BOT_ACTIONSTATUS_DOING_BATTLE) and not pBot.IsActionStatusFlag(BOT_ACTIONSTATUS_OUT_OF_NEST):
                    return False

    return True


def AddHelpList(self, hCallObj, hTarget, dwAggroPoint) -> None:
    m_cPartyPublicSight.AddHelpList(hCallObj, hTarget, dwAggroPoint)

def DeleteHelpList(self, hCallObj) -> None:
    m_cPartyPublicSight.DeleteHelpList(hCallObj)

def DeleteHelpList(self, hTarget, hCallObj) -> None:
    m_cPartyPublicSight.DeleteHelpList(hTarget, hCallObj)

def IsHelpTarget(self, hTarget) -> "bool":
    return m_cPartyPublicSight.IsHelpTarget(hTarget)


def AddShareTarget(self, hTarget) -> None:
    it = m_mapShareTarget.find(hTarget)
    if it == m_mapShareTarget.end():
        m_mapShareTarget.insert(std.make_pair(hTarget, 1))

def RemoveShareTarget(self, hTarget) -> None:
    it = m_mapShareTarget.find(hTarget)
    if it != m_mapShareTarget.end():
        if it.second == 1:
            m_mapShareTarget.erase(it)
        else:
            it -= 1.second

def OnShareTargetList(self, pBot) -> "HOBJECT":
    if pBot:
        if m_mapShareTarget.size():
            hProvoker = INVALID_HOBJECT
            fLength = 1000000.0

            for P in :iterator it = m_mapShareTarget.begin(); it != m_mapShareTarget.end(); it += 1:
                pShareBot = g_pObjectManager.GetChar(it.first)
                if pShareBot and pShareBot.IsInitialized():
                    if pBot.IsTargetAttackble(pShareBot.GetID(), pBot.GetTbldat().wSight_Range):
                        byNestRange = pBot.GetNestRange()
                        if pBot.GetTbldat().wSight_Range + pBot.GetWanderRange() > byNestRange:
                            if pBot.GetTbldat().wSight_Range + pBot.GetWanderRange() < 255:
                                byNestRange = pBot.GetTbldat().wSight_Range + pBot.GetWanderRange()
                            else:
                                byNestRange = -2

                        if pBot.IsInRange(pBot.GetEnterLoc(), byNestRange):
                            CNtlVector vTemp(pShareBot.GetCurLoc() - pBot.GetCurLoc())
                            vTemp.y = 0.0

                            fSquaredLength = vTemp.SquaredLength()
                            if fLength > fSquaredLength:
                                hProvoker = pShareBot.GetID()
                                fLength = fSquaredLength
                else:
                    m_mapShareTarget.erase(it)
                    it = m_mapShareTarget.begin()

            if hProvoker != INVALID_HOBJECT:
                dwAggroPoint = pBot.GetTbldat().wBasic_Aggro_Point + 1
                pBot.GetTargetListManager().AddAggro(hProvoker, dwAggroPoint, False)

                CNtlPacket packet(len(sGU_BOT_BOTCAUTION_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_BOT_BOTCAUTION_NFY
                res.hBot = pBot.GetID()
                packet.SetPacketLen(len(sGU_BOT_BOTCAUTION_NFY))
                pBot.Broadcast(packet)

            return hProvoker
    else:
        ERR_LOG(LOG_SYSTEM, "NULL == pBot")

    return INVALID_HOBJECT
