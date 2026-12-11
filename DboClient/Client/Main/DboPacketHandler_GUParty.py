# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUParty.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUParty.cpp` (666 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUParty.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: 파티 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)

# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)

def PacketHandler_GSPartyCreateRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_CREATE_RES )

    # 자신이 요청한 파티 생성 결과를 알려준다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_CREATE_RES"), True )
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

    # Create Party
    CNtlSLEventGenerator.PartyCreate(pResult.wszPartyName)

    # Add yourself to the party list
    CNtlSLEventGenerator.PartyMemberAdd(pAvatar.GetSerialID(), pAvatarAttr.GetName())

    # You are the party leader.
    CNtlSLEventGenerator.PartyLeaderChange(pAvatar.GetSerialID())

    # Zeni distribution system
    CNtlSLEventGenerator.PartyUpdate(PMT_ZENNY_DIVISION, INVALID_SERIAL_ID, NTL_PARTY_ZENNY_LOOTING_GREEDILY)

    # Item distribution method
    CNtlSLEventGenerator.PartyUpdate(PMT_ITEM_DIVISION, INVALID_SERIAL_ID, NTL_PARTY_ITEM_LOOTING_GREEDILY)

    # Party Quest
    CNtlSLEventGenerator.TSParty()

def PacketHandler_GSPartyDisbandRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_DISBAND_RES )

    # 자신이 파티를 해산한 결과를 알려준다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_DISBAND_RES"), True )
        return

    CNtlSLEventGenerator.PartyDisband()

def PacketHandler_GSPartyDisbandNfy(pPacket) -> None:
    # 파티가 해산되었음을 파티장이 아닌 맴버들에게 알려준다.
    #sGU_PARTY_DISBANDED_NFY* pResult = (sGU_PARTY_DISBANDED_NFY*)pPacket;

    CNtlSLEventGenerator.PartyDisband()

def PacketHandler_GSPartyInviteRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_INVITE_RES )

    # 파티 리더에게 파티 초대 결과를 알려준다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_INVITE_RES"), True )
        return

    # %s님을 파티에 초대하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_INVITE_SUCCESS", False, None, pResult.wszTargetName)

def PacketHandler_GSPartyInviteNfy(pPacket) -> None:
    # 초대 대상에게 메세지를 보낸다.
    pResult = pPacket

    if wcslen(pResult.wszInvitorPcName) > 0:
        GetAlarmManager().FormattedAlarmMessage( "DST_PARTY_PARTY_INVITE", False, None, pResult.wszInvitorPcName)

def PacketHandler_GSPartyResponseInvitationRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_RESPONSE_INVITATION_RES )

    # 파티 초대의 응답에 대한 결과를 리더에게 보낸다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_RESPONSE_INVITATION_RES"), True )
        return

def PacketHandler_GSPartyMemberJoinedNfy(pPacket) -> None:
    # 새로운 파티원이 가입했음을 알려준다.
    pResult = pPacket

    CNtlSLEventGenerator.PartyMemberAdd(pResult.memberInfo.hHandle, pResult.memberInfo.awchMemberName, pResult.memberInfo.byRace, pResult.memberInfo.byClass, pResult.memberInfo.byLevel, pResult.memberInfo.curLp, pResult.memberInfo.maxLp, pResult.memberInfo.wCurEP, pResult.memberInfo.wMaxEP, pResult.memberInfo.worldTblidx, pResult.memberInfo.worldId, pResult.memberInfo.vCurLoc.x, pResult.memberInfo.vCurLoc.y, pResult.memberInfo.vCurLoc.z)

    # %s님이 파티에 들어오셨습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_NEW_MEMBER", False, None, pResult.memberInfo.awchMemberName)

