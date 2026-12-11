# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_TU.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_TU.cpp` (555 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_TU.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		:
#
# Desc         : 커뮤니티 서버 패킷 핸들

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)

# cleint
from PetitionManager import *  # noqa: F403 (it is fine)
from GMChatGui import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# chatting server packethandler

def PacketHandler_TSChatEnterRes(pPacket) -> None:
    pEnterRes = pPacket

    if pEnterRes.wResultCode != CHAT_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pEnterRes.wResultCode, "").c_str())
        return

def PacketHandler_TSChatDisconnectNfy(pPacket) -> None:
    # 커뮤니티 서버 끊겼을 때는 아무런 처리를 하지 않기로 하였다.
    # 길드, 천하제일무도회, 채팅 등의 제약사항이 생긴다
    #sTU_DISCONNECTED_NFY* pEnterRes = (sTU_DISCONNECTED_NFY*)pPacket;

    pConnectData = GetDboGlobal().GetConnectData()
    pConnectData.sChatCon.bBanishment = True

def PacketHandler_TSChatMsgSay(pPacket) -> None:
    pMsgSay = pPacket

    # 블랙리스트(차단) 체크
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsgSay.awchSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_GENERAL, pMsgSay.awchSenderCharName, pMsgSay.wMessageLengthInUnicode, pMsgSay.awchMessage, pMsgSay.hSubject)

def PacketHandler_TSChatMsgShout(pPacket) -> None:
    pMsgShout = pPacket

    # 블랙리스트(차단) 체크
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsgShout.awchSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_SHOUT, pMsgShout.awchSenderCharName, pMsgShout.wMessageLengthInUnicode, pMsgShout.awchMessage, pMsgShout.hSubject)

def PacketHandler_TSChatMsgWhisper(pPacket) -> None:
    pMsgWhisper = pPacket

    if pMsgWhisper.bIsMessageFromYou == False:
        if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsgWhisper.uCharName.wszMessageSenderCharName):
            return

        CDboEventGenerator.SayMessage(CHAT_TYPE_WHISPER, pMsgWhisper.uCharName.wszMessageSenderCharName, pMsgWhisper.wMessageLengthInUnicode, pMsgWhisper.awchMessage)
    else:
        CDboEventGenerator.SayMessage(CHAT_TYPE_WHISPER, pMsgWhisper.uCharName.wszMessageReceiverCharName, pMsgWhisper.wMessageLengthInUnicode, pMsgWhisper.awchMessage, 1)

def PacketHandler_TSChatMsgWhisperFailNfy(pPacket) -> None:
    pMsgWhisperFail = pPacket

    GetAlarmManager().FormattedAlarmMessage( "DST_CHAT_FAIL_TO_WHISPER_NO_TARGET", False, None, pMsgWhisperFail.awchReceiverCharName )

def PacketHandler_TSChatMsgParty(pPacket) -> None:
    pMsgParty = pPacket

    # 블랙리스트(차단) 체크
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsgParty.awchSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_PARTY, pMsgParty.awchSenderCharName, pMsgParty.wMessageLengthInUnicode, pMsgParty.awchMessage, pMsgParty.hSubject)

    if pMsgParty.byChattingType == DBO_CHATTING_TYPE_PARTY_NOTICE:
        CDboEventGenerator.GroupNotify(GROUP_NOTIFY_PARTY, pMsgParty.awchMessage)

def PacketHandler_TSChatMsgGuild(pPacket) -> None:
    pMsgGuild = pPacket

    # 블랙리스트(차단) 체크
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsgGuild.wszSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_GUILD, pMsgGuild.wszSenderCharName, pMsgGuild.wMessageLengthInUnicode, pMsgGuild.awchMessage)

    if pMsgGuild.byChattingType == DBO_CHATTING_TYPE_GUILD_SCRAMBLE_NOTICE:
        CDboEventGenerator.GroupNotify(GROUP_NOTIFY_GUILD, pMsgGuild.awchMessage)

def PacketHandler_TSChatMsgTrade(pPacket) -> None:
    pMsg = pPacket

    # Blacklist (block) check
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsg.awchSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_TRADE, pMsg.awchSenderCharName, pMsg.wMessageLengthInUnicode, pMsg.awchMessage, pMsg.hSubject, pMsg.serverChannelId)

