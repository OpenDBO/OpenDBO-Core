# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DojoManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DojoManager.cpp` (887 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)


def __init__(self, dojoData, pMark):
    m_brief.byLevel = dojoData.byLevel
    m_brief.dojoTblidx = dojoData.dojoTblidx
    m_brief.guildId = dojoData.guildId
    memcpy(m_brief.sMark, pMark, len(sDBO_GUILD_MARK))

    m_matchStateInfo.eState = eDBO_DOJO_STATUS_NORMAL

    memset(m_warPoint, 0, len(sDOJO_SCRAMBLE_POINT))
    m_warPoint.dojoTblidx = dojoData.dojoTblidx

    m_dwNextUpdate = 0
    m_matchStateInfo.tmNextStepTime = 0
    m_attGuildId = INVALID_GUILDID

    m_pWorld = None

    m_bGmWar = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetDojoMark(self, pMark) -> None:
    memcpy(m_brief.sMark, pMark, len(sDBO_GUILD_MARK))

def SetDojoData(self, guildId) -> None:
    m_brief.byLevel = 0
    m_brief.guildId = guildId

def TickProcess(self, dwTickDiff) -> None:
    app = g_pApp

    m_dwNextUpdate = UnsignedSafeDecrease<DWORD>(m_dwNextUpdate, dwTickDiff)
    if m_dwNextUpdate > 0:
        return

    curTime = app.GetTime()

    if m_matchStateInfo.eState == eDBO_DOJO_STATUS_START:
        UpdatePoints()

    if m_matchStateInfo.tmNextStepTime > curTime:
        return

    #printf("eState %u, tmNextStepTime %I64u, m_dwNextUpdate %u, curTime %I64u \n", m_matchStateInfo.eState, m_matchStateInfo.tmNextStepTime, m_dwNextUpdate, curTime);

    match m_matchStateInfo.eState:
        case eDBO_DOJO_STATUS_NORMAL:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_NORMAL")
            m_matchStateInfo.eState = eDBO_DOJO_STATUS_RECEIVE

            tmReceive = GetPhaseDuration(sDOJO_TBLDAT.byReceiveDuration, 1800)  # time to receive war requests

            m_dwNextUpdate = tmReceive * 1000
            m_matchStateInfo.tmNextStepTime = curTime + tmReceive

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
            res.byState = m_matchStateInfo.eState
            res.dojoTblidx = m_brief.dojoTblidx
            res.tmNextStepTime = m_matchStateInfo.tmNextStepTime
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            app.SendTo(app.GetChatServerSession(), packet)
        break
        case eDBO_DOJO_STATUS_RECEIVE:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_RECEIVE")

            #this is only called if no dojo war has been accepted or requested (2h time run out)

            m_matchStateInfo.eState = eDBO_DOJO_STATUS_NORMAL

            EndWar()

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_RESET))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_RESET
            res.byState = eDBO_DOJO_STATUS_NORMAL
            res.dojoTblidx = m_brief.dojoTblidx
            res.tmNextStepTime = 0
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_RESET))
            app.SendTo(app.GetChatServerSession(), packet)
        break
        case eDBO_DOJO_STATUS_REJECT_END:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_REJECT_END")
        break
        case eDBO_DOJO_STATUS_STANDBY:  #prepare war 30 minutes
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_STANDBY")
            m_matchStateInfo.eState = eDBO_DOJO_STATUS_READY

            m_matchStateInfo.tmNextStepTime = curTime + GetPhaseDuration(sDOJO_TBLDAT.byReadyDuration, 180)  # time to enter the dojo before the battle

            #this is called when preparation timer end
            if GetAttGuildID() != INVALID_GUILDID:
                pDojoTbl = g_pTableContainer.GetDojoTable().FindData(GetDojoTblidx())
                pTWorld = g_pTableContainer.GetWorldTable().FindData(pDojoTbl.zoneTblidx)

                m_pWorld = app.GetGameMain().GetWorldManager().FindWorld(pTWorld.tblidx)

                #teleport all players out which are inside
                TeleportAllOut()

                #spawn seals
                SpawnSeals()

                CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
                res = packet.GetPacketData()
                res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
                res.byState = m_matchStateInfo.eState
                res.dojoTblidx = m_brief.dojoTblidx
                res.tmNextStepTime = m_matchStateInfo.tmNextStepTime
                packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
                app.SendTo(app.GetChatServerSession(), packet)

                CNtlVector vDst(pTWorld.vStart1Loc)
                vDst.x = -64.
                vDst.y = 84.100
                vDst.z = -43.7

                CNtlPacket packet2(len(sGT_DOJO_SEND_TELEPORT_PROPOSAL))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GT_DOJO_SEND_TELEPORT_PROPOSAL
                res2.attGuildId = m_attGuildId
                res2.byTeleportType = TELEPORT_TYPE_DOJO
                res2.defGuildId = GetGuildID()
                res2.destWorldId = pTWorld.tblidx
                res2.destWorldTblidx = pTWorld.tblidx
                res2.vDestAttLoc = vDst
                res2.vDestDefLoc = pTWorld.vStart2Loc
                res2.wWaitTime = 3600
                packet2.SetPacketLen(len(sGT_DOJO_SEND_TELEPORT_PROPOSAL))
                app.SendTo(app.GetChatServerSession(), packet2)
        break
        case eDBO_DOJO_STATUS_INITIAL:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_INITIAL")
        break
        case eDBO_DOJO_STATUS_READY:  #start battle
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_READY")
            m_matchStateInfo.eState = eDBO_DOJO_STATUS_START
            m_matchStateInfo.tmNextStepTime = curTime + GetPhaseDuration(sDOJO_TBLDAT.byBattleDuration, 3600)  # battle time

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
            res.byState = m_matchStateInfo.eState
            res.dojoTblidx = m_brief.dojoTblidx
            res.tmNextStepTime = m_matchStateInfo.tmNextStepTime
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            app.SendTo(app.GetChatServerSession(), packet)
        break
        case eDBO_DOJO_STATUS_START:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_START")
            m_matchStateInfo.eState = eDBO_DOJO_STATUS_END
            m_matchStateInfo.tmNextStepTime = curTime + 60

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
            res.byState = m_matchStateInfo.eState
            res.dojoTblidx = m_brief.dojoTblidx
            res.tmNextStepTime = m_matchStateInfo.tmNextStepTime
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            app.SendTo(app.GetChatServerSession(), packet)

            #check score and decide winner. If attacker has more points than defender, than attacker receive dojo
            DecideWinner(True)
        break
        case eDBO_DOJO_STATUS_END:
            ERR_LOG(LOG_GENERAL, "eDBO_DOJO_STATUS_END")
            m_dwNextUpdate = INVALID_DWORD

            m_matchStateInfo.eState = eDBO_DOJO_STATUS_NORMAL

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
            res.byState = m_matchStateInfo.eState
            res.dojoTblidx = m_brief.dojoTblidx
            res.tmNextStepTime = 0
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
            app.SendTo(app.GetChatServerSession(), packet)

            #teleport all out
            TeleportAllOut()
        break


