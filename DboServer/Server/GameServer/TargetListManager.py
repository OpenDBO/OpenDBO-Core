# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TargetListManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TargetListManager.cpp` (681 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Npc.h_..includes_char.h___targetlistmanager import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from SpellAreaChecker import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from CombatTargetFallbackPolicy import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pBotRef = None
    m_bNeedSync = False
    m_dwTickTime = 0
    m_bCalledByHelp = False
    m_hFixedTarget = INVALID_HOBJECT
    m_hTauntTarget = INVALID_HOBJECT

def __del__(self):
    Destroy()


def Create(self, pBot) -> "bool":
    m_pBotRef = pBot
    m_dwTickTime = 0
    m_dwAggroLastUpdateTime = 0
    m_bCalledByHelp = False

    return True

def Destroy(self) -> None:
    m_mapAggroPoint.clear()
    m_setFightParticipants.clear()
    m_mapTargetMe.clear()
    m_pBotRef = None

def IsGoneOrDead(hObject) -> "bool":
    pChar = g_pObjectManager.GetChar(hObject)
    if not pChar or not pChar.IsInitialized() or pChar.GetCurLP() <= 0:
        return True

    byState = pChar.GetCharStateID()
    return byState == CHARSTATE_FAINTING or byState == CHARSTATE_DESPAWNING or byState == CHARSTATE_LEAVING

def PruneFightParticipants(self) -> None:
    for d in :set<HOBJECT>.iterator it = m_setFightParticipants.begin(); it != m_setFightParticipants.end();:
        if IsGoneOrDead(*it):
            it = m_setFightParticipants.erase(it)
        else:
            it += 1

def TickProcess(self, dwTickDiff, fMultiple) -> None:
    m_dwTickTime += dwTickDiff
    if m_dwTickTime > 1000:
        m_dwTickTime = 0
        pAggroBot = None
        lstRemove: "list" = None

        PruneFightParticipants()

        for P in :const_iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
            pAggroBot = g_pObjectManager.GetChar(it.first)
            if pAggroBot and pAggroBot.IsInitialized():
                if m_pBotRef.IsInSightRange(pAggroBot):
                    if pAggroBot.GetCharStateID() == CHARSTATE_FAINTING:
                        lstRemove.push_back(it.first)
                # A monster keeps a living ranged attacker or healer that stands beyond its
                # sight range but inside its combat keep range.
                elif m_pBotRef.GetObjType() == OBJTYPE_MOB and CNpc(m_pBotRef).IsWithinCombatKeepRange(pAggroBot):
                    pass  # TODO(snake): port the rest of this
                else:
                    lstRemove.push_back(it.first)
            else:
                lstRemove.push_back(it.first)

        while lstRemove.size() != 0:
            if m_pBotRef.GetObjType() != OBJTYPE_NPC and m_pBotRef.GetObjType() != OBJTYPE_MOB:
                RemoveAggro(lstRemove.front())
            else:
                CNpc(m_pBotRef).RemoveTargetAndPartyHelpList(lstRemove.front())

            lstRemove.pop_front()

    m_dwSyncTickTime += dwTickDiff
    if m_dwSyncTickTime > 1000:
        m_dwSyncTickTime = 0

        if m_bNeedSync:
            m_bNeedSync = False

            rTotalAggroPoint = 0
            rCount = 0
            aAggroInfo = [None] * NTL_PARTY_MAX_AGGRO  # was sCHAR_AGGRO_INFO[NTL_PARTY_MAX_AGGRO]
            memset(aAggroInfo, 0, len(aAggroInfo))
            GetAggroList(rTotalAggroPoint, rCount, aAggroInfo)

            for P in :const_iterator it = m_mapTargetMe.begin(); it != m_mapTargetMe.end(); it += 1:
                if it.second == OBJTYPE_PC:
                    pPlayer = g_pObjectManager.GetChar(it.first)
                    if pPlayer and pPlayer.IsInitialized():
                        if pPlayer.GetPartyID() != INVALID_PARTYID:
                            CNtlPacket packet(len(sGU_AGGRO_UPDATE_NFY))
                            res = packet.GetPacketData()
                            res.wOpCode = GU_AGGRO_UPDATE_NFY
                            res.hTarget = m_pBotRef.GetID()
                            memcpy(res.aAggroInfo, aAggroInfo, len(res.aAggroInfo))
                            res.byCount = rCount
                            res.dwTotalAggroPoint = rTotalAggroPoint
                            packet.SetPacketLen(len(sGU_AGGRO_UPDATE_NFY))
                            pPlayer.SendPacket(packet)


