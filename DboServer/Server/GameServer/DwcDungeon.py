# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DwcDungeon.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DwcDungeon.cpp` (380 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DungeonManager.h_..include_DwcDungeon import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ServerConfigTable import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)


def __init__(self, dwID, pTbldat, hNpc):
    m_dwID(dwID), m_pTbldat(pTbldat), m_hNpc(hNpc)
    m_pWorld = None
    m_pScript = None
    m_byState = DWC_DUNGEON_STATE_PROPOSAL
    m_dwWaitTime = 0
    m_bLeaving = False


def __del__(self):
    Destroy()


def Create(self, rMembers, bProposal) -> "bool":
    if rMembers.empty():
        return False

    if bProposal == False:
        for d in :vector<CPlayer*>.const_iterator it = rMembers.begin(); it != rMembers.end(); it += 1:
            AddMember(*it, True)

        # a failed start already told the members and ends the dungeon on the next tick
        StartDirection(False)
        return True

    pConfig = g_pTableContainer.GetServerConfigTable().GetServerConfigData()

    dwProposalWaitTime = pConfig.sDWCData.dwEnterProposalWaitTime
    if dwProposalWaitTime == INVALID_DWORD or dwProposalWaitTime == 0:
        dwProposalWaitTime = 30

    for d in :vector<CPlayer*>.const_iterator it = rMembers.begin(); it != rMembers.end(); it += 1:
        pMember = *it

        AddMember(pMember, False)

        CNtlPacket packet(len(sGU_DWC_ENTER_PROPOSAL_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_DWC_ENTER_PROPOSAL_NFY
        res.dwcTblidx = m_pTbldat.tblidx
        res.byDWCLimitCount = pMember.GetDwcRemainCount()
        res.dwWaitTime = dwProposalWaitTime
        packet.SetPacketLen(len(sGU_DWC_ENTER_PROPOSAL_NFY))
        pMember.SendPacket(packet)

    m_byState = DWC_DUNGEON_STATE_PROPOSAL
    m_dwWaitTime = dwProposalWaitTime * 1000

    return True


def Destroy(self) -> None:
    for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end(); it += 1:
        pMember = g_pObjectManager.GetPC(it.first)
        if pMember and pMember.GetDWC() == self:
            pMember.SetDWC(None)

    m_mapMembers.clear()

    if m_pWorld:
        app = g_pApp

        app.GetGameMain().GetWorldManager().DestroyWorld(m_pWorld)
        m_pWorld = None
        m_pScript = None


def TickProcess(self, dwTickDiff) -> "bool":
    match m_byState:
        case DWC_DUNGEON_STATE_PROPOSAL:
            m_dwWaitTime = UnsignedSafeDecrease<DWORD>(m_dwWaitTime, dwTickDiff)
            if m_dwWaitTime == 0:
                Cancel(GAME_COMMON_EXIST_USER_WHO_DO_NOT_AGREE)
        break

        case DWC_DUNGEON_STATE_DIRECTION:
            m_dwWaitTime = UnsignedSafeDecrease<DWORD>(m_dwWaitTime, dwTickDiff)
            if m_dwWaitTime == 0:
                EnterWorld()
        break

        case DWC_DUNGEON_STATE_FAIL:
            m_dwWaitTime = UnsignedSafeDecrease<DWORD>(m_dwWaitTime, dwTickDiff)
            if m_dwWaitTime == 0:
                Leave()
        break

        case _:
            break

    return m_byState == DWC_DUNGEON_STATE_END


def Confirm(self, pPlayer, bEnter) -> None:
    wResultCode = GAME_SUCCESS

    dict.iterator it = m_mapMembers.find(pPlayer.GetID())
    if it == m_mapMembers.end() or m_byState != DWC_DUNGEON_STATE_PROPOSAL:
        wResultCode = DWC_FAIL

    CNtlPacket packet(len(sGU_DWC_ENTER_CONFIRM_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_ENTER_CONFIRM_RES
    res.wResultCode = wResultCode
    res.bEnter = bEnter
    packet.SetPacketLen(len(sGU_DWC_ENTER_CONFIRM_RES))
    pPlayer.SendPacket(packet)

    if wResultCode != GAME_SUCCESS:
        return

    if bEnter == False:
        Cancel(GAME_COMMON_EXIST_USER_WHO_DO_NOT_AGREE)
        return

    it.second.bAccepted = True

    for it in range(m_mapMembers.begin(), m_mapMembers.end()):
        if it.second.bAccepted == False:
            return

    # retail: the party waits the config enter direction time (9 seconds) while the clients play the
    # statue next to the npc (GU_DWC_ENTER_DIRECTION_NFY), then goes in
    StartDirection(True)


def AddMember(self, pMember, bAccepted) -> None:
    sMember: "sMEMBER" = None
    sMember.charId = pMember.GetCharID()
    sMember.bAccepted = bAccepted
    sMember.bInside = False
    sMember.returnWorldId = pMember.GetWorldID()
    sMember.vReturnLoc = pMember.GetCurLoc()
    sMember.vReturnDir = pMember.GetCurDir()

    m_mapMembers.insert(

    pMember.SetDWC(self)


def Cancel(self, wResultCode) -> None:
    CNtlPacket packet(len(sGU_DWC_ENTER_CANCELED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_ENTER_CANCELED_NFY
    res.wResultCode = wResultCode
    packet.SetPacketLen(len(sGU_DWC_ENTER_CANCELED_NFY))

    for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end(); it += 1:
        pMember = g_pObjectManager.GetPC(it.first)
        if pMember and pMember.GetDWC() == self:
            pMember.SendPacket(packet)
            pMember.SetDWC(None)

    m_mapMembers.clear()

    m_byState = DWC_DUNGEON_STATE_END


def StartDirection(self, bDirection) -> None:
    pWorldTbldat = g_pTableContainer.GetWorldTable().FindData(m_pTbldat.worldTblidx)
    if pWorldTbldat == None:
        ERR_LOG(LOG_GENERAL, "DWC %u: world %u not found", m_pTbldat.tblidx, m_pTbldat.worldTblidx)
        Cancel(DWC_FAIL)
        return

    app = g_pApp

    m_pWorld = app.GetGameMain().GetWorldManager().CreateWorld(pWorldTbldat)
    if m_pWorld == None:
        Cancel(GAME_WORLD_CAN_NOT_CREATE_DYNAMIC_WORLD)
        return

    m_pScript = m_pWorld.GetScript(pWorldTbldat.wpsLinkIndex)
    if m_pScript == None:
        ERR_LOG(LOG_SCRIPT, "DWC %u: could not create wps script %u for world %u", m_pTbldat.tblidx, pWorldTbldat.wpsLinkIndex, pWorldTbldat.tblidx)
        Cancel(DWC_FAIL)
        return

    pConfig = g_pTableContainer.GetServerConfigTable().GetServerConfigData()

    # the members wait the enter direction time standing, a quest entry goes in at once. The config direction
    # (10004, SIT_DOWN) is not played on them: it only sat them down and stood them up again
    dwDirectionTime = pConfig.sDWCData.dwEnterDirectionPlayTime
    if dwDirectionTime == INVALID_DWORD:
        dwDirectionTime = 0

    CNtlPacket packet(len(sGU_DWC_ENTER_DIRECTION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_DWC_ENTER_DIRECTION_NFY
    res.hNpc = m_hNpc
    res.dwcTblidx = m_pTbldat.tblidx
    packet.SetPacketLen(len(sGU_DWC_ENTER_DIRECTION_NFY))

    for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end(); it += 1:
        pMember = g_pObjectManager.GetPC(it.first)
        if pMember == None or pMember.IsInitialized() == False:
            continue

        pMember.AddDwcEnterCount()
        pMember.SendPacket(packet)

    m_byState = DWC_DUNGEON_STATE_DIRECTION
    m_dwWaitTime = bDirection ? dwDirectionTime * 1000 : 0


def EnterWorld(self) -> None:
    for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end();:
        pMember = g_pObjectManager.GetPC(it.first)
        if pMember == None or pMember.IsInitialized() == False or pMember.GetDWC() != self:
            it = m_mapMembers.erase(it)
            continue

        # a stuck or completed system quest of an earlier run would keep the scripts of this run from going on
        pMember.GetQuests().ResetQuestRange(DWC_SYSTEM_QUEST_MIN, DWC_SYSTEM_QUEST_MAX)

        m_pScript.AddPlayer(pMember.GetID())
        pMember.AddScript(m_pScript)

        pMember.StartTeleport(m_pWorld.GetTbldat().vStart1Loc, m_pWorld.GetTbldat().vStart1Dir, m_pWorld.GetID(), TELEPORT_TYPE_DWC)

        it.second.bInside = True
        it += 1

    if m_mapMembers.size() == 0:
        m_byState = DWC_DUNGEON_STATE_END
        return

    m_byState = DWC_DUNGEON_STATE_PLAY

    m_pScript.Start()


def Fail(self) -> None:
    if m_byState != DWC_DUNGEON_STATE_PLAY:
        return

    pConfig = g_pTableContainer.GetServerConfigTable().GetServerConfigData()

    dwFailWaitTime = pConfig.sDWCData.dwFailStateWaitTime
    if dwFailWaitTime == INVALID_DWORD:
        dwFailWaitTime = 10

    if pConfig.sDWCData.failFlashTblidx != INVALID_TBLIDX:
        for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end(); it += 1:
            pMember = g_pObjectManager.GetPC(it.first)
            if pMember and it.second.bInside:
                pMember.SendDirectionFlash(pConfig.sDWCData.failFlashTblidx)

    m_byState = DWC_DUNGEON_STATE_FAIL
    m_dwWaitTime = dwFailWaitTime * 1000


def Leave(self) -> None:
    if m_bLeaving:
        return

    m_bLeaving = True

    if m_byState == DWC_DUNGEON_STATE_FAIL:
        m_byState = DWC_DUNGEON_STATE_PLAY

    for d in :map<HOBJECT, sMEMBER>.iterator it = m_mapMembers.begin(); it != m_mapMembers.end(); it += 1:
        pMember = g_pObjectManager.GetPC(it.first)
        if pMember and it.second.bInside and pMember.GetWorldID() == m_pWorld.GetID():
            pMember.StartTeleport(it.second.vReturnLoc, it.second.vReturnDir, it.second.returnWorldId, TELEPORT_TYPE_DWC)


def LeaveDungeon(self, pPlayer) -> None:
    dict.iterator it = m_mapMembers.find(pPlayer.GetID())
    if it == m_mapMembers.end():
        return

    if m_byState == DWC_DUNGEON_STATE_PROPOSAL:  # somebody gave up before everybody accepted
        Cancel(GAME_COMMON_EXIST_USER_WHO_DO_NOT_AGREE)
        return

    m_mapMembers.erase(it)
    pPlayer.SetDWC(None)

    if m_mapMembers.size() == 0:
        m_byState = DWC_DUNGEON_STATE_END


def GetReturnLocation(self, hPlayer, rWorldId, rLoc, rDir) -> "bool":
    dict.iterator it = m_mapMembers.find(hPlayer)
    if it == m_mapMembers.end():
        return False

    rWorldId = it.second.returnWorldId
    rLoc = it.second.vReturnLoc
    rDir = it.second.vReturnDir

    return True