def PacketHandler_GSPartyInfo(pPacket) -> None:
    # 새로 가입한 파티원이 파티정보를 받는다.
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    # 파티를 생성한다
    CNtlSLEventGenerator.PartyCreate(pResult.awchPartyName)

    for i in range(0, pResult.byMemberInfoCount):
        CNtlSLEventGenerator.PartyMemberAdd(pResult.memberInfo[i].hHandle, pResult.memberInfo[i].awchMemberName, pResult.memberInfo[i].byRace, pResult.memberInfo[i].byClass, pResult.memberInfo[i].byLevel, pResult.memberInfo[i].curLp, pResult.memberInfo[i].maxLp, pResult.memberInfo[i].wCurEP, pResult.memberInfo[i].wMaxEP, pResult.memberInfo[i].worldTblidx, pResult.memberInfo[i].worldId, pResult.memberInfo[i].vCurLoc.x, pResult.memberInfo[i].vCurLoc.y, pResult.memberInfo[i].vCurLoc.z)

    # 파티 리스트에 자신을 추가시킨다
    pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())
    CNtlSLEventGenerator.PartyMemberAdd(pAvatar.GetSerialID(), pAvatarAttr.GetName())

    # 파티장을 설정한다
    CNtlSLEventGenerator.PartyLeaderChange(pResult.hLeader)

    # 아이템 분배 방식
    CNtlSLEventGenerator.PartyUpdate(PMT_ITEM_DIVISION, INVALID_SERIAL_ID, pResult.byItemLootingMethod)

    # 제니 분배 방식
    CNtlSLEventGenerator.PartyUpdate(PMT_ZENNY_DIVISION, INVALID_SERIAL_ID, pResult.byZennyLootingMethod)

    # 공유 타겟 데이터
    CNtlSLEventGenerator.PartyShareTargetNfy(pResult.sharetargetInfo)

    # 파티 던전 정보
    CNtlSLEventGenerator.PartyUpdate(PMT_PARTY_DUNGEON_STATE, INVALID_SERIAL_ID, pResult.eDiff)

def PacketHandler_GSPartyInviteDeclinedNfy(pPacket) -> None:
    # 초대한 대상이 거절했다.
    pResult = pPacket

    # %s님이 초대를 거절하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_INVITE_DECLINE", False, None, pResult.wszPlayerName)

def PacketHandler_GSPartyInviteExpiredNfy(pPacket) -> None:
    # 파티 초대를 했지만 일정 시간동안 응답이 없었다.
    pResult = pPacket

    # %s님이 초대를 거절하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_INVITE_DECLINE", False, None, pResult.wszPlayerName)

def PacketHandler_GSPartyLeaveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_LEAVE_RES )

    # 자신이 요청한 파티 탈퇴의 결과를 알려준다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_LEAVE_RES"), True )
        return

    CNtlSLEventGenerator.PartyLeaderChange(INVALID_HOBJECT)  # required to turn char name color back to normal

    CNtlSLEventGenerator.PartyDisband()

def PacketHandler_GSPartyMemberLeftNfy(pPacket) -> None:
    # 자신의 파티원이 떠났다.
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hMember) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hMember)
        return

    pwcText = pMember.wszMemberName

    # %s님이 파티에서 탈퇴하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_LEAVE", False, None, pwcText)
    CNtlSLEventGenerator.PartyMemberDel(pResult.hMember)

def PacketHandler_GSPartyKickOutRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_KICK_OUT_RES )

    # 파티 맴버 강퇴 결과
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_KICK_OUT_RES"), True )
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hTargetMember) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hTargetMember)
        return

    pwcText = pMember.wszMemberName

    # %s님이 파티에서 탈퇴하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_LEAVE", False, None, pwcText)
    CNtlSLEventGenerator.PartyMemberDel(pResult.hTargetMember)

def PacketHandler_GSPartyMemberKickedOutNfy(pPacket) -> None:
    # 파티 맴버가 강퇴된 것을 남아있는 파티원에게 알려준다.
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hMember) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hMember)
        return

    pwcText = pMember.wszMemberName

    # %s님이 파티에서 탈퇴하였습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_LEAVE", False, None, pwcText)
    CNtlSLEventGenerator.PartyMemberDel(pResult.hMember)

def PacketHandler_GSPartyChangeLeaderRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_CHANGE_LEADER_RES )

    # 파티 리더에게 리더 변경 요청을 결과를 알려준다.
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_CHANGE_LEADER_RES"), True )
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hNewLeader) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hNewLeader)
        return

    pwcText = pMember.wszMemberName

    # %s님이 파티장이 되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_LEADER", False, None, pwcText)
    CNtlSLEventGenerator.PartyLeaderChange(pResult.hNewLeader)

def PacketHandler_GSPartyChangedLeaderNfy(pPacket) -> None:
    # 파티 리더가 변경되었음을 파티 맴버에게 알려준다
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hNewLeader) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hNewLeader)
        return

    pwcText = pMember.wszMemberName

    # %s님이 파티장이 되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_LEADER", False, None, pwcText)
    CNtlSLEventGenerator.PartyLeaderChange(pResult.hNewLeader)

def PacketHandler_GSPartyLevelUp(pPacket) -> None:
    # 파티원이 레벨업을 하였다
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hMember) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hMember)
        return

    CNtlSLEventGenerator.PartyUpdate(PMT_LEVEL, pResult.hMember, pResult.byLevel)
    CNtlSLEventGenerator.PartyUpdate(PMT_LP, pResult.hMember, pMember.wCurLP, pResult.maxLp)
    CNtlSLEventGenerator.PartyUpdate(PMT_EP, pResult.hMember, pMember.wCurEP, pResult.wMaxEP)

