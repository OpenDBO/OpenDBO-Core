# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/DungeonManager.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/DungeonManager.cpp` (373 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from TimeQuest import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from TimeLeapDungeon import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from WorldPlayScriptManager import *  # noqa: F403 (it is fine)
from WorldPlayTable import *  # noqa: F403 (it is fine)


def __init__(self):
    m_dwLastDwcDungeonID = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this



def TickProcess(self, dwTickDiff) -> None:
    for d in :map<PARTYID, CTimeQuest*>.iterator it = m_mapTimeQuest.begin(); it != m_mapTimeQuest.end();:
        pDungeon = it.second

        if pDungeon.TickProcess(dwTickDiff):
            it = m_mapTimeQuest.erase(it)
            SAFE_DELETE(pDungeon)
        else:
            it += 1

    for d in :map<DWORD, CDwcDungeon*>.iterator it = m_mapDwcDungeon.begin(); it != m_mapDwcDungeon.end();:
        pDungeon = it.second

        if pDungeon.TickProcess(dwTickDiff):
            it = m_mapDwcDungeon.erase(it)
            SAFE_DELETE(pDungeon)
        else:
            it += 1




def CreateTimeQuest(self, player, id, byDifficulty, byMode) -> "WORD":
    pTimeQuestTbldat = g_pTableContainer.GetTimeQuestTable().FindData(id)
    if pTimeQuestTbldat == None:
        print("Could not find pTimeQuestTbldat. Tblidx %u\n", id)
        return GAME_TIMEQUEST_ERROR

    partyID = (byMode == TIMEQUEST_MODE_PARTY) ? player.GetPartyID() : 50000 + player.GetCharID()  #party id can never be 12000 or higher

    if FindTimeQuest(partyID):  #check if party already exist
        return GAME_TIMEQUEST_ALREADY_JOINED

    pItem = None

    if byMode == TIMEQUEST_MODE_PARTY:
        pParty = player.GetParty()

        pItem = player.GetPlayerItemContainer().GetItemByIdx(pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].needItemTblidx)

        if pItem == None:
            return GAME_TIMEQUEST_MUST_HAVE_NEED_ITEM
        elif pParty == None:
            return GAME_PARTY_YOU_ARE_NOT_IN_PARTY
        elif player.GetZeni() < pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].dwNeedZenny:
            return GAME_TIMEQUEST_MUST_HAVE_NEED_ZENNY
        elif pParty.GetPartyMemberCount() > pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].byMaxMemberCount:  #check max member count
            return GAME_TIMEQUEST_EXCEED_MAX_MEMBER_COUNT
        elif pParty.GetPartyMemberCount() < pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].byMinMemberCount:  #check min member count
            return GAME_TIMEQUEST_NEED_MORE_MEMBER
        else:
            for i in range(0, pParty.GetPartyMemberCount()):
                pMember = g_pObjectManager.GetPC(pParty.GetMemberInfo(i).hHandle)
                if pMember and pMember.IsInitialized():
                    if pMember.GetLevel() < pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].byMinMemberLevel:  #check min level
                        return GAME_TOO_LOW_MEMBER_LEVEL
                    elif pMember.GetLevel() > pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].byMaxMemberLevel:  #check max level
                        return GAME_TOO_HIGHT_MEMBER_LEVEL

    pTimeQuest = CTimeQuest(partyID, pTimeQuestTbldat, byDifficulty, byMode)

    if pTimeQuest.Create(player):
        m_mapTimeQuest.insert(

        #remove required zeni
        if pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].dwNeedZenny > 0:
            player.UpdateZeni(ZENNY_CHANGE_TYPE_ITEM_BUY, pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].dwNeedZenny, False, True)

        #remove required item
        if pItem and pTimeQuestTbldat.sTimeQuestDataset[byDifficulty].needItemTblidx != INVALID_TBLIDX:
            pItem.SetCount(pItem.GetCount() - 1, False, True)
    else:
        SAFE_DELETE(pTimeQuest)
        return GAME_TIMEQUEST_ERROR

    return GAME_SUCCESS


def FindTimeQuest(self, partyid) -> "CTimeQuest":
    dict.iterator it = m_mapTimeQuest.find(partyid)

    if m_mapTimeQuest.end() == it:
        return None

    return it.second