def AddAggro(self, hProvoker, dwAggroPoint, bCalledByHelp, bCallForHelp=True*/) -> None:
    if m_pBotRef.GetID() != hProvoker:
        if m_mapAggroPoint.size() == 0:
            #CPacketSender::Send_BattleModeNfy(v7, v29->m_pBotRef, 1);

            if m_pBotRef.GetObjType() > OBJTYPE_PC and m_pBotRef.GetObjType() <= OBJTYPE_MOB:
                (m_pBotRef).SetFirstBattleLoc(m_pBotRef.GetCurLoc())
                (m_pBotRef).SetFirstBattleDir(m_pBotRef.GetCurDir())
            if m_pBotRef.GetObjType() == OBJTYPE_NPC or m_pBotRef.GetObjType() == OBJTYPE_MOB:
                if bCalledByHelp:
                    m_bCalledByHelp = bCalledByHelp
                elif bCallForHelp:
                    (m_pBotRef).HelpParty(hProvoker)

        # Remember the fight's participants (bounded).
        if m_pBotRef.GetObjType() == OBJTYPE_MOB and CNpc(m_pBotRef).UsesCombatTargetFallback() and m_setFightParticipants.size() < combat_target_fallback.MaxFightParticipants:
            m_setFightParticipants.insert(hProvoker)

        it = m_mapAggroPoint.find(hProvoker)
        if it == m_mapAggroPoint.end():
            sBOT_AGGROPOINT sBotAggro(hProvoker,dwAggroPoint, dwAggroPoint)
            m_mapAggroPoint.insert(AGGROPOINT_VAL(hProvoker, sBotAggro))

            pParty = m_pBotRef.GetNpcParty()
            if pParty:
                pParty.AddShareTarget(hProvoker)
        else:
            it.second.dwAggroPoint += dwAggroPoint
            it.second.dwTotalDamage += dwAggroPoint

        if not m_bNeedSync:
            m_bNeedSync = True

        m_dwAggroLastUpdateTime = GetTickCount()
        OnAggroTargetAdded(hProvoker)
        m_pBotRef.SetMeAttackBot(hProvoker)


def RemoveAggro(self, itRemove) -> "dict.iterator":
    it = itRemove
    OnAggroTargetRemoved(it.first)

    if IsGoneOrDead(it.first):
        m_setFightParticipants.erase(it.first)

    m_mapAggroPoint.erase(itRemove)

    if not m_bNeedSync:
        m_bNeedSync = True

    if m_mapAggroPoint.size() == 0:
        pass  # TODO(snake): port the rest of this
        #CPacketSender::Send_BattleModeNfy(v8, v18->m_pBotRef, 0);

    return m_mapAggroPoint.begin()

def RemoveAggro(self, hProvoker) -> None:
    it = m_mapAggroPoint.find(hProvoker)
    if it == m_mapAggroPoint.end():
        OnAggroTargetRemoved(hProvoker)
    else:
        RemoveAggro(it)

