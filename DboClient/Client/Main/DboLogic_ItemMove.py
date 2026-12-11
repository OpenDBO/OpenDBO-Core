# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboLogic_ItemMove.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboLogic_ItemMove.cpp` (1449 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DboLogic_String.h
# Author		: Hong sungbock
# Copyright		: (주)NTL
# Date			: 2007. 1. 12
# Abstract		: 아이템 이동 관련 로직을 모아둔다
#
# Desc         :

from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)


# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presention
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from WarehouseGui import *  # noqa: F403 (it is fine)
from TradeCart import *  # noqa: F403 (it is fine)


def Logic_ItemMoveProc(hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount=1 */) -> "RwBool":
    uiResult = "DST_ITEM_CAN_NOT_MOVE_THERE"

    if eSrcPlace == PLACE_EQUIP:
        if eDestPlace == PLACE_EQUIP:
            uiResult = Logic_ItemMoveSubProcEquipToEquip( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcEquipToBagSlot( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcEquipToBagChild( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_SCOUTER_SLOT:
            uiResult = Logic_ItemMoveSubProcEquipToEquip( hSrcSerial, ucSrcSlotIdx, EQUIP_SLOT_TYPE_SCOUTER, uiStackCount )
        elif eDestPlace == PLACE_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcEquipToWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx)
        elif eDestPlace == PLACE_GUILD_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcEquipToGuildWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx )
    elif eSrcPlace == PLACE_BAGSLOT:
        if eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcBagSlotToBagSlot( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcBagSlotToBagChild( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcBagSlotToWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx)
        elif eDestPlace == PLACE_GUILD_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcBagSlotToGuildWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx)
    elif eSrcPlace == PLACE_BAG:
        if eDestPlace == PLACE_EQUIP:
            uiResult = Logic_ItemMoveSubProcBagChildToEquip( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcBagChildToBagSlot( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcBagChildToBagChild( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_SCOUTER_SLOT:
            uiResult = Logic_ItemMoveSubProcBagChildToEquip( hSrcSerial, ucSrcSlotIdx, EQUIP_SLOT_TYPE_SCOUTER, uiStackCount )
        elif eDestPlace == PLACE_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcBagChildToWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount)
        elif eDestPlace == PLACE_GUILD_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcBagChildToGuildWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount)
    elif eSrcPlace == PLACE_SCOUTER_SLOT:
        if eDestPlace == PLACE_EQUIP:
            uiResult = Logic_ItemMoveSubProcEquipToEquip( hSrcSerial, EQUIP_SLOT_TYPE_SCOUTER, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcEquipToBagSlot( hSrcSerial, EQUIP_SLOT_TYPE_SCOUTER, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcEquipToBagChild( hSrcSerial, EQUIP_SLOT_TYPE_SCOUTER, hDestParentSerial, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_SCOUTER_SLOT:
            GetIconMoveManager().IconMoveEnd()
        elif eDestPlace == PLACE_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcEquipToWarehouse( hSrcSerial, EQUIP_SLOT_TYPE_SCOUTER, hDestParentSerial, ucDestSlotIdx )
        elif eDestPlace == PLACE_GUILD_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcEquipToGuildWarehouse( hSrcSerial, EQUIP_SLOT_TYPE_SCOUTER, hDestParentSerial, ucDestSlotIdx )
    elif eSrcPlace == PLACE_QUESTBAG:
        if eDestPlace == PLACE_QUESTBAG:
            uiResult = Logic_ItemMoveSubProcQuestToQuest( ucSrcSlotIdx, ucDestSlotIdx )
    elif eSrcPlace == PLACE_WAREHOUSE:
        if eDestPlace == PLACE_EQUIP:
            uiResult = Logic_ItemMoveSubProcWarehouseToEquip( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx)
        elif eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcWarehouseToBagSlot( hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount )
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcWarehouseToBagChild( hSrcSerial, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount)
        elif eDestPlace == PLACE_SCOUTER_SLOT:
            uiResult = Logic_ItemMoveSubProcWarehouseToEquip( hSrcSerial, ucSrcSlotIdx, EQUIP_SLOT_TYPE_SCOUTER )
        elif eDestPlace == PLACE_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcWarehouseToWarehouse( hSrcSerial, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount)
    elif eSrcPlace == PLACE_GUILD_WAREHOUSE:
        if eDestPlace == PLACE_EQUIP:
            uiResult = Logic_ItemMoveSubProcGuildWarehouseToEquip( hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount)
        elif eDestPlace == PLACE_BAGSLOT:
            uiResult = Logic_ItemMoveSubProcGuildWarehouseToBagSlot( hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount)
        elif eDestPlace == PLACE_BAG:
            uiResult = Logic_ItemMoveSubProcGuildWarehouseToBagChild( hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount)
        elif eDestPlace == PLACE_SCOUTER_SLOT:
            uiResult = Logic_ItemMoveSubProcGuildWarehouseToEquip( hSrcSerial, eSrcPlace, ucSrcSlotIdx, PLACE_EQUIP, hDestParentSerial, EQUIP_SLOT_TYPE_SCOUTER, uiStackCount )
        elif eDestPlace == PLACE_GUILD_WAREHOUSE:
            uiResult = Logic_ItemMoveSubProcGuildWarehouseToGuildWarehouse( hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount)
    # Zenny 이동 관련 처리.
    elif eSrcPlace == PLACE_SUB_BAG_ZENNY:
        if eDestPlace == PLACE_SUB_WAREHOUSE_ZENNY:
            uiResult = Logic_ItemMoveSubProcSubBagZennyToWarehouseZenny( hDestParentSerial, uiStackCount )
        elif eDestPlace == PLACE_SUB_GUILD_WAREHOUSE_ZENNY:
            uiResult = Logic_ItemMoveSubProcSubBagZennyToGuildWarehouseZenny( hDestParentSerial, uiStackCount )
        elif eDestPlace == PLACE_SUB_TRADECART_ZENNY:
            uiResult = Logic_ItemMoveSubProcSubBagZennyToTradeCartZenny( hDestParentSerial, uiStackCount )
        elif eDestPlace == PLACE_SUB_MAILSYSTEM_ZENNY:
            uiResult = Logic_ItemMoveSubProcSubBagZennyToMailSystemZenny( uiStackCount )
    elif eSrcPlace == PLACE_SUB_WAREHOUSE_ZENNY:
        if eDestPlace == PLACE_SUB_BAG_ZENNY:
            uiResult = Logic_ItemMoveSubProcWareHouseZennyToSubBagZenny( uiStackCount )
    elif eSrcPlace == PLACE_SUB_GUILD_WAREHOUSE_ZENNY:
        if eDestPlace == PLACE_SUB_BAG_ZENNY:
            uiResult = Logic_ItemMoveSubProcGuildWareHouseZennyToSubBagZenny( uiStackCount )
    elif eSrcPlace == PLACE_SUB_TRADECART_ZENNY:
        if eDestPlace == PLACE_SUB_BAG_ZENNY:
            uiResult = Logic_ItemMoveSubProcTradeCartZennyToSubBagZenny( uiStackCount )
    elif eSrcPlace == PLACE_SUB_MAILSYSTEM_ZENNY:
        if eDestPlace == PLACE_SUB_BAG_ZENNY:
            uiResult = Logic_ItemMoveSubProcMailSystemZennyToSubBagZenny( uiStackCount )

    if uiResult == "":
        return True
    else:
        GetAlarmManager().AlarmMessage( uiResult )
        return False

def Logic_ItemMoveSubProcEquipToEquip(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcEquipToEquip" )
    # 비교 조건
    # 1. 같은 슬롯인경우 취소
    if ucSrcSlotIdx == ucDestSlotIdx:
        GetIconMoveManager().IconMoveEnd()
        NTL_RETURN( "" )

    # 2. Pair(반지,귀걸이)끼리만 이동이 가능
    RwInt32 usSrcSlotFlag, usDestSlotFlag
    usSrcSlotFlag = Logic_ConvertEquipSlotIdxToFlag( ucSrcSlotIdx )
    usDestSlotFlag= Logic_ConvertEquipSlotIdxToFlag( ucDestSlotIdx )
    if not Logic_EquipSlotTypeFlagCheck( usSrcSlotFlag, usDestSlotFlag ):
        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )

    RwUInt8 srcType, destType
    srcType = Logic_ConvertEquipSlotIdxToType( ucSrcSlotIdx )
    destType = Logic_ConvertEquipSlotIdxToType( ucDestSlotIdx )

    # 3. 각각 사용기간 체크.
    hDestSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem( ucDestSlotIdx )

    if hSrcSerial != INVALID_SERIAL_ID:
        pSrcItemAttr = Logic_GetItemSobAttrFromSobSerial( hSrcSerial )
        DBO_ASSERT( pSrcItemAttr, "Logic_ItemMoveSubProcEquipToEquip : Src Object is NULL" )

        if pSrcItemAttr.IsExpired():
            NTL_RETURN( "DST_ITEM_CAN_NOT_EQUIP_EXPIRED_DURATION" )

    if hDestSerial != INVALID_SERIAL_ID:
        pDestItemAttr = Logic_GetItemSobAttrFromSobSerial( hDestSerial )
        DBO_ASSERT( pDestItemAttr, "Logic_ItemMoveSubProcEquipToEquip : Dest Object is NULL" )

        if pDestItemAttr.IsExpired():
            NTL_RETURN( "DST_ITEM_CAN_NOT_EQUIP_EXPIRED_DURATION" )

    if Logic_IsStackMovable( hSrcSerial, hDestSerial, uiStackCount ):
        if GetDboGlobal().GetGamePacketGenerator().SendItemStackMoveReq( CONTAINER_TYPE_EQUIP, srcType, CONTAINER_TYPE_EQUIP, destType, uiStackCount ):
            def NTL_RETURN():
                else:
                    def NTL_RETURN(arg0):
                        pass  # TODO(snake): port the rest of this
                    else:
                        if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( CONTAINER_TYPE_EQUIP, srcType, CONTAINER_TYPE_EQUIP, destType ):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcEquipToBagSlot(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcEquipToBag" )

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hDestBagItem = pInventory.GetBagItem( ucDestSlotIdx )

                    # 비교 조건
                    # 1. 스카우터의 경우 사용중인지, 파츠를 장착했는지를 비교.
                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcItem, "Invalid Src Item" )

                    # 2. DestSlot이 비어있으면 취소
                    if hDestBagItem == INVALID_SERIAL_ID:
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_NOT_BAG" )

                    pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBagItem ) )
                    # 3. 가방의 기간제한이 만료되었으면 취소
                    pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
                    if pDestBagItemAttr.IsExpired():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

                    # 4. 가방이 존재하나 빈칸이 없으면 취소.
                    if pDestBagItem.FullChild():
                        NTL_RETURN( "DST_ITEM_BAG_FULL" )

                    nEmptyBagChildSlot = pDestBagItem.FindEmptyChildSlot()

                    NTL_RETURN( Logic_ItemMoveSubProcEquipToBagChild( hSrcSerial, ucSrcSlotIdx, hDestBagItem, nEmptyBagChildSlot, uiStackCount ) )

def Logic_ItemMoveSubProcEquipToBagChild(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcEquipToBagChild" )

    # 비교 조건
    # 1. 스카우터의 경우 사용중인지, 파츠를 장착했는지를 비교.
    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
    DBO_ASSERT( pSrcItem, "Invalid Src Item" )

    # 2. 넷창고인 경우 체크.
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    nBagSlotIdx = pInventory.FindBagSlot( hDestParentSerial )
    DBO_ASSERT( ( nBagSlotIdx >= 0 ), "Bag is not found in BagSlot" )

    # 3. 가방의 사용기간이 만료되었으면 취소
    pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestParentSerial ) )
    DBO_ASSERT( pBagItem, "Invalid DestBagItem" )
    pBagItemAttr = CNtlSobItemAttr( pBagItem.GetSobAttr() )
    DBO_ASSERT( pBagItemAttr, "Invalid DestBagItemAttr" )
    if pBagItemAttr.IsExpired():
        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

    # 4. DestSlot이 비어있지 않다면 Equip으로 옮길수 있는 아이템인지 확인
    if pBagItem.IsValidChild( ucDestSlotIdx ):
        pDestItem = pBagItem.GetChildItem( ucDestSlotIdx )
        DBO_ASSERT( pDestItem, "Inccorect ucDestSlotIdx" )
        pDestItemAttr = CNtlSobItemAttr( pDestItem.GetSobAttr() )
        DBO_ASSERT( pDestItemAttr, "Inccorect GetSobAttr" )

        # peessi : 장비할 수 없다면 메시지는 가방이 꽉차있는 것으로.
        if not pDestItem.IsEquipItem():
            NTL_RETURN( "DST_ITEM_BAG_FULL" )

        pDestItemTable = pDestItemAttr.GetItemTbl()
        DBO_ASSERT( pDestItemTable, "Equip ItemAttr has no ItemTable" )

        usSrcSlotFlag = Logic_ConvertEquipSlotIdxToFlag( ucSrcSlotIdx )

        if not Logic_EquipSlotTypeFlagCheck( usSrcSlotFlag, pDestItemTable.dwEquip_Slot_Type_Bit_Flag ):
            NTL_RETURN( "DST_ITEM_BAG_FULL" )

    eBagType = Logic_ConvertBagIdxToContainerType( nBagSlotIdx )
    srcType = Logic_ConvertEquipSlotIdxToType( ucSrcSlotIdx )

    hDestSerial = pBagItem.GetChildSerial( ucDestSlotIdx )

    if Logic_IsStackMovable( hSrcSerial, hDestSerial, uiStackCount ):
        if GetDboGlobal().GetGamePacketGenerator().SendItemStackMoveReq(CONTAINER_TYPE_EQUIP, srcType, eBagType, ucDestSlotIdx, uiStackCount ):
            def NTL_RETURN():
                else:
                    def NTL_RETURN(arg0):
                        pass  # TODO(snake): port the rest of this
                    else:
                        if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq(CONTAINER_TYPE_EQUIP, srcType, eBagType, ucDestSlotIdx ):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcEquipToWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcEquipToWarehouse" )

                    # 1. 스카우터의 경우 사용중인지, 파츠를 장착했는지를 비교.
                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcItem, "Invalid Src Item" )

                    # src
                    #sITEM_TBLDAT* pITEM_TBLDAT = Logic_GetItemDataFromSob(hSrcSerial);
                    pItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    DBO_ASSERT( pItemAttr, "Invalid Src ItemAttr" )

                    if Logic_IsCanSaveWarehouse( pItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                    hCommonWarehouse = pWarehouse.GetSlotSerailID(NTL_COMMON_WAREHOUSE)
                    if hDestParentSerial == hCommonWarehouse and Logic_IsCanSaveCommonWarehouse( pItemAttr ) == False:
                        # 공유 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_SAVE_COMMON_WAREHOUSE" )

                    # dest
                    eDestContainerType = Logic_ConverWarehouseIdxToContainderType(pWarehouse.FindWarehouseSlot(hDestParentSerial))

                    # 창고 NPC Serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, CONTAINER_TYPE_EQUIP, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx ):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcEquipToGuildWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcEquipToGuildWarehouse" )

                    # 1. 스카우터의 경우 사용중인지, 파츠를 장착했는지를 비교.
                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcItem, "Invalid Src Item" )

                    #sITEM_TBLDAT* pITEM_TBLDAT = Logic_GetItemDataFromSob(hSrcSerial);
                    pItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    DBO_ASSERT( pItemAttr, "Invalid Src ItemAttr" )

                    if Logic_IsCanSaveWarehouse( pItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

                    # hDestParentSerial : 핸들이 아니라 길드 창고의 인덱스를 받았다
                    eDestContainerType = Logic_ConverGuildWarehouseIdxToContainderType(hDestParentSerial)

                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), CONTAINER_TYPE_EQUIP, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagSlotToBagSlot(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagToBag" )
                    # 비교 조건
                    # 1. 같은 자리이면 취소
                    if ucSrcSlotIdx == ucDestSlotIdx:
                        GetIconMoveManager().IconMoveEnd()
                        NTL_RETURN( "" )

                    # 2. 옮기려는 가방이 기본가방이면 취소, 목적지가 기본가방이면 취소.
                    if ucSrcSlotIdx == 0 or ucDestSlotIdx == 0:
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BASICBAG" )

                    pSrcBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcBagItem, "Invalid SrcSerial" )
                    pSrcBagItemAttr = CNtlSobItemAttr( pSrcBagItem.GetSobAttr() )
                    DBO_ASSERT( pSrcBagItemAttr, "Invalid SrcSerialAttr" )

                    # 3. 옮기려는 가방의 사용기간이 만료되었으면 취소.
                    if pSrcBagItemAttr.IsExpired():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

                    # 4. 옮기려는 가방의 가방이 비어있지 않으면 취소.
                    if not pSrcBagItem.EmptyChild():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EMPTY_BAG" )

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hDestBagSerial = pInventory.GetBagItem( ucDestSlotIdx )

                    if hDestBagSerial != INVALID_SERIAL_ID:
                        pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBagSerial ) )
                        DBO_ASSERT( pDestBagItem, "Invalid DestBag" )
                        pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
                        DBO_ASSERT( pDestBagItemAttr, "Invalid DestBagAttr" )

                        # 5. 목적지의 가방의 사용기간이 만료되었으면 취소.
                        if pDestBagItemAttr.IsExpired():
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

                        # 6. 목적지의 가방의 사용기간이 만료되었으면 취소.
                        if pDestBagItem.FullChild():
                            NTL_RETURN( "DST_ITEM_BAG_FULL" )

                    if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( CONTAINER_TYPE_BAGSLOT, ucSrcSlotIdx, CONTAINER_TYPE_BAGSLOT, ucDestSlotIdx ):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagSlotToBagChild(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagToBagChild" )
                    # 비교 조건
                    # 1. 옮기려는 가방이 기본가방이면 취소
                    if ucSrcSlotIdx == 0:
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BASICBAG" )

                    pSrcBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT( pSrcBagItem, "Invalid SrcSerial" )

                    # 2. 옮기려는 가방이 비어있지 않다면 취소
                    if not pSrcBagItem.EmptyChild():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EMPTY_BAG" )

                    # 3. 자기 자신으로 옮기려면 취소
                    if hDestParentSerial == hSrcSerial:
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_THERE" )

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    nBagSlotIdx = pInventory.FindBagSlot( hDestParentSerial )
                    DBO_ASSERT( ( nBagSlotIdx >= 0 ), "Bag is not found in BagSlot" )

                    pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestParentSerial ) )
                    NTL_ASSERT( pDestBagItem, "Invalid DestParentSerial" )
                    pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
                    DBO_ASSERT( pDestBagItemAttr, "Invalid DestBag ItemAttr" )

                    # 5. 옮기려는 가방의 사용기간이 만료되었다면 취소.
                    if pDestBagItemAttr.IsExpired():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

                    # 6. DestSlot이 비어있지 않은경우, 그곳의 아이템이 가방이 아니라면 취소.
                    if pDestBagItem.IsValidChild( ucDestSlotIdx ):
                        pDestItem = CNtlSobItem( pDestBagItem.GetChildItem( ucDestSlotIdx ) )
                        DBO_ASSERT( pDestItem, "Must be valid DestItem" )

                        if not pDestItem.IsBagItem():
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_NOT_BAG" )

                    eDestBagType = Logic_ConvertBagIdxToContainerType( pInventory.FindBagSlot( hDestParentSerial ) )
                    NTL_ASSERT( eDestBagType != CONTAINER_TYPE_NONE, "Invalid DestSlot Index" )

                    if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( CONTAINER_TYPE_BAGSLOT, ucSrcSlotIdx, eDestBagType, ucDestSlotIdx ):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagSlotToWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagSlotToWarehouse" )

                    # src
                    pSrcBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcBagItem, "Invalid SrcSerial" )

                    #sITEM_TBLDAT* pITEM_TBLDAT = Logic_GetItemDataFromSob(hSrcSerial);
                    pItemAttr = CNtlSobItemAttr( pSrcBagItem.GetSobAttr() )
                    if Logic_IsCanSaveWarehouse( pItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                    hCommonWarehouse = pWarehouse.GetSlotSerailID(NTL_COMMON_WAREHOUSE)
                    if hDestParentSerial == hCommonWarehouse and Logic_IsCanSaveCommonWarehouse( pItemAttr ) == False:
                        # 공유 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_SAVE_COMMON_WAREHOUSE" )

                    # 가방이 비어있지 않으면 취소.
                    if not pSrcBagItem.EmptyChild():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EMPTY_BAG" )

                    # dest
                    eDestContainerType = Logic_ConverWarehouseIdxToContainderType(pWarehouse.FindWarehouseSlot(hDestParentSerial))

                    # 창고 NPC Serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, CONTAINER_TYPE_BAGSLOT, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagSlotToGuildWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagSlotToGuildWarehouse" )

                    # src
                    pSrcBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    DBO_ASSERT( pSrcBagItem, "Invalid SrcSerial" )

                    #sITEM_TBLDAT* pITEM_TBLDAT = Logic_GetItemDataFromSob(hSrcSerial);

                    pItemAttr = CNtlSobItemAttr( pSrcBagItem.GetSobAttr() )
                    if Logic_IsCanSaveWarehouse( pItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    # 가방이 비어있지 않으면 취소.
                    if not pSrcBagItem.EmptyChild():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EMPTY_BAG" )

                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

                    # hDestParentSerial : 핸들이 아니라 길드 창고의 인덱스를 받았다
                    eDestContainerType = Logic_ConverGuildWarehouseIdxToContainderType(hDestParentSerial)

                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), CONTAINER_TYPE_BAGSLOT, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagChildToEquip(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagChildToEquip" )
                    # 비교 조건
                    # 1. DestSlot으로 갈수 있는 아이템인가 확인
                    # 2. DestSlot이 비어있지 않다면 교환
                    # 3. 사용기간이 만료되어 있는 아이템이면 Equip불가.
                    # 4. DestItem 이 스카우터 일때, 스카우터의 사용기한 확인 및 체크.
                    # peessi 여기까지만 작업함. 일단은 서버에 맡기고, 실패시 메시지에 관해 다시한번 얘기해본다. 현재 내구도는 서버에 맡기고 있음.

                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT( pSrcItem, "Invalid hSrcSerial" )
                    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    NTL_ASSERT( pSrcItemAttr, "Have No Attr" )

                    # 1. 사용기간이 만료되어 있는 아이템이면 Equip불가.
                    if pSrcItemAttr.IsExpired():
                        NTL_RETURN( "DST_ITEM_CAN_NOT_EQUIP_EXPIRED_DURATION" )

                    pSrcItemTable = pSrcItemAttr.GetItemTbl()
                    NTL_ASSERT( pSrcItemTable, "Have No Table" )

                    usDestSlotFlag = Logic_ConvertEquipSlotIdxToFlag( ucDestSlotIdx )
                    eSrcBagType = Logic_ConvertBagIdxToContainerType( pSrcItem.GetParentItemSlotIdx() )
                    hDestSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem( ucDestSlotIdx )

                    # 2. Dest가 스카우터이고 이미 스카우터를 착용중인 경우, 3,4번 사항 확인.
                    if ucDestSlotIdx == EQUIP_SLOT_TYPE_SCOUTER and hDestSerial != INVALID_SERIAL_ID:
                        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestSerial ) )
                        DBO_ASSERT( pDestItem, "Invalid DestItem" )

                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )
                    else:
                        # 5. 아이템 장착타입 검사.
                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )

                    if Logic_IsStackMovable( hSrcSerial, hDestSerial, uiStackCount ):
                        NTL_RETURN("DST_ITEM_CAN_NOT_MOVE_ERROR_PACKET_SEND")
                    else:

                        if pSrcItemTable.byRestrictType != ITEM_RESTRICT_TYPE_NONE and pSrcItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_NONE:
                            # open dialog
                            data: "sMsgBoxData" = None
                            data.sMoveEquipInfo.hSerial = hSrcSerial
                            data.sMoveEquipInfo.bySrcPlace = eSrcBagType
                            data.sMoveEquipInfo.bySrcPos = ucSrcSlotIdx
                            data.sMoveEquipInfo.byDestPos = ucDestSlotIdx
                            data.sMoveEquipInfo.bBank = False
                            data.sMoveEquipInfo.bGuildBank = False

                            GetAlarmManager().AlarmMessage("DST_REVERTED_MB_CONFIRM_ACTIVATE", False, data)

                            NTL_RETURN("")

                        if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( eSrcBagType, ucSrcSlotIdx, CONTAINER_TYPE_EQUIP, ucDestSlotIdx ):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagChildToBagSlot(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagChildToBag" )

                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT( pSrcItem, "Invalid hSrcSerial" )
                    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    NTL_ASSERT( pSrcItemAttr, "Have No Attr" )

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hDestBagSerial = pInventory.GetBagItem( ucDestSlotIdx )
                    nEmptyBagChildSlot = -1

                    # 1. DestSlot의 가방이 있을때와 없을때 체크.
                    if hDestBagSerial == INVALID_SERIAL_ID:
                        # 2. src아이템이 가방이라면.
                        if pSrcItem.IsBagItem():
                            # 3. src 가방의 사용기간 체크.
                            if pSrcItemAttr.IsExpired():
                                NTL_RETURN( "DST_ITEM_CAN_NOT_EQUIP_EXPIRED_DURATION" )

                            eSrcBagType = Logic_ConvertBagIdxToContainerType( ( pSrcItem.GetParentItemSlotIdx() ) )

                            if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( eSrcBagType, ucSrcSlotIdx, CONTAINER_TYPE_BAGSLOT, ucDestSlotIdx ):
                                def NTL_RETURN():
                                    else:
                                        def NTL_RETURN(arg0):
                                            pass  # TODO(snake): port the rest of this
                                        else:
                                            # 4. 가방이 아니고, dest에 가방도 없다면 취소.
                                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_NOT_BAG" )
                    else:
                        hSrcBagSerial = pSrcItem.GetParentItemSerial()

                        # 5. src의 가방과, dest가방이 같은 것일때. 같은 슬롯을 선택한것처럼.
                        if hSrcBagSerial == hDestBagSerial:
                            NTL_RETURN( "" )

                        pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBagSerial ) )
                        NTL_ASSERT( pDestBagItem, "Invalid hDestBagSerial" )

                        # 6. dest의 가방이 꽉 찼을때 취소.
                        if pDestBagItem.FullChild():
                            NTL_RETURN( "DST_ITEM_BAG_FULL" )

                        nEmptyBagChildSlot = pDestBagItem.FindEmptyChildSlot()

                        # 7. 이 경우는 BagChildToBagChild서브로직으로.
                        NTL_RETURN( Logic_ItemMoveSubProcBagChildToBagChild( hSrcSerial, ucSrcSlotIdx, hDestBagSerial, nEmptyBagChildSlot, uiStackCount ) )

