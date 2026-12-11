# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItem.cpp` (484 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLItemProperty import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)

# simulation
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobAttrFactory import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hParentSerial = INVALID_SERIAL_ID
        m_eItemPos = SIP_NONE
        m_uiSlotIdx = -1
        m_iChildNum = 0
        m_pChildSerial = None


        m_pIcon = NTL_NEW CNtlSobItemIcon
        m_pIcon.SetSobObj(self)

def __del__(self):
    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobItem::Create")

    if not CNtlSob.Create():
        NTL_RETURN(False)

    # class name 설정.
    SetClassName(SLCLASS_NAME_SLOT_ITEM)

    m_pIcon.Create()
    m_pIcon.PostCreate()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSobItem::Destroy")

    # Update 가 걸려있는 경우 삭제.
    if CNtlSobItemAttr( GetSobAttr() ).GetDurationType():
        GetNtlSobManager().RemoveUpdateQueue( self )

    # icon destroy
    if m_pIcon:
        m_pIcon.Destroy()

        NTL_DELETE( m_pIcon )

    # parent에 자신을 등록을 없애준다.
    pParentSobItem = GetParentItem()
    if pParentSobItem:
        pParentSobItem.SetChildSerial(GetItemSlotIdx(), INVALID_SERIAL_ID)

    # child item을 없애준다.
    if m_pChildSerial:
        for i in range(0, m_iChildNum):
            if IsValidChild(i):
                pChildSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetChildSerial(i)))
                # When the whole inventory is torn down (teleport, logout) a child can already be gone while its serial remains.
                if pChildSobItem:
                    pChildSobItem.SetParentItemSerial(INVALID_SERIAL_ID)
                CNtlSLEventGenerator.SobDelete(GetChildSerial(i))

        NTL_DELETE(m_pChildSerial)

    m_hParentSerial = INVALID_SERIAL_ID
    m_iChildNum = 0

    CNtlSob.Destroy()

    NTL_RETURNVOID()


def Update(self, fElapsed) -> None:
    if m_pSobAttr:
        CNtlSobItemAttr( m_pSobAttr ).Update( fElapsed )

    if m_pIcon:
        m_pIcon.Update( fElapsed )

def CreateEventHandler(self, pMsg) -> None:
    pSobItemCreate = SNtlEventSobItemCreate(pMsg.pData)
    pItemAttr = CNtlSobItemAttr( GetSobAttr() )

    # 현재 아이템이 Child Slot을 가지는 아이템이면
    if pItemAttr.IsContainerItem():
        AllocateChild(pItemAttr.GetChildSlotSize())

    # peessi : 사용기간 제한 아이템은 Update
    if pSobItemCreate.byDurationType:
        GetNtlSobManager().AddUpdate( self )

    byPlace = pSobItemCreate.byPlace

    if byPlace == CONTAINER_TYPE_BAGSLOT:
        SetItemPosition(SIP_BAG)
        SetItemSlotIdx(pSobItemCreate.bySlotIdx)
    elif byPlace >= CONTAINER_TYPE_BAG_FIRST and byPlace <= CONTAINER_TYPE_BAG_LAST:
        SetItemPosition(SIP_BAG_CHILD)
        SetItemSlotIdx(pSobItemCreate.bySlotIdx)
        pParentSobItem = CNtlSobItem( pSobItemCreate.pParentSobObj )
        NTL_ASSERT(pParentSobItem, "CNtlSobItem::CreateEventHandler is item bag child type")
        pParentSobItem.SetChildSerial(pSobItemCreate.bySlotIdx, GetSerialID())
        SetParentItemSerial(pParentSobItem.GetSerialID())
    elif byPlace == CONTAINER_TYPE_EQUIP:
        SetItemPosition(SIP_EQUIP)
        SetItemSlotIdx(pSobItemCreate.bySlotIdx)
    elif byPlace == CONTAINER_TYPE_BANKSLOT:
        SetItemPosition(SIP_WAREHOUSE)
        SetItemSlotIdx(pSobItemCreate.bySlotIdx)
    elif byPlace >= CONTAINER_TYPE_BANK1 and byPlace <= CONTAINER_TYPE_BANK_LAST:
        SetItemPosition(SIP_WAREHOUSE_CHILD)
        SetItemSlotIdx(pSobItemCreate.bySlotIdx)
        pParentSobItem = CNtlSobItem( pSobItemCreate.pParentSobObj )
        NTL_ASSERT(pParentSobItem, "CNtlSobItem::CreateEventHandler is item bag child type")
        pParentSobItem.SetChildSerial(pSobItemCreate.bySlotIdx, GetSerialID())
        SetParentItemSerial(pParentSobItem.GetSerialID())
    else:
        NTL_ASSERTFAIL("CNtlSobItem::CreateEventHandler : item place not invalid" << pSobItemCreate.byPlace)