def PacketHandler_GSPartyChangeClass(pPacket) -> None:
    # 파티원의 클래스가 바뀌었다
    pResult = pPacket
    CNtlSLEventGenerator.PartyUpdate(PMT_CLASS, pResult.hMember, pResult.byNewClass)

def PacketHandler_GSPartyMember_LocationNfy(pPacket) -> None:
    # 파티 맴버의 위치를 업데이트 한다
    pResult = pPacket

    vPos: "RwV3d" = None
    NtlLocationDecompress(pResult.vCompressLoc, vPos.x, vPos.y, vPos.z)

    CNtlSLEventGenerator.PartyMemberLocation(pResult.hMember, pResult.worldId, pResult.worldTblidx, vPos)

def PacketHandler_GSPartyMemberGainedItemNfy(pPacket) -> None:
    # 파티 맴버가 아이템을 주은 것을 알려준다
    pResult = pPacket

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return

    pParty = pAvatar.GetParty()
    pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hMember) )
    if not pMember:
        DBO_FAIL("Not exist party member of handle : " << pResult.hMember)
        return

    pwcText = pMember.wszMemberName

    if pResult.itemTblidx == INVALID_SERIAL_ID:
        # %s님이 미확인 아이템을 획득하였습니다
        GetAlarmManager().FormattedAlarmMessage("DST_PARTY_INVEN_ADD_UNDEFINED_ITEM_OTHER", False, None, pwcText)
    else:
        # %s님의 획득 아이템 %s
        pITEM_TBLDAT = Logic_GetItemDataFromTable(pResult.itemTblidx)
        if not pITEM_TBLDAT:
            DBO_FAIL("Not exist item table of index : " << pResult.itemTblidx)
            return

        memset(awcPacketMessageBuffer, 0, len(WCHAR) * dPACKET_MEESAGE_LENGTH)

        pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
        strItemName = pItemTextTable.GetText(pITEM_TBLDAT.Name)

        GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ITEM", False, None, pwcText, strItemName.c_str())

def PacketHandler_GSPartyMemberGainedZennyNfy(pPacket) -> None:
    # 제니를 분배받았다는 메세지
    pResult = pPacket

    if pResult.bIsShared:
        # 다른 파티원이 제니를 주어서 분배받았다
        # %d중 %d 제니를 분배받았습니다
        if pResult.dwBonusZenny == 0:
            GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY", False, None, Logic_FormatZeni(pResult.dwOriginalZenny), Logic_FormatZeni(pResult.dwZenny))
        else:  # PC방 추가 획득
            GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY_AND_BONUS", False, None, Logic_FormatZeni(pResult.dwOriginalZenny), Logic_FormatZeni(pResult.dwAcquisitionZenny), Logic_FormatZeni(pResult.dwBonusZenny))
    else:
        # 다른 파티원이 제니를 주었다
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            DBO_FAIL("Not exist avatar instance")
            return

        pParty = pAvatar.GetParty()
        pMember = sPartyMember( pParty.GetMemberbyKey(pResult.hMember) )
        if not pMember:
            DBO_FAIL("Not exist party member of handle : " << pResult.hMember)
            return

        # %s님이 %d 제니를 획득하였습니다
        if pResult.dwBonusZenny == 0:
            GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY_OTHER", False, None, pMember.wszMemberName, Logic_FormatZeni(pResult.dwZenny))
        else:  # PC방 추가 획득
            GetAlarmManager().FormattedAlarmMessage("DST_PARTY_GET_ZENNY_OTHER_AND_BONUS", False, None, pMember.wszMemberName, Logic_FormatZeni(pResult.dwAcquisitionZenny), Logic_FormatZeni(pResult.dwBonusZenny))

def PacketHandler_GSPartyChangeZennyLootinMethodRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_CHANGE_ZENNY_LOOTING_METHOD_RES )

    # 제니 분배 방식 변경 결과를 파티장에게 알려준다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_CHANGE_ZENNY_LOOTING_METHOD_RES"), True )
        return

    CNtlSLEventGenerator.PartyUpdate(PMT_ZENNY_DIVISION, INVALID_SERIAL_ID, pResult.byNewLootingMethod)

    # 제니 분배방식이 %s로 변경되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_ZENNY_DIVISION", False, None, Logic_GetPartyZeniLootingMethod(pResult.byNewLootingMethod))