def Logic_ItemMoveSubProcBagChildToBagChild(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcBagChildToBagChild" )

    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
    NTL_ASSERT( pSrcItem, "Invalid hSrcSerial" )
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    ucSrcBagIdx = pSrcItem.GetParentItemSlotIdx()
    ucDestBagIdx = pInventory.FindBagSlot( hDestParentSerial )

    # 1. 같은 가방, 같은 자리일 경우 취소
    if ucSrcBagIdx == ucDestBagIdx and ucSrcSlotIdx == ucDestSlotIdx:
        GetIconMoveManager().IconMoveEnd()
        NTL_RETURN( "" )

    eSrcBagType = Logic_ConvertBagIdxToContainerType( ucSrcBagIdx )
    eDestBagType = Logic_ConvertBagIdxToContainerType( ucDestBagIdx )

    pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestParentSerial ) )
    DBO_ASSERT( pDestBagItem, "Invalid DestBagItem" )
    pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
    DBO_ASSERT( pDestBagItemAttr, "Invalid DestBagItemAttr" )
    hDestSerial = pDestBagItem.GetChildSerial( ucDestSlotIdx )

    # 3. dest 가방의 사용기간 검사
    if pDestBagItemAttr.IsExpired():
        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

    if Logic_IsStackMovable( hSrcSerial, hDestSerial, uiStackCount ):
        if GetDboGlobal().GetGamePacketGenerator().SendItemStackMoveReq( eSrcBagType, ucSrcSlotIdx, eDestBagType, ucDestSlotIdx, uiStackCount ):
            def NTL_RETURN():
                else:
                    def NTL_RETURN(arg0):
                        pass  # TODO(snake): port the rest of this
                    else:
                        if GetDboGlobal().GetGamePacketGenerator().SendItemMoveReq( eSrcBagType, ucSrcSlotIdx, eDestBagType, ucDestSlotIdx ):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this


                def Logic_ItemMoveSubProcBagChildToWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagChildToWarehouse" )

                    # src
                    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT(pItem, "Logic_ItemMoveSubProcBagChildToWarehouse, Not exist item : " << hSrcSerial)
                    pSobItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                    NTL_ASSERT(pSobItemAttr, "Logic_ItemMoveSubProcBagChildToWarehouse, Not exist item attr : " << hSrcSerial)

                    if Logic_IsCanSaveWarehouse( pSobItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
                    hCommonWarehouse = pWarehouse.GetSlotSerailID(NTL_COMMON_WAREHOUSE)
                    if hDestParentSerial == hCommonWarehouse and Logic_IsCanSaveCommonWarehouse( pSobItemAttr ) == False:
                        # 공유 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_SAVE_COMMON_WAREHOUSE" )

                    ucBagIdx = pItem.GetParentItemSlotIdx()
                    NTL_ASSERT( ( ucBagIdx >= 0 ), "Bag is not found in BagSlot" )

                    eSrcBagType = Logic_ConvertBagIdxToContainerType( ucBagIdx )

                    # dest
                    eDestContainerType = Logic_ConverWarehouseIdxToContainderType(pWarehouse.FindWarehouseSlot(hDestParentSerial))

                    # 창고 NPC serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    # for Logic_IsStackMovable
                    pDestParentItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hDestParentSerial))

                    if Logic_IsStackMovable(hSrcSerial, pDestParentItem.GetChildSerial(ucDestSlotIdx), uiStackCount):
                        if GetDboGlobal().GetGamePacketGenerator().SendBankMoveStack(hNPCHandle, eSrcBagType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx, uiStackCount):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this
                                    else:
                                        if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, eSrcBagType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                                            def NTL_RETURN():
                                                else:
                                                    def NTL_RETURN(arg0):
                                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcBagChildToGuildWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcBagChildToGuildWarehouse" )

                    # src
                    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT(pItem, "Logic_ItemMoveSubProcBagChildToGuildWarehouse, Not exist item : " << hSrcSerial)
                    pSobItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                    NTL_ASSERT(pSobItemAttr, "Logic_ItemMoveSubProcBagChildToGuildWarehouse, Not exist item attr : " << hSrcSerial)

                    if Logic_IsCanSaveWarehouse( pSobItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    ucBagIdx = pItem.GetParentItemSlotIdx()
                    NTL_ASSERT( ( ucBagIdx >= 0 ), "Bag is not found in BagSlot" )

                    eSrcBagType = Logic_ConvertBagIdxToContainerType( ucBagIdx )

                    # Dest
                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    # hDestParentSerial : 핸들이 아니라 길드 창고의 인덱스를 받았다
                    eDestContainerType = Logic_ConverGuildWarehouseIdxToContainderType(hDestParentSerial)
                    pGuildWarehouseItem = pGuildWarehouse.GetItem(hDestParentSerial, ucDestSlotIdx)

                    if Logic_IsStackMovable_to_GuildWarehouse(pGuildWarehouseItem, hSrcSerial, uiStackCount):
                        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveStackReq(pGuildWarehouse.GetNPCHandle(), eSrcBagType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx, uiStackCount):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this
                                    else:
                                        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), eSrcBagType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                                            def NTL_RETURN():
                                                else:
                                                    def NTL_RETURN(arg0):
                                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcQuestToQuest(ucSrcSlotIdx, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcQuestToQuest" )
                    # 비교조건
                    # 1. 같은자리는 제외.
                    if ucSrcSlotIdx == ucDestSlotIdx:
                        GetIconMoveManager().IconMoveEnd()
                        NTL_RETURN( "" )

                    if GetDboGlobal().GetGamePacketGenerator().SendQuestItemMoveReq( ucSrcSlotIdx, ucDestSlotIdx ):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcWarehouseToEquip(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcWarehouseToEquip" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()

                    # src
                    pSrcItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcSerial))
                    DBO_ASSERT( pSrcItem, "Invalid SrcItem" )
                    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    DBO_ASSERT( pSrcItemAttr, "Invalid SrcItemAttr" )
                    pSrcItemTable = pSrcItemAttr.GetItemTbl()
                    NTL_ASSERT( pSrcItemTable, "Have No Table" )

                    bySrcSlot = pWarehouse.FindWarehouseSlot(pSrcItem.GetParentItem().GetSerialID())
                    eSrcContainerType = Logic_ConverWarehouseIdxToContainderType(bySrcSlot)

                    hDestSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem( ucDestSlotIdx )
                    usDestSlotFlag = Logic_ConvertEquipSlotIdxToFlag( ucDestSlotIdx )

                    # 0. 현재는 창고에 보관가능한 아이템은 사용기간제한이 아님. 검사가 필요없다.

                    # 1. Dest가 스카우터이고 이미 스카우터를 착용중인 경우, 2,3번 사항 확인.
                    if ucDestSlotIdx == EQUIP_SLOT_TYPE_SCOUTER and hDestSerial != INVALID_SERIAL_ID:
                        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestSerial ) )
                        DBO_ASSERT( pDestItem, "Invalid DestItem" )

                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )
                    else:
                        # 5. 아이템 장착타입 검사.
                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )

                    # 창고 NPC Serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    if pSrcItemTable.byRestrictType != ITEM_RESTRICT_TYPE_NONE and pSrcItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_NONE:
                        # open dialog
                        data: "sMsgBoxData" = None
                        data.sMoveEquipInfo.hSerial = hSrcSerial
                        data.sMoveEquipInfo.bySrcPlace = eSrcContainerType
                        data.sMoveEquipInfo.bySrcPos = ucSrcSlotIdx
                        data.sMoveEquipInfo.byDestPos = ucDestSlotIdx
                        data.sMoveEquipInfo.bBank = True
                        data.sMoveEquipInfo.bGuildBank = False
                        data.sMoveEquipInfo.hNPCHandle = hNPCHandle

                        GetAlarmManager().AlarmMessage("DST_REVERTED_MB_CONFIRM_ACTIVATE", False, data)

                        NTL_RETURN("")

                    if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, eSrcContainerType, ucSrcSlotIdx, CONTAINER_TYPE_EQUIP, ucDestSlotIdx):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcWarehouseToBagSlot(hSrcSerial, ucSrcSlotIdx, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcWarehouseToBagSlot" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()

                    # src
                    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
                    NTL_ASSERT( pSrcItem, "Invalid hSrcSerial" )
                    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
                    NTL_ASSERT( pSrcItemAttr, "Have No Attr" )

                    bySrcSlot = pWarehouse.FindWarehouseSlot(pSrcItem.GetParentItem().GetSerialID())
                    eSrcContainerType = Logic_ConverWarehouseIdxToContainderType(bySrcSlot)

                    # 창고 NPC Serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hDestBagSerial = pInventory.GetBagItem( ucDestSlotIdx )
                    nEmptyBagChildSlot = -1

                    # 1. DestSlot의 가방이 있을때와 없을때 체크.
                    if hDestBagSerial == INVALID_SERIAL_ID:
                        # 2. src아이템이 가방이라면.
                        if pSrcItem.IsBagItem():
                            # 3. src 가방의 사용기간 체크는 하지 않아도 된다. 창고에 저장하는 것들은 사용기간의 제한이 없다.
                            if GetDboGlobal().GetGamePacketGenerator().SendBankMove( hNPCHandle, eSrcContainerType, ucSrcSlotIdx, CONTAINER_TYPE_BAGSLOT, ucDestSlotIdx ):
                                def NTL_RETURN():
                                    else:
                                        def NTL_RETURN(arg0):
                                            pass  # TODO(snake): port the rest of this
                                        else:
                                            # 4. 가방이 아니고, dest에 가방도 없다면 취소.
                                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_NOT_BAG" )
                    else:
                        pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBagSerial ) )
                        NTL_ASSERT( pDestBagItem, "Invalid hDestBagSerial" )

                        # 4. dest의 가방이 꽉 찼을때 취소.
                        if pDestBagItem.FullChild():
                            NTL_RETURN( "DST_ITEM_BAG_FULL" )

                        nEmptyBagChildSlot = pDestBagItem.FindEmptyChildSlot()

                        # 5. 이 경우는 WarehouseToBagChild서브로직으로.
                        NTL_RETURN( Logic_ItemMoveSubProcWarehouseToBagChild( hSrcSerial, ucSrcSlotIdx, PLACE_BAG, hDestBagSerial, ucDestSlotIdx, uiStackCount ) )