def UpdateEventHandler(self, pMsg) -> None:
    #! peessi : In case of UnIdentified item, bag does not create child space even when created.
    pItemAttr = CNtlSobItemAttr( GetSobAttr() )

    if pItemAttr.IsContainerItem() and not m_pChildSerial:
        AllocateChild( pItemAttr.GetChildSlotSize() )

def ItemMoveEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobItem::ItemMoveEventHandler")

    pItemMove = SNtlEventSobItemMove(pMsg.pData)
    if pItemMove.hSrcSerial == GetSerialID():
        if pItemMove.byDestPlace == CONTAINER_TYPE_BAGSLOT:
            SetItemPosition(SIP_BAG)
        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            SetItemPosition(SIP_BAG_CHILD)
        elif pItemMove.byDestPlace == CONTAINER_TYPE_EQUIP:
            SetItemPosition(SIP_EQUIP)
        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BANK1 or pItemMove.byDestPlace <= CONTAINER_TYPE_BANK_LAST:
            SetItemPosition(SIP_WAREHOUSE_CHILD)

        SetItemSlotIdx(pItemMove.byDestSlotIdx)

    if pItemMove.hDestSerial == GetSerialID():
        if pItemMove.bySrcPlace == CONTAINER_TYPE_BAGSLOT:
            SetItemPosition(SIP_BAG)
        elif pItemMove.bySrcPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.bySrcPlace <= CONTAINER_TYPE_BAG_LAST:
            SetItemPosition(SIP_BAG_CHILD)
        elif pItemMove.bySrcPlace == CONTAINER_TYPE_EQUIP:
            SetItemPosition(SIP_EQUIP)
        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BANKSLOT:
            SetItemPosition(SIP_WAREHOUSE)
        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BANK1 or pItemMove.byDestPlace <= CONTAINER_TYPE_BANK_LAST:
            SetItemPosition(SIP_WAREHOUSE_CHILD)

        SetItemSlotIdx(pItemMove.bySrcSlotIdx)

    NTL_RETURNVOID()

def ItemStackMoveEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobItem::ItemStackMoveEventHandler")

    pItemStackMove = SNtlEventSobItemStackMove(pMsg.pData)

    pItemAttr = CNtlSobItemAttr( GetSobAttr() )

    if GetSerialID() == pItemStackMove.hSrcSerial:
        pItemAttr.SetStackNum( pItemStackMove.bySrcStackCount )
    elif GetSerialID() == pItemStackMove.hDestSerial:
        pItemAttr.SetStackNum( pItemStackMove.byDestStackCount )

    NTL_RETURNVOID()

def ItemRestrictStateUpdateEventHandler(self, pMsg) -> None:
    pSobItemUpdate = SNtlEventSobItemRestrictionUpdate(pMsg.pData)

    pSobItemAttr = CNtlSobItemAttr(GetSobAttr())

    pSobItemAttr.SetRestrictState(pSobItemUpdate.byRestrictState)

def ItemSocketInsertBeadEventHandler(self, pMsg) -> None:
    pSobItemUpdate = SNtlEventItemSocketInsertBead(pMsg.pData)

    pSobItemAttr = CNtlSobItemAttr(GetSobAttr())

    pSobItemAttr.SetRestrictState(pSobItemUpdate.byRestrictState)
    pSobItemAttr.SetDurationType(pSobItemUpdate.byDurationType)
    pSobItemAttr.SetStartTime(pSobItemUpdate.nUseStartTime)
    pSobItemAttr.SetEndTime(pSobItemUpdate.nUseEndTime)

    pSobItemAttr.GetOptionSet().SetItemOption(NTL_MAX_RANDOM_OPTION_IN_ITEM - 2, pSobItemUpdate.pRandomOption[0].wOptionIndex, pSobItemUpdate.pRandomOption[0].optionValue)
    pSobItemAttr.GetOptionSet().SetItemOption(NTL_MAX_RANDOM_OPTION_IN_ITEM - 1, pSobItemUpdate.pRandomOption[1].wOptionIndex, pSobItemUpdate.pRandomOption[1].optionValue)

