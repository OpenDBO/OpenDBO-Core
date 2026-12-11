# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboPacketHandler_GUPrivateShop.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboPacketHandler_GUPrivateShop.cpp` (390 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboPackethandler_GUPrivateShop.cpp
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 16
# Abstract		: 개인상점 관련 패킷 핸들
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboPacketHandler import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlWorldConceptPrivateShop import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# dbo
from IconMoveManager import *  # noqa: F403 (it is fine)


#PrivateShop
def PacketHandler_GUPrivateShop_Create_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_CREATE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_PRIVATESHOP)

    pController = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_PRIVATESHOP)
    pPrivateShopController = CNtlWorldConceptPrivateShop(pController)

    if pPrivateShopController:
        pPrivateShopController.SetPrivateShopState(PRIVATESHOP_STATE_CLOSE)

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
    sShopData.waittimeCashShopStart = pResult.sPrivateShopData.waittimeCashShopStart
    sShopData.waittimeCashShopEnd = pResult.sPrivateShopData.waittimeCashShopEnd
    sShopData.sSummaryPrivateShopData = pResult.sPrivateShopData.sSummaryPrivateShopData

    memcpy_s(sShopData.wcNotice, len(sShopData.wcNotice), pResult.sPrivateShopData.wcNotice, pResult.sPrivateShopData.byNoticeSize)

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_CREATE, PRIVATESHOP_STATE_CLOSE, sShopData, True)

#
# \brief 주변에 개인상점이 열렸을 경우 브로드 캐스팅을 받는다.
def PacketHandler_GUPrivateShop_Create_Nfy(pPacket) -> None:
    pNotify = pPacket

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = pNotify.hOwner
    sShopData.waittimeCashShopStart = 0
    sShopData.waittimeCashShopEnd = 0
    sShopData.sSummaryPrivateShopData = pNotify.sSummaryPrivateShopData

    swprintf_s( sShopData.wcNotice, NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1, L"%s", L"Data Loading..." )

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_CREATE, PRIVATESHOP_STATE_CLOSE, sShopData, False)

def PacketHandler_GUPrivateShop_Exit_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_EXIT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    pController = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_PRIVATESHOP)
    pPrivateShopController = CNtlWorldConceptPrivateShop(pController)

    if pPrivateShopController:
        pPrivateShopController.SetPrivateShopState(PRIVATESHOP_STATE_NONE)
    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_PRIVATESHOP)

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = GetNtlSLGlobal().GetSobAvatar().GetSerialID()

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_EXIT, PRIVATESHOP_STATE_NONE, sShopData, True)

def PacketHandler_GUPrivateShop_Open_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_OPEN_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    pController = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_PRIVATESHOP)
    pPrivateShopController = CNtlWorldConceptPrivateShop(pController)

    if pPrivateShopController:
        pPrivateShopController.SetPrivateShopState(PRIVATESHOP_STATE_OPEN)


    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = GetNtlSLGlobal().GetSobAvatar().GetSerialID()
    sShopData.sSummaryPrivateShopData = pResult.sSummaryPrivateShopData

    memcpy_s(sShopData.wcNotice, len(sShopData.wcNotice), pResult.wcNotice, pResult.byNoticeSize)

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_OPEN, PRIVATESHOP_STATE_OPEN, sShopData, True)

def PacketHandler_GUPrivateShop_Open_Nfy(pPacket) -> None:
    pResult = pPacket

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = pResult.hOwner
    memcpy(sShopData.sSummaryPrivateShopData, pResult.sSummaryPrivateShopData, len(sSUMMARY_PRIVATESHOP_SHOP_DATA))

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_OPEN, PRIVATESHOP_STATE_OPEN, sShopData, False)

def PacketHandler_GUPrivateShop_Close_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_CLOSE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    pController = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_PRIVATESHOP)
    pPrivateShopController = CNtlWorldConceptPrivateShop(pController)

    if pPrivateShopController:
        pPrivateShopController.SetPrivateShopState(PRIVATESHOP_STATE_CLOSE)

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = GetNtlSLGlobal().GetSobAvatar().GetSerialID()

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_CLOSE, PRIVATESHOP_STATE_CLOSE, sShopData, True)

def PacketHandler_GUPrivateShop_Close_Nfy(pPacket) -> None:
    pResult = pPacket

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = pResult.hOwner

    CNtlSLEventGenerator.PrivateShopState(PRIVATESHOP_EVENT_CLOSE, PRIVATESHOP_STATE_CLOSE, sShopData, False)