def Logic_ItemMoveSubProcWarehouseToBagChild(hSrcSerial, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcWarehouseToBag" )

    # src
    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
    pSrcItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcSerial))
    bySrcSlot = pWarehouse.FindWarehouseSlot(pSrcItem.GetParentItem().GetSerialID())
    eSrcContainerType = Logic_ConverWarehouseIdxToContainderType(bySrcSlot)

    # dest
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    ucDestBagIdx = pInventory.FindBagSlot( hDestParentSerial )
    eDestBagType = Logic_ConvertBagIdxToContainerType( ucDestBagIdx )

    pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestParentSerial ) )
    DBO_ASSERT( pDestBagItem, "Invalid DestBagItem" )
    pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
    DBO_ASSERT( pDestBagItemAttr, "Invalid DestBagItemAttr" )
    hDestSerial = pDestBagItem.GetChildSerial( ucDestSlotIdx )

    # 3. dest 가방의 사용기간 검사
    if pDestBagItemAttr.IsExpired():
        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

    # 창고 NPC Serial
    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

    if Logic_IsStackMovable(hSrcSerial, hDestSerial, uiStackCount):
        if GetDboGlobal().GetGamePacketGenerator().SendBankMoveStack(hNPCHandle, eSrcContainerType, ucSrcSlotIdx, eDestBagType, ucDestSlotIdx, uiStackCount):
            def NTL_RETURN():
                else:
                    def NTL_RETURN(arg0):
                        pass  # TODO(snake): port the rest of this
                    else:
                        if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, eSrcContainerType, ucSrcSlotIdx, eDestBagType, ucDestSlotIdx):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcWarehouseToWarehouse(hSrcSerial, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcWarehouseToWarehouse" )

                    pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()

                    # src
                    pSrcItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcSerial))
                    NTL_ASSERT(pSrcItem, "Logic_ItemMoveSubProcWarehouseToWarehouse, Not exist item : " << hSrcSerial)
                    pSobItemAttr = CNtlSobItemAttr(pSrcItem.GetSobAttr())
                    NTL_ASSERT(pSobItemAttr, "Logic_ItemMoveSubProcWarehouseToWarehouse, Not exist item attr : " << hSrcSerial)

                    if Logic_IsCanSaveWarehouse( pSobItemAttr ) == False:
                        # 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_WAREHOUSE" )

                    hCommonWarehouse = pWarehouse.GetSlotSerailID(NTL_COMMON_WAREHOUSE)
                    if hDestParentSerial == hCommonWarehouse and Logic_IsCanSaveCommonWarehouse( pSobItemAttr ) == False:
                        # 공유 창고에 저장할 수 없는 아이템
                        NTL_RETURN( "DST_ITEM_CAN_NOT_SAVE_COMMON_WAREHOUSE" )

                    bySrcSlot = pWarehouse.FindWarehouseSlot(pSrcItem.GetParentItem().GetSerialID())
                    eSrcContainerType = Logic_ConverWarehouseIdxToContainderType(bySrcSlot)

                    # dest
                    eDestContainerType = Logic_ConverWarehouseIdxToContainderType(pWarehouse.FindWarehouseSlot(hDestParentSerial))

                    # 창고 NPC Serial
                    pWarehouseBarGui = CWarehouseBarGui(GetDialogManager().GetDialog(DIALOG_WAREHOUSEBAR))
                    hNPCHandle = pWarehouseBarGui.GetNPCSerial()

                    # 비교조건
                    # 1. 같은자리는 제외.
                    if ucSrcSlotIdx == ucDestSlotIdx and eSrcContainerType == eDestContainerType:
                        GetIconMoveManager().IconMoveEnd()
                        NTL_RETURN( "" )

                    # for Logic_IsStackMovable
                    pDestParentItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hDestParentSerial))

                    if Logic_IsStackMovable(hSrcSerial, pDestParentItem.GetChildSerial(ucDestSlotIdx), uiStackCount):
                        if GetDboGlobal().GetGamePacketGenerator().SendBankMoveStack(hNPCHandle, eSrcContainerType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx, uiStackCount):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this
                                    else:
                                        if GetDboGlobal().GetGamePacketGenerator().SendBankMove(hNPCHandle, eSrcContainerType, ucSrcSlotIdx, eDestContainerType, ucDestSlotIdx):
                                            def NTL_RETURN():
                                                else:
                                                    def NTL_RETURN(arg0):
                                                        pass  # TODO(snake): port the rest of this

                #RwBool Logic_ItemMoveSubProcWarehouseToScouterSlot( SERIAL_HANDLE hSrcSerial, RwUInt8 ucSrcSlotIdx)
                #{
                #	NTL_FUNCTION( "Logic_ItemMoveSubProcWarehouseToScouterSlot" );
                #
                #	if( Logic_IsMovableEquipedScouter() == FALSE )
                #		NTL_RETURN( FALSE );
                #
                #	CNtlWarehouse* pWarehouse = GetNtlSLGlobal()->GetSobAvatar()->GetWarehouse();
                #
                #	// src
                #	CNtlSobItem* pSrcItem = reinterpret_cast<CNtlSobItem*>(GetNtlSobManager()->GetSobObject(hSrcSerial));
                #	RwUInt8 bySrcSlot = pWarehouse->FindWarehouseSlot(pSrcItem->GetParentItem()->GetSerialID());
                #	eCONTAINER_TYPE eSrcContainerType = Logic_ConverWarehouseIdxToContainderType(bySrcSlot);
                #
                #	// 창고 NPC Serial
                #	CWarehouseBarGui* pWarehouseBarGui = reinterpret_cast<CWarehouseBarGui*>(GetDialogManager()->GetDialog(DIALOG_WAREHOUSEBAR));
                #	SERIAL_HANDLE hNPCHandle = pWarehouseBarGui->GetNPCSerial();
                #
                #	NTL_RETURN( GetDboGlobal()->GetGamePacketGenerator()->SendBankMove(hNPCHandle, (RwUInt8)eSrcContainerType, ucSrcSlotIdx,
                #		CONTAINER_TYPE_EQUIP, EQUIP_SLOT_TYPE_SCOUTER) );
                #}

                def Logic_ItemMoveSubProcGuildWarehouseToEquip(hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcGuildWarehouseToEquip" )

                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    pGuildWarehouseItem = pGuildWarehouse.GetItem(hSrcSerial)
                    NTL_ASSERT(pGuildWarehouseItem, "Logic_ItemMoveSubProcGuildWarehouseToBagSlot, Not exist guild warehouse item of handle << " << hSrcSerial)
                    pSrcItemTable = pGuildWarehouseItem.pITEM_TBLDAT
                    NTL_ASSERT( pSrcItemTable, "Have No Table" )

                    hDestSerial = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetEquipItem( ucDestSlotIdx )
                    usDestSlotFlag = Logic_ConvertEquipSlotIdxToFlag( ucDestSlotIdx )

                    # 0. 현재는 창고에 보관가능한 아이템은 사용기간제한이 아님. 검사가 필요없다.
                    # 1. Dest가 스카우터이고 이미 스카우터를 착용중인 경우, 2,3번 사항 확인.
                    if ucDestSlotIdx == EQUIP_SLOT_TYPE_SCOUTER and hDestSerial != INVALID_SERIAL_ID:
                        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestSerial ) )
                        DBO_ASSERT( pDestItem, "Invalid DestItem" )

                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )
                    else:
                        # 5. 아이템 장착타입 검사.
                        if not Logic_EquipSlotTypeFlagCheck( usDestSlotFlag, pSrcItemTable.dwEquip_Slot_Type_Bit_Flag ):
                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )

                    if pSrcItemTable.byRestrictType != ITEM_RESTRICT_TYPE_NONE and pGuildWarehouseItem.byRestrictState == ITEM_RESTRICT_STATE_TYPE_NONE:
                        # open dialog
                        data: "sMsgBoxData" = None
                        data.sMoveEquipInfo.hSerial = hSrcSerial
                        data.sMoveEquipInfo.bySrcPlace = pGuildWarehouseItem.byServerPlace
                        data.sMoveEquipInfo.bySrcPos = pGuildWarehouseItem.byPos
                        data.sMoveEquipInfo.byDestPos = ucDestSlotIdx
                        data.sMoveEquipInfo.bBank = False
                        data.sMoveEquipInfo.bGuildBank = True
                        data.sMoveEquipInfo.hNPCHandle = pGuildWarehouse.GetNPCHandle()

                        GetAlarmManager().AlarmMessage("DST_REVERTED_MB_CONFIRM_ACTIVATE", False, data)

                        NTL_RETURN("")

                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, CONTAINER_TYPE_EQUIP, ucDestSlotIdx):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcGuildWarehouseToBagSlot(hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcGuildWarehouseToBagSlot" )

                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    pGuildWarehouseItem = pGuildWarehouse.GetItem(hSrcSerial)
                    NTL_ASSERT(pGuildWarehouseItem, "Logic_ItemMoveSubProcGuildWarehouseToBagSlot, Not exist guild warehouse item of handle << " << hSrcSerial)
                    pSrcItemTable = pGuildWarehouseItem.pITEM_TBLDAT
                    NTL_ASSERT( pSrcItemTable, "Have No Table" )

                    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                    hDestBagSerial = pInventory.GetBagItem( ucDestSlotIdx )
                    nEmptyBagChildSlot = -1

                    # 1. DestSlot의 가방이 있을때와 없을때 체크.
                    if hDestBagSerial == INVALID_SERIAL_ID:
                        # 2. src아이템이 가방이라면.
                        if pSrcItemTable.byItem_Type == ITEM_TYPE_BAG:
                            # 3. src 가방의 사용기간 체크는 하지 않아도 된다. 창고에 저장하는 것들은 사용기간의 제한이 없다.
                            if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, CONTAINER_TYPE_BAGSLOT, ucDestSlotIdx):
                                def NTL_RETURN():
                                    else:
                                        def NTL_RETURN(arg0):
                                            pass  # TODO(snake): port the rest of this
                                        else:
                                            # 4. 가방이 아니고, dest에 가방도 없다면 취소.
                                            NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_NOT_BAG" )
                    else:
                        pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBagSerial ) )
                        NTL_ASSERT( pDestBagItem, "Invalid hDestBagSerial" )

                        # 4. dest의 가방이 꽉 찼을때 취소.
                        if pDestBagItem.FullChild():
                            NTL_RETURN( "DST_ITEM_BAG_FULL" )

                        nEmptyBagChildSlot = pDestBagItem.FindEmptyChildSlot()

                        # 5. 이 경우는 BagChildToBagChild서브로직으로.
                        NTL_RETURN( Logic_ItemMoveSubProcGuildWarehouseToBagChild( hSrcSerial, eDestPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount ) )