def CreateTimeLeapDungeon(self, pOwner, dungeonTblidx) -> "CTimeLeapDungeon":
    pDungeon = g_pTableContainer.GetDungeonTable().FindData(dungeonTblidx)
    if pDungeon == None:
        print("Could not find dungeon tblidx %u \n", dungeonTblidx)
        return None

    #TODO: Checks if player has valid loc and can enter dungeon... etc..

    # a leftover instance would stay alive forever once the map entry is overwritten
    if CTimeLeapDungeon* pOld = FindTimeLeapDungeon(pOwner.GetCharID()):
        if pOwner.GetTLQ() == pOld:
            pOwner.SetTLQ(None)

        DestroyTimeLeapDungeon(pOwner.GetCharID(), pOld)

    pTLD = CTimeLeapDungeon(pOwner, pDungeon)

    if pTLD.Create():
        m_mapTimeLeapDungeon.insert(

        return pTLD

    SAFE_DELETE(pTLD)

    return None


def FindTimeLeapDungeon(self, charID) -> "CTimeLeapDungeon":
    dict.iterator it = m_mapTimeLeapDungeon.find(charID)

    if m_mapTimeLeapDungeon.end() == it:
        return None

    return it.second


def DestroyTimeLeapDungeon(self, charID, pDungeon) -> None:
    m_mapTimeLeapDungeon.erase(charID)
    SAFE_DELETE(pDungeon)




def CreateUltimateDungeon(self, pOwner, groupid, byDifficulty) -> "CUltimateDungeon":
    pDungeon = g_pTableContainer.GetDungeonTable().FindDataByGroupIdx(groupid, byDifficulty)
    if pDungeon == None:
        print("Could not find dungeon groupid %u byDifficulty %u\n", groupid, byDifficulty)
        return None

    if pOwner.GetLevel() < pDungeon.byMinLevel or pOwner.GetLevel() > pDungeon.byMaxLevel:
        return None

    if FindUltimateDungeon(pOwner.GetPartyID()) != None:
        return None

    pUD = CUltimateDungeon(pOwner.GetPartyID(), pDungeon)

    if pUD.Create(pOwner):
        m_mapUltimateDungeon.insert(

        return pUD

    SAFE_DELETE(pUD)

    return None


def FindUltimateDungeon(self, partyID) -> "CUltimateDungeon":
    dict.iterator it = m_mapUltimateDungeon.find(partyID)

    if m_mapUltimateDungeon.end() == it:
        return None

    return it.second


def DestroyUltimateDungeon(self, pDungeon) -> None:
    m_mapUltimateDungeon.erase(pDungeon.GetPartyID())
    SAFE_DELETE(pDungeon)

def CreateBattleDungeon(self, pOwner, rwResultcode, byBeginStage) -> "CBattleDungeon":
    if FindBattleDungeon(pOwner.GetPartyID()) != None:
        rwResultcode = GAME_BATTLE_DUNGEON_FAIL
        return None

    pCCBD = CBattleDungeon(pOwner.GetPartyID())

    if pCCBD.Create(pOwner, byBeginStage):
        m_mapBattleDungeon.insert(

        return pCCBD

    SAFE_DELETE(pCCBD)

    return None

def FindBattleDungeon(self, partyID) -> "CBattleDungeon":
    dict.iterator it = m_mapBattleDungeon.find(partyID)

    if m_mapBattleDungeon.end() == it:
        return None

    return it.second

def DestroyBattleDungeon(self, pDungeon) -> None:
    m_mapBattleDungeon.erase(pDungeon.GetPartyID())
    SAFE_DELETE(pDungeon)

def CreateDwcDungeon(self, rMembers, pDwcTbldat, hNpc, bProposal=True*/) -> "CDwcDungeon":
    pDwc = CDwcDungeon(m_dwLastDwcDungeonID += 1, pDwcTbldat, hNpc)

    if pDwc.Create(rMembers, bProposal):
        m_mapDwcDungeon.insert(

        return pDwc

    SAFE_DELETE(pDwc)

    return None

def StartQuestDwc(self, pPlayer, dwcTblidx) -> "WORD":
    pDwcTbldat = g_pTableContainer.GetDwcTable().FindData(dwcTblidx)
    if pDwcTbldat == None or IsDwcPlayable(pDwcTbldat) == False:
        return DWC_FAIL

    # the npc invites the avatar, only the admission conditions are left out
    if pPlayer.GetDWC() or pPlayer.GetTMQ() or pPlayer.GetTLQ() or pPlayer.GetUD() or pPlayer.GetCCBD():
        return GAME_CHAR_IS_WRONG_STATE
    if pPlayer.GetCurWorld() == None or pPlayer.GetCurWorld().GetRuleType() != GAMERULE_NORMAL:
        return GAME_COMMON_CAN_NOT_DO_HERE
    if pPlayer.GetLevel() < pDwcTbldat.byLevel_Min:
        return GAME_TOO_LOW_MEMBER_LEVEL
    if pPlayer.GetLevel() > pDwcTbldat.byLevel_Max:
        return GAME_TOO_HIGHT_MEMBER_LEVEL
    if pPlayer.GetDwcRemainCount() == 0:
        return GAME_COMMON_EXIST_USER_WHO_OVER_LIMIT_COUNT

    list vecMembers
    vecMembers.push_back(pPlayer)

    # the quest sends the avatar in straight away, without the entry question and the enter direction
    if CreateDwcDungeon(vecMembers, pDwcTbldat, INVALID_HOBJECT, False) == None:
        return DWC_FAIL

    return GAME_SUCCESS

def GetDwcUseCount(self, dwcTblidx) -> "WORD":
    pDwcTbldat = g_pTableContainer.GetDwcTable().FindData(dwcTblidx)
    if pDwcTbldat == None:
        return 0

    pWorldTbldat = g_pTableContainer.GetWorldTable().FindData(pDwcTbldat.worldTblidx)
    if pWorldTbldat == None or pWorldTbldat.nCreateCount <= 0:
        return 0

    nRunning = 0
    for d in :map<DWORD, CDwcDungeon*>.iterator it = m_mapDwcDungeon.begin(); it != m_mapDwcDungeon.end(); it += 1:
        if it.second.GetTbldat().tblidx == dwcTblidx and it.second.GetWorld():
            nRunning += 1

    nPercent = nRunning * 100 / pWorldTbldat.nCreateCount

    return (nPercent > 100 ? 100 : nPercent)

def IsDwcPlayable(self, pDwcTbldat) -> "bool":
    pWorldTbldat = g_pTableContainer.GetWorldTable().FindData(pDwcTbldat.worldTblidx)
    if pWorldTbldat == None or pWorldTbldat.wpsLinkIndex == INVALID_TBLIDX:
        return False

    if g_pTableContainer.GetWorldPlayTable().FindData(pWorldTbldat.wpsLinkIndex) == None:
        return False

    # dwc 3 (70200) and dwc 4 (70300) are empty placeholders in the tw data, the retail scripts never surfaced:
    # a script with nothing but its stage node is not offered
    pScript = g_pWorldPlayScriptManager.FindScript(pWorldTbldat.wpsLinkIndex)
    return pScript != None and pScript.GetScriptNodeCount() > 1