def PacketHandler_GUPrivateShop_Enter_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_ENTER_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.CameraNpc(pResult.sPrivateShopData.hOwner)
    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_PRIVATESHOP_VISITOR)

    sShopData: "sPRIVATESHOP_SHOP_DATA" = None
    sShopData.hOwner = pResult.sPrivateShopData.hOwner
    sShopData.waittimeCashShopStart = pResult.sPrivateShopData.waittimeCashShopStart
    sShopData.waittimeCashShopEnd = pResult.sPrivateShopData.waittimeCashShopEnd

    memcpy(sShopData.sSummaryPrivateShopData, pResult.sPrivateShopData.sSummaryPrivateShopData, len(sSUMMARY_PRIVATESHOP_SHOP_DATA))
    memcpy_s(sShopData.wcNotice, len(sShopData.wcNotice), pResult.sPrivateShopData.wcNotice, pResult.sPrivateShopData.byNoticeSize)

    CNtlSLEventGenerator.PrivateShopStateVisitor(PRIVATESHOP_EVENT_ENTER, sShopData)

def PacketHandler_GUPrivateShop_Leave_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_LEAVE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_NPC)
    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_PRIVATESHOP_VISITOR)

    CNtlSLEventGenerator.PrivateShopStateVisitor(PRIVATESHOP_EVENT_LEAVE, None)

def PacketHandler_GUPrivateShop_Leave_Nfy(pPacket) -> None:
    #sGU_PRIVATESHOP_LEAVE_NFY* pResult = (sGU_PRIVATESHOP_LEAVE_NFY*)pPacket;

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_NPC)
    GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_PRIVATESHOP_VISITOR)
    CNtlSLEventGenerator.PrivateShopStateVisitor(PRIVATESHOP_EVENT_LEAVE, None)

def PacketHandler_GUPrivateShop_Item_Insert_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_ITEM_INSERT_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    GetIconMoveManager().IconMoveEnd()
    CNtlSLEventGenerator.PrivateShopItem(PRIVATESHOP_EVENT_ITEM_INSERT, pResult.sPrivateShopItemData)

def PacketHandler_GUPrivateShop_Item_Update_Res(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return
    sItemData: "sPRIVATESHOP_ITEM_DATA" = None
    sItemData.byPrivateShopInventorySlotPos = pResult.byPrivateShopInventorySlotPos
    sItemData.dwZenny = pResult.dwZenny

    CNtlSLEventGenerator.PrivateShopItem(PRIVATESHOP_EVENT_ITEM_UPDATE, sItemData)

def PacketHandler_GUPrivateShop_Item_Delete_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_ITEM_DELETE_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.PrivateShopItem(PRIVATESHOP_EVENT_ITEM_DELETE, pResult.sPrivateShopItemData)

def PacketHandler_GUPrivateShop_Item_Data_Info(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.PrivateShopItemDataInfo(pResult.hOwnerID, pResult.sPrivateShopItemData)

def PacketHandler_GUPrivateShop_Item_Select_Res(pPacket) -> None:
    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.PrivateShopItemSelect(pResult.byPrivateShopInventorySlotPos, pResult.byItemState)

    if pResult.byItemState == sPRIVATESHOP_ITEM_DATA.PRIVATESHOP_VISITOR_SELECT_ITEM:
        CDboEventGenerator.PrivateShopSelectNfy(pResult.byPrivateShopInventorySlotPos, pResult.byItemState)

def PacketHandler_GUPrivateShop_Item_Select_Nfy(pPacket) -> None:
    pResult = pPacket

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    CNtlSLEventGenerator.PrivateShopItemSelect(pResult.byPrivateShopInventorySlotPos, pResult.byItemState)

def PacketHandler_GUPrivateShop_Item_Buying_Res(pPacket) -> None:
    API_GetSLPacketLockManager().Unlock(GU_PRIVATESHOP_ITEM_BUYING_RES)

    pResult = pPacket

    if pResult.wResultCode != GAME_SUCCESS:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, Logic_GetResultCodeString(pResult.wResultCode, "").c_str())
        return

    CNtlSLEventGenerator.PrivateShopItemBuying(INVALID_SERIAL_ID, True, pResult.sPrivateShopItemData, pResult.byBuyItemCount)

def PacketHandler_GUPrivateShop_Item_Buying_Nfy(pPacket) -> None:
    pResult = pPacket

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    CNtlSLEventGenerator.PrivateShopItemBuying(pResult.hPrivateShopOwner, False, pResult.sPrivateShopItemData, pResult.byBuyItemCount)

def PacketHandler_GUPrivateShop_Item_State_Nfy(pPacket) -> None:
    pResult = pPacket

    # if (pResult->wResultCode != GAME_SUCCESS)
    # {
    # CNtlSLEventGenerator::SysMsg(INVALID_SERIAL_ID, pResult->wResultCode);
    # return;
    # }

    CNtlSLEventGenerator.PrivateShopItemState(pResult.abyPrivateShopItemState, pResult.nPrivateShopItemStateCount)
