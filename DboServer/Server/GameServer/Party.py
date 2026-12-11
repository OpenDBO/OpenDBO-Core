# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Party.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/Party.cpp` (2089 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from CPlayer.h_..include_party import *  # noqa: F403 (it is fine)
from PartyMatching import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from UltimateDungeon import *  # noqa: F403 (it is fine)
from BattleDungeon import *  # noqa: F403 (it is fine)
from ScriptAlgoObject import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ServerConfigTable import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from ItemDrop import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)



def __init__(self):
    app = g_pApp

    m_PartyHandler = 1 + (app.GetGsChannel() * NTL_MAX_PARTY_COUNT)  # CH 0 = party id 1 - 2000, CH1 = 1001 - 3000, CH2 = 2001 - 4000 ...

    m_map_Party.clear()

def __del__(self):
    for d in :map<PARTYID, CParty*>.iterator it = m_map_Party.begin(); it != m_map_Party.end(); it += 1:
        pParty = it.second
        SAFE_DELETE(pParty)
    m_map_Party.clear()

def TickProcess(self, dwTickDiff) -> None:
    for d in :map<PARTYID, CParty*>.iterator it = m_map_Party.begin(); it != m_map_Party.end(); it += 1:
        pParty = it.second
        if pParty:
            pParty.TickProcess(dwTickDiff)