def PacketHandler_TSChatMsgFindParty(pPacket) -> None:
    pMsg = pPacket

    # Blacklist (block) check
    if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pMsg.awchSenderCharName):
        return

    CDboEventGenerator.SayMessage(CHAT_TYPE_FIND_PARTY, pMsg.awchSenderCharName, pMsg.wMessageLengthInUnicode, pMsg.awchMessage, pMsg.hSubject, pMsg.serverChannelId)

def PacketHandler_TSPetitionUserInsertRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_PETITION_USER_INSERT_RES)
    CDboEventGenerator.PetitionEvent(PETITON_ENABLE_PETITON_GUI)

    # 유저가 보낸 진정이 접수 됬는지 여부
    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_PETITION_USER_INSERT_RES"), True )
        return

    GetPetitionManager().SetPetitionID(pResult.petitionID)
    CDboEventGenerator.PetitionEvent(PETITON_REQUEST_OK)
    CDboEventGenerator.PetitionEvent(PETITON_CLOSE_DILAOG)

def PacketHandler_TSPetitionModifyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_PETITION_CONTENT_MODIFY_RES)
    CDboEventGenerator.PetitionEvent(PETITON_ENABLE_PETITON_GUI)

    # 이미 보낸 진정의 수정 결과
    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_PETITION_CONTENT_MODIFY_RES"), True )
        return

    CDboEventGenerator.PetitionEvent(PETITON_MODIFY_OK)
    CDboEventGenerator.PetitionEvent(PETITON_CLOSE_DILAOG)

def PacketHandler_TSPetitionUserCancelRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_PETITION_USER_CANCEL_RES)

    # 진정 취소
    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_PETITION_USER_CANCEL_RES"), True )
        return

    GetPetitionManager().FinishPetition()

    CDboEventGenerator.PetitionEvent(PETITON_CANCEL)
    CDboEventGenerator.PetitionEvent(PETITON_CLOSE_DILAOG)

def PacketHandler_TSPetitionFinishNfy(pPacket) -> None:
    #sTU_PETITION_FINISH_NFY* pResult = (sTU_PETITION_FINISH_NFY*)pPacket;

    GetPetitionManager().FinishPetition()

    CDboEventGenerator.PetitionEvent(PETITON_FINISH)
    CDboEventGenerator.PetitionEvent(PETITON_CLOSE_DILAOG)

def PacketHandler_TSPetitionChatStartReq(pPacket) -> None:
    # GM으로 부터 GM 채팅 요청을 받았다.
    pResult = pPacket

    GetPetitionManager().StartGMChatting(pResult.petitionID, pResult.gmAccountID, pResult.awchGMCharName_Consult, pResult.bNeedSatisfactionRate)
    CDboEventGenerator.PetitionEvent(PETITON_CHATTING_START)

def PacketHandler_TSPetitionChatGMSayReq(pPacket) -> None:
    # GM으로 부터 GM 채팅 메세지를 받았다
    pResult = pPacket

    if GetPetitionManager().GetChattingGMID() == INVALID_ACCOUNTID:
        # TU_PETITION_CHAT_START_REQ패킷을 유저가 아직 받지 않았다
        GetDboGlobal().GetChatPacketGenerator().SendPetitionChatGMSayRes(PETITION_NOT_STARTED_CLEINT_GM_CHAT, pResult.gmAccountID)
        return

    if GetPetitionManager().GetChattingGMID() != pResult.gmAccountID:
        # 이미 채팅중인 GM의 ID가 아니다
        GetDboGlobal().GetChatPacketGenerator().SendPetitionChatGMSayRes(PETITION_DIFFERENT_CHAATING_GM_ID, pResult.gmAccountID)
        return

    GetDboGlobal().GetChatPacketGenerator().SendPetitionChatGMSayRes(CHAT_SUCCESS, pResult.gmAccountID)

    pGMChatGui = CGMChatGui( GetDialogManager().GetDialog(DIALOG_GM_CHATTING) )
    if not pGMChatGui:
        return

    pGMChatGui.SetGMText( pResult.awchMessage )

def PacketHandler_TSPetitionChatUserSayRes(pPacket) -> None:
    # GM에게 보낸 자신의 메세지의 결과
    pResult = pPacket

    if pResult.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_PETITION_CHAT_USER_SAY_RES"), True )
        return