def ClearAggro(self) -> None:
    if m_mapAggroPoint.size() > 0:
        pass  # TODO(snake): port the rest of this
        #	CPacketSender::Send_BattleModeNfy(v3, v31->m_pBotRef, 0);

    pParty = m_pBotRef.GetNpcParty()
    if pParty:
        pParty.DeleteHelpList(m_pBotRef.GetID())

    for P in :const_iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        OnAggroTargetRemoved(it.first)
    m_mapAggroPoint.clear()
    m_setFightParticipants.clear()

    m_bCalledByHelp = False

    for P in :iterator it = m_mapTargetMe.begin(); it != m_mapTargetMe.end(); it += 1:
        if it.second == OBJTYPE_PC:
            pPC = g_pObjectManager.GetChar(it.first)
            if pPC and pPC.IsInitialized():
                if pPC.GetPartyID() != INVALID_PARTYID:
                    CNtlPacket packet2(len(sGU_AGGRO_RESET_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_AGGRO_RESET_NFY
                    res2.hTarget = m_pBotRef.GetID()
                    packet2.SetPacketLen(len(sGU_AGGRO_RESET_NFY))
                    pPC.SendPacket(packet2)


def ChangeAggroDirectly(self, hProvoker, byAggroChangeType, dwValue) -> "bool":
    match byAggroChangeType:
        case DBO_AGGRO_CHANGE_TYPE_INCREASE:
            AddAggro(hProvoker, dwValue, False)
        break
        case DBO_AGGRO_CHANGE_TYPE_DECREASE:
            it = m_mapAggroPoint.find(hProvoker)
            if it != m_mapAggroPoint.end():
                it.second.dwAggroPoint = UnsignedSafeDecrease<DWORD>(it.second.dwAggroPoint, dwValue)
                if not m_bNeedSync:
                    m_bNeedSync = True
            else:
                return False
        break
        case DBO_AGGRO_CHANGE_TYPE_HIGHEST:
            if m_mapAggroPoint.size() == 0:
                AddAggro(hProvoker, dwValue, False)
            else:
                itAggro = m_mapAggroPoint.find(hProvoker)
                if itAggro == m_mapAggroPoint.end():
                    AddAggro(hProvoker, 1, False)
                    return True
                else:
                    ERR_LOG(LOG_SYSTEM, "m_mapAggroPoint.end() == itProvoker")
                    return False

                dwNewAggro = 0

                for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
                    if it.second.dwAggroPoint > dwNewAggro:
                        dwNewAggro = it.second.dwAggroPoint

                itAggro.second.dwAggroPoint = UnsignedSafeIncrease<DWORD>(dwNewAggro, dwValue)
                if not m_bNeedSync:
                    m_bNeedSync = True
        break
        case DBO_AGGRO_CHANGE_TYPE_LOWEST:
            itAggro = m_mapAggroPoint.find(hProvoker)
            if itAggro != m_mapAggroPoint.end():
                dwNewAggro = itAggro.second.dwAggroPoint

                for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
                    if it.second.dwAggroPoint < dwNewAggro:
                        dwNewAggro = it.second.dwAggroPoint

                itAggro.second.dwAggroPoint = UnsignedSafeDecrease<DWORD>(dwNewAggro, dwValue)
                if not m_bNeedSync:
                    m_bNeedSync = True
        break
        case DBO_AGGRO_CHANGE_TYPE_PERCENT:
            itAggro = m_mapAggroPoint.find(hProvoker)
            if itAggro != m_mapAggroPoint.end():
                dwNewAggro = DWORD(itAggro.second.dwAggroPoint * dwValue / 100.0)
                itAggro.second.dwAggroPoint = dwNewAggro

                if not m_bNeedSync:
                    m_bNeedSync = True
        break
        case DBO_AGGRO_CHANGE_TYPE_HIGHEST_PERCENT:
            if m_mapAggroPoint.size() == 0:
                AddAggro(hProvoker, dwValue, False)
            else:
                itAggro = m_mapAggroPoint.find(hProvoker)
                if itAggro == m_mapAggroPoint.end():
                    AddAggro(hProvoker, 1, False)
                    return True
                else:
                    ERR_LOG(LOG_SYSTEM, "m_mapAggroPoint.end() == itProvoker")
                    return False

                dwNewAggro = 0

                for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
                    if it.second.dwAggroPoint > dwNewAggro:
                        dwNewAggro = it.second.dwAggroPoint

                itAggro.second.dwAggroPoint = UnsignedSafeIncrease<DWORD>(dwNewAggro, DWORD(dwNewAggro * dwValue / 100.0))
                if not m_bNeedSync:
                    m_bNeedSync = True
        break
        case DBO_AGGRO_CHANGE_TYPE_LOWEST_PERCENT:
            itAggro = m_mapAggroPoint.find(hProvoker)
            if itAggro != m_mapAggroPoint.end():
                dwNewAggro = itAggro.second.dwAggroPoint

                for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
                    if it.second.dwAggroPoint < dwNewAggro:
                        dwNewAggro = it.second.dwAggroPoint

                itAggro.second.dwAggroPoint = UnsignedSafeDecrease<DWORD>(dwNewAggro, DWORD(dwNewAggro * dwValue / 100.0))
                if not m_bNeedSync:
                    m_bNeedSync = True
        break

        case _:
            ERR_LOG(LOG_SYSTEM, "The value of byAggroChangeType is not allowed here. byAggroChangeType = %u", byAggroChangeType)
            return False
            break

    return True

def GetAggroCount(self) -> "size_t":
    return m_mapAggroPoint.size()

def GetHighestAggroTarget(self) -> "HOBJECT":
    hTarget = INVALID_HOBJECT
    dwMaxAggro = 0
    #float fRange = 100.f;

    for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        #	CCharacter* pChar = g_pObjectManager->GetChar(it->first);
        #	if (pChar)
        if True:  # scoped block (python does not have those, so here is an if)
            #	float fDistance = NtlGetDistance(pChar->GetCurLoc(), m_pBotRef->GetCurLoc());

            #	if (fDistance <= fRange)
            if True:  # scoped block (python does not have those, so here is an if)
                #		fRange = fDistance;

                if it.second.dwAggroPoint >= dwMaxAggro:
                    hTarget = it.first
                    dwMaxAggro = it.second.dwAggroPoint

    return hTarget

def GetMeanTarget(self) -> "HOBJECT":
    hTarget = INVALID_HOBJECT
    pBot = None
    byLevel = INVALID_BYTE

    for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        pBot = g_pObjectManager.GetChar(it.first)
        # A fainting entry is never the next target.
        if pBot and pBot.IsInitialized() and pBot.GetCharStateID() != CHARSTATE_FAINTING:
            if pBot.GetLevel() < byLevel:
                hTarget = it.first
                byLevel = pBot.GetLevel()

    return hTarget

def GetBraveTarget(self) -> "HOBJECT":
    hTarget = INVALID_HOBJECT
    pBot = None
    byLevel = 0

    for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        pBot = g_pObjectManager.GetChar(it.first)
        # A fainting entry is never the next target.
        if pBot and pBot.IsInitialized() and pBot.GetCharStateID() != CHARSTATE_FAINTING:
            if pBot.GetLevel() > byLevel:
                hTarget = it.first
                byLevel = pBot.GetLevel()

    return hTarget


def GetTargetApplyRange(self, rSpellAreaChecker, rTargetList, byMaxTargetCount) -> None:
    for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        if rTargetList.byTargetCount >= byMaxTargetCount:
            break

        pObject = g_pObjectManager.GetChar(it.second.hObject)
        if pObject and pObject.IsInitialized():
            if rSpellAreaChecker.IsObjectInApplyRange(pObject, None):
                if not rTargetList.IsExist(pObject.GetID()):
                    rTargetList.AddTarget(pObject.GetID())
        else:
            it = RemoveAggro(it)



def GetAggroList(self, rTotalAggroPoint, rCount, aAggroInfo) -> None:
    dwTotalAggroPoint = 0
    byCount = 0

    for P in :iterator it = m_mapAggroPoint.begin(); it != m_mapAggroPoint.end(); it += 1:
        dwTotalAggroPoint += it.second.dwAggroPoint

        if byCount < NTL_PARTY_MAX_AGGRO:
            aAggroInfo[byCount].handle = it.second.hObject
            aAggroInfo[byCount += 1].dwAggoPoint = it.second.dwAggroPoint
        else:
            nLowestLoc = 0
            for nLoc in range(1, byCount):
                if aAggroInfo[nLoc].dwAggoPoint < aAggroInfo[nLowestLoc].dwAggoPoint:
                    nLowestLoc = nLoc
            if it.second.dwAggroPoint > aAggroInfo[nLowestLoc].dwAggoPoint:
                aAggroInfo[nLowestLoc].handle = it.second.hObject
                aAggroInfo[nLowestLoc].dwAggoPoint = it.second.dwAggroPoint

    *rTotalAggroPoint = dwTotalAggroPoint
    *rCount = byCount

def SetAggroLastUpdateTime(self) -> None:
    m_dwAggroLastUpdateTime = GetTickCount()

def GetAggroPoint(self, hObject) -> "sBOT_AGGROPOINT":
    it = m_mapAggroPoint.find(hObject)
    if it == m_mapAggroPoint.end():
        return None

    return &it.second

def ReleaseAllTargets(self, bLoseTargetNfy=True*/) -> None:
    TARGETME_MAP tempMap(m_mapTargetMe)

    for P in :iterator it = tempMap.begin(); it != tempMap.end(); it += 1:
        if it.second == OBJTYPE_PC:
            pPlayer = g_pObjectManager.GetChar(it.first)
            if pPlayer and pPlayer.IsInitialized():
                pPlayer.ChangeTarget(INVALID_HOBJECT)

                if bLoseTargetNfy:
                    CNtlPacket packet2(len(sGU_CHAR_TARGET_LOST_NFY))
                    res2 = packet2.GetPacketData()
                    res2.wOpCode = GU_CHAR_TARGET_LOST_NFY
                    res2.hSubject = m_pBotRef.GetID()
                    packet2.SetPacketLen(len(sGU_CHAR_TARGET_LOST_NFY))
                    pPlayer.SendPacket(packet2)


def OnAggroTargetAdded(self, hTarget) -> None:
    pBot = g_pObjectManager.GetChar(hTarget)
    if pBot and pBot.IsInitialized():
        pBot.GetMeHaterManager().GetContainerMeHater().AddMeHater(m_pBotRef.GetID())

def OnAggroTargetRemoved(self, hTarget) -> None:
    pBot = g_pObjectManager.GetChar(hTarget)
    if pBot and pBot.IsInitialized():
        pBot.GetMeHaterManager().GetContainerMeHater().DeleteMeHater(m_pBotRef.GetID())
        pBot.GetBotBreakUp().UnsetBreakUp(m_pBotRef.GetID())

        #CPacketSender::Send_NG_AGGRO_END_NFY(v8, handle);

    if m_hFixedTarget == hTarget:
        SetFixedTarget(INVALID_HOBJECT)
    if m_hTauntTarget == hTarget:
        SetTauntTarget(INVALID_HOBJECT)

    pParty = m_pBotRef.GetNpcParty()
    if pParty:
        pParty.RemoveShareTarget(hTarget)

def OnTargeted(self, hTarget, eObjType) -> None:
    m_mapTargetMe.insert(

def OnTargetReleased(self, hTarget) -> None:
    m_mapTargetMe.erase(hTarget)

def BroadcastTargetPacket(self, pPacket) -> None:
    for P in :iterator it = m_mapTargetMe.begin(); it != m_mapTargetMe.end(); it += 1:
        if it.second == OBJTYPE_PC:
            pPlayer = g_pObjectManager.GetChar(it.first)
            if pPlayer and pPlayer.IsInitialized() and m_pBotRef.GetID() != pPlayer.GetID():  # dont send to myself.
                pPlayer.SendPacket(pPacket)