#--------------------------------------------------------------------------------------//
#		CREATE PARTY AND ADD CREATOR TO PARTY
#--------------------------------------------------------------------------------------//
def CreateParty(self, player, name, bSendCreatePartyPacket=False*/) -> "CParty":
    party = CParty

    if GetPartyCount() + 1 == NTL_MAX_PARTY_COUNT:
        return None

    partyid = CreatePartyID()

    party.SetPartyLeaderID(player.GetID())
    party.SetPartyName(name)
    party.SetPartyID(partyid)

    m_map_Party.insert(std.make_pair(partyid, party))

    party.SetMemberInfo(player, 0)  #add player to party info
    party.SetMemberCount(True)

    app = g_pApp

    #send to chat server
    CNtlPacket chatPacket(len(sGT_PARTY_CREATED))
    chatRes = chatPacket.GetPacketData()
    chatRes.wOpCode = GT_PARTY_CREATED
    chatRes.leaderCharId = player.GetCharID()
    chatRes.partyId = partyid
    chatPacket.SetPacketLen( len(sGT_PARTY_CREATED) )
    app.SendTo( app.GetChatServerSession(), chatPacket)  #Send to chat server

    if bSendCreatePartyPacket:
        CNtlPacket packet(len(sGU_PARTY_CREATE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PARTY_CREATE_RES
        res.wResultCode = 500
        res.partyID = partyid
        wcscpy_s(res.wszPartyName, NTL_MAX_SIZE_PARTY_NAME + 1, name)
        packet.SetPacketLen(len(sGU_PARTY_CREATE_RES))
        g_pApp.Send(player.GetClientSessionID(), packet)

    player.SetParty(party)
    player.SetPartyID(partyid)

    return party

#--------------------------------------------------------------------------------------//
#		RETURN PARTY
#--------------------------------------------------------------------------------------//
def GetParty(self, partyid) -> "CParty":
    dict.iterator it = m_map_Party.find(partyid)

    if m_map_Party.end() == it:
        NTL_PRINT(PRINT_APP,"CPartyManager::GetParty(PARTYID partyid) PARTY NOT FOUND %d", partyid)
        return None

    return it.second

#--------------------------------------------------------------------------------------//
#		DISBAND PARTY
#--------------------------------------------------------------------------------------//
def DisbandParty(self, party) -> None:
    app = g_pApp

    #send to chat server
    CNtlPacket chatPacket(len(sGT_PARTY_DISBANDED))
    chatRes = chatPacket.GetPacketData()
    chatRes.wOpCode = GT_PARTY_DISBANDED
    chatRes.partyId = party.GetPartyID()
    chatPacket.SetPacketLen(len(sGT_PARTY_DISBANDED))
    app.SendTo(app.GetChatServerSession(), chatPacket)  #Send to chat server

    #if delete party while members still inside
    if party.GetPartyMemberCount() > 0:
        #send to all party members
        CNtlPacket packet(len(sGU_PARTY_DISBANDED_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_PARTY_DISBANDED_NFY
        packet.SetPacketLen( len(sGU_PARTY_DISBANDED_NFY))
        party.SendMsgToParty(packet)

        #remove party from player
        for i in range(0, party.GetPartyMemberCount()):
            player = g_pObjectManager.GetPC(party.GetMemberInfo(i).hHandle)
            if player and player.IsInitialized():
                if player.GetRankBattleRoomTblidx() != INVALID_TBLIDX and player.GetRankBattleRoomTblidx() == party.GetRankBattleRoomTblidx():
                    player.LeaveRankBattleQueue()

                player.SetPartyID(INVALID_PARTYID)
                player.SetParty(None)

    if party.GetRankBattleRoomTblidx() != INVALID_TBLIDX and party.GetRankBattleRoomId() == INVALID_ROOMID:  # if party is in rank battle queue and not inside battle already
        g_pRankbattleManager.LeaveRoom(party.GetPartyID(), party.GetRankBattleRoomTblidx())

    #remove from party search if registered
    if party.IsInPartySearch():
        g_pPartyMatching.Unregister(None, party.GetPartyID())

    #decrease total party count
    DeletePartyID(party.GetPartyID())

    m_map_Party.erase(party.GetPartyID())

    SAFE_DELETE(party)


#--------------------------------------------------------------------------------------//
#		remove mark from parties which have marked object X.
#--------------------------------------------------------------------------------------//
def CleanMark(self, pSetMarkedByEnemyParty, hTarget) -> None:
    for d in :set<PARTYID>.iterator it = pSetMarkedByEnemyParty.begin(); it != pSetMarkedByEnemyParty.end(); it += 1:
        pParty = GetParty(*it)
        if pParty:
            pParty.RemoveTargetMark(hTarget)

    pSetMarkedByEnemyParty.clear()


#--------------------------------------------------------------------------------------//
#		CREATE PARTY-ID
#--------------------------------------------------------------------------------------//
def CreatePartyID(self) -> "PARTYID":
    partyID = INVALID_HOBJECT

    if m_vPartyHandlerVec.size() > 0:
        partyID = m_vPartyHandlerVec.front()
        m_vPartyHandlerVec.erase(m_vPartyHandlerVec.begin())
    else:
        partyID = m_PartyHandler += 1

    return partyID

#--------------------------------------------------------------------------------------//
#		REMOVE PARTY ID
#--------------------------------------------------------------------------------------//
def DeletePartyID(self, partyID) -> None:
    m_vPartyHandlerVec.push_back(partyID)

def BudokaiCreateParty(self, pPlayer, teamName, leaderCharId) -> None:
    #search if party already exist
    for d in :map<PARTYID, CParty*>.iterator it = m_map_Party.begin(); it != m_map_Party.end(); it += 1:
        pParty = it.second
        if pParty:
            #compare party names
            if wcscmp(pParty.GetPartyName(), teamName) == 0:
                #add player to party
                if pParty.AddPartyMember(pPlayer):
                    #check if player is team leader
                    if leaderCharId == pPlayer.GetCharID():
                        #change party leader
                        pParty.UpdatePartyLeader(pPlayer.GetID())
                else:
                    ERR_LOG(LOG_GENERAL, "Could not add player to budokai party. Party member count %u", pParty.GetPartyMemberCount())

                return

    pParty = CreateParty(pPlayer, teamName)
    if pParty == None:
        ERR_LOG(LOG_GENERAL, "Could create party for budokai")



#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////											PARTY											/////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_byMemberInfoCount = 0
    m_byItemLootingMethod = NTL_PARTY_ITEM_LOOTING_IN_ORDER
    m_byZennyLootingMethod = NTL_PARTY_ZENNY_LOOTING_SHARED
    m_eDiff = PARTY_DUNGEON_STATE_INVALID
    m_byItemRank = ITEM_RANK_SUPERIOR

    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        m_sharetargetInfo[i].hTarget = INVALID_HOBJECT

    m_rankBattleInfo.roomId = INVALID_ROOMID
    m_rankBattleInfo.rankBattleTblidx = INVALID_TBLIDX
    m_rankBattleInfo.hObject = INVALID_HOBJECT
    m_rankBattleInfo.byMemberCount = 0
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):
        m_memberInfo[i].hHandle = INVALID_HOBJECT
        m_rankBattleInfo.asMember[i].hPc = INVALID_HOBJECT

    bIsInPartySearch = False

    ResetPartyDirectPlay()

    m_diceProgress.Init()
    m_byLastItemOrderPartyIndex = 0

    m_rewardItemIdx = INVALID_TBLIDX
    m_bLastStage = False
    m_bRewardSelectOpen = False

def __del__(self):
    for i in range(0, NTL_MAX_SHARETARGET_COUNT):  #unsert mark at targets
        if m_sharetargetInfo[i].hTarget != INVALID_HOBJECT:
            pChar = g_pObjectManager.GetChar(m_sharetargetInfo[i].hTarget)
            if pChar and pChar.IsInitialized():
                pChar.RemoveMarkedByParty(GetPartyID())

    m_mapRewardSelectState.clear()

    #unlock items from inventory
    for d in :map<BYTE, sPARTY_ITEM>.iterator it = m_mapPartyInventory.begin(); it != m_mapPartyInventory.end(); it += 1:
        pDrop = g_pItemManager.FindDrop(it.second.hHandle)
        if pDrop and pDrop.IsInitialized() and pDrop.GetLocked():
            pDrop.SetLocked(False)
    #clear inventory map
    m_mapPartyInventory.clear()


def TickProcess(self, dwTickDiff) -> None:
    if m_diceProgress.bInventoryDiceInProgress:
        dict.iterator it = m_mapPartyInventory.find(m_diceProgress.byInventorySlotDiceInProgress)
        if it != m_mapPartyInventory.end():
            partyItem = it.second

            partyItem.dwDiceTimeLeft = UnsignedSafeDecrease<DWORD>(partyItem.dwDiceTimeLeft, dwTickDiff)

            if partyItem.dwDiceTimeLeft == 0:
                DecideDice(partyItem)
        else:
            m_diceProgress.Init()
    else:
        dict.iterator it = m_mapPartyInventory.begin()
        if it != m_mapPartyInventory.end():
            partyItem = it.second

            pDrop = g_pItemManager.FindDrop(partyItem.hHandle)
            if pDrop and pDrop.IsInitialized() and pDrop.GetCurWorld():
                pItemTbldat = g_pTableContainer.GetItemTable().FindData(pDrop.GetTblidx())
                if pItemTbldat:
                    m_diceProgress.bInventoryDiceInProgress = True
                    m_diceProgress.byInventorySlotDiceInProgress = it.first
                    m_diceProgress.hInventoryItemHandleDiceInProgress = partyItem.hHandle

                    byItemTypeGroup = GetItemTypeGroup(pItemTbldat.byItem_Type)

                    for i in range(0, m_byMemberInfoCount):
                        player = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
                        if player and player.IsInitialized() and player.IsInRange(pDrop, DBO_VALID_DISTANCE_TO_GET_ITEM_IN_PARTY):
                            player.SetItemDice(True)

                            #increase counter players received dice
                            m_diceProgress += 1.byReceivedDiceCount

                            #send nfy that dice begin
                            CNtlPacket packetEnd(len(sGU_ITEM_PICK_DICE_NFY))
                            res = packetEnd.GetPacketData()
                            res.wOpCode = GU_ITEM_PICK_DICE_NFY
                            res.hItemHandle = partyItem.hHandle
                            res.bEquiped = True

                            if GetItemLootingMethod() == NTL_PARTY_ITEM_LOOTING_DICE_BY_EQUIPED and byItemTypeGroup != ITEM_TYPE_GROUP_ETC:
                                if Dbo_CheckClass(player.GetClass(), pItemTbldat.dwNeed_Class_Bit_Flag) == False:  #check class
                                    res.bEquiped = False
                                elif BIT_FLAG_TEST(MAKE_BIT_FLAG(player.GetGender()), pItemTbldat.dwNeed_Gender_Bit_Flag) == False:  #check gender
                                    res.bEquiped = False
                                elif pItemTbldat.byRace_Special != player.GetRace() and pItemTbldat.byRace_Special != INVALID_BYTE:  #check race
                                    res.bEquiped = False

                            res.itemInfo.objType = OBJTYPE_DROPITEM
                            res.itemInfo.itemBrief.byBattleAttribute = partyItem.itemInfo.byBattleAttribute
                            res.itemInfo.itemBrief.byGrade = partyItem.itemInfo.byGrade
                            res.itemInfo.itemBrief.byRank = partyItem.itemInfo.byRank
                            res.itemInfo.itemBrief.tblidx = partyItem.itemInfo.tblidx
                            res.itemInfo.itemState.bIsNew = False
                            res.itemInfo.itemState.bNeedToIdentify = partyItem.itemInfo.bNeedToIdentify
                            res.itemInfo.itemState.dwDropTime = 0  # if this is 20000 then the time left to dice will be 40seconds(40000ms) because drop time is 60seconds(60000ms) //Lets set it to 0
                            res.itemInfo.itemState.hOwner = pDrop.GetOwnerID()
                            res.itemInfo.itemState.partyID = pDrop.GetPartyID()
                            pDrop.GetCurLoc().CopyTo(res.itemInfo.itemState.vCurLoc)
                            packetEnd.SetPacketLen(len(sGU_ITEM_PICK_DICE_NFY))
                            player.SendPacket(packetEnd)

                    #printf("dice begin \n");
                else:
                    ERR_LOG(LOG_GENERAL, "Couldnt find item tblidx: %u", pDrop.GetTblidx())
                    m_mapPartyInventory.erase(it)
            else:
                #printf("m_mapPartyInventory.erase(it); \n");
                m_mapPartyInventory.erase(it)


#--------------------------------------------------------------------------------------//
#		UPDATE PARTY MEMBER COUNTER
#--------------------------------------------------------------------------------------//
def SetMemberCount(self, bIsPlus) -> None:
    bIsPlus == True ? m_byMemberInfoCount = UnsignedSafeIncrease<BYTE>(m_byMemberInfoCount, 1) : m_byMemberInfoCount = UnsignedSafeDecrease<BYTE>(m_byMemberInfoCount, 1)

#--------------------------------------------------------------------------------------//
#		ADD PARTY MEMBER
#--------------------------------------------------------------------------------------//
def AddPartyMember(self, player) -> "bool":
    if m_byMemberInfoCount == NTL_MAX_MEMBER_IN_PARTY:
        return False

    player.SetParty(self)
    player.SetPartyID(self.GetPartyID())


    app = g_pApp

    #send party info member
    CNtlPacket pPartyInfo(len(sGU_PARTY_INFO))
    rPartyInfo = pPartyInfo.GetPacketData()
    rPartyInfo.wOpCode = GU_PARTY_INFO
    wcscpy_s(rPartyInfo.awchPartyName, NTL_MAX_SIZE_PARTY_NAME + 1, m_awchPartyName)
    rPartyInfo.byItemLootingMethod = m_byItemLootingMethod
    rPartyInfo.byMemberInfoCount = m_byMemberInfoCount
    rPartyInfo.byZennyLootingMethod = m_byZennyLootingMethod
    rPartyInfo.byItemRank = m_byItemRank
    rPartyInfo.eDiff = m_eDiff
    rPartyInfo.hLeader = m_hLeader
    memcpy(rPartyInfo.memberInfo, m_memberInfo, m_byMemberInfoCount * len(sPARTY_MEMBER_INFO))
    rPartyInfo.partyID = m_partyID
    memcpy(rPartyInfo.sharetargetInfo, m_sharetargetInfo, len(rPartyInfo.sharetargetInfo))
    pPartyInfo.SetPacketLen( len(sGU_PARTY_INFO) )
    g_pApp.Send(player.GetClientSessionID(), pPartyInfo )


    #set party member info
    SetMemberInfo(player, m_byMemberInfoCount)


    #send to chat server
    CNtlPacket chatPacket(len(sGT_PARTY_MEMBER_JOINED))
    chatRes = chatPacket.GetPacketData()
    chatRes.wOpCode = GT_PARTY_MEMBER_JOINED
    chatRes.memberCharId = player.GetCharID()
    chatRes.partyId = m_partyID
    chatPacket.SetPacketLen(len(sGT_PARTY_MEMBER_JOINED))
    app.SendTo(app.GetChatServerSession(), chatPacket)


    #send nfy to party members that new player joined
    CNtlPacket packet(len(sGU_PARTY_MEMBER_JOINED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_JOINED_NFY
    memcpy(res.memberInfo, m_memberInfo[m_byMemberInfoCount], len(sPARTY_MEMBER_INFO))
    packet.SetPacketLen( len(sGU_PARTY_MEMBER_JOINED_NFY) )
    self.SendMsgToPartyExceptOne(packet, player.GetID())


    #send buff info to party & get buff info from party
    GetPartyBuffInfo(player)


    #increase member counter
    SetMemberCount(True)

    return True

#--------------------------------------------------------------------------------------//
#		MEMBER LEAVE PARTY
#--------------------------------------------------------------------------------------//
def LeaveParty(self, player) -> None:
    app = NtlSfxGetApp()

    player.CancelDice()

    player.SetPartyID(INVALID_PARTYID)
    player.SetParty(None)

    #if player leave party in dungeon then he will be teleported out
    if player.GetCurWorld() and (player.GetUD() or player.GetCCBD()):
        pWorld = player.GetCurWorld()
        player.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_DUNGEON)

    if m_byMemberInfoCount == 1:  #delete party if last member leaves
        g_pPartyManager.DisbandParty(self)
        return

    #SET MEMBER INFO
    for e in range(0, m_byMemberInfoCount):
        if player.GetID() == m_memberInfo[e].hHandle:
            SetMemberInfo(None, e)  #set member info to null

            for ee in range(e, m_byMemberInfoCount):
                if ee == NTL_MAX_MEMBER_IN_PARTY:
                    break

                #check if next member slot is a member. if true then set that member on the leaver slot
                if m_memberInfo[ee + 1].hHandle != INVALID_HOBJECT:
                    memcpy(m_memberInfo[ee], m_memberInfo[ee + 1], len(sPARTY_MEMBER_INFO))
                else:
                    if ee+1 <= NTL_MAX_MEMBER_IN_PARTY:
                        memset(m_memberInfo[ee + 1], None, len(sPARTY_MEMBER_INFO))
                        m_memberInfo[ee + 1].hHandle = INVALID_HOBJECT

            break

    #SET BATTLERANK INFO
    for e in range(0, m_rankBattleInfo.byMemberCount):
        if player.GetID() == m_memberInfo[e].hHandle:
            m_rankBattleInfo.asMember[e].hPc = INVALID_HOBJECT

            for ee in range(e, m_rankBattleInfo.byMemberCount):
                if ee == NTL_MAX_MEMBER_IN_PARTY:
                    break

                #check if next member slot is a member. if true then set that member on the leaver slot
                if m_memberInfo[ee + 1].hHandle != INVALID_HOBJECT:
                    m_rankBattleInfo.asMember[ee].hPc = m_rankBattleInfo.asMember[ee + 1].hPc
                else:
                    if ee + 1 <= NTL_MAX_MEMBER_IN_PARTY:
                        m_rankBattleInfo.asMember[ee + 1].hPc = INVALID_HOBJECT

            player.LeaveRankBattleQueue()
            break
    m_rankBattleInfo.byMemberCount = UnsignedSafeDecrease<BYTE>(m_rankBattleInfo.byMemberCount, 1)

    if GetRankBattleRoomTblidx() != INVALID_TBLIDX and GetRankBattleRoomId() == INVALID_ROOMID and GetMemberCanEnterRankbattleQueueCount(1, 100) < 2:  # if party is in rank battle queue and not inside battle already and not enough players can enter rank battle
        g_pRankbattleManager.LeaveRoom(GetPartyID(), GetRankBattleRoomTblidx())


    #decrease member count
    SetMemberCount(False)

    RemoveMembersBuffs(player)

    #SEND TO CHAT SERVER
    CNtlPacket chatpacket(len(sGT_PARTY_MEMBER_LEFT))
    chatres = chatpacket.GetPacketData()
    chatres.wOpCode = GT_PARTY_MEMBER_LEFT
    chatres.memberCharId = player.GetCharID()
    chatres.partyId = m_partyID
    chatpacket.SetPacketLen(len(sGT_PARTY_MEMBER_LEFT))
    app.SendTo(app.GetChatServerSession(), chatpacket)

    #send nfy to party that member left
    CNtlPacket packet(len(sGU_PARTY_MEMBER_LEFT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_LEFT_NFY
    res.hMember = player.GetID()
    packet.SetPacketLen(len(sGU_PARTY_MEMBER_LEFT_NFY))
    SendMsgToParty(packet)

    if player.GetID() == self.GetPartyLeaderID():  #if party leader leave party then update leader
        UpdatePartyLeader(m_memberInfo[0].hHandle)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SetMemberInfo(self, pPlayer, nMemberCount) -> None:
    if pPlayer:
        wcscpy_s(m_memberInfo[nMemberCount].awchMemberName, NTL_MAX_SIZE_CHAR_NAME + 1, pPlayer.GetCharName())
        m_memberInfo[nMemberCount].byClass = pPlayer.GetClass()
        m_memberInfo[nMemberCount].byLevel = pPlayer.GetLevel()
        m_memberInfo[nMemberCount].byRace = pPlayer.GetRace()
        m_memberInfo[nMemberCount].curLp = pPlayer.GetCurLP()
        m_memberInfo[nMemberCount].dwZenny = pPlayer.GetZeni()
        m_memberInfo[nMemberCount].hHandle = pPlayer.GetID()
        m_memberInfo[nMemberCount].maxLp = pPlayer.GetMaxLP()
        pPlayer.GetCurLoc().CopyTo(m_memberInfo[nMemberCount].vCurLoc)
        m_memberInfo[nMemberCount].wCurEP = pPlayer.GetCurEP()
        m_memberInfo[nMemberCount].wMaxEP = pPlayer.GetMaxEP()
        m_memberInfo[nMemberCount].worldId = pPlayer.GetWorldID()
        m_memberInfo[nMemberCount].worldTblidx = pPlayer.GetWorldTblidx()
    else:
        memset(m_memberInfo[nMemberCount], None, len(sPARTY_MEMBER_INFO))
        m_memberInfo[nMemberCount].hHandle = INVALID_HOBJECT

def IsMemberInsideGuild(self) -> "bool":
    for i in range(0, m_byMemberInfoCount):
        player = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if player and player.IsInitialized():
            if player.GetGuildID() != 0:
                return True
        else:
            return True

    return False


#--------------------------------------------------------------------------------------//
#		UPDATE PARTY LEADER
#--------------------------------------------------------------------------------------//
def UpdatePartyLeader(self, newLeader) -> None:
    app = g_pApp

    CNtlPacket pNewLeader(len(sGU_PARTY_LEADER_CHANGED_NFY))
    rNewLeader = pNewLeader.GetPacketData()
    rNewLeader.wOpCode = GU_PARTY_LEADER_CHANGED_NFY
    rNewLeader.hNewLeader = newLeader
    pNewLeader.SetPacketLen( len(sGU_PARTY_LEADER_CHANGED_NFY) )
    self.SendMsgToPartyExceptOne(pNewLeader, m_hLeader)

    #SEND TO CHAT SERVER
    CNtlPacket chatpacket(len(sGT_PARTY_LEADER_CHANGED))
    chatres = chatpacket.GetPacketData()
    chatres.wOpCode = GT_PARTY_LEADER_CHANGED
    chatres.partyId = m_partyID
    chatres.newLeaderCharId = newLeader
    chatpacket.SetPacketLen(len(sGT_PARTY_LEADER_CHANGED))
    app.SendTo(app.GetChatServerSession(), chatpacket)  #Send to chat server

    m_hLeader = newLeader

#--------------------------------------------------------------------------------------//
#		KICK PARTY MEMBER
#--------------------------------------------------------------------------------------//
def KickPartyMember(self, kickedplayer) -> None:
    app = g_pApp

    kickedplayer.CancelDice()

    #SEND TO CHAT SERVER
    CNtlPacket chatpacket(len(sGT_PARTY_MEMBER_LEFT))
    chatres = chatpacket.GetPacketData()
    chatres.wOpCode = GT_PARTY_MEMBER_LEFT
    chatres.memberCharId = kickedplayer.GetCharID()
    chatres.partyId = m_partyID
    chatpacket.SetPacketLen( len(sGT_PARTY_MEMBER_LEFT) )
    app.SendTo(app.GetChatServerSession(), chatpacket)  #Send to chat server

    #Send nfy to party that player has been kicked
    CNtlPacket pKick(len(sGU_PARTY_MEMBER_KICKED_OUT_NFY))
    rKick = pKick.GetPacketData()
    rKick.wOpCode = GU_PARTY_MEMBER_KICKED_OUT_NFY
    rKick.hMember = kickedplayer.GetID()
    pKick.SetPacketLen( len(sGU_PARTY_MEMBER_KICKED_OUT_NFY) )
    self.SendMsgToPartyExceptOne(pKick, m_hLeader)


    #set party member info
    for e in range(0, m_byMemberInfoCount):
        if kickedplayer.GetID() == m_memberInfo[e].hHandle:
            SetMemberInfo(None, e)

            for ee in range(e, m_byMemberInfoCount):
                if ee == NTL_MAX_MEMBER_IN_PARTY:
                    break

                if m_memberInfo[ee + 1].hHandle != INVALID_HOBJECT:
                    memcpy(m_memberInfo[ee], m_memberInfo[ee + 1], len(sPARTY_MEMBER_INFO))
                else:
                    if ee+1 <= NTL_MAX_MEMBER_IN_PARTY:
                        memset(m_memberInfo[ee + 1], None, len(sPARTY_MEMBER_INFO))
                        m_memberInfo[ee + 1].hHandle = INVALID_HOBJECT

            break

    #SET BATTLERANK INFO
    for e in range(0, m_rankBattleInfo.byMemberCount):
        if kickedplayer.GetID() == m_memberInfo[e].hHandle:
            m_rankBattleInfo.asMember[e].hPc = INVALID_HOBJECT

            for ee in range(e, m_rankBattleInfo.byMemberCount):
                if ee == NTL_MAX_MEMBER_IN_PARTY:
                    break

                #check if next member slot is a member. if true then set that member on the leaver slot
                if m_memberInfo[ee + 1].hHandle != INVALID_HOBJECT:
                    m_rankBattleInfo.asMember[ee].hPc = m_rankBattleInfo.asMember[ee + 1].hPc
                else:
                    if ee + 1 <= NTL_MAX_MEMBER_IN_PARTY:
                        m_rankBattleInfo.asMember[ee + 1].hPc = INVALID_HOBJECT

            kickedplayer.LeaveRankBattleQueue()
            break
    m_rankBattleInfo.byMemberCount = UnsignedSafeDecrease<BYTE>(m_rankBattleInfo.byMemberCount, 1)

    if GetRankBattleRoomTblidx() != INVALID_TBLIDX and GetRankBattleRoomId() == INVALID_ROOMID and GetMemberCanEnterRankbattleQueueCount(1, 100) < 2:  # if party is in rank battle queue and not inside battle already and not enough players can enter rank battle
        g_pRankbattleManager.LeaveRoom(GetPartyID(), GetRankBattleRoomTblidx())

    #unset party data for kicked player
    kickedplayer.SetPartyID(INVALID_PARTYID)
    kickedplayer.SetParty(None)

    #decrease member count
    SetMemberCount(False)

    RemoveMembersBuffs(kickedplayer)

    #if player get kicked in dungeon then he will be teleported out
    if kickedplayer.GetUD() and kickedplayer.GetUD().GetWorld():
        pWorld = kickedplayer.GetUD().GetWorld()
        kickedplayer.StartTeleport(pWorld.GetTbldat().outWorldLoc, pWorld.GetTbldat().outWorldDir, pWorld.GetTbldat().outWorldTblidx, TELEPORT_TYPE_DUNGEON)

#--------------------------------------------------------------------------------------//
#		SHARE TARGET
#--------------------------------------------------------------------------------------//
def ShareTarget(self, pTarget, bySlot) -> None:
    CNtlPacket packet(len(sGU_PARTY_SHARETARGET_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_SHARETARGET_NFY

    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        if i == bySlot:
            if m_sharetargetInfo[i].hTarget == pTarget.GetID():  #remove mark
                res.sharetargetInfo[i].hTarget = INVALID_HOBJECT
                m_sharetargetInfo[i].hTarget = INVALID_HOBJECT

                pTarget.RemoveMarkedByParty(GetPartyID())
            else:  #update mark
                res.sharetargetInfo[i].hTarget = pTarget.GetID()
                m_sharetargetInfo[i].hTarget = pTarget.GetID()

                pTarget.SetMarkedByParty(GetPartyID())
        else:
            if m_sharetargetInfo[i].hTarget == pTarget.GetID():  #if target already marked on other slot then remove from other slot
                res.sharetargetInfo[i].hTarget = INVALID_HOBJECT
                m_sharetargetInfo[i].hTarget = INVALID_HOBJECT
            else:
                res.sharetargetInfo[i].hTarget = m_sharetargetInfo[i].hTarget

    packet.SetPacketLen( len(sGU_PARTY_SHARETARGET_NFY) )
    self.SendMsgToParty(packet)

#--------------------------------------------------------------------------------------//
#		REMOVE SHARED TARGET
#--------------------------------------------------------------------------------------//
def RemoveTargetMark(self, hTarget) -> None:
    CNtlPacket packet(len(sGU_PARTY_SHARETARGET_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_SHARETARGET_NFY

    for i in range(0, NTL_MAX_SHARETARGET_COUNT):
        if m_sharetargetInfo[i].hTarget == hTarget:  #if target already marked on other slot then remove from other slot
            res.sharetargetInfo[i].hTarget = INVALID_HOBJECT
            m_sharetargetInfo[i].hTarget = INVALID_HOBJECT
        else:
            res.sharetargetInfo[i].hTarget = m_sharetargetInfo[i].hTarget

    packet.SetPacketLen(len(sGU_PARTY_SHARETARGET_NFY))
    self.SendMsgToParty(packet)


#--------------------------------------------------------------------------------------//
#		SET ITEM LOOTING METHOD
#--------------------------------------------------------------------------------------//
def SetItemLootingMethod(self, byMethod) -> None:
    self.m_byItemLootingMethod = byMethod

    CNtlPacket packet(len(sGU_PARTY_ITEM_LOOTING_METHOD_CHANGED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_ITEM_LOOTING_METHOD_CHANGED_NFY
    res.byNewLootingMethod = byMethod
    packet.SetPacketLen( len(sGU_PARTY_ITEM_LOOTING_METHOD_CHANGED_NFY) )
    self.SendMsgToPartyExceptOne(packet, m_hLeader)

#--------------------------------------------------------------------------------------//
#		SET ZENI LOOTING METHOD
#--------------------------------------------------------------------------------------//
def SetZeniLootingMethod(self, byMethod) -> None:
    self.m_byZennyLootingMethod = byMethod

    CNtlPacket packet(len(sGU_PARTY_ZENNY_LOOTING_METHOD_CHANGED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_ZENNY_LOOTING_METHOD_CHANGED_NFY
    res.byNewLootingMethod = byMethod
    packet.SetPacketLen( len(sGU_PARTY_ZENNY_LOOTING_METHOD_CHANGED_NFY) )
    self.SendMsgToPartyExceptOne(packet, m_hLeader)
#--------------------------------------------------------------------------------------//
#		SET ITEM LOOTING RANK
#--------------------------------------------------------------------------------------//
def SetItemLootingMethodRank(self, byRank) -> None:
    self.m_byItemRank = byRank

    CNtlPacket packet(len(sGU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_NFY
    res.byRank = byRank
    packet.SetPacketLen( len(sGU_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_NFY) )
    self.SendMsgToPartyExceptOne(packet, m_hLeader)
#--------------------------------------------------------------------------------------//
#		SET DUNGEON DIFFICULTY
#--------------------------------------------------------------------------------------//
def SetDungeonDiff(self, eDiff) -> None:
    self.m_eDiff = eDiff

    CNtlPacket packet(len(sGU_PARTY_DUNGEON_DIFF_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_DUNGEON_DIFF_NFY
    res.eDiff = eDiff
    packet.SetPacketLen( len(sGU_PARTY_DUNGEON_DIFF_NFY) )
    self.SendMsgToPartyExceptOne(packet, m_hLeader)

#--------------------------------------------------------------------------------------//
#		INIT DUNGEON
#--------------------------------------------------------------------------------------//
def InitDungeon(self) -> None:
    self.m_eDiff = PARTY_DUNGEON_STATE_INVALID

    CNtlPacket packet(len(sGU_PARTY_DUNGEON_INIT_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_DUNGEON_INIT_NFY
    packet.SetPacketLen( len(sGU_PARTY_DUNGEON_INIT_NFY) )
    self.SendMsgToPartyExceptOne(packet, m_hLeader)

#--------------------------------------------------------------------------------------//
#		SET PARTY NAME
#--------------------------------------------------------------------------------------//
def SetPartyName(self, name) -> None:
    NTL_SAFE_WCSCPY(m_awchPartyName, name)
#--------------------------------------------------------------------------------------//
#		GET PARTY SLOT FROM MEMBER
#--------------------------------------------------------------------------------------//
def GetPartyMemberSlot(self, hMember) -> "BYTE":
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == hMember:
            return i

    return INVALID_BYTE
#--------------------------------------------------------------------------------------//
#		CHECK IF IS PARTY MEMBER
#--------------------------------------------------------------------------------------//
def IsPartyMember(self, hTarget) -> "bool":
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == hTarget:
            return True

    return False

#--------------------------------------------------------------------------------------//
#		SET MEMBER LP
#--------------------------------------------------------------------------------------//
def SetMemberLP(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            m_memberInfo[i].curLp = player.GetCurLP()
            m_memberInfo[i].maxLp = player.GetMaxLP()

            CNtlPacket packet(len(sGU_UPDATE_CHAR_LP))
            res = packet.GetPacketData()
            res.wOpCode = GU_UPDATE_CHAR_LP
            res.handle = player.GetID()
            res.dwLpEpEventId = player.GetLpEpEventID()
            res.curLp = m_memberInfo[i].curLp
            res.maxLp = m_memberInfo[i].maxLp
            packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP))
            SendMsgToPartyExceptOne(packet, player.GetID())

            break




#--------------------------------------------------------------------------------------//
#		SET MEMBER EP
#--------------------------------------------------------------------------------------//
def SetMemberEP(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            m_memberInfo[i].wCurEP = player.GetCurEP()
            m_memberInfo[i].wMaxEP = player.GetMaxEP()

            CNtlPacket packet(len(sGU_UPDATE_CHAR_EP))
            res = packet.GetPacketData()
            res.wOpCode = GU_UPDATE_CHAR_EP
            res.handle = player.GetID()
            res.dwLpEpEventId = player.GetLpEpEventID()
            res.wCurEP = m_memberInfo[i].wCurEP
            res.wMaxEP = m_memberInfo[i].wMaxEP
            packet.SetPacketLen(len(sGU_UPDATE_CHAR_EP))
            SendMsgToPartyExceptOne(packet, player.GetID())

            break

#--------------------------------------------------------------------------------------//
#		SET MEMBER LP EP
#--------------------------------------------------------------------------------------//
def SetMemberLpEp(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            m_memberInfo[i].curLp = player.GetCurLP()
            m_memberInfo[i].maxLp = player.GetMaxLP()
            m_memberInfo[i].wCurEP = player.GetCurEP()
            m_memberInfo[i].wMaxEP = player.GetMaxEP()

            CNtlPacket packet(len(sGU_UPDATE_CHAR_LP_EP))
            res = packet.GetPacketData()
            res.wOpCode = GU_UPDATE_CHAR_LP_EP
            res.handle = player.GetID()
            res.dwLpEpEventId = player.GetLpEpEventID()
            res.curLp = m_memberInfo[i].curLp
            res.maxLp = m_memberInfo[i].maxLp
            res.wCurEP = m_memberInfo[i].wCurEP
            res.wMaxEP = m_memberInfo[i].wMaxEP
            packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP_EP))
            SendMsgToPartyExceptOne(packet, player.GetID())

            break

#--------------------------------------------------------------------------------------//
#		UPDATE PARTY MEMBER LOCATION
#--------------------------------------------------------------------------------------//
def UpdateMemberLocation(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            player.GetCurLoc().CopyTo(m_memberInfo[i].vCurLoc)
            m_memberInfo[i].worldId = player.GetWorldID()
            m_memberInfo[i].worldTblidx = player.GetWorldTblidx()

            break

    CNtlPacket packet(len(sGU_PARTY_MEMBER_LOCATION_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_LOCATION_NFY
    res.hMember = player.GetID()
    NtlLocationCompress(res.vCompressLoc, player.GetCurLoc().x, player.GetCurLoc().y, player.GetCurLoc().z)
    res.worldId = player.GetWorldID()
    res.worldTblidx = player.GetWorldTblidx()
    SendMsgToPartyExceptOne(packet, player.GetID())


#--------------------------------------------------------------------------------------//
#		UPDATE PARTY MEMBER LEVEL
#--------------------------------------------------------------------------------------//
def UpdateMemberLevel(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            m_memberInfo[i].byLevel = player.GetLevel()
            m_memberInfo[i].maxLp = player.GetMaxLP()
            m_memberInfo[i].wMaxEP = player.GetMaxEP()

            break

    CNtlPacket packet(len(sGU_PARTY_MEMBER_LEVELED_UP_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_LEVELED_UP_NFY
    res.hMember = player.GetID()
    res.byLevel = player.GetLevel()
    res.maxLp = player.GetMaxLP()
    res.wMaxEP = player.GetMaxEP()
    packet.SetPacketLen(len(sGU_PARTY_MEMBER_LEVELED_UP_NFY))
    self.SendMsgToPartyExceptOne(packet, player.GetID())

#--------------------------------------------------------------------------------------//
#		UPDATE PARTY MEMBER CLASS
#--------------------------------------------------------------------------------------//
def UpdateMemberClass(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == player.GetID():
            m_memberInfo[i].byClass = player.GetClass()

            break

    CNtlPacket packet(len(sGU_PARTY_MEMBER_CLASS_CHANGED_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_CLASS_CHANGED_NFY
    res.hMember = player.GetID()
    res.byNewClass = player.GetClass()
    packet.SetPacketLen(len(sGU_PARTY_MEMBER_CLASS_CHANGED_NFY))
    self.SendMsgToPartyExceptOne(packet, player.GetID())


#--------------------------------------------------------------------------------------//
#		send buff from party members to player
#--------------------------------------------------------------------------------------//
def GetPartyBuffInfo(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle != player.GetID():
            member = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
            if member:
                member.GetBuffManager().SendBuffInfo(player)  #send member buff to player
                player.GetBuffManager().SendBuffInfo(member)  #send player buff to member

#--------------------------------------------------------------------------------------//
#		SEND MSG(PACKET) TO ALL PARTY MEMBERS
#--------------------------------------------------------------------------------------//
def SendMsgToParty(self, pPacket) -> None:
    for i in range(0, m_byMemberInfoCount):
        player = g_pObjectManager.GetChar(m_memberInfo[i].hHandle)
        if player and player.IsInitialized():
            player.SendPacket(pPacket)

#--------------------------------------------------------------------------------------//
#		SEND MSG(PACKET) TO ALL PARTY MEMBERS EXCEPT ONE MEMBER
#--------------------------------------------------------------------------------------//
def SendMsgToPartyExceptOne(self, pPacket, hHandle) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle != hHandle:
            player = g_pObjectManager.GetChar(m_memberInfo[i].hHandle)
            if player:
                g_pApp.Send(player.GetClientSessionID(), pPacket)


#--------------------------------------------------------------------------------------//
#		BROADCAST PACKET TO PARTY MEMBERS WITHIN RANGE
#--------------------------------------------------------------------------------------//
def BroadcastWithinRange(self, pPacket, pSender, fRange) -> None:
    for i in range(0, m_byMemberInfoCount):
        player = g_pObjectManager.GetChar(m_memberInfo[i].hHandle)
        if player and player.IsInitialized():
            if player.IsInRange(pSender, fRange):
                g_pApp.Send(player.GetClientSessionID(), pPacket)

def AddEventIdToAll(self, dwEventID) -> None:
    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer:
            pPlayer.GetQuests().GetEventMap().OnEventReceived(dwEventID)

def AddEventIdToWithinRange(self, dwEventID, pSender, fRange) -> None:
    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized():
            if pPlayer.IsInRange(pSender, fRange):
                pPlayer.GetQuests().GetEventMap().OnEventReceived(dwEventID)

#--------------------------------------------------------------------------------------//
#		UPDATE AGGRO POINTS FROM SUBJECT
#--------------------------------------------------------------------------------------//
def UpdatePartyAggro(self, hSubject, pPacket) -> None:
    for i in range(0, m_byMemberInfoCount):
        player = g_pObjectManager.GetChar(m_memberInfo[i].hHandle)
        if player:
            if player.GetTargetHandle() == hSubject:
                player.SendPacket(pPacket)

#--------------------------------------------------------------------------------------//
#		TELEPORT PARTY TO MEMBER
#--------------------------------------------------------------------------------------//
def StartPartyTeleport(self, player) -> None:
    for i in range(0, m_byMemberInfoCount):
        target = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if target and target.IsInitialized():
            if player.GetDragonballScramble() != target.GetDragonballScramble():
                continue

            if target.GetID() != player.GetID() and target.GetCurWorld() and target.GetCurWorld().GetTbldat().bDynamic == False and target.GetDragonballScrambleBallFlag() == 0:
                target.StartTeleportProposal(player, 15, TELEPORT_TYPE_PARTY_POPO, TELEPORT_TYPE_PARTY_POPO, player.GetWorldTblidx(), player.GetWorldID(), player.GetCurLoc(), target.GetCurDir())



def EnterDungeon(self, pPartyLeader, pDungeon, pWorld, pScript) -> None:
    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized():
            if pPartyLeader.IsInRange(pMember, 100.):
                if pMember.GetLevel() < pDungeon.GetTbldat().byMinLevel or pMember.GetLevel() > pDungeon.GetTbldat().byMaxLevel:
                    continue
                elif pMember.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                    continue
                elif pMember.GetDragonballScramble():
                    continue

                pDungeon.AddPlayer(pMember.GetID())  #add party member to dungeon set

                pScript.AddPlayer(pMember.GetID())  #add player to wps script
                pMember.AddScript(pScript)  #add wps script to player

                pMember.StartTeleport(pWorld.GetTbldat().vStart1Loc, pWorld.GetTbldat().vStart1Dir, pWorld.GetID(), TELEPORT_TYPE_DUNGEON)

                pMember.SetUD(pDungeon)


def EnterBattleDungeon(self, pPartyLeader, pDungeon, pWorld, pScript) -> None:
    directPlayIdx = g_pTableContainer.GetServerConfigTable().GetServerConfigData().sBattleDungeonData.directPlay_EnterWorld

    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized():
            if pPartyLeader.IsInRange(pMember, NTL_MAX_RADIUS_OF_VISIBLE_AREA):
                if pMember.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                    continue
                if pMember.GetDragonballScramble():
                    continue

                pDungeon.AddPlayer(pMember.GetID())  #add party member to dungeon set

                pScript.AddPlayer(pMember.GetID())  #add player to wps script
                pMember.AddScript(pScript)  #add wps script to player

                pMember.StartTeleport(pWorld.GetTbldat().vStart1Loc, pWorld.GetTbldat().vStart1Dir, pWorld.GetID(), TELEPORT_TYPE_WORLD_MOVE, directPlayIdx, True)

                pMember.SetCCBD(pDungeon)


def ShareZeniDropInParty(self, pPlayer, dwZeni) -> None:
    byReceiverCount = 0
    ppMember = [None] * NTL_MAX_MEMBER_IN_PARTY  # was CPlayer[NTL_MAX_MEMBER_IN_PARTY]

    ppMember[byReceiverCount += 1] = pPlayer

    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized() and pMember.GetID() != pPlayer.GetID():
            if pMember.IsInRange(pPlayer, DBO_VALID_DISTANCE_TO_GET_ZENNY_IN_PARTY):
                ppMember[byReceiverCount += 1] = pMember

    app = g_pApp

    dwBonusZeni = dwZeni * app.GetZeniPartyBonusRate() / 100
    dwZeniPerMember = dwZeni / byReceiverCount

    CNtlPacket packet(len(sGU_PARTY_MEMBER_GAINED_ZENNY_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_MEMBER_GAINED_ZENNY_NFY
    res.bIsShared = True
    res.dwBonusZenny = dwBonusZeni
    res.dwOriginalZenny = dwZeni
    res.dwAcquisitionZenny = dwZeniPerMember
    res.dwZenny = res.dwAcquisitionZenny + dwBonusZeni
    res.hMember = pPlayer.GetID()
    packet.SetPacketLen(len(sGU_PARTY_MEMBER_GAINED_ZENNY_NFY))

    for i in range(0, byReceiverCount):
        if ppMember[i].CanReceiveZeni(res.dwZenny):
            ERR_LOG(LOG_USER, "Player: %u receive %u zeni from party share", ppMember[i].GetCharID(), res.dwZenny)

            ppMember[i].UpdateZeni(ZENNY_CHANGE_TYPE_PICK, res.dwZenny, True, True)
            ppMember[i].SendPacket(packet)

def IsSomeoneInDynamic(self, destWorldId) -> "bool":
    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized():
            if pMember.GetCurWorld() == None:
                return True

            if pMember.GetCurWorld().GetTbldat().bDynamic == True and (destWorldId != INVALID_WORLDID and pMember.GetCurWorld().GetID() != destWorldId):  #required for UD. So players can re-join.
                return True

    return False

def IsEveryoneInLeaderRange(self, pLeader, fRange) -> "bool":
    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized():
            if pMember.GetID() == pLeader.GetID():
                continue

            if pLeader.IsInRange(pMember, fRange) == False:
                return False
        else:
            return False

    return True

def GetPlayer(self, bySlot) -> "CPlayer":
    pPlayer = g_pObjectManager.GetPC(m_memberInfo[bySlot].hHandle)
    if pPlayer and pPlayer.IsInitialized():
        return pPlayer

    return None

def RegisterRankBattle(self, hObject, roomTblidx) -> "bool":
    app = g_pApp

    m_rankBattleInfo.roomId = INVALID_ROOMID
    m_rankBattleInfo.hObject = hObject
    m_rankBattleInfo.rankBattleTblidx = roomTblidx
    m_rankBattleInfo.byMemberCount = 0

    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized():
            if pPlayer.GetCurWorld() and pPlayer.GetCurWorld().GetTbldat().bDynamic:
                continue
            if pPlayer.GetDragonballScramble() and app.GetGsChannel() == 0:
                continue

            m_rankBattleInfo.asMember[m_rankBattleInfo.byMemberCount += 1].hPc = m_memberInfo[i].hHandle

            pPlayer.SetRankBattleRoomTblidx(roomTblidx)  #set room tblidx
            pPlayer.SetRankBattleRegisterObject(hObject)  #set object handle where player registered. User to teleport player out of battle

            CNtlPacket packetNfy(len(sGU_RANKBATTLE_JOIN_NFY))
            resNfy = packetNfy.GetPacketData()
            resNfy.wOpCode = GU_RANKBATTLE_JOIN_NFY
            resNfy.rankBattleTblidx = roomTblidx
            packetNfy.SetPacketLen(len(sGU_RANKBATTLE_JOIN_NFY))
            pPlayer.SendPacket(packetNfy)


    return m_rankBattleInfo.byMemberCount > 0

def LeaveRankBattleQueue(self) -> None:
    m_rankBattleInfo.roomId = INVALID_ROOMID
    m_rankBattleInfo.hObject = INVALID_HOBJECT
    m_rankBattleInfo.rankBattleTblidx = INVALID_TBLIDX

    for i in range(0, m_rankBattleInfo.byMemberCount):
        pPlayer = g_pObjectManager.GetPC(m_rankBattleInfo.asMember[i].hPc)
        if pPlayer and pPlayer.IsInitialized():
            pPlayer.LeaveRankBattleQueue()

        m_rankBattleInfo.asMember[i].hPc = INVALID_HOBJECT

    m_rankBattleInfo.byMemberCount = 0

def PlayerCancelRankTeleport(self, hId) -> None:
    if m_rankBattleInfo.byMemberCount == 1:
        ResetRankBattleInfo()

        return

    #SET BATTLERANK INFO
    for e in range(0, m_rankBattleInfo.byMemberCount):
        if hId == m_memberInfo[e].hHandle:
            m_rankBattleInfo.asMember[e].hPc = INVALID_HOBJECT

            for ee in range(e, m_rankBattleInfo.byMemberCount):
                if ee == NTL_MAX_MEMBER_IN_PARTY:
                    break

                #check if next member slot is a member. if true then set that member on the leaver slot
                if m_memberInfo[ee + 1].hHandle != INVALID_HOBJECT:
                    m_rankBattleInfo.asMember[ee].hPc = m_rankBattleInfo.asMember[ee + 1].hPc
                else:
                    if ee + 1 <= NTL_MAX_MEMBER_IN_PARTY:
                        m_rankBattleInfo.asMember[ee + 1].hPc = INVALID_HOBJECT

            break

    m_rankBattleInfo.byMemberCount = UnsignedSafeDecrease<BYTE>(m_rankBattleInfo.byMemberCount, 1)


def GetRankBattlePlayer(self, bySlot) -> "CPlayer":
    pPlayer = g_pObjectManager.GetPC(m_rankBattleInfo.asMember[bySlot].hPc)
    if pPlayer and pPlayer.IsInitialized():
        return pPlayer

    return None

def ResetRankBattleInfo(self) -> None:
    m_rankBattleInfo.roomId = INVALID_ROOMID
    m_rankBattleInfo.rankBattleTblidx = INVALID_TBLIDX
    m_rankBattleInfo.hObject = INVALID_HOBJECT
    m_rankBattleInfo.byMemberCount = 0
    memset(m_rankBattleInfo.asMember, None, len(m_rankBattleInfo.asMember))

def GetPartyLevel(self) -> "int":
    nlv = 0

    for i in range(0, m_byMemberInfoCount):
        nlv += m_memberInfo[i].byLevel

    return nlv

def GetMemberCanEnterRankbattleQueueCount(self, byMinLevel, byMaxLevel) -> "BYTE":
    app = g_pApp
    byCount = 0

    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized():
            if pPlayer.GetCurWorld() == None:
                continue
            if pPlayer.GetCurWorld().GetTbldat().bDynamic:
                continue

            if pPlayer.GetRankBattleRoomTblidx() != INVALID_TBLIDX:
                continue
            if pPlayer.GetRankBattleRoomId() != INVALID_ROOMID:
                continue
            if pPlayer.GetLevel() < byMinLevel:
                continue
            if pPlayer.GetLevel() > byMaxLevel:
                continue
            if pPlayer.GetDragonballScramble() and app.GetGsChannel() == 0:
                continue

            byCount += 1

    return byCount


def CancelDirectPlay(self, hPc) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == hPc:
            if m_bSkipDirectPlay[i]:  #if already canceled then return
                return

            m_bySkipDirectPlayCount += 1
            m_bSkipDirectPlay[i] = True

            CNtlPacket packet(len(sGU_CHAR_DIRECT_PLAY_CANCEL_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_CHAR_DIRECT_PLAY_CANCEL_NFY
            res.hPc = hPc
            SendMsgToParty(packet)

            break


def ResetPartyDirectPlay(self) -> None:
    m_bySkipDirectPlayCount = 0
    memset(m_bSkipDirectPlay, False, len(m_bSkipDirectPlay))

def IsCancelDirectPlay(self, byPlayerCount) -> "bool":
    if m_bySkipDirectPlayCount >= byPlayerCount:
        ResetPartyDirectPlay()
        return True

    return False

def MemberHasScript(self, scriptId, scripType) -> "bool":
    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized():
            pScript = pPlayer.GetScript(scriptId)
            if pScript and pScript.GetScriptType() == scripType:
                return True

    return False


def ShareQuest(self, hActor, qId) -> None:
    for i in range(0, m_byMemberInfoCount):
        if m_memberInfo[i].hHandle == hActor:
            continue

        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized():
            if pPlayer.GetQuests().CheckQuestCounter(qId) and pPlayer.GetQuests().GetQuestProgress(qId) == None:
                CNtlPacket packet(len(sGU_QUEST_SHARE_NFY))
                res = packet.GetPacketData()
                res.wOpCode = GU_QUEST_SHARE_NFY
                res.wResultCode = 0  #RESULT_SUCCESS
                res.hActor = hActor
                res.tId = qId
                packet.SetPacketLen(len(sGU_QUEST_SHARE_NFY))
                pPlayer.SendPacket(packet)

def RemoveMembersBuffs(self, pPlayer) -> None:
    if pPlayer.GetCurWorld() == None:
        return

    hHandle = pPlayer.GetID()

    for i in range(0, m_byMemberInfoCount):
        pMember = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pMember and pMember.IsInitialized() and pMember.GetID() != hHandle and pMember.GetCurWorld() and pMember.GetCurWorld().GetTbldat().bDynamic:
            pMember.GetBuffManager().RemoveBlessBuffsFromCaster(hHandle)


def InitPartySelect(self, bLastStage, rewardItemIdx) -> None:
    m_rewardItemIdx = rewardItemIdx
    m_bLastStage = bLastStage
    m_bRewardSelectOpen = True
    m_setRewardClaimed.clear()

    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized() and pPlayer.GetCCBD():
            CNtlPacket packet(len(sGU_PARTY_SELECT_STATE_INIT_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_PARTY_SELECT_STATE_INIT_NFY
            res.bySelectState = NTL_PARTY_SELECT_TYPE_CCBD_REWARD
            res.dwParam = rewardItemIdx
            res.bLastStage = bLastStage
            packet.SetPacketLen(len(sGU_PARTY_SELECT_STATE_INIT_NFY))
            pPlayer.SendPacket(packet)

def PartyMemberSelect(self, hPlayer, bySelectState) -> None:
    m_mapRewardSelectState[hPlayer] = bySelectState

    CNtlPacket packet(len(sGU_PARTY_SELECT_STATE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_PARTY_SELECT_STATE_NFY
    res.hTarget = hPlayer
    res.bySelectState = bySelectState
    packet.SetPacketLen(len(sGU_PARTY_SELECT_STATE_NFY))
    SendMsgToPartyExceptOne(packet, hPlayer)

def DecidePartySelect(self) -> None:
    CNtlPacket packet(len(sGU_BATTLE_DUNGEON_REWARD_FINISH_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BATTLE_DUNGEON_REWARD_FINISH_NFY
    packet.SetPacketLen(len(sGU_BATTLE_DUNGEON_REWARD_FINISH_NFY))

    for i in range(0, m_byMemberInfoCount):
        pPlayer = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if pPlayer and pPlayer.IsInitialized() and pPlayer.GetCCBD():
            if m_setRewardClaimed.find(pPlayer.GetID()) != m_setRewardClaimed.end():
                continue  # already took the last stage reward and left

            pPlayer.SendPacket(packet)

            dict.iterator it = m_mapRewardSelectState.find(pPlayer.GetID())
            bySelectState = NTL_PARTY_SELECT_TYPE_CCBD_REWARD

            if it != m_mapRewardSelectState.end():
                bySelectState = it.second

            if m_bLastStage or bySelectState == NTL_PARTY_SELECT_TYPE_CCBD_REWARD:
                GiveRewardAndLeave(pPlayer)
            else:
                CNtlVector destLoc(g_pTableContainer.GetServerConfigTable().GetServerConfigData().sBattleDungeonData.sEnterLoc_NormalStage.sLoc)
                CNtlVector destDir(g_pTableContainer.GetServerConfigTable().GetServerConfigData().sBattleDungeonData.sEnterLoc_NormalStage.sDir)

                pPlayer.StartTeleport(destLoc, destDir, pPlayer.GetWorldID(), TELEPORT_TYPE_DEFAULT, g_pTableContainer.GetServerConfigTable().GetServerConfigData().sBattleDungeonData.directPlay_StageChange, True)

    m_mapRewardSelectState.clear()
    m_setRewardClaimed.clear()
    m_bRewardSelectOpen = False

def ClaimLastStageReward(self, pPlayer) -> None:
    if not IsLastStageRewardOpen() or pPlayer == None or pPlayer.GetCCBD() == None:
        return

    if m_setRewardClaimed.insert(pPlayer.GetID()).second == False:
        return  # clicked exit twice

    CNtlPacket packet(len(sGU_BATTLE_DUNGEON_REWARD_FINISH_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_BATTLE_DUNGEON_REWARD_FINISH_NFY
    packet.SetPacketLen(len(sGU_BATTLE_DUNGEON_REWARD_FINISH_NFY))
    pPlayer.SendPacket(packet)

    GiveRewardAndLeave(pPlayer)

def GiveRewardAndLeave(self, pPlayer) -> None:
    pWorld = pPlayer.GetCurWorld()
    if pWorld:
        CNtlVector destLoc(pWorld.GetTbldat().outWorldLoc)
        destWorldID = pWorld.GetTbldat().outWorldTblidx

        g_pItemManager.CreateItem(pPlayer, m_rewardItemIdx, 1)
        pPlayer.StartTeleport(destLoc, pPlayer.GetCurDir(), destWorldID, TELEPORT_TYPE_WORLD_MOVE)

def CreatePartyInventoryItem(self, pDrop) -> "bool":
    if m_mapPartyInventory.size() >= 3:
        return False

    byInventoryPos = INVALID_BYTE

    #Get free inventory pos
    for i in range(0, 3):
        if m_mapPartyInventory.find(i) == m_mapPartyInventory.end():
            byInventoryPos = i
            break

    if byInventoryPos == INVALID_BYTE:
        return False

    #lock the drop
    pDrop.SetLocked(True)

    partyItem: "sPARTY_ITEM" = None
    partyItem.hHandle = pDrop.GetID()
    partyItem.dwDiceTimeLeft = DBO_MAX_TIME_PARTY_DICE_ITEM
    partyItem.itemInfo.tblidx = pDrop.GetTblidx()
    partyItem.itemInfo.byStackcount = 1
    partyItem.itemInfo.byRank = pDrop.GetRank()
    partyItem.itemInfo.byGrade = pDrop.GetGrade()
    partyItem.itemInfo.byBattleAttribute = pDrop.GetBattleAttribute()
    partyItem.itemInfo.bNeedToIdentify = pDrop.NeedToIdentify()
    memcpy(partyItem.itemInfo.sOptionSet, pDrop.GetOptionSet(), len(sITEM_OPTION_SET))

    m_mapPartyInventory.insert(std.make_pair(byInventoryPos, partyItem))

    return True

def ShareItemDropInOrder(self, pDrop) -> "bool":
    for i in range(0, NTL_MAX_MEMBER_IN_PARTY):  #must not be "m_byMemberInfoCount" otherwise issues when member(s) out of range
        if m_byLastItemOrderPartyIndex == NTL_MAX_MEMBER_IN_PARTY:
            m_byLastItemOrderPartyIndex = 0

        if GetMemberInfo(m_byLastItemOrderPartyIndex).hHandle != INVALID_HOBJECT:
            pPlayer = g_pObjectManager.GetPC(GetMemberInfo(m_byLastItemOrderPartyIndex += 1).hHandle)
            if pPlayer and pPlayer.IsInitialized():
                if pPlayer.IsInRange(pDrop, DBO_VALID_DISTANCE_TO_GET_ITEM_IN_PARTY):
                    if g_pItemManager.CreateItem(pPlayer, pDrop):
                        return True
        else:
            m_byLastItemOrderPartyIndex = 0

    return False

def RollDice(self, hId, byDice) -> None:
    if m_diceProgress.bInventoryDiceInProgress == False:
        return

    for i in range(0, m_diceProgress.byReceivedDiceCount):
        if m_diceProgress.ahPlayerHandle[i] == hId:
            return

        if m_diceProgress.ahPlayerHandle[i] == 0:
            m_diceProgress.ahPlayerHandle[i] = hId
            m_diceProgress.abyDice[i] = byDice

            if byDice == DBO_ITEM_DICE_DICE:
                m_diceProgress.abyDiceResult[i] = m_diceProgress.dice.RollDice()

                if m_diceProgress.abyDiceResult[i] > m_diceProgress.byHighestDice:
                    m_diceProgress.byHighestDice = m_diceProgress.abyDiceResult[i]
                    m_diceProgress.hGainCharHandle = hId
            elif byDice == DBO_ITEM_DICE_RESERVE:
                m_diceProgress.vecReservedPlayerHandle.push_back(hId)
                m_diceProgress += 1.byReservedCount

            #increase counter
            m_diceProgress += 1.byPlayerCount

            #if everyone diced, then end the dice
            if m_diceProgress.byPlayerCount == m_diceProgress.byReceivedDiceCount:
                dict.iterator it = m_mapPartyInventory.find(m_diceProgress.byInventorySlotDiceInProgress)
                if it != m_mapPartyInventory.end():
                    partyItem = it.second

                    DecideDice(partyItem)

            break


def LeaveDice(self, hId) -> None:
    if m_diceProgress.bInventoryDiceInProgress == False:
        return

    bParticipated = False

    #check if player participated in the dice
    for i in range(0, m_diceProgress.byPlayerCount):
        if m_diceProgress.ahPlayerHandle[i] == hId:
            bParticipated = True

            m_diceProgress.ahPlayerHandle[i] = 0
            m_diceProgress.abyDiceResult[i] = 0

            if m_diceProgress.abyDice[i] == DBO_ITEM_DICE_DICE:
                #check if player which has highest dice leaves
                if m_diceProgress.hGainCharHandle == hId:
                    m_diceProgress.byHighestDice = 0  #set highest dice to 0

                    #get new highest dice
                    for ii in range(0, m_diceProgress.byReceivedDiceCount):
                        if m_diceProgress.abyDiceResult[ii] > m_diceProgress.byHighestDice:
                            m_diceProgress.byHighestDice = m_diceProgress.abyDiceResult[ii]
                            m_diceProgress.hGainCharHandle = m_diceProgress.ahPlayerHandle[ii]
            elif m_diceProgress.abyDice[i] == DBO_ITEM_DICE_RESERVE:
                for d in :vector<HOBJECT>.iterator iter = m_diceProgress.vecReservedPlayerHandle.begin(); iter != m_diceProgress.vecReservedPlayerHandle.end(); iter += 1:
                    if *iter == hId:
                        m_diceProgress -= 1.byReservedCount
                        m_diceProgress.vecReservedPlayerHandle.erase(iter)
                        break

            break

    if bParticipated == False:
        #increase dice counter
        m_diceProgress += 1.byPlayerCount

        #if everyone diced, then end the dice
        if m_diceProgress.byPlayerCount == m_diceProgress.byReceivedDiceCount:
            dict.iterator it = m_mapPartyInventory.find(m_diceProgress.byInventorySlotDiceInProgress)
            if it != m_mapPartyInventory.end():
                partyItem = it.second

                DecideDice(partyItem)


def DecideDice(self, partyItem) -> None:
    #printf("DecideDice \n");
    pDrop = g_pItemManager.FindDrop(partyItem.hHandle)
    if pDrop and pDrop.IsInitialized() and pDrop.GetCurWorld():
        #printf("item drop found \n");
        bDestroyItem = True
        bItemCreated = False

        if m_diceProgress.hGainCharHandle != INVALID_HOBJECT:
            player = g_pObjectManager.GetPC(m_diceProgress.hGainCharHandle)
            if player and player.IsInitialized():
                if g_pItemManager.CreateItem(player, pDrop) == True:
                    bItemCreated = True
                else:
                    player.GetClientSession().SendResultcode(818)  # GAME_ITEM_INVEN_FULL


        if bItemCreated == False and m_diceProgress.byReservedCount > 0:
            player = g_pObjectManager.GetPC(m_diceProgress.vecReservedPlayerHandle[RandomRange(0, m_diceProgress.byReservedCount - 1)])
            if player and player.IsInitialized():
                if g_pItemManager.CreateItem(player, pDrop) == True:
                    bItemCreated = True
                else:
                    player.GetClientSession().SendResultcode(818)  # GAME_ITEM_INVEN_FULL


        CNtlPacket packet(len(sGU_ITEM_DICE_RESULT_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_ITEM_DICE_RESULT_NFY
        res.hItemHandle = partyItem.hHandle
        res.bCancelDice = (bItemCreated == True) ? False:True
        res.hGainCharHandle = m_diceProgress.hGainCharHandle

        for i in range(0, m_diceProgress.byReceivedDiceCount):
            if m_diceProgress.ahPlayerHandle[i] != 0:
                res.hCharHandle[res.byDiceCount] = m_diceProgress.ahPlayerHandle[i]
                res.byDice[res.byDiceCount] = m_diceProgress.abyDice[i]
                res.byDiceNum[res.byDiceCount] = m_diceProgress.abyDiceResult[i]

                res += 1.byDiceCount

        packet.SetPacketLen(len(sGU_ITEM_DICE_RESULT_NFY))

        for i in range(0, res.byDiceCount):
            player = g_pObjectManager.GetPC(res.hCharHandle[i])
            if player and player.IsInitialized():
                player.SetItemDice(False)
                player.SendPacket(packet)

        if bDestroyItem:
            pDrop.SetLocked(False)  #unlock item
            g_pItemManager.DestroyItemDropOverTime(pDrop)

    #remove item from party inventory
    m_mapPartyInventory.erase(m_diceProgress.byInventorySlotDiceInProgress)

    #init dice in progress
    m_diceProgress.Init()