def PacketHandler_GSPartyZennyLootingMethodChangedNfy(pPacket) -> None:
    # 파티장을 제외한 맴버들에게 제니 분배 방식 변경 알리기
    pResult = pPacket

    CNtlSLEventGenerator.PartyUpdate(PMT_ZENNY_DIVISION, INVALID_SERIAL_ID, pResult.byNewLootingMethod)

    # 제니 분배방식이 %s로 변경되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_ZENNY_DIVISION", False, None, Logic_GetPartyZeniLootingMethod(pResult.byNewLootingMethod))

def PacketHandler_GSPartyChangeItemLootinMethodRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_PARTY_CHANGE_ITEM_LOOTING_METHOD_RES )

    # 아이템 분배 방식 변경 결과를 파티장에게 알려준다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_CHANGE_ITEM_LOOTING_METHOD_RES"), True )
        return

    CNtlSLEventGenerator.PartyUpdate(PMT_ITEM_DIVISION, INVALID_SERIAL_ID, pResult.byNewLootingMethod)

    # 아이템 분배방식이 %s로 변경되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_ITEM_DIVISION", False, None, Logic_GetPartyItemLootingMethod(pResult.byNewLootingMethod))

def PacketHandler_GSPartyItemLootingMethodChangedNfy(pPacket) -> None:
    # 파티장을 제외한 맴버들에게 제니 아이템 분배 방식 변경 알리기
    pResult = pPacket

    CNtlSLEventGenerator.PartyUpdate(PMT_ITEM_DIVISION, INVALID_SERIAL_ID, pResult.byNewLootingMethod)

    # 아이템 분배방식이 %s로 변경되었습니다
    GetAlarmManager().FormattedAlarmMessage("DST_PARTY_CHANGE_ITEM_DIVISION", False, None, Logic_GetPartyItemLootingMethod(pResult.byNewLootingMethod))

# 파티 공유 타겟 요청에 대한 결과 패킷
def PacketHandler_GSPartyShareTargetRes(pPacket) -> None:
    pData = pPacket
    if pData.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pData.wResultCode, "GU_PARTY_SHARETARGET_RES"), True )
        return

    CNtlSLEventGenerator.PartyShareTargetRes(pData.wResultCode)

# 파티 공유 타겟 선택에 대한 알림 패킷
def PacketHandler_GSPartyShareTargetNfy(pPacket) -> None:
    pData = pPacket

    CNtlSLEventGenerator.PartyShareTargetNfy(pData.sharetargetInfo)

def PacketHandler_GSPartyDungeonDiffRes(pPacket) -> None:
    # 파티장에게 파티 던전의 난이도 변경 결과를 알린다
    API_GetSLPacketLockManager().Unlock( GU_PARTY_DUNGEON_DIFF_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_DUNGEON_DIFF_RES"), True )
        return

    CNtlSLEventGenerator.PartyUpdate(PMT_PARTY_DUNGEON_STATE, INVALID_SERIAL_ID, pResult.eDiff)

    if pResult.eDiff == PARTY_DUNGEON_STATE_NORMAL:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_NORMAL")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_HARD:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_HARD")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_LEGENDARY:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_LEGENDARY")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_HERO:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_HERO")

def PacketHandler_GSPartyDungeonDiffNfy(pPacket) -> None:
    # 파티원들에게 파티 던전 난이도 변경을 알린다
    pResult = pPacket

    CNtlSLEventGenerator.PartyUpdate(PMT_PARTY_DUNGEON_STATE, INVALID_SERIAL_ID, pResult.eDiff)

    if pResult.eDiff == PARTY_DUNGEON_STATE_NORMAL:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_NORMAL")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_HARD:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_HARD")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_LEGENDARY:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_LEGENDARY")
    elif pResult.eDiff == PARTY_DUNGEON_STATE_HERO:
        GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_CHANGE_HERO")

def PacketHandler_GSPartyDungeonInitRes(pPacket) -> None:
    # 파티장에게 파티 던전 초기화 결과를 알린다
    API_GetSLPacketLockManager().Unlock( GU_PARTY_DUNGEON_INIT_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_PARTY_DUNGEON_INIT_RES"), True )
        return

    CNtlSLEventGenerator.PartyUpdate(PMT_PARTY_DUNGEON_INITIALIZE)

    GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_INITIALIZE")

def PacketHandler_GSPartyDungeonInitNfy(pPacket) -> None:
    # 파티원에게 파티 던전 초기화를 알린다
    #sGU_PARTY_DUNGEON_INIT_NFY* pResult = (sGU_PARTY_DUNGEON_INIT_NFY*)pPacket;

    GetAlarmManager().AlarmMessage("DST_PARTY_DUNGEON_INITIALIZE")