def ItemSocketDestroyBeadEventHandler(self, pMsg) -> None:
    pSobItemUpdate = SNtlEventItemSocketDestroyBead(pMsg.pData)

    pSobItemAttr = CNtlSobItemAttr(GetSobAttr())

    pSobItemAttr.SetRestrictState(pSobItemUpdate.byRestrictState)
    pSobItemAttr.SetDurationType(pSobItemUpdate.byDurationType)

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlSobItem::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        # item attribute events.
        GetSobAttr().HandleEvents(pMsg)

        # item create event handler.
        CreateEventHandler(pMsg)

        # item icon events.
        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobItemMove or pMsg.Id == g_EventSobWarehouseItemMove:
        ItemMoveEventHandler(pMsg)

        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobItemSort:
        # tw: the container already points to the item at its new slot, merged stacks keep the new count
        pItemSort = SNtlEventSobItemSort(pMsg.pData)
        if pItemSort.hItemSerialId == GetSerialID():
            SetItemSlotIdx(pItemSort.bySlotIdx)

            pSobItemAttr = CNtlSobItemAttr(GetSobAttr())
            pSobItemAttr.SetStackNum(pItemSort.byStackCount)

        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobItemStackMove or pMsg.Id == g_EventSobWarehouseItemStackMove:
        ItemStackMoveEventHandler(pMsg)

        m_pIcon.HandleEvents(pMsg)
    elif pMsg.Id == g_EventSobItemUpdate:
        # Order is important. On the Icon, check the previous Attr state.
        m_pIcon.HandleEvents(pMsg)

        GetSobAttr().HandleEvents(pMsg)
        # Order is important. In the case of an unidentified item in the Attr, after inputting data, it is processed by UpdateEventHandler.
        UpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemRestrictionUpdate:
        # Order is important. On the Icon, check the previous Attr state.
        m_pIcon.HandleEvents(pMsg)

        ItemRestrictStateUpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventItemSocketInsertBead:
        ItemSocketInsertBeadEventHandler(pMsg)
    elif pMsg.Id == g_EventItemSocketDestroyBead:
        ItemSocketDestroyBeadEventHandler(pMsg)

    NTL_RETURNVOID()


def AllocateChild(self, iChildNum) -> None:
    NTL_FUNCTION("CNtlSobItem::AllocateChild")

    NTL_ASSERT(m_pChildSerial == None, "Child Item pointer not Null")

    m_iChildNum = iChildNum
    m_pChildSerial = NTL_NEW RwUInt32 [iChildNum]

    for i in range(0, m_iChildNum):
        m_pChildSerial[i] = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def GetParentItem(self) -> "CNtlSobItem":
    if m_hParentSerial == INVALID_SERIAL_ID:
        return None

    pSobParentItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hParentSerial))

    return pSobParentItem


def GetParentItemPosition(self) -> "CNtlSobItem.SLOT_ITEM_POSITION":
    if m_hParentSerial == INVALID_SERIAL_ID:
        return SIP_NONE

    pSobParentItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hParentSerial))

    return pSobParentItem.GetItemPosition()

def GetParentItemSlotIdx(self) -> "RwUInt32":
    if m_hParentSerial == INVALID_SERIAL_ID:
        return SIP_NONE

    pSobParentItem = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hParentSerial))

    return pSobParentItem.GetItemSlotIdx()

def GetChildItem(self, iIdx) -> "CNtlSobItem":
    if not IsValidChild(iIdx):
        return None

    uiSerial = GetChildSerial(iIdx)
    return CNtlSobItem(GetNtlSobManager().GetSobObject(uiSerial))

def FindEmptyChildSlot(self) -> "RwInt32":
    if m_pChildSerial == None:
        return -1

    for i in range(0, m_iChildNum):
        if m_pChildSerial[i] == INVALID_SERIAL_ID:
            return i

    return -1


def IsDragAndDropPossible(self) -> "RwBool":
    return True

def IsUsePossible(self) -> "RwBool":
    return m_pIcon.IsUsePossible()

def IsStackable(self) -> "RwBool":
    return m_pIcon.IsStackable()

def IsEquipItem(self) -> "RwBool":
    pItemAttr = CNtlSobItemAttr( GetSobAttr() )
    return pItemAttr.IsEquipItem()

def IsBagItem(self) -> "RwBool":
    pItemAttr = CNtlSobItemAttr( GetSobAttr() )
    return pItemAttr.IsBagItem()

def IsScouterItem(self) -> "RwBool":
    pItemAttr = CNtlSobItemAttr( GetSobAttr() )
    return pItemAttr.IsScouterItem()

def GetIcon(self) -> "CNtlSobIcon":
    return m_pIcon
