# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUBank.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUBank.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUBank.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: 은행 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlWorldConceptNPCCommu import *  # noqa: F403 (it is fine)

# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)

def PacketHandler_GSBankLoadReq(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_LOAD_RES )

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        # a remote bank request waiting for this load is dropped with it
        Logic_ConsumeMascotRemoteBank()

        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_LOAD_RES"), True)
        return

    CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_RECIEVE_DATA, pResult.handle)

    # the mascot remote bank skill was used before the bank data arrived
    if Logic_ConsumeMascotRemoteBank():
        bPacketLock = False
        GetDboGlobal().GetGamePacketGenerator().SendBankStart(INVALID_SERIAL_ID, bPacketLock)

def PacketHandler_GSBankStartRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_START_RES )

    # 창고를 처음 여는 동작의 결과
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CDboEventGenerator.DialogEvent(DIALOGEVENT_OPEN_FAIL_NPC_DIALOG, PLACE_NONE, DIALOG_WAREHOUSEBAR)
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_START_RES"), True)
        return

    pWorldConceptController = CNtlWorldConceptNPCCOMMU( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_NPC_COMMU) )

    # a bank opened by the mascot remote bank skill has no npc conversation
    if pWorldConceptController:
        pWorldConceptController.ChangeState(WORLD_NPC_WAREHOUSE)

    CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_WAREHOUSE_START, pResult.handle)

def PacketHandler_GSBankMoveRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_MOVE_RES )

    # 창고에 아이템을 넣거나 꺼냈다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_MOVE_RES"), True)
        return

    GetIconMoveManager().IconMoveEnd()

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobWarehouseItemMove(pSobAvatar.GetSerialID(), pResult.hSrcItem, pResult.bySrcPlace, pResult.bySrcPos, pResult.hDstItem, pResult.byDestPlace, pResult.byDestPos)

def PacketHandler_GSBankStackRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_MOVE_STACK_RES )

    # 창고에 아이템을 1개보다 많이 넣거나 꺼냈다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_MOVE_STACK_RES"), True)
        return

    GetIconMoveManager().IconMoveEnd()

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    CNtlSLEventGenerator.SobWarehouseItemMoveStack(pSobAvatar.GetSerialID(), pResult.hSrcItem, pResult.bySrcPlace, pResult.bySrcPos, pResult.byStackCount1, pResult.hDestItem, pResult.byDestPlace, pResult.byDestPos, pResult.byStackCount2)

def PacketHandler_GSBankEndRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_END_RES )

    # 창고를 닫았다. 메세지만 뿌린다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_END_RES"), True)
        return

    CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_CLOSE, INVALID_SERIAL_ID)

def PacketHandler_GSBankItemInfo(pPacket) -> None:
    # 처음으로 창고를 열어서 패킷을 받았다
    pResult = pPacket

    CNtlSLEventGenerator.SobWarehouseItemCreate(pResult.byItemCount, pResult.aBankProfile)

def PacketHandler_GSBankZennyInfo(pPacket) -> None:
    pResult = pPacket

    # 제니
    CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_ADD_ZENNY, INVALID_SERIAL_ID, pResult.dwZenny)

def PacketHandler_GSBankZennyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_ZENNY_RES )

    # 창고의 제니에 변화
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_ZENNY_RES"), True)
        return

    GetIconMoveManager().IconMoveEnd()

    if pResult.bIsSave:
        # 저금
        CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_ADD_ZENNY, pResult.handle, pResult.dwZenny)
    else:
        # 인출
        CNtlSLEventGenerator.SobWarehouseUpdate(NESWUT_SUB_ZENNY, pResult.handle, pResult.dwZenny)

def PacketHandler_GSBankBuyRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_BUY_RES )

    # 창고 슬롯을 늘렸다
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_BUY_RES"), True)
        return

    itemProfile: "sITEM_PROFILE" = None
    itemProfile.handle = pResult.hItemhandle
    itemProfile.tblidx = pResult.sData.itemNo
    itemProfile.byPlace = pResult.sData.byPlace
    itemProfile.byPos = pResult.sData.byPosition
    itemProfile.byStackcount = pResult.sData.byStackcount
    itemProfile.byRank = pResult.sData.byRank
    itemProfile.byCurDur = pResult.sData.byCurrentDurability
    itemProfile.bNeedToIdentify = pResult.sData.bNeedToIdentify
    itemProfile.byGrade = pResult.sData.byGrade

    memcpy(itemProfile.sOptionSet, pResult.sData.sOptionSet, len(sITEM_OPTION_SET))

    CNtlSLEventGenerator.SobWarehouseItemCreate(1, itemProfile)

    # 창고를 구입하였습니다
    GetAlarmManager().AlarmMessage("DST_WAREHOUSE_SUCCESS_BUY")

def PacketHandler_GSBankItemDeleteRes(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock( GU_BANK_ITEM_DELETE_RES )

    # 창고 안의 아이템을 지운 결과를 알려준다
    # 실제로 지우는 것은 GU_ITEM_DELETE
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pResult.wResultCode, "GU_BANK_ITEM_DELETE_RES"), True)
        return