def SetState(self, byState, tmNextStepTime) -> None:
    app = g_pApp

    m_matchStateInfo.eState = byState
    m_matchStateInfo.tmNextStepTime = tmNextStepTime
    m_dwNextUpdate = 0  #set to 0 to avoid lock

    if m_matchStateInfo.eState == eDBO_DOJO_STATUS_NORMAL:
        EndWar()

    elif app.IsDojoChannel() and m_matchStateInfo.eState == eDBO_DOJO_STATUS_START:  #only do the following when its dojo server
        #send info
        SendWarPointNfy()

def SetUserCount(self, byDefCount, byAttCount) -> None:
    m_warPoint.byDefCount = byDefCount
    m_warPoint.byAttCount = byAttCount

def CanEnterDojo(self, guildId) -> "bool":
    #printf("CanEnterDojo: DefCount %u, AttCount %u \n", m_warPoint.byDefCount, m_warPoint.byAttCount);
    if GetGuildID() == guildId:
        if m_warPoint.byDefCount < DBO_DOJO_SCRAMBLE_MAX_MEMBER:
            m_warPoint += 1.byDefCount  #increase here just for a little bit security
            return True
    elif GetAttGuildID() == guildId:
        if m_warPoint.byAttCount < DBO_DOJO_SCRAMBLE_MAX_MEMBER:
            m_warPoint += 1.byAttCount  #increase here just for a little bit security
            return True

    return False

