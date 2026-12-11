# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWareHouse.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWareHouse.cpp` (675 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWareHouse import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

from NtlSLLogic import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_uiZenny(0)
    ,m_bHaveCommonWarehouse(False)
,m_bRecieveData_from_Server(False)
    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        m_hWareHouseSlot[i] = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlWarehouse::Destroy")

    NTL_RETURNVOID()

def GetSlotSerailID(self, bySlot) -> "SERIAL_HANDLE":
    if False == Logic_IsUsableIndex(bySlot, NTL_MAX_BANKSLOT_COUNT):
        return INVALID_SERIAL_ID

    return m_hWareHouseSlot[bySlot]

def FindWarehouseSlot(self, hSerial) -> "RwUInt8":
    for i in range(0, NTL_MAX_BANKSLOT_COUNT):
        if m_hWareHouseSlot[i] == hSerial:
            return i

    return INVALID_BYTE

def GetZenny(self) -> "RwUInt32":
    return m_uiZenny

def IsHaveCommonWarehouse(self) -> "RwBool":
    return m_bHaveCommonWarehouse

def IsRecieveData_from_Server(self) -> "RwBool":
    return m_bRecieveData_from_Server

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CNtlWarehouse::HandleEvents")

    if pMsg.Id == g_EventSobWarehouseUpdate:
        pSobWarehouseUpdate = SNtlEventSobWarehouseUpdate( pMsg.pData )

        match pSobWarehouseUpdate.uiMessageType:
            case NESWUT_RECIEVE_DATA:
                # 게임중 처음 창고 데이터를 받았다
                m_bRecieveData_from_Server = True
                break
            case NESWUT_WAREHOUSE_START:
                # 게임중 처음으로 창고를 열었다
                break
            case NESWUT_ADD_ZENNY:
                # 창고에 제니가 늘었다
                m_uiZenny += pSobWarehouseUpdate.uiValue
                break
            case NESWUT_SUB_ZENNY:
                # 창고에 제니가 줄었다
                m_uiZenny -= pSobWarehouseUpdate.uiValue
                break
            case NESWUT_CLOSE:
                break
    elif pMsg.Id == g_EventSobWarehouseItemCreate:
        CreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobWarehouseItemAdd:
        AddEventHandler(pMsg)
    elif pMsg.Id == g_EventSobWarehouseItemDelete:
        DeleteEventHandler(pMsg)
    elif pMsg.Id == g_EventSobWarehouseItemMove:
        ItemMoveEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemSort:
        ItemSortEventHandler(pMsg)
    elif pMsg.Id == g_EventSobWarehouseItemStackMove:
        ItemStackMoveEventHandler(pMsg)

    NTL_RETURNVOID()

def CreateItem(self, pParentSobItem, pItemProfile) -> "CNtlSobItem":
    if not pItemProfile:
        DBO_FAIL("Null item profile pointer")
        return None

    pSobObj = CNtlSLEventGenerator.SobSlotItemCreate(pParentSobItem, SLCLASS_SLOT_ITEM, pItemProfile.handle, pItemProfile.tblidx, pItemProfile.sOptionSet, pItemProfile.byPlace, pItemProfile.byPos, pItemProfile.byStackcount, pItemProfile.byRank, pItemProfile.byGrade, pItemProfile.byCurDur, pItemProfile.bNeedToIdentify, False, pItemProfile.byBattleAttribute, pItemProfile.byRestrictState, pItemProfile.awchMaker, pItemProfile.byDurationType, pItemProfile.nUseStartTime, pItemProfile.nUseEndTime)

    if not pSobObj:
        DBO_FAIL("Fail to create sob item")
        return None

    pSobItem = CNtlSobItem(pSobObj)
    pSobItem.SetOwnerID(GetNtlSLGlobal().GetSobAvatar().GetSerialID())

    return pSobItem

def CreateItem(self, pParentSobItem, pSobItemAdd) -> "CNtlSobItem":
    if not pSobItemAdd:
        DBO_FAIL("Null pointer")
        return None

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobObj = CNtlSLEventGenerator.SobSlotItemCreate(pParentSobItem, SLCLASS_SLOT_ITEM, pSobItemAdd.hItemSerialId, pSobItemAdd.uiItemTblId, pSobItemAdd.sOptionSet, pSobItemAdd.byPlace, pSobItemAdd.bySlotIdx, pSobItemAdd.byStackCount, pSobItemAdd.byRank, pSobItemAdd.byGrade, pSobItemAdd.byDur, pSobItemAdd.bNeedToIdentify, False, pSobItemAdd.byBattleAttribute, pSobItemAdd.byRestrictState, pSobItemAdd.wszMaker, pSobItemAdd.byDurationType, pSobItemAdd.StartTime, pSobItemAdd.EndTime)

    if not pSobObj:
        DBO_FAIL("Fail to create sob item")
        return None

    pSobItem = CNtlSobItem(pSobObj)
    pSobItem.SetOwnerID(pSobAvatar.GetSerialID())

    return pSobItem


def CreateEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlWarehouse::CreateEventHandler")

    pSobItemCreate = SNtlEventSobWarehouseItemCreate(pMsg.pData)
    pItemProfile = sITEM_PROFILE(pSobItemCreate.pData)

    for i in range(0, pSobItemCreate.byItemCount):
        byPlace = pItemProfile[i].byPlace
        if byPlace == CONTAINER_TYPE_BANKSLOT:
            if False == Logic_IsUsableIndex(pItemProfile[i].byPos, NTL_MAX_BANKSLOT_COUNT):
                DBO_FAIL("CONTAINER_TYPE_BANKSLOT Bag Slot idx is invalid : " << pItemProfile[i].byPos)
                NTL_RETURNVOID()


            CreateItem(None, pItemProfile[i])

            m_hWareHouseSlot[pItemProfile[i].byPos] = pItemProfile[i].handle

            bySlot = (pItemProfile[i].byPos + CONTAINER_TYPE_BANK1)
            if bySlot == CONTAINER_TYPE_BANK4:
                # 공유 창고를 구입하였다
                m_bHaveCommonWarehouse = True
            elif bySlot >= CONTAINER_TYPE_BANK1 and bySlot <= CONTAINER_TYPE_BANK3:
                pass  # TODO(snake): port the rest of this
                # 일반 창고를 구입하였다

            # 창고를 구입했음을 클라이언트 단에 알린다
            CNtlSLEventGenerator.SobUpdate(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), EVENT_AIUT_WAREHOUSE, NESWUT_BUY_SLOT)
        elif byPlace >= CONTAINER_TYPE_BANK1 and byPlace <= CONTAINER_TYPE_BANK4:
            byIndex = (byPlace - CONTAINER_TYPE_BANK1)

            if False == Logic_IsUsableIndex(byIndex, NTL_MAX_BANKSLOT_COUNT):
                NTL_RETURNVOID()

            CreateItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[byIndex]), pItemProfile[i])

    NTL_RETURNVOID()

def AddEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlWarehouse::AddEventHandler")

    pSobItemAdd = SNtlEventSobItemAdd( pMsg.pData )

    byPlace = pSobItemAdd.byPlace
    if byPlace == CONTAINER_TYPE_BANK1:
        CreateItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[0]), pSobItemAdd)
    elif byPlace == CONTAINER_TYPE_BANK2:
        CreateItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[1]), pSobItemAdd)
    elif byPlace == CONTAINER_TYPE_BANK3:
        CreateItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[2]), pSobItemAdd)
    elif byPlace == CONTAINER_TYPE_BANK4:
        CreateItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[3]), pSobItemAdd)

    NTL_RETURNVOID()

def DeleteEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlWarehouse::DeleteEventHandler")

    pSobItemDelete = SNtlEventSobItemDelete( pMsg.pData )

    if pSobItemDelete.byPlace == CONTAINER_TYPE_BANKSLOT:
        if False == Logic_IsUsableIndex(pSobItemDelete.bySlotIdx, NTL_MAX_BANKSLOT_COUNT):
            DBO_FAIL("Invalid index : " << pSobItemDelete.bySlotIdx)
            NTL_RETURNVOID()

        m_hWareHouseSlot[pSobItemDelete.bySlotIdx] = INVALID_SERIAL_ID
    elif pSobItemDelete.byPlace > CONTAINER_TYPE_BANK_FIRST and pSobItemDelete.byPlace <= CONTAINER_TYPE_BANK_LAST:
        CNtlSLEventGenerator.SobDelete( pSobItemDelete.hItemSerialId )

        # delete for parent bag
        bySrcParentSlotIdx = (pSobItemDelete.byPlace - CONTAINER_TYPE_BANK1)

        if False == Logic_IsUsableIndex(bySrcParentSlotIdx, NTL_MAX_BANKSLOT_COUNT):
            DBO_FAIL("Invalid index : " << bySrcParentSlotIdx)
            NTL_RETURNVOID()

        pSrcParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(m_hWareHouseSlot[bySrcParentSlotIdx]) )
        if not pSrcParentBagSobItem:
            DBO_FAIL("src parent item instance is null !!!. src item handle is" << m_hWareHouseSlot[bySrcParentSlotIdx])
            NTL_RETURNVOID()

        pSrcParentBagSobItem.SetChildSerial(pSobItemDelete.bySlotIdx, INVALID_SERIAL_ID)

    NTL_RETURNVOID()

def ItemMoveEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlWarehouse::ItemMoveEventHandler")

    pItemMove = SNtlEventSobItemMove(pMsg.pData)

    # source item handle event
    pSrcSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pItemMove.hSrcSerial) )
    if not pSrcSobItem:
        DBO_FAIL("source item instance is null !!!. src item handle : " << pItemMove.hSrcSerial)
        NTL_RETURNVOID()

    if pItemMove.byDestPlace > CONTAINER_TYPE_BANK_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BANK_LAST:
        # 창고로 아이템을 넣는 경우

        byDestParentSlotIdx = (pItemMove.byDestPlace - CONTAINER_TYPE_BANK1)

        if False == Logic_IsUsableIndex(byDestParentSlotIdx, NTL_MAX_BANKSLOT_COUNT):
            DBO_FAIL("Invalid index : " << byDestParentSlotIdx)
            NTL_RETURNVOID()

        pDestParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hWareHouseSlot[byDestParentSlotIdx] ) )
        if not pDestParentBagSobItem:
            DBO_FAIL("dest parent item instance is null !!!. dest item handle : " << m_hWareHouseSlot[byDestParentSlotIdx])
            NTL_RETURNVOID()

        # source 이동.
        pSrcSobItem.SetParentItemSerial(m_hWareHouseSlot[byDestParentSlotIdx])
        pDestParentBagSobItem.SetChildSerial(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

        if pItemMove.bySrcPlace > CONTAINER_TYPE_BANK_FIRST and pItemMove.bySrcPlace <= CONTAINER_TYPE_BANK_LAST:
            bySrcParentSlotIdx = (pItemMove.bySrcPlace - CONTAINER_TYPE_BANK1)

            if False == Logic_IsUsableIndex(bySrcParentSlotIdx, NTL_MAX_BANKSLOT_COUNT):
                DBO_FAIL("Invalid index : " << bySrcParentSlotIdx)
                NTL_RETURNVOID()

            pSrcParentBagSobItem = CNtlSobItem((GetNtlSobManager().GetSobObject(m_hWareHouseSlot[bySrcParentSlotIdx]) ) )
            if not pSrcParentBagSobItem:
                DBO_FAIL("src parent item instance is null !!!. src item handle is " << m_hWareHouseSlot[bySrcParentSlotIdx])
                NTL_RETURNVOID()

            # dest 이동.
            if pItemMove.hDestSerial != INVALID_SERIAL_ID:
                pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
                if not pDestSobItem:
                    DBO_FAIL("Dest item instance is null !!!. dest item handle is " << pItemMove.hDestSerial)
                    NTL_RETURNVOID()

                pDestSobItem.SetParentItemSerial(pSrcParentBagSobItem.GetSerialID())

            pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)
        elif pItemMove.bySrcPlace == CONTAINER_TYPE_BAGSLOT:
            # dest 이동.
            pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
            pInventory.SetBagItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)
        elif pItemMove.bySrcPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.bySrcPlace <= CONTAINER_TYPE_BAG_LAST:
            pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
            bySrcParentSlotIdx = (pItemMove.bySrcPlace - CONTAINER_TYPE_BAG1)
            hSrcItemHandle = pInventory.GetBagItem(bySrcParentSlotIdx)
            pSrcParentBagSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hSrcItemHandle) )
            if not pSrcParentBagSobItem:
                DBO_FAIL("src parent item instance is null !!!. src item handle is " << hSrcItemHandle)
                NTL_RETURNVOID()

            # dest 이동.
            if pItemMove.hDestSerial != INVALID_SERIAL_ID:
                pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
                if not pDestSobItem:
                    DBO_FAIL("Dest item instance is null !!!. dest item handle is " << pItemMove.hDestSerial)
                    NTL_RETURNVOID()

                pDestSobItem.SetParentItemSerial(pSrcParentBagSobItem.GetSerialID())

            pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)
        elif pItemMove.bySrcPlace == CONTAINER_TYPE_EQUIP:
            pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

            # dest 이동.
            if pItemMove.hDestSerial != INVALID_SERIAL_ID:
                pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
                if not pDestSobItem:
                    DBO_FAIL("Dest item instance is null !!!. dest item handle is " << pItemMove.hDestSerial)
                    NTL_RETURNVOID()

                pDestSobItem.SetParentItemSerial(INVALID_SERIAL_ID)

            pInventory.SetEquipItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)
    elif pItemMove.bySrcPlace > CONTAINER_TYPE_BANK_FIRST and pItemMove.bySrcPlace <= CONTAINER_TYPE_BANK_LAST:
        # 창고에서 아이템을 다른 컨테이너로 옮기는 경우

        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
        bySrcParentSlotIdx = (pItemMove.bySrcPlace - CONTAINER_TYPE_BANK1)

        if False == Logic_IsUsableIndex(bySrcParentSlotIdx, NTL_MAX_BANKSLOT_COUNT):
            DBO_FAIL("Invalid index : " << bySrcParentSlotIdx)
            NTL_RETURNVOID()

        pSrcParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hWareHouseSlot[bySrcParentSlotIdx] ) )
        if not pSrcParentBagSobItem:
            DBO_FAIL("source parent item instance is null !!!. src item handle is " << m_hWareHouseSlot[bySrcParentSlotIdx])
            NTL_RETURNVOID()

        # dest 이동.
        if pItemMove.hDestSerial != INVALID_SERIAL_ID:
            pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
            if not pDestSobItem:
                DBO_FAIL("Dest item instance is null !!!. dest item handle is " << pItemMove.hDestSerial )
                NTL_RETURNVOID()

            pDestSobItem.SetParentItemSerial(pSrcParentBagSobItem.GetSerialID())

        pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

        if pItemMove.byDestPlace == CONTAINER_TYPE_BAGSLOT:
            # source 이동.
            pSrcSobItem.SetParentItemSerial(INVALID_SERIAL_ID)
            pInventory.SetBagItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)
        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            # source 이동.
            byDestParentSlotIdx = (pItemMove.byDestPlace - CONTAINER_TYPE_BAG1)
            hDestItemHandle = pInventory.GetBagItem(byDestParentSlotIdx)
            pDestParentBagSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject( hDestItemHandle ) )
            if not pSrcParentBagSobItem:
                DBO_FAIL("dest parent item instance is null !!!. dest item handle is " << hDestItemHandle)
                NTL_RETURNVOID()

            pSrcSobItem.SetParentItemSerial(pInventory.GetBagItem(byDestParentSlotIdx))
            pDestParentBagSobItem.SetChildSerial(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)
        elif pItemMove.byDestPlace == CONTAINER_TYPE_EQUIP:
            # source 이동.
            pSrcSobItem.SetParentItemSerial(INVALID_SERIAL_ID)
            pInventory.SetEquipItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

    # source item handle event
    pSrcSobItem.HandleEvents(pMsg)

    # dest item handle event
    if pItemMove.hDestSerial != INVALID_SERIAL_ID:
        pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pItemMove.hDestSerial) )
        if not pDestSobItem:
            DBO_FAIL("dest item instance is null !!!. dest item handle is " << pItemMove.hDestSerial)
            NTL_RETURNVOID()

        pDestSobItem.HandleEvents(pMsg)

    NTL_RETURNVOID()

def ItemStackMoveEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlWarehouse::ItemStackMoveEventHandler")

    pItemStackMove = SNtlEventSobItemStackMove(msg.pData)

    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMove.hSrcSerial ) )
    if not pSrcItem:
        DBO_FAIL("SrcItem is Null!! item handle : " << pItemStackMove.hDestSerial)
        NTL_RETURNVOID()


    hDestBag: "SERIAL_HANDLE" = None

    if pItemStackMove.byDestPlace >= CONTAINER_TYPE_BANK1 and pItemStackMove.byDestPlace <= CONTAINER_TYPE_BANK_LAST:
        uiIndex = pItemStackMove.byDestPlace - CONTAINER_TYPE_BANK1

        if False == Logic_IsUsableIndex(uiIndex, NTL_MAX_BANKSLOT_COUNT):
            DBO_FAIL("Invalid index : " << uiIndex)
            NTL_RETURNVOID()

        hDestBag = m_hWareHouseSlot[uiIndex]
    elif pItemStackMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemStackMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
        hDestBag = pInventory.GetBagItem(pItemStackMove.byDestPlace - CONTAINER_TYPE_BAG1)
    else:
        NTL_RETURNVOID()

    pDestBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBag ) )
    if not pDestBag:
        DBO_FAIL("Dest Bag is Null!!. dest item handle is " << hDestBag)
        NTL_RETURNVOID()

    # 둘로 나뉠 때
    if pDestBag.GetChildSerial( pItemStackMove.byDestSlotIdx ) == INVALID_SERIAL_ID:
        pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
        pItemData = pSrcItemAttr.GetItemTbl()
        if not pItemData:
            DBO_FAIL("SrcItem Table is NULL!. srd item handle : " << pItemStackMove.hSrcSerial)
            NTL_RETURNVOID()

        # Item Create
        if pItemStackMove.byDestPlace >= CONTAINER_TYPE_BAGSLOT and pItemStackMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            CNtlSLEventGenerator.SobItemAdd( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hDestSerial, pItemData.tblidx, pSrcItemAttr.GetOptionSet(), pItemStackMove.byDestPlace, pItemStackMove.byDestSlotIdx, pItemStackMove.byDestStackCount, pSrcItemAttr.GetRank(), pSrcItemAttr.GetGrade(), pSrcItemAttr.GetDur(), pSrcItemAttr.GetMaxDur(), False, pSrcItemAttr.GetBattleAttribute(), pSrcItemAttr.GetRestrictState(), pSrcItemAttr.GetMaker(), pSrcItemAttr.GetDurationType(), pSrcItemAttr.GetStartTime(), pSrcItemAttr.GetEndTime())
        else:
            CNtlSLEventGenerator.SobWarehouseItemAdd( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hDestSerial, pItemData.tblidx, pSrcItemAttr.GetOptionSet(), pItemStackMove.byDestPlace, pItemStackMove.byDestSlotIdx, pItemStackMove.byDestStackCount, pSrcItemAttr.GetRank(), pSrcItemAttr.GetGrade(), pSrcItemAttr.GetDur(), pSrcItemAttr.GetMaxDur(), False, pSrcItemAttr.GetBattleAttribute(), pSrcItemAttr.GetRestrictState(), pSrcItemAttr.GetMaker(), pSrcItemAttr.GetDurationType(), pSrcItemAttr.GetStartTime(), pSrcItemAttr.GetEndTime())

        pSrcItem.HandleEvents( msg )

    #  하나로 합쳐질 때
    elif pItemStackMove.bySrcStackCount == 0:
        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMove.hDestSerial ) )
        if not pDestItem:
            DBO_FAIL("DestItem is Null!! item handle : " << pItemStackMove.hDestSerial)
            NTL_RETURNVOID()

        # Item Delete
        if pItemStackMove.bySrcPlace >= CONTAINER_TYPE_BAGSLOT and pItemStackMove.bySrcPlace <= CONTAINER_TYPE_BAG_LAST:
            CNtlSLEventGenerator.SobItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hSrcSerial, pItemStackMove.bySrcPlace, pItemStackMove.bySrcSlotIdx )
        else:
            CNtlSLEventGenerator.SobWarehouseItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hSrcSerial, pItemStackMove.bySrcPlace, pItemStackMove.bySrcSlotIdx )

        # Stack 적용
        pDestItem.HandleEvents( msg )

    # 둘다 존재할 때
    else:
        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMove.hDestSerial ) )
        if not pDestItem:
            DBO_FAIL("DestItem is Null!! item handle : " << pItemStackMove.hDestSerial)
            NTL_RETURNVOID()

        pSrcItem.HandleEvents( msg )
        pDestItem.HandleEvents( msg )

    NTL_RETURNVOID()

# tw: the item takes its new position in its bank page, its old slot is cleared only if it still holds the item
# (another item may already have been moved there by this sort)
def ItemSortEventHandler(self, pMsg) -> None:
    pItemSort = SNtlEventSobItemSort(pMsg.pData)

    if pItemSort.byPlace < CONTAINER_TYPE_BANK1 or pItemSort.byPlace > CONTAINER_TYPE_BANK4:
        return

    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pItemSort.hItemSerialId))
    pBagSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hWareHouseSlot[pItemSort.byPlace - CONTAINER_TYPE_BANK1]))
    if pSobItem == None or pBagSobItem == None:
        DBO_FAIL("CNtlWarehouse::ItemSortEventHandler : item or bank page instance is null")
        return

    iOldSlotIdx = pSobItem.GetItemSlotIdx()
    if iOldSlotIdx != pItemSort.bySlotIdx:
        pBagSobItem.SetChildSerial(pItemSort.bySlotIdx, pItemSort.hItemSerialId)

        if pBagSobItem.GetChildSerial(iOldSlotIdx) == pItemSort.hItemSerialId:
            pBagSobItem.SetChildSerial(iOldSlotIdx, INVALID_SERIAL_ID)

    pSobItem.HandleEvents(pMsg)