def PacketHandler_TSPetitionChatGMEndNfy(pPacket) -> None:
    # GM이 GM 채팅을 종료하였다
    #sTU_PETITION_CHAT_GM_END_NFY* pResult = (sTU_PETITION_CHAT_GM_END_NFY*)pPacket;

    CDboEventGenerator.PetitionEvent(PETITON_CHATTING_END)
    GetPetitionManager().EndGMChatting()

def PacketHandler_TUFreind_Add_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_FRIEND_ADD_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        CNtlSLEventGenerator.FriendAddRes(pResult.wResultCode, pResult.wchName, pResult.targetID)
        GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_FRIEND_ADD_RESULT", False, None, pResult.wchName)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_FRIEND_ADD_RES").c_str(), True)

def PacketHandler_TUFriend_Del_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_FRIEND_DEL_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        CNtlSLEventGenerator.FriendDelRes(pResult.wResultCode, pResult.targetID)
        GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_FRIEND_DEL_RESULT", False, None, pResult.wchName)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_FRIEND_DEL_RES").c_str(), True)

def PacketHandler_TUFriend_Move_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_FRIEND_MOVE_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        CNtlSLEventGenerator.FriendMoveRes(pResult.wResultCode, pResult.targetID)
        GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_FRIEND_MOVE_RESULT", False, None, pResult.wchName)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_FRIEND_MOVE_RES").c_str(), True)

def PacketHandler_TUFriend_List_Info(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.FriendListInfo(pResult.byCount, pResult.asInfo)

def PacketHandler_TUFriend_BlackAdd_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_FRIEND_BLACK_ADD_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        CNtlSLEventGenerator.BlackListAddRes(pResult.wResultCode, pResult.wchName, pResult.targetID)
        GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_BLACK_ADD_RESULT", False, None, pResult.wchName)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_FRIEND_BLACK_ADD_RES").c_str(), True)

def PacketHandler_TUFriend_BlackDel_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_FRIEND_BLACK_DEL_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        CNtlSLEventGenerator.BlackListDelRes(pResult.wResultCode, pResult.targetID)
        GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_BLACK_DEL_RESULT", False, None, pResult.wchName)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "TU_FRIEND_BLACK_DEL_RES").c_str(), True)

def PacketHandler_TUFriend_Info(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.FriendInfo(pResult.sInfo, pResult.bIsFirst)

def PacketHandler_TUFriend_Info_Change(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.FriendInfoChange(pResult.targetID, pResult.byChangeType, pResult.dwChangeValue)


def PacketHandler_TUBudokai_Notice_Nfy(pPacket) -> None:
    pNotify = pPacket

    if pNotify.byNoticeType == BUDOKAI_NOTICE_GM:
        if pNotify.sGmNotice.byNoticeLength > BUDOKAI_MAX_NOTICE_LENGTH:
            return

        awcBuffer = [None] * BUDOKAI_MAX_NOTICE_LENGTH+1  # was WCHAR[BUDOKAI_MAX_NOTICE_LENGTH+1]

        .CopyMemory( awcBuffer, pNotify.sGmNotice.wszNotice, len(WCHAR) * pNotify.sGmNotice.byNoticeLength )
        awcBuffer[pNotify.sGmNotice.byNoticeLength/len(WCHAR)] = L'\0'

        CDboEventGenerator.NotifyMessage( SDboEventNotify.NPC, awcBuffer )

    CNtlSLEventGenerator.BudokaiNoticeNfy(pNotify.byNoticeType, pNotify.tblidxNotice, void(pNotify.sGmNotice.wszNotice))

def PacketHandler_TUBudokaiTournamentIndividualListRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES )

    pList = pPacket

    if pList.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pList.wResultCode, "TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_LIST_RES"), True )
        return

    CDboEventGenerator.BudokaiTournamentIndividualList( pList.wEntryTeam, pList.byMatchDataCount, pList.wMatchData, pList.sData )

def PacketHandler_TUBudokaiTournamentIndividualInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES )

    pInfo = pPacket

    if pInfo.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pInfo.wResultCode, "TU_BUDOKAI_TOURNAMENT_INDIVIDUAL_INFO_RES"), True )
        return

    CDboEventGenerator.BudokaiTournamentIndividualInfo( pInfo.awTeamType, pInfo.sData )

def PacketHandler_TUBudokaiTournamentTeamListRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES )

    pList = pPacket

    if pList.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pList.wResultCode, "TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES"), True )
        return

    CDboEventGenerator.BudokaiTournamentTeamList( pList.wEntryTeam, pList.byMatchDataCount, pList.wMatchData, pList.sData )