def UpdateSeal(self, wchName, guildId, sealIdx, rbyMainState) -> "bool":
    bUpdate = False

    if rbyMainState == TOBJECT_STATE_TYPE_C_NO_TEAM:
        bUpdate = True
    elif rbyMainState == TOBJECT_STATE_TYPE_C_ATTACK_TEAM:
        if m_brief.guildId == guildId:
            bUpdate = True
    elif rbyMainState == TOBJECT_STATE_TYPE_C_DEFENCE_TEAM:
        if m_attGuildId == guildId:
            bUpdate = True

    if bUpdate:
        app = g_pApp

        pDojoTbl = GetDojoTbldat()
        dwCapturePoint = pDojoTbl ? pDojoTbl.dwBattlePointGet : 2  # points for taking the seal

        if m_brief.guildId == guildId:
            if rbyMainState == TOBJECT_STATE_TYPE_C_ATTACK_TEAM:
                m_warPoint.byAttSealCount -= 1

            rbyMainState = TOBJECT_STATE_TYPE_C_DEFENCE_TEAM

            m_warPoint.byDefSealCount += 1
            m_warPoint.dwDefPoint += dwCapturePoint
        else:
            if rbyMainState == TOBJECT_STATE_TYPE_C_DEFENCE_TEAM:
                m_warPoint.byDefSealCount -= 1

            rbyMainState = TOBJECT_STATE_TYPE_C_ATTACK_TEAM

            m_warPoint.byAttSealCount += 1
            m_warPoint.dwAttPoint += dwCapturePoint

        CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY
        res.dojoTblidx = m_brief.dojoTblidx
        res.guildId = guildId
        res.objectTblidx = sealIdx
        packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY))
        app.SendTo(app.GetChatServerSession(), packet)

        CNtlPacket packet2(len(sGU_DOJO_SCRAMBLE_SHIFT_SEAL_STATE_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_DOJO_SCRAMBLE_SHIFT_SEAL_STATE_NFY
        res2.dojoTblidx = GetDojoTblidx()
        res2.objectTblidx = sealIdx
        res2.guildId = guildId
        NTL_SAFE_WCSCPY(res2.wszName, wchName)
        packet2.SetPacketLen(len(sGU_DOJO_SCRAMBLE_SHIFT_SEAL_STATE_NFY))
        m_pWorld.Broadcast(packet2)

        SendWarPointNfy()

    return bUpdate

def SendSealState(self, hSession) -> None:
    for d in :vector<CTriggerObject*>.iterator it = m_setSeals.begin(); it != m_setSeals.end(); it += 1:
        pObj = *it
        if pObj:
            CNtlPacket packet(len(sGU_DOJO_SEAL_CURRENT_STATE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_DOJO_SEAL_CURRENT_STATE_NFY
            res.sealObjectTblidx = pObj.GetTblidx()
            res.byState = pObj.GetMainState()
            pObj.GetCurLoc().CopyTo(res.vLoc)
            packet.SetPacketLen(len(sGU_DOJO_SEAL_CURRENT_STATE_NFY))
            g_pApp.Send(hSession, packet)

def SendSealUnderAttack(self, hSeal, attackerGuildId) -> None:
    for d in :vector<CTriggerObject*>.iterator it = m_setSeals.begin(); it != m_setSeals.end(); it += 1:
        pObj = *it
        if pObj and pObj.GetID() == hSeal:
            if pObj.GetMainState() == TOBJECT_STATE_TYPE_C_NO_TEAM:
                return

            # only the team owning the seal is warned, and only when the other team is taking it
            ownerGuildId = (pObj.GetMainState() == TOBJECT_STATE_TYPE_C_ATTACK_TEAM) ? m_attGuildId : GetGuildID()
            if attackerGuildId == ownerGuildId:
                return

            nObjCount = m_pWorld.GetObjectList().GetObjCount(OBJTYPE_PC)
            pPlayer = m_pWorld.GetObjectList().GetFirst(OBJTYPE_PC)

            for i in range(0, nObjCount and pPlayer):
                if pPlayer.GetGuildID() != ownerGuildId:
                    pPlayer = m_pWorld.GetObjectList().GetNext(pPlayer.GetWorldObjectLinker())
                    continue

                CNtlPacket packet(len(sGU_DOJO_SEAL_ATTACK_BEGIN_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_DOJO_SEAL_ATTACK_BEGIN_NFY
                res.sealObjectTblidx = pObj.GetTblidx()
                res.bIsBeingStolen = True
                pObj.GetCurLoc().CopyTo(res.vLoc)
                packet.SetPacketLen(len(sGU_DOJO_SEAL_ATTACK_BEGIN_NFY))
                pPlayer.SendPacket(packet)

                pPlayer = m_pWorld.GetObjectList().GetNext(pPlayer.GetWorldObjectLinker())

            return

def SendStopSealUnderAttack(self, hSeal) -> None:
    for d in :vector<CTriggerObject*>.iterator it = m_setSeals.begin(); it != m_setSeals.end(); it += 1:
        pObj = *it
        if pObj and pObj.GetID() == hSeal:
            if pObj.GetMainState() == TOBJECT_STATE_TYPE_C_NO_TEAM:
                return

            CNtlPacket packet(len(sGU_DOJO_SEAL_ATTACK_END_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_DOJO_SEAL_ATTACK_END_NFY
            res.sealObjectTblidx = pObj.GetTblidx()
            packet.SetPacketLen(len(sGU_DOJO_SEAL_ATTACK_END_NFY))
            m_pWorld.Broadcast(packet)

            return

def SpawnSeals(self) -> None:
    app = g_pApp

    pObj = g_pTableContainer.GetObjectTable(m_pWorld.GetIdx())
    for e in :TABLEIT itObjSpawn = pObj.Begin(); itObjSpawn != pObj.End(); itObjSpawn += 1:
        pObjTblData = itObjSpawn.second

        pObj = m_pWorld.FindStaticObject(MakeTriggerObjectHandle(m_pWorld.GetTiggerObjectOffset(), pObjTblData.dwSequence))
        if pObj and pObj.GetTblidx() >= 5 and pObj.GetTblidx() <= 9:
            #main state = decides who own the seal. eTOBJECT_STATE_TYPE_C. 0 = none, 1 = attacker, 2 = defender

            pObj.UpdateToObjectState(TOBJECT_STATE_TYPE_C_NO_TEAM, TOBJECT_SUBSTATE_FLAG_SHOW, GetTickCount())

            CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY
            res.dojoTblidx = m_brief.dojoTblidx
            res.guildId = INVALID_GUILDID
            res.objectTblidx = pObjTblData.tblidx
            packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_SHIEFT_SEAL_STATE_NFY))
            app.SendTo(app.GetChatServerSession(), packet)

            m_setSeals.push_back(pObj)

def DespawnSeals(self) -> None:
    for d in :vector<CTriggerObject*>.iterator it = m_setSeals.begin(); it != m_setSeals.end(); it += 1:
        pObj = *it
        if pObj:
            pObj.UpdateToObjectState(TOBJECT_STATE_TYPE_C_NO_TEAM, 0, GetTickCount())

    m_setSeals.clear()

def SendWarPointNfy(self) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_POINT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GT_DOJO_SCRAMBLE_POINT_NFY
    res.sData = m_warPoint
    packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_POINT_NFY))
    app.SendTo(app.GetChatServerSession(), packet)

def UpdatePoints(self) -> None:
    app = g_pApp

    pDojoTbl = GetDojoTbldat()

    # retail rules from the dojo table: every charge tick each owned seal adds charge,
    # a full charge bar converts into battle points, first team to the point goal wins
    dwChargeTime = (pDojoTbl and pDojoTbl.dwChargeTime > 0) ? pDojoTbl.dwChargeTime : 1
    dwChargePerSeal = pDojoTbl ? pDojoTbl.dwChageTimePoint : 2
    dwChargeGoal = (pDojoTbl and pDojoTbl.dwChargePointGoal > 0) ? pDojoTbl.dwChargePointGoal : 300
    dwPointPerCharge = pDojoTbl ? pDojoTbl.dwBattlePointCharge : 8
    dwPointGoal = (pDojoTbl and pDojoTbl.dwBattlePointGoal > 0) ? pDojoTbl.dwBattlePointGoal : 500

    m_dwNextUpdate = dwChargeTime * 1000

    m_warPoint.dwDefCharge += m_warPoint.byDefSealCount * dwChargePerSeal
    while m_warPoint.dwDefCharge >= dwChargeGoal:
        m_warPoint.dwDefPoint += dwPointPerCharge
        m_warPoint.dwDefCharge -= dwChargeGoal

    m_warPoint.dwAttCharge += m_warPoint.byAttSealCount * dwChargePerSeal
    while m_warPoint.dwAttCharge >= dwChargeGoal:
        m_warPoint.dwAttPoint += dwPointPerCharge
        m_warPoint.dwAttCharge -= dwChargeGoal

    #send point nfy to chat server
    SendWarPointNfy()

    #check if someone won
    if m_warPoint.dwDefPoint >= dwPointGoal or m_warPoint.dwAttPoint >= dwPointGoal:
        app = g_pApp

        m_matchStateInfo.eState = eDBO_DOJO_STATUS_END
        m_matchStateInfo.tmNextStepTime = app.GetTime() + 180  # 180 sekunden = 3 minutes

        CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
        res = packet.GetPacketData()
        res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
        res.byState = m_matchStateInfo.eState
        res.dojoTblidx = m_brief.dojoTblidx
        res.tmNextStepTime = m_matchStateInfo.tmNextStepTime
        packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
        app.SendTo(app.GetChatServerSession(), packet)

        DecideWinner(False)

def DecideWinner(self, bTime) -> None:
    #check score and decide winner. If attacker has more points than defender, than attacker receive dojo
    app = g_pApp

    CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_REWARD_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GT_DOJO_SCRAMBLE_REWARD_REQ
    res.dojoTblidx = m_brief.dojoTblidx
    res.dwAddGuildReputation = 10000
    res.guildId = m_brief.guildId

    if m_warPoint.dwAttPoint > m_warPoint.dwDefPoint:
        res.guildId = GetAttGuildID()

    res.sItem.Init()

    packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_REWARD_REQ))
    app.SendTo(app.GetChatServerSession(), packet)


    # despawn seals
    DespawnSeals()

def TeleportAllOut(self) -> None:
    pTWorld = g_pTableContainer.GetWorldTable().FindData(m_pWorld.GetIdx())

    CNtlVector vDst(pTWorld.outWorldLoc)

    n = 0
    nObjCount = m_pWorld.GetObjectList().GetObjCount(OBJTYPE_PC)
    pExistObject = m_pWorld.GetObjectList().GetFirst(OBJTYPE_PC)

    for i in range(0, nObjCount):  #use for instead of "while" to avoid endless loop ;)
        if pExistObject:
            vDst.x = vDst.x + (rand() % 10)

            pExistObject.TeleportAnotherServer(vDst, pTWorld.outWorldDir, pTWorld.outWorldTblidx, pTWorld.outWorldTblidx, TELEPORT_TYPE_DOJO, pExistObject.GetPrevChannelID(), 0, False)

        if n += 1 >= MAX_PC:
            ERR_LOG(LOG_GENERAL, "ERROR !! ENDLESS LOOP.")
            break

        pExistObject = m_pWorld.GetObjectList().GetNext(pExistObject.GetWorldObjectLinker())

def EndWar(self) -> None:
    app = g_pApp

    m_dwNextUpdate = 0
    m_matchStateInfo.tmNextStepTime = app.GetTime() + (3600 * 24)  #block dojo war for next 24h
    memset(m_warPoint, None, len(m_warPoint))
    m_warPoint.dojoTblidx = GetDojoTblidx()
    m_attGuildId = INVALID_GUILDID
    m_bGmWar = False

    g_pDojoWarManager.RemoveDojo(GetDojoTblidx())

def GetDojoTbldat(self) -> "sDOJO_TBLDAT":
    return g_pTableContainer.GetDojoTable().FindData(GetDojoTblidx())

# phase length from the dojo table (minutes), or the fallback (seconds) when the table has none
def GetPhaseDuration(self, pDurationMinutes, tmFallback) -> "DOJOTIME":
    pDojoTbl = GetDojoTbldat()
    if pDojoTbl == None or pDojoTbl.*pDurationMinutes == 0:
        return tmFallback

    return (pDojoTbl.*pDurationMinutes) * 60

# end the current step on the next tick, also outside of the weekly schedule
def SkipCurrentStep(self) -> None:
    m_bGmWar = True
    m_matchStateInfo.tmNextStepTime = 0
    m_dwNextUpdate = 0

def SendStateChange(self, byState, tmNextStepTime) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
    res = packet.GetPacketData()
    res.wOpCode = GT_DOJO_SCRAMBLE_STATE_CHANGE
    res.byState = byState
    res.dojoTblidx = m_brief.dojoTblidx
    res.tmNextStepTime = tmNextStepTime
    packet.SetPacketLen(len(sGT_DOJO_SCRAMBLE_STATE_CHANGE))
    app.SendTo(app.GetChatServerSession(), packet)

# open the dojo for challenges right now, ignoring the weekly schedule
def GmStart(self) -> None:
    if m_matchStateInfo.eState == eDBO_DOJO_STATUS_NORMAL:
        SkipCurrentStep()

# skip the timer of the current war step
def GmNext(self) -> None:
    match m_matchStateInfo.eState:
        case eDBO_DOJO_STATUS_STANDBY:
            case eDBO_DOJO_STATUS_READY:
                case eDBO_DOJO_STATUS_START:
                    case eDBO_DOJO_STATUS_END:
                        SkipCurrentStep()
        break

        case _:
            break

# end the event for this dojo: close the challenge period, decide a running battle by score
# and cancel a war that did not reach the battle yet
def GmStop(self) -> None:
    app = g_pApp

    match m_matchStateInfo.eState:
        # the tick closes the challenge period, or ends the battle and sends everyone out
        case eDBO_DOJO_STATUS_RECEIVE:
            case eDBO_DOJO_STATUS_START:
                case eDBO_DOJO_STATUS_END:
                    SkipCurrentStep()
        break

        case eDBO_DOJO_STATUS_STANDBY:
            case eDBO_DOJO_STATUS_READY:
                if m_pWorld:
                    DespawnSeals()
                    TeleportAllOut()

                m_matchStateInfo.eState = eDBO_DOJO_STATUS_NORMAL

                # END releases the guilds war request, NORMAL resets the dojo on every server
                SendStateChange(eDBO_DOJO_STATUS_END, app.GetTime())
                SendStateChange(eDBO_DOJO_STATUS_NORMAL, 0)

                EndWar()
        break

        case _:
            break



def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_dwNextUpdateTick = 0

def UpdateDojoMark(self, guildId, mark) -> None:
    it = m_map_Dojo.find(guildId)
    if it != m_map_Dojo.end():
        pDojo = it.second
        pDojo.SetDojoMark(mark)

        CNtlPacket packet(len(sGU_DOJO_MARK_CHANGED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_DOJO_MARK_CHANGED_NFY
        res.dojoTblidx = pDojo.GetDojoTblidx()
        res.guildId = guildId
        memcpy(res.sMark, mark, len(sDBO_GUILD_MARK))
        packet.SetPacketLen(len(sGU_DOJO_MARK_CHANGED_NFY))
        g_pObjectManager.SendPacketToAll(packet)

def GetDojo(self, guildId) -> "CDojo":
    it = m_map_Dojo.find(guildId)
    if it != m_map_Dojo.end():
        return it.second

    return None

def GetDojoWithTblidx(self, dojoTblidx) -> "CDojo":
    for d in :map<GUILDID, CDojo*>.const_iterator it = GetDojoSetBegin(); it != GetDojoSetEnd(); it += 1:
        pDojo = it.second
        if pDojo and pDojo.GetDojoTblidx() == dojoTblidx:
            return pDojo

    return None

def GetDojoBrief(self, guildId) -> "sDBO_DOJO_BRIEF":
    it = m_map_Dojo.find(guildId)
    if it != m_map_Dojo.end():
        return &it.second.GetDojoBrief()

    return None

def AddDojo(self, dojoData, pMark) -> None:
    if m_map_Dojo.find(dojoData.guildId) == m_map_Dojo.end():
        pDojo = CDojo(dojoData, pMark)

        m_map_Dojo.insert(std.make_pair(dojoData.guildId, pDojo))

        CNtlPacket packet(len(sGU_DOJO_MARK_CHANGED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_DOJO_MARK_CHANGED_NFY
        res.dojoTblidx = dojoData.dojoTblidx
        res.guildId = dojoData.guildId
        memcpy(res.sMark, pMark, len(sDBO_GUILD_MARK))
        packet.SetPacketLen(len(sGU_DOJO_MARK_CHANGED_NFY))
        g_pObjectManager.SendPacketToAll(packet)

def DelDojo(self, guildid) -> None:
    #
    # TODO: Is it required to send sGU_DOJO_MARK_CHANGED_NFY ?

    it = m_map_Dojo.find(guildid)
    if it != m_map_Dojo.end():
        pDojo = it.second

        CNtlPacket packet(len(sGU_DOJO_MARK_CHANGED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_DOJO_MARK_CHANGED_NFY
        res.dojoTblidx = pDojo.GetDojoTblidx()
        res.guildId = INVALID_GUILDID
        memset(res.sMark, INVALID_BYTE, len(sDBO_GUILD_MARK))
        packet.SetPacketLen(len(sGU_DOJO_MARK_CHANGED_NFY))
        g_pObjectManager.SendPacketToAll(packet)

        m_map_Dojo.erase(it)
        del pDojo

def FillDojoData(self, pBrief, rCount) -> None:
    for d in :map<GUILDID, CDojo*>.const_iterator it = GetDojoSetBegin(); it != GetDojoSetEnd(); it += 1:
        pDojo = it.second
        if pDojo:
            memcpy(pBrief[rCount += 1], pDojo.GetDojoBrief(), len(sDBO_DOJO_BRIEF))

def RemoveDojo(self, guildId) -> None:
    m_map_Dojo.erase(guildId)

def AddDojo(self, guildId, pDojo) -> None:
    m_map_Dojo.insert(std.make_pair(guildId, pDojo))


def TickProcess(self, dwTickDiff) -> None:
    app = g_pApp

    if dwTickDiff < m_dwNextUpdateTick:
        return

    curTime = app.GetTime()

    timeStruct = []
    localtime_s(timeStruct, curTime)

    bWarTime = timeStruct.tm_wday == 0 and (timeStruct.tm_hour >= 16 and timeStruct.tm_hour <= 20)  #check if its sunday

    for d in :map<GUILDID, CDojo*>.const_iterator it = GetDojoSetBegin(); it != GetDojoSetEnd(); it += 1:
        pDojo = it.second
        if pDojo and (bWarTime or pDojo.IsGmWar()):
            pDojo.TickProcess(dwTickDiff)

def OnGmCommand(self, byCommand, dojoTblidx) -> None:
    for d in :map<GUILDID, CDojo*>.const_iterator it = GetDojoSetBegin(); it != GetDojoSetEnd(); it += 1:
        pDojo = it.second
        if pDojo == None or (dojoTblidx != INVALID_TBLIDX and pDojo.GetDojoTblidx() != dojoTblidx):
            continue

        match byCommand:
            case eDBO_DOJO_COMMAND_TYPE_START:
                pDojo.GmStart()
                break
            case eDBO_DOJO_COMMAND_TYPE_NEXT:
                pDojo.GmNext()
                break
            case eDBO_DOJO_COMMAND_TYPE_CLEAR:
                pDojo.GmStop()
                break
            case _:
                break