def Logic_ItemMoveSubProcGuildWarehouseToBagChild(hSrcSerial, eSrcPlace, ucSrcSlotIdx, eDestPlace, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcGuildWarehouseToBag" )

    # src
    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
    pGuildWarehouseItem = pGuildWarehouse.GetItem(hSrcSerial)
    NTL_ASSERT(pGuildWarehouseItem, "Logic_ItemMoveSubProcGuildWarehouseToBagSlot, Not exist guild warehouse item of handle << " << hSrcSerial)

    # dest
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    ucDestBagIdx = pInventory.FindBagSlot( hDestParentSerial )
    eDestBagType = Logic_ConvertBagIdxToContainerType( ucDestBagIdx )

    pDestBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestParentSerial ) )
    DBO_ASSERT( pDestBagItem, "Invalid DestBagItem" )
    pDestBagItemAttr = CNtlSobItemAttr( pDestBagItem.GetSobAttr() )
    DBO_ASSERT( pDestBagItemAttr, "Invalid DestBagItemAttr" )
    hDestSerial = pDestBagItem.GetChildSerial( ucDestSlotIdx )

    # 3. dest 가방의 사용기간 검사
    if pDestBagItemAttr.IsExpired():
        NTL_RETURN( "DST_ITEM_CAN_NOT_MOVE_BAG_EXPIRED_DURATION" )

    if Logic_IsStackMovable_from_GuildWarehouse(pGuildWarehouseItem, hDestSerial, uiStackCount):
        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveStackReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, eDestBagType, ucDestSlotIdx, uiStackCount):
            def NTL_RETURN():
                else:
                    def NTL_RETURN(arg0):
                        pass  # TODO(snake): port the rest of this
                    else:
                        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, eDestBagType, ucDestSlotIdx):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcGuildWarehouseToGuildWarehouse(hSrcSerial, ucSrcSlotIdx, hDestParentSerial, ucDestSlotIdx, uiStackCount) -> "str":
                    # src
                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()
                    pGuildWarehouseItem = pGuildWarehouse.GetItem(hSrcSerial)
                    bySrcIndex = (pGuildWarehouseItem.byServerPlace - CONTAINER_TYPE_GUILD_FIRST)
                    NTL_ASSERT(pGuildWarehouseItem, "Logic_ItemMoveSubProcGuildWarehouseToBagSlot, Not exist guild warehouse item of handle << " << hSrcSerial)

                    # 같은 슬롯은 이동하지 않는다
                    if bySrcIndex == hDestParentSerial:
                        if ucSrcSlotIdx == ucDestSlotIdx:
                            GetIconMoveManager().IconMoveEnd()
                            NTL_RETURN( "" )

                    # Dest
                    # hDestParentSerial : 핸들이 아니라 길드 창고의 인덱스를 받았다
                    pGuildWarehouseDestItem = pGuildWarehouse.GetItem(hDestParentSerial, ucDestSlotIdx)
                    eDestContainerType = Logic_ConverGuildWarehouseIdxToContainderType(hDestParentSerial)

                    if Logic_IsStackMovable_from_GuildWarehouse(pGuildWarehouseItem, pGuildWarehouseDestItem, uiStackCount):
                        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveStackReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, eDestContainerType, ucDestSlotIdx, uiStackCount):
                            def NTL_RETURN():
                                else:
                                    def NTL_RETURN(arg0):
                                        pass  # TODO(snake): port the rest of this
                                    else:
                                        if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseMoveReq(pGuildWarehouse.GetNPCHandle(), pGuildWarehouseItem.byServerPlace, pGuildWarehouseItem.byPos, eDestContainerType, ucDestSlotIdx):
                                            def NTL_RETURN():
                                                else:
                                                    def NTL_RETURN(arg0):
                                                        pass  # TODO(snake): port the rest of this

                #////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
                # Zenny 이동 관련

                def Logic_ItemMoveSubProcSubBagZennyToWarehouseZenny(hNPCHandle, uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcSubBagMoneyToWarehouse" )

                    # 창고(은행)에 돈을 넣다
                    if GetDboGlobal().GetGamePacketGenerator().SendBankZenny(hNPCHandle, uiZenny, True):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcSubBagZennyToGuildWarehouseZenny(hNPCHandle, uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcSubBagMoneyToGuildWarehouse" )

                    # 길드 창고(은행)에 돈을 넣다
                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseZennyReq(hNPCHandle, uiZenny, True):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcSubBagZennyToTradeCartZenny(hTargetHandle, uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcSubBagZennyToTradeCartZenny" )

                    uiTradeZenny = -1 * ( GetNtlSLGlobal().GetAdjustZennyInfo().GetAdjustZenny(SAdjustZennyInfo.USER_TRADE ) - uiZenny)

                    if GetDboGlobal().GetGamePacketGenerator().SendTradeZennyUpdateReq(hTargetHandle, uiTradeZenny):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcSubBagZennyToMailSystemZenny(uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcSubBagZennyToMailSystemZenny" )

                    GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, GetNtlSLGlobal().GetAdjustZennyInfo().GetAdjustZenny(SAdjustZennyInfo.MAIL_BOX ) - uiZenny )

                    GetIconMoveManager().IconMoveEnd()
                    NTL_RETURN( "" )

def Logic_ItemMoveSubProcWareHouseZennyToSubBagZenny(uiZenny) -> "str":
    NTL_FUNCTION( "Logic_ItemMoveSubProcWareHouseZennyToSubBagZenny" )

    pWarehouseCommonGui = CWarehouseCommonGui( GetDialogManager().GetDialog(DIALOG_WAREHOUSE_COMMON) )

    # 창고(은행)에서 돈을 뺀다
    if GetDboGlobal().GetGamePacketGenerator().SendBankZenny(pWarehouseCommonGui.GetNPCHandle(), uiZenny, False):
        def NTL_RETURN():
            else:
                def NTL_RETURN(arg0):
                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcGuildWareHouseZennyToSubBagZenny(uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcGuildWareHouseZennyToSubBagZenny" )

                    pGuildWarehouse = GetNtlSLGlobal().GetSobAvatar().GetGuildWarehouse()

                    # 길드 창고(은행)에 돈을 뺀다
                    if GetDboGlobal().GetGamePacketGenerator().SendGuildWarehouseZennyReq(pGuildWarehouse.GetNPCHandle(), uiZenny, False):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcTradeCartZennyToSubBagZenny(uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcTradeCartZennyToSubBagZenny" )

                    uiTradeZenny = -1 * (GetNtlSLGlobal().GetAdjustZennyInfo().GetAdjustZenny(SAdjustZennyInfo.USER_TRADE ) + uiZenny)
                    pGui = CTradeCart( GetDialogManager().GetDialog(DIALOG_TRADECART) )

                    if not pGui:
                        NTL_RETURN( "DST_ZENNY_CAN_NOT_MOVE_TO_TRADECART_NOT_VALID" )

                    uiTargetSerial = pGui.GetTargetSerial()

                    if GetDboGlobal().GetGamePacketGenerator().SendTradeZennyUpdateReq(uiTargetSerial, uiTradeZenny):
                        def NTL_RETURN():
                            else:
                                def NTL_RETURN(arg0):
                                    pass  # TODO(snake): port the rest of this

                def Logic_ItemMoveSubProcMailSystemZennyToSubBagZenny(uiZenny) -> "str":
                    NTL_FUNCTION( "Logic_ItemMoveSubProcMailSystemZennyToSubBagZenny" )

                    GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, GetNtlSLGlobal().GetAdjustZennyInfo().GetAdjustZenny(SAdjustZennyInfo.MAIL_BOX ) + uiZenny )
                    GetIconMoveManager().IconMoveEnd()
                    NTL_RETURN( "" )