def PacketHandler_TUBudokaiTournamentTeamInfoRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( TU_BUDOKAI_TOURNAMENT_TEAM_INFO_RES )

    pInfo = pPacket

    if pInfo.wResultCode != CHAT_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pInfo.wResultCode, "TU_BUDOKAI_TOURNAMENT_TEAM_LIST_RES"), True )
        return

    CDboEventGenerator.BudokaiTournamentTeamInfo( pInfo.awTeamType, pInfo.sData )

def PacketHandler_CharNameChangedNfy(pPacket) -> None:
    pResult = pPacket

    CNtlSLEventGenerator.ChangeCharName(pResult.targetID, pResult.wszCharName, pResult.wszOldCharName)

def PacketHandler_TUBroadCastRes(pPacket) -> None:
    pResult = pPacket

    CDboEventGenerator.BroadCast(pResult.byMsgType, pResult.sData)

def PacketHandler_TUWaguMachinesInfo(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_HLS_SLOT_MACHINE_INFO_RES)

    pResult = pPacket

    sData: "SDboEventWaguMachineInfo" = None

    sData.byMachineCount = pResult.byMachineCount
    sData.byType = pResult.byType
    memcpy(sData.bOnOff, pResult.bOnOff, len(int) * 4)
    memcpy(sData.byCoin, pResult.byCoin, len(BYTE) * 4)
    memcpy(sData.ItemTblidx, pResult.ItemTblidx, len(TBLIDX) * 4 * 10)
    memcpy(sData.wCurrentCapsule, pResult.wCurrentCapsule, len(WORD) * 4)
    memcpy(sData.wMaxCapsule, pResult.wMaxCapsule, len(WORD) * 4)
    memcpy(sData.wMachineIndex, pResult.wMachineIndex, len(WORD) * 4)
    memcpy(sData.wWaitingTime, pResult.wWaitingTime, len(WORD) * 4)

    CDboEventGenerator.WaguMachinesInfo(sData)

def PacketHandler_TUWaguMachineWinnerInfo(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_HLS_SLOT_MACHINE_WINNER_INFO_RES)

    pResult = pPacket

    sData: "SDboEventWaguWinnerInfo" = None

    sData.byInfoCount = pResult.byInfoCount
    sData.wMachineIndex = pResult.wMachineIndex
    memcpy(sData.nWinnerIndex, pResult.nWinnerIndex, len(pResult.nWinnerIndex))
    memcpy(sData.wszPlayer, pResult.wszPlayer, len(pResult.wszPlayer))
    memcpy(sData.wWinCount, pResult.wWinCount, len(pResult.wWinCount))
    memcpy(sData.nExtractTime, pResult.nExtractTime, len(pResult.nExtractTime))

    CDboEventGenerator.WaguWinnerInfoRes(sData)

def PacketHandler_TUWaguMachineExcuteRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(TU_HLS_SLOT_MACHINE_EXTRACT_RES)

    pResult = pPacket

    if pResult.wResultCode == CHAT_SUCCESS:
        pData: "SDboEventWaguExcuteRes" = None
        for i in range(0, 10):
            pData.byRanking[i] = pResult.byRanking[i]
            pData.bySetCount[i] = pResult.bySetCount[i]
            pData.byStackCount[i] = pResult.byStackCount[i]
            pData.ItemTblidx[i] = pResult.ItemTblidx[i]

        pData.wNewWaguWaguPoints = pResult.wNewWaguWaguPoints
        pData.byReallyExtractCount = pResult.byReallyExtractCount
        pData.wMachineIndex = pResult.wMachineIndex

        CDboEventGenerator.WaguMachinesExcuteRes(pData)
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GAME_FAIL"), True)

def PacketHandler_TUWaguCoinUpdateInfo(pPacket) -> None:
    pResult = pPacket

    Logic_SetWaguCoin(pResult.wWaguWaguCoin)
    CDboEventGenerator.HlsCoinUpdateInfo(pResult.wWaguWaguCoin, 0)

def PacketHandler_TUEventCoinUpdateInfo(pPacket) -> None:
    pResult = pPacket

    Logic_SetEventCoin(pResult.wEventCoin)
    CDboEventGenerator.HlsCoinUpdateInfo(pResult.wEventCoin, 1)
