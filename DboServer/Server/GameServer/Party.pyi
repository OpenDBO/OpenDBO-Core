# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Party.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Party.h` (323 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_PARTY_H__  (preprocessor? i barely know her)
__INC_DBOG_PARTY_H__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)
from NtlPartyDungeon import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CUltimateDungeon = object  # forward declaration (python: "what is a forward declaration")
CBattleDungeon = object  # forward declaration (python: "what is a forward declaration")
CWorld = object  # forward declaration (python: "what is a forward declaration")
CScriptAlgoObject = object  # forward declaration (python: "what is a forward declaration")
from ControlScriptGlobal.h_.._enum_eSSD_SCRIPT_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)
CItemDrop = object  # forward declaration (python: "what is a forward declaration")

class CParty(EventableObject):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def AddPartyMember(self, player) -> "bool": ...
    def LeaveParty(self, player) -> None: ...

    def SetMemberInfo(self, pPlayer, nMemberCount) -> None: ...

    def IsMemberInsideGuild(self) -> "bool": ...

    def GetPartyLeaderID(self) -> "HOBJECT":
        return m_hLeader
    def SetPartyLeaderID(self, Leader) -> None:
        m_hLeader = Leader
    def UpdatePartyLeader(self, newLeader) -> None: ...

    def KickPartyMember(self, kickedplayer) -> None: ...

    def ShareTarget(self, pTarget, bySlot) -> None: ...
    def RemoveTargetMark(self, hTarget) -> None: ...

    def SetItemLootingMethod(self, byMethod) -> None: ...
    def SetZeniLootingMethod(self, byMethod) -> None: ...
    def SetItemLootingMethodRank(self, byRank) -> None: ...

    def GetItemLootingMethod(self) -> "BYTE":
        return m_byItemLootingMethod
    def GetZeniLootingMethod(self) -> "BYTE":
        return m_byZennyLootingMethod
    def GetItemLootingMethodRank(self) -> "BYTE":
        return m_byItemRank

    def GetPartyID(self) -> "PARTYID":
        return m_partyID
    def SetPartyID(self, id) -> None:
        m_partyID = id
    def SetPartyName(self, name) -> None: ...
    def GetPartyName(self) -> "WCHAR":
        return m_awchPartyName

    def GetPartyMemberCount(self) -> "BYTE":
        return m_byMemberInfoCount

    def GetMemberInfo(self, slot) -> "sPARTY_MEMBER_INFO":
        return m_memberInfo[slot]

    def GetPartyMemberSlot(self, hMember) -> "BYTE": ...

    def SetMemberCount(self, bIsPlus) -> None: ...

    def IsPartyMember(self, hTarget) -> "bool": ...

    def SetMemberLP(self, player) -> None: ...
    def SetMemberEP(self, player) -> None: ...
    def SetMemberLpEp(self, player) -> None: ...

    def UpdateMemberLocation(self, player) -> None: ...
    def UpdateMemberLevel(self, player) -> None: ...
    def UpdateMemberClass(self, player) -> None: ...

    def GetPartyBuffInfo(self, player) -> None: ...

    #send msg(packet)
    def SendMsgToParty(self, pPacket) -> None: ...
    def SendMsgToPartyExceptOne(self, pPacket, hHandle) -> None: ...

    def BroadcastWithinRange(self, pPacket, pSender, fRange) -> None: ...

    def AddEventIdToAll(self, dwEventID) -> None: ...
    def AddEventIdToWithinRange(self, dwEventID, pSender, fRange) -> None: ...

    #party aggro
    def UpdatePartyAggro(self, hSubject, pPacket) -> None: ...

    #party tp
    def StartPartyTeleport(self, player) -> None: ...


    def EnterDungeon(self, pPartyLeader, pDungeon, pWorld, pScript) -> None: ...
    def EnterBattleDungeon(self, pPartyLeader, pDungeon, pWorld, pScript) -> None: ...

    def ShareZeniDropInParty(self, pPlayer, dwZeni) -> None: ...

    def IsSomeoneInDynamic(self, destWorldId) -> "bool": ...

    def IsEveryoneInLeaderRange(self, pLeader, fRange) -> "bool": ...

    def GetPlayer(self, bySlot) -> "CPlayer": ...

    #Rank battle
    def RegisterRankBattle(self, hObject, roomTblidx) -> "bool": ...
    def SetRankBattleRoomID(self, roomId) -> None:
        m_rankBattleInfo.roomId = roomId
    def GetRankBattleRoomId(self) -> "ROOMID":
        return m_rankBattleInfo.roomId
    def GetRankBattleRoomTblidx(self) -> "TBLIDX":
        return m_rankBattleInfo.rankBattleTblidx
    def LeaveRankBattleQueue(self) -> None: ...
    def PlayerCancelRankTeleport(self, hId) -> None: ...
    def GetRankBattleMemberCount(self) -> "BYTE":
        return m_rankBattleInfo.byMemberCount
    def GetRankBattlePlayer(self, bySlot) -> "CPlayer": ...
    def ResetRankBattleInfo(self) -> None: ...

    def GetPartyLevel(self) -> "int": ...
    def GetMemberCanEnterRankbattleQueueCount(self, byMinLevel, byMaxLevel) -> "BYTE": ...


    def CancelDirectPlay(self, hPc) -> None: ...
    def ResetPartyDirectPlay(self) -> None: ...
    def IsCancelDirectPlay(self, byPlayerCount) -> "bool": ...

    def MemberHasScript(self, scriptId, scripType) -> "bool": ...

    def ShareQuest(self, hActor, qId) -> None: ...

    # template <class Func> void ForEachOnlineMember(Func & f)  (duck typing has entered the chat)

    # private:  (we are all consenting adults here)

    def RemoveMembersBuffs(self, pPlayer) -> None: ...  # remove all buffs from party members which were given from pPlayer

    # private:  (we are all consenting adults here)

    self.m_awchPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
    self.m_partyID: "PARTYID" = None

    self.m_hLeader: "HOBJECT" = None

    self.m_byItemLootingMethod: "BYTE" = None
    self.m_byZennyLootingMethod: "BYTE" = None
    self.m_byItemRank: "BYTE" = None

    self.m_sharetargetInfo = [None] * NTL_MAX_SHARETARGET_COUNT  # was sSHARETARGET_INFO[NTL_MAX_SHARETARGET_COUNT]

    self.m_byMemberInfoCount: "BYTE" = None
    self.m_memberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was sPARTY_MEMBER_INFO[NTL_MAX_MEMBER_IN_PARTY]

    self.m_eDiff: "ePARTY_DUNGEON_STATE" = None

    self.m_rankBattleInfo: "sRANKBATTLE_ROOMINFO_PARTY" = None

    self.m_bySkipDirectPlayCount: "BYTE" = None
    self.m_bSkipDirectPlay = [None] * NTL_MAX_MEMBER_IN_PARTY  # was bool[NTL_MAX_MEMBER_IN_PARTY]

    # public:  (we are all consenting adults here)

    def SetDungeonDiff(self, eDiff) -> None: ...
    def GetDungeonDiff(self) -> "BYTE":
        return m_eDiff

    def InitDungeon(self) -> None: ...


    # private:  (we are all consenting adults here)
    self.bIsInPartySearch: "bool" = None

    # public:  (we are all consenting adults here)
    def SetPartySearch(self, b) -> None:
        bIsInPartySearch = b
    def IsInPartySearch(self) -> "BYTE":
        return bIsInPartySearch


    #party select (used for ccbd)
    # public:  (we are all consenting adults here)

    def InitPartySelect(self, bLastStage, rewardItemIdx) -> None: ...
    def PartyMemberSelect(self, hPlayer, bySelectState) -> None: ...
    def DecidePartySelect(self) -> None: ...  #return true when not last stage and decide next stage

    # last stage: a member who clicks exit takes the reward and leaves alone, the others stay
    def IsLastStageRewardOpen(self) -> "bool":
        return m_bRewardSelectOpen and m_bLastStage
    def ClaimLastStageReward(self, pPlayer) -> None: ...

    # private:  (we are all consenting adults here)

    def GiveRewardAndLeave(self, pPlayer) -> None: ...

    self.m_rewardItemIdx: "TBLIDX" = None
    self.m_bLastStage: "bool" = None
    self.m_bRewardSelectOpen: "bool" = None
    dict m_mapRewardSelectState
    self.m_setRewardClaimed: "set" = None

    #party inventory
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sPARTY_ITEM:
        self.dwDiceTimeLeft: "DWORD" = None
        self.hHandle: "HOBJECT" = None
        self.itemInfo: "sITEM_PROFILE" = None

    dict m_mapPartyInventory


    @dataclass  # was a struct
    class sDICE_PROGRESS:
        def Init(self) -> None:
            bInventoryDiceInProgress = False
            byInventorySlotDiceInProgress = INVALID_BYTE
            byReceivedDiceCount = 0
            byPlayerCount = 0
            memset(ahPlayerHandle, None, len(ahPlayerHandle))
            memset(abyDiceResult, None, len(abyDiceResult))
            hGainCharHandle = INVALID_HOBJECT
            byHighestDice = 0
            byReservedCount = 0
            vecReservedPlayerHandle.clear()
            dice.Init()

        #dice manager
        self.dice: "CDiceManager" = None

        self.bInventoryDiceInProgress: "bool" = None
        self.byInventorySlotDiceInProgress: "BYTE" = None
        self.hInventoryItemHandleDiceInProgress: "HOBJECT" = None

        self.byReceivedDiceCount: "BYTE" = None  #amount players received the dice
        self.byPlayerCount: "BYTE" = None  #amount players participated in the dice
        self.ahPlayerHandle = [None] * NTL_MAX_MEMBER_IN_PARTY  # was HOBJECT[NTL_MAX_MEMBER_IN_PARTY]
        self.abyDiceResult = [None] * NTL_MAX_MEMBER_IN_PARTY  # was BYTE[NTL_MAX_MEMBER_IN_PARTY]
        self.abyDice = [None] * NTL_MAX_MEMBER_IN_PARTY  # was BYTE[NTL_MAX_MEMBER_IN_PARTY]
        self.hGainCharHandle: "HOBJECT" = None
        self.byHighestDice: "BYTE" = None
        self.byReservedCount: "BYTE" = None
        self.vecReservedPlayerHandle: "list" = None


    self.m_byLastItemOrderPartyIndex: "BYTE" = None

    # public:  (we are all consenting adults here)

    def CreatePartyInventoryItem(self, pDrop) -> "bool": ...
    def ShareItemDropInOrder(self, pDrop) -> "bool": ...

    def RollDice(self, hId, byDice) -> None: ...
    def LeaveDice(self, hId) -> None: ...

    def DecideDice(self, partyItem) -> None: ...

    def GetDiceItemHandle(self) -> "HOBJECT":
        return m_diceProgress.hInventoryItemHandleDiceInProgress


from ObjectManager.h_..temp import *  # noqa: F403 (it is fine)

def ForEachOnlineMember(self, f) -> None:
    for i in range(0, m_byMemberInfoCount):
        player = g_pObjectManager.GetPC(m_memberInfo[i].hHandle)
        if player:
            f(player)





# PARTY MANAGER
class CPartyManager(CNtlSingleton<CPartyManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_PartyHandler: "PARTYID" = None
    self.m_vPartyHandlerVec: "list" = None

    dict m_map_Party


    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def CreateParty(self, pLeader, name, bSendCreatePartyPacket=False) -> "CParty": ...
    def GetParty(self, partyid) -> "CParty": ...
    def DisbandParty(self, party) -> None: ...

    def GetPartyCount(self) -> "int":
        return m_map_Party.size()

    def CleanMark(self, pSetMarkedByEnemyParty, hTarget) -> None: ...

    def CreatePartyID(self) -> "PARTYID": ...
    def DeletePartyID(self, partyID) -> None: ...

    def BudokaiCreateParty(self, pPlayer, teamName, leaderCharId) -> None: ...


GetPartyManager = lambda : CPartyManager.GetInstance()
g_pPartyManager = GetPartyManager()


# #endif
