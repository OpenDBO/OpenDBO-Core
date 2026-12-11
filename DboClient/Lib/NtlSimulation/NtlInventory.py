# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlInventory.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlInventory.cpp` (1387 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItem import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

from RWS import *
##include "../../Client/Gui/AlarmManager.h"

def __init__(self):
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_uiTblId[i] = INVALID_TBLIDX

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetEquipTableId(self, bySlotIdx, uiTblId) -> None:
    NTL_ASSERT(bySlotIdx >= 0 and bySlotIdx < NTL_MAX_EQUIP_ITEM_SLOT, "CNtlInventoryBase::SetEquipTableId")

    m_uiTblId[bySlotIdx] = uiTblId

def GetEquipTableId(self, bySlotIdx) -> "RwUInt32":
    if bySlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return INVALID_TBLIDX

    return m_uiTblId[bySlotIdx]

def IsValidEquipTable(self, bySlotIdx) -> "RwBool":
    if bySlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return False

    if m_uiTblId[bySlotIdx] == INVALID_TBLIDX:
        return False

    return True

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventoryBase::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        pSobPlayerCreate = SNtlEventSobPlayerCreate(pMsg.pData)
        pItemBrief = pSobPlayerCreate.pPcBrief.sItemBrief

        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            if pItemBrief[i].tblidx == INVALID_TBLIDX:
                continue

            SetEquipTableId(i, pItemBrief[i].tblidx)

    NTL_RETURNVOID()


#/////////////////////////////////////////////////////////////////////////////////////////////
# avatar 사용

def __init__(self):
    i: "RwInt32" = None

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_hEquipItem[i] = INVALID_SERIAL_ID

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        m_hBagItem[i] = INVALID_SERIAL_ID

    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        m_stCoolTimeGroup[i].dwFlag = 0x01 << i
        m_stCoolTimeGroup[i].fCoolTime = 0.0
        m_stCoolTimeGroup[i].fCurrentTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    i = 0

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if IsValidEquipItem(i):
            CNtlSLEventGenerator.SobDelete(GetEquipItem(i))
            m_hEquipItem[i] = INVALID_SERIAL_ID

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if IsValidBagItem( i ):
            CNtlSLEventGenerator.SobDelete( GetBagItem( i ) )
            m_hBagItem[i] = INVALID_SERIAL_ID

    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        m_stCoolTimeGroup[i].dwFlag = 0x01 << i
        m_stCoolTimeGroup[i].fCoolTime = 0.0
        m_stCoolTimeGroup[i].fCurrentTime = 0.0

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventory::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        CreateEventHandler(pMsg)
        CNtlSLEventGenerator.SobCheckItemInOut()
    elif pMsg.Id == g_EventSobItemAdd:
        AddEventHandler(pMsg)
        CNtlSLEventGenerator.SobCheckItemInOut()
    elif pMsg.Id == g_EventSobItemDelete:
        DeleteEventHandler(pMsg)
        CNtlSLEventGenerator.SobCheckItemInOut()
    elif pMsg.Id == g_EventSobItemMove:
        ItemMoveEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemSort:
        ItemSortEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemStackMove:
        ItemStackMoveEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemUpdate:
        ItemUpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobEquipItemDurDown:
        ItemDurDownEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemDurUpdate:
        ItemDurUpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemUseAction:
        ItemUseActionEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemUpgrade:
        ItemUpgradeEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemChangeOptionSet:
        ItemChangeOptionSetEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemChangeBattleAttribute:
        ItemChangeBattleAttributeEventHandler(pMsg)
    elif pMsg.Id == g_EventSobEquippedItemUpgradeAll:
        EquippedItemUpgradeAllEventHandler(pMsg)
    elif pMsg.Id == g_EventSobItemRestrictionUpdate:
        ItemRestrictStateUpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventItemSocketInsertBead:
        ItemSocketInsertBeadEventHandler(pMsg)
    elif pMsg.Id == g_EventItemSocketDestroyBead:
        ItemSocketDestroyBeadEventHandler(pMsg)

    NTL_RETURNVOID()

def CoolTimeUpdate(self, fElapsed) -> None:
    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        if m_stCoolTimeGroup[i].fCoolTime != 0.0:
            m_stCoolTimeGroup[i].fCurrentTime += fElapsed

            if m_stCoolTimeGroup[i].fCurrentTime >= m_stCoolTimeGroup[i].fCoolTime:
                m_stCoolTimeGroup[i].fCoolTime = 0.0
                m_stCoolTimeGroup[i].fCurrentTime = 0.0

def CreateItem(self, pParentSobItem, iItemPfIdx) -> "CNtlSobItem":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pItemProfile = &pAvatarInfo.sItemPf[iItemPfIdx]

    pSobObj = CNtlSLEventGenerator.SobSlotItemCreate(pParentSobItem, SLCLASS_SLOT_ITEM, pItemProfile.handle, pItemProfile.tblidx, pItemProfile.sOptionSet, pItemProfile.byPlace, pItemProfile.byPos, pItemProfile.byStackcount, pItemProfile.byRank, pItemProfile.byGrade, pItemProfile.byCurDur, pItemProfile.bNeedToIdentify, False, pItemProfile.byBattleAttribute, pItemProfile.byRestrictState, pItemProfile.awchMaker, pItemProfile.byDurationType, pItemProfile.nUseStartTime, pItemProfile.nUseEndTime)

    pSobItem = CNtlSobItem(pSobObj)
    pSobItem.SetOwnerID(pSobAvatar.GetSerialID())

    return pSobItem

def CreateItem(self, pParentSobItem, pSobItemAdd) -> "CNtlSobItem":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobObj = CNtlSLEventGenerator.SobSlotItemCreate(pParentSobItem, SLCLASS_SLOT_ITEM, pSobItemAdd.hItemSerialId, pSobItemAdd.uiItemTblId, pSobItemAdd.sOptionSet, pSobItemAdd.byPlace, pSobItemAdd.bySlotIdx, pSobItemAdd.byStackCount, pSobItemAdd.byRank, pSobItemAdd.byGrade, pSobItemAdd.byDur, pSobItemAdd.bNeedToIdentify, False, pSobItemAdd.byBattleAttribute, pSobItemAdd.byRestrictState, pSobItemAdd.wszMaker, pSobItemAdd.byDurationType, pSobItemAdd.StartTime, pSobItemAdd.EndTime)

    pSobItem = CNtlSobItem(pSobObj)
    pSobItem.SetOwnerID(pSobAvatar.GetSerialID())

    return pSobItem

def CreateEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventory::CreateEventHandler")

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    for i in range(0, pAvatarInfo.wItemCount):
        byPlace = pAvatarInfo.sItemPf[i].byPlace
        if byPlace == CONTAINER_TYPE_BAGSLOT:
            CreateItem(None, i)

            NTL_ASSERT( pAvatarInfo.sItemPf[i].byPos >= 0 and pAvatarInfo.sItemPf[i].byPos < NTL_MAX_BAGSLOT_COUNT, "CNtlInventory::HandleEvents : CONTAINER_TYPE_BAGSLOT Bag Slot idx is invalid : " << pAvatarInfo.sItemPf[i].byPos)

            m_hBagItem[pAvatarInfo.sItemPf[i].byPos] = pAvatarInfo.sItemPf[i].handle

        elif byPlace == CONTAINER_TYPE_BAG1:
            CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[0]), i)

        elif byPlace == CONTAINER_TYPE_BAG2:
            CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[1]), i)

        elif byPlace == CONTAINER_TYPE_BAG3:
            CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[2]), i)

        elif byPlace == CONTAINER_TYPE_BAG4:
            CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[3]), i)

        elif byPlace == CONTAINER_TYPE_BAG5:
            CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[4]), i)

        elif byPlace == CONTAINER_TYPE_EQUIP:
            CreateItem(None, i)

            NTL_ASSERT( pAvatarInfo.sItemPf[i].byPos >= 0 and pAvatarInfo.sItemPf[i].byPos < NTL_MAX_EQUIP_ITEM_SLOT, "CNtlInventory::HandleEvents : CONTAINER_TYPE_EQUIP Slot idx is invalid : " << pAvatarInfo.sItemPf[i].byPos)

            m_hEquipItem[pAvatarInfo.sItemPf[i].byPos] = pAvatarInfo.sItemPf[i].handle

    NTL_RETURNVOID()

def AddEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventory::AddEventHandler")

    pSobItemAdd = SNtlEventSobItemAdd( pMsg.pData )

    byPlace = pSobItemAdd.byPlace
    if byPlace == CONTAINER_TYPE_BAGSLOT:
        CreateItem(None, pSobItemAdd)

        NTL_ASSERT( pSobItemAdd.bySlotIdx >= 0 and pSobItemAdd.bySlotIdx < NTL_MAX_BAGSLOT_COUNT, "CNtlInventory::HandleEvents : CONTAINER_TYPE_BAGSLOT Bag Slot idx is invalid : " << pSobItemAdd.bySlotIdx)

        m_hBagItem[pSobItemAdd.bySlotIdx] = pSobItemAdd.hItemSerialId

    elif byPlace == CONTAINER_TYPE_BAG1:
        CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[0]), pSobItemAdd)

    elif byPlace == CONTAINER_TYPE_BAG2:
        CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[1]), pSobItemAdd)

    elif byPlace == CONTAINER_TYPE_BAG3:
        CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[2]), pSobItemAdd)

    elif byPlace == CONTAINER_TYPE_BAG4:
        CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[3]), pSobItemAdd)

    elif byPlace == CONTAINER_TYPE_BAG5:
        CreateItem(GetNtlSobManager().GetSobObject(m_hBagItem[4]), pSobItemAdd)

    elif byPlace == CONTAINER_TYPE_EQUIP:
        CreateItem(None, pSobItemAdd)

        NTL_ASSERT( pSobItemAdd.bySlotIdx >= 0 and pSobItemAdd.bySlotIdx < NTL_MAX_EQUIP_ITEM_SLOT, "CNtlInventory::HandleEvents : CONTAINER_TYPE_EQUIP Slot idx is invalid : " << pSobItemAdd.bySlotIdx)

        SetEquipItem(pSobItemAdd.bySlotIdx, pSobItemAdd.hItemSerialId)


    NTL_RETURNVOID()

def DeleteEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventory::DeleteEventHandler")

    pSobItemDelete = SNtlEventSobItemDelete( pMsg.pData )

    if pSobItemDelete.byPlace >= CONTAINER_TYPE_BAG_FIRST and pSobItemDelete.byPlace <= CONTAINER_TYPE_BAG_LAST:
        CNtlSLEventGenerator.SobDelete( pSobItemDelete.hItemSerialId )
    elif pSobItemDelete.byPlace == CONTAINER_TYPE_EQUIP:
        CNtlSLEventGenerator.SobDelete( pSobItemDelete.hItemSerialId )
        SetEquipItem( pSobItemDelete.bySlotIdx, INVALID_SERIAL_ID )
    elif pSobItemDelete.byPlace == CONTAINER_TYPE_BAGSLOT:
        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pSobItemDelete.hItemSerialId ) )
        NTL_ASSERT( pItem.EmptyChild(), "CNtlInventory::DeleteEventHandler, Bag Must be Empty!!" )

        CNtlSLEventGenerator.SobDelete( pSobItemDelete.hItemSerialId )
        SetBagItem( pSobItemDelete.bySlotIdx, INVALID_SERIAL_ID )

def ItemMoveEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemMoveEventHandler")

    pItemMove = SNtlEventSobItemMove(pMsg.pData)

    # source item handle event
    pSrcSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pItemMove.hSrcSerial) )
    NTL_ASSERT(pSrcSobItem, "CNtlInventory::ItemMoveEventHandler : source item instance is null !!!")

    if pItemMove.bySrcPlace == CONTAINER_TYPE_BAGSLOT:
        if pItemMove.byDestPlace == CONTAINER_TYPE_BAGSLOT:
            SetBagItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)
            SetBagItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            byDestParentSlotIdx = (pItemMove.byDestPlace - CONTAINER_TYPE_BAG1)

            pDestParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetBagItem(byDestParentSlotIdx) ) )
            NTL_ASSERT(pDestParentBagSobItem, "CNtlInventory::ItemMoveEventHandler : dest parent item instance is null !!!")

            # source 이동.
            pSrcSobItem.SetParentItemSerial(GetBagItem(byDestParentSlotIdx))
            pDestParentBagSobItem.SetChildSerial(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)
            # dest 이동.
            SetBagItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

        elif pItemMove.byDestPlace == CONTAINER_TYPE_EQUIP:
            NTL_ASSERTFAIL("CNtlInventory::ItemMoveEventHandler : source item type is CONTAINER_TYPE_BAGSLOT")

    elif pItemMove.bySrcPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.bySrcPlace <= CONTAINER_TYPE_BAG_LAST:
        bySrcParentSlotIdx = (pItemMove.bySrcPlace - CONTAINER_TYPE_BAG1)
        pSrcParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetBagItem(bySrcParentSlotIdx) ) )
        NTL_ASSERT(pSrcParentBagSobItem, "CNtlInventory::ItemMoveEventHandler : source parent item instance is null !!!")

        if pItemMove.byDestPlace == CONTAINER_TYPE_BAGSLOT:
            # source 이동.
            pSrcSobItem.SetParentItemSerial(INVALID_SERIAL_ID)
            pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)
            # dest 이동.
            SetBagItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            byDestParentSlotIdx = (pItemMove.byDestPlace - CONTAINER_TYPE_BAG1)

            # source 이동.
            pSrcSobItem.SetParentItemSerial(GetBagItem(byDestParentSlotIdx))
            pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

            # dest 이동
            if pItemMove.hDestSerial != INVALID_SERIAL_ID:
                pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
                NTL_ASSERT( pDestSobItem, "CNtlInventory::ItemMoveEventHandler : Dest item instance is null !!!" )
                pDestSobItem.SetParentItemSerial(GetBagItem(bySrcParentSlotIdx))

            pDestParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetBagItem(byDestParentSlotIdx) ) )
            NTL_ASSERT(pDestParentBagSobItem, "CNtlInventory::ItemMoveEventHandler : dest parent item instance is null !!!")
            pDestParentBagSobItem.SetChildSerial(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

        elif pItemMove.byDestPlace == CONTAINER_TYPE_EQUIP:
            # source 이동.
            pSrcSobItem.SetParentItemSerial(INVALID_SERIAL_ID)
            pSrcParentBagSobItem.SetChildSerial(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

            # dest 이동
            SetEquipItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)
            if pItemMove.hDestSerial != INVALID_SERIAL_ID:
                pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemMove.hDestSerial ) )
                NTL_ASSERT( pDestItem, "CNtlInventory::ItemMoveEventHandler : Dest item instance is null !!!" )
                pDestItem.SetParentItemSerial( pSrcParentBagSobItem.GetSerialID() )

            Logic_PlayGUISound(GSD_SYSTEM_ITEM_EQUIP)

    elif pItemMove.bySrcPlace == CONTAINER_TYPE_EQUIP:
        if pItemMove.byDestPlace == CONTAINER_TYPE_BAGSLOT:
            NTL_ASSERTFAIL("CNtlInventory::ItemMoveEventHandler : source item type equip to bag slot")

        elif pItemMove.byDestPlace >= CONTAINER_TYPE_BAG_FIRST and pItemMove.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            pSrcSobItemSlot = CNtlSobItem( GetNtlSobManager().GetSobObject( GetEquipItem(pItemMove.bySrcSlotIdx) ) )
            NTL_ASSERT(pSrcSobItemSlot, "CNtlInventory::ItemMoveEventHandler : source item instance(CONTAINER_TYPE_EQUIP) is null !!!")

            byDestParentSlotIdx = (pItemMove.byDestPlace - CONTAINER_TYPE_BAG1)
            pDestsParentBagSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetBagItem(byDestParentSlotIdx) ) )
            NTL_ASSERT(pDestsParentBagSobItem, "CNtlInventory::ItemMoveEventHandler : dest bag item instance is null !!!")

            # source 이동.
            pSrcSobItemSlot.SetParentItemSerial(GetBagItem(byDestParentSlotIdx))
            SetEquipItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

            # dest 이동.
            pDestsParentBagSobItem.SetChildSerial(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

            Logic_PlayGUISound(GSD_SYSTEM_ITEM_TAKEOFF)

        elif pItemMove.byDestPlace == CONTAINER_TYPE_EQUIP:
            # source 이동.
            SetEquipItem(pItemMove.bySrcSlotIdx, pItemMove.hDestSerial)

            # dest 이동.
            SetEquipItem(pItemMove.byDestSlotIdx, pItemMove.hSrcSerial)

            Logic_PlayGUISound(GSD_SYSTEM_ITEM_EQUIP)

    # source item handle event
    pSrcSobItem.HandleEvents(pMsg)

    # dest item handle event
    if pItemMove.hDestSerial != INVALID_SERIAL_ID:
        pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pItemMove.hDestSerial) )
        NTL_ASSERT(pDestSobItem, "CNtlInventory::ItemMoveEventHandler : dest item instance is null !!!")
        pDestSobItem.HandleEvents(pMsg)

    NTL_RETURNVOID()

def ItemStackMoveEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::ItemStackMoveEventHandler" )

    pItemStackMove = SNtlEventSobItemStackMove(msg.pData)

    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMove.hSrcSerial ) )
    pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemStackMove.hDestSerial ) )

    hDestBag = m_hBagItem[pItemStackMove.byDestPlace - CONTAINER_TYPE_BAG1]
    pDestBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestBag ) )
    NTL_ASSERT( pDestBag, "CNtlInventory::ItemStackMoveEventHandler : Dest Bag is Null!!" )

    # When divided into two
    if pDestBag.GetChildSerial( pItemStackMove.byDestSlotIdx ) == INVALID_SERIAL_ID:
        NTL_ASSERT( pSrcItem, "CNtlInventory::ItemStackMoveEventHandler : SrcItem is Null!!" )
        pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
        pItemData = pSrcItemAttr.GetItemTbl()
        NTL_ASSERT( pItemData, "CNtlInventory::ItemStackMoveEventHandler : SrcItem Table is NULL!" )

        # Item Create
        CNtlSLEventGenerator.SobItemAdd( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hDestSerial, pItemData.tblidx, pSrcItemAttr.GetOptionSet(), pItemStackMove.byDestPlace, pItemStackMove.byDestSlotIdx, pItemStackMove.byDestStackCount, pSrcItemAttr.GetRank(), pSrcItemAttr.GetGrade(), pSrcItemAttr.GetDur(), pSrcItemAttr.GetMaxDur(), False, pSrcItemAttr.GetBattleAttribute(), pSrcItemAttr.GetRestrictState(), pSrcItemAttr.GetMaker(), pSrcItemAttr.GetDurationType(), pSrcItemAttr.GetStartTime(), pSrcItemAttr.GetEndTime() )
        pSrcItem.HandleEvents( msg )

    # Items to be added are added together only when they are in same time, same owner.

    # when combined into one
    elif pItemStackMove.bySrcStackCount == 0:
        NTL_ASSERT( pDestItem, "CNtlInventory::ItemStackMoveEventHandler : DestItem is Null!!" )
        # Item Delete
        CNtlSLEventGenerator.SobItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItemStackMove.hSrcSerial, pItemStackMove.bySrcPlace, pItemStackMove.bySrcSlotIdx )
        pDestItem.HandleEvents( msg )

    # 둘다 존재할 때
    else:
        NTL_ASSERT( pSrcItem, "CNtlInventory::ItemStackMoveEventHandler : SrcItem is Null!!" )
        NTL_ASSERT( pDestItem, "CNtlInventory::ItemStackMoveEventHandler : DestItem is Null!!" )

        pSrcItem.HandleEvents( msg )
        pDestItem.HandleEvents( msg )

    NTL_RETURNVOID()

def ItemUpdateEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::ItemUpdateEventHandler" )

    pItemUpdate = SNtlEventSobItemUpdate(msg.pData)

    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemUpdate.hItemSerialId ) )

    pItem.HandleEvents(msg)
    NTL_RETURNVOID()

def ItemDurDownEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::ItemDurDownEventHandler" )
    pDurData = msg.pData

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        hSerial = GetEquipItem( i )
        if hSerial == INVALID_SERIAL_ID or pDurData[i] == NTL_DUR_UNKNOWN:
            continue

        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSerial ) )
        NTL_ASSERT( pItem, "CNtlInventory::ItemDurDownEventHandler, pItem Must be present" )
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

        pItemAttr.SetDur( pDurData[i] )

    NTL_RETURNVOID()

def ItemDurUpdateEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::ItemDurUpdateEventHandler" )

    pItemUpdate = SNtlEventSobItemDurUpdate(msg.pData)

    if pItemUpdate.hSerialId != INVALID_SERIAL_ID or pItemUpdate.byDur != NTL_DUR_UNKNOWN:
        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pItemUpdate.hSerialId ) )
        NTL_ASSERT( pItem, "CNtlInventory::ItemDurUpdateEventHandler, pItem Must be present" )
        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

        pItemAttr.SetDur( pItemUpdate.byDur )

    NTL_RETURNVOID()

def ItemRestrictStateUpdateEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemRestrictStateUpdateEventHandler")

    pItemUpdate = SNtlEventSobItemRestrictionUpdate(msg.pData)

    pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(pItemUpdate.byPlace - CONTAINER_TYPE_BAG1)))  # convert item place to bag slot
    NTL_ASSERT(pBagItem, "Bag is must present")


    pItem = pBagItem.GetChildItem(pItemUpdate.byPos)
    NTL_ASSERT(pItem, "Item must present")

    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
    if pItemAttr.GetRestrictState() == pItemUpdate.byRestrictState:
        return

    pItem.HandleEvents(msg)

    NTL_RETURNVOID()

def ItemSocketInsertBeadEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemSocketInsertBeadEventHandler")

    pItemUpdate = SNtlEventItemSocketInsertBead(msg.pData)

    if pItemUpdate.bSuccess:
        pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(pItemUpdate.byItemPlace - CONTAINER_TYPE_BAG1)))  # convert item place to bag slot
        NTL_ASSERT(pBagItem, "Bag is must present")
        pItem = pBagItem.GetChildItem(pItemUpdate.byItemPos)
        NTL_ASSERT(pItem, "Item must present")

        pItem.HandleEvents(msg)

    if pItemUpdate.byBeadRemainStack == 0:  # if no left, return to avoid crash.
        return

    pBagItemBead = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(pItemUpdate.byBeadPlace - CONTAINER_TYPE_BAG1)))  # convert item place to bag slot
    NTL_ASSERT(pBagItemBead, "pBagItemBead is must present")
    pItemBead = pBagItemBead.GetChildItem(pItemUpdate.byBeadPos)
    NTL_ASSERT(pItemBead, "pItemBead must present")

    Logic_SetItemStack(pItemBead, pItemUpdate.byBeadRemainStack)

    NTL_RETURNVOID()

def ItemSocketDestroyBeadEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemSocketDestroyBeadEventHandler")

    pItemUpdate = SNtlEventItemSocketDestroyBead(msg.pData)

    pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(pItemUpdate.byPlace - CONTAINER_TYPE_BAG1)))  # convert item place to bag slot
    NTL_ASSERT(pBagItem, "Bag is must present")


    pItem = pBagItem.GetChildItem(pItemUpdate.byPos)
    NTL_ASSERT(pItem, "Item must present")

    pItem.HandleEvents(msg)

    NTL_RETURNVOID()

def ItemUseActionEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemUseActionEventHandler")

    pItemUseAction = SNtlEventSobItemUseAction(msg.pData)

    pUseItemTbl = API_GetTableContainer().GetUseItemTable()
    pUseItemTblData = sUSE_ITEM_TBLDAT(pUseItemTbl.FindData(pItemUseAction.uiItemTableIdx))
    NTL_ASSERT(pUseItemTblData, "CNtlInventory::ItemUseActionEventHandler => use item table data not found" << "(" << pItemUseAction.uiItemTableIdx << ")")

    SetItemCooltimeInfo(pUseItemTblData.dwCool_Time_Bit_Flag, pUseItemTblData.dwCool_Time)

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if GetBagItem(i) == INVALID_SERIAL_ID:
            continue

        pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(i)))
        NTL_ASSERT(pBagItem, "Bag must be present")

        for j in range(0, pBagItem.GetChildNum()):
            pItem = pBagItem.GetChildItem(j)
            if pItem == None:
                continue

            pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
            if pItemAttr.IsNeedToIdentify():
                continue

            pItemData = pItemAttr.GetItemTbl()
            NTL_ASSERT(pItemData, "CNtlInventory::ItemUseActionEventHandler : pItemData must be present!")

            if pItemData.Use_Item_Tblidx == INVALID_TBLIDX:
                continue

            pItemUseData = sUSE_ITEM_TBLDAT(pUseItemTbl.FindData(pItemData.Use_Item_Tblidx))

            # Check if pItemUseData is valid before using it
            if pItemUseData:
                pCooltimeData = GetFirstItemCooltimeInfo(pItemUseData.dwCool_Time_Bit_Flag)

                if pCooltimeData:
                    if pCooltimeData.fCoolTime != 0.0:
                        pSobIcon = pItem.GetIcon()
                        pSobIcon.SetIconState(CNtlSobIcon.ICON_STATE_COOLING, pCooltimeData.fCoolTime, pCooltimeData.fCurrentTime)
                else:
                    # Notify user with custom message when no cool time data is found
                    coolTimeMessage = "No cool time data found for item: " + std.to_string(pItemData.Use_Item_Tblidx)
                    #SendMessage(coolTimeMessage);
            else:
                # Notify user with custom message when item use data is not found
                customMessage = "Item use data not found for item table index: " + std.to_string(pItemData.Use_Item_Tblidx)
                #SendMessage(customMessage);

    NTL_RETURNVOID()

def ItemUpgradeEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::ItemUpgradeEventHandler" )

    pItemUpgrade = SNtlEventSobItemUpgrade( msg.pData )

    if pItemUpgrade.byStonePlace >= CONTAINER_TYPE_BAG_FIRST and pItemUpgrade.byStonePlace <= CONTAINER_TYPE_BAG_LAST:
        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagItem[pItemUpgrade.byStonePlace-CONTAINER_TYPE_BAG1] ) )
        pStoneItem = pBag ? pBag.GetChildItem( pItemUpgrade.byStonePos ) : None

        # a used up coupon is already deleted by the server (GU_ITEM_DELETE) before its upgrade result
        if pStoneItem:
            pStoneItemAttr = CNtlSobItemAttr( pStoneItem.GetSobAttr() )

            nStackCount = pItemUpgrade.byStoneStack

            if nStackCount <= 0:
                CNtlSLEventGenerator.SobItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pStoneItem.GetSerialID(), pItemUpgrade.byStonePlace, pItemUpgrade.byStonePos )
            else:
                pStoneItemAttr.SetStackNum( nStackCount )
    else:
        NTL_ASSERTFAIL( "CNtlInventory::ItemUpgradeEventHandler : Upgrade stone place is Wrong" )

    if pItemUpgrade.byCorePlace != CONTAINER_TYPE_NONE:
        if pItemUpgrade.byCorePlace >= CONTAINER_TYPE_BAG_FIRST and pItemUpgrade.byCorePlace <= CONTAINER_TYPE_BAG_LAST:
            pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hBagItem[pItemUpgrade.byCorePlace - CONTAINER_TYPE_BAG1]))
            pStoneItem = pBag ? pBag.GetChildItem(pItemUpgrade.byCorePos) : None
            if pStoneItem:
                pStoneItemAttr = CNtlSobItemAttr(pStoneItem.GetSobAttr())

                if pItemUpgrade.byCoreStack <= 0:
                    CNtlSLEventGenerator.SobItemDelete(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pStoneItem.GetSerialID(), pItemUpgrade.byCorePlace, pItemUpgrade.byCorePos)
                else:
                    pStoneItemAttr.SetStackNum(pItemUpgrade.byCoreStack)
        else:
            NTL_ASSERTFAIL("CNtlInventory::ItemUpgradeEventHandler : Upgrade core stone place is Wrong")

    if pItemUpgrade.byItemPlace >= CONTAINER_TYPE_BAG_FIRST and pItemUpgrade.byItemPlace <= CONTAINER_TYPE_BAG_LAST:
        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( m_hBagItem[pItemUpgrade.byItemPlace-CONTAINER_TYPE_BAG1] ) )
        pItem = pBag ? pBag.GetChildItem( pItemUpgrade.byItemPos ) : None
        if pItem:
            pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

            if pItemUpgrade.bItemDestroy:
                CNtlSLEventGenerator.SobItemDelete( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pItem.GetSerialID(), pItemUpgrade.byItemPlace, pItemUpgrade.byItemPos )
            else:
                pItemAttr.SetGrade( pItemUpgrade.byItemGrade )
    else:
        NTL_ASSERTFAIL( "CNtlInventory::ItemUpgradeEventHandler : Upgrade item place is Wrong" )


    NTL_RETURNVOID()

def ItemChangeOptionSetEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemChangeOptionSetEventHandler")

    pItemOption = SNtlEventSobItemChangeOptionSet(msg.pData)

    if pItemOption.byKitPlace >= CONTAINER_TYPE_BAG_FIRST and pItemOption.byKitPlace <= CONTAINER_TYPE_BAG_LAST:
        pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hBagItem[pItemOption.byKitPlace - CONTAINER_TYPE_BAG1]))
        NTL_ASSERT(pBag, "Bag not found")
        pStoneItem = pBag.GetChildItem(pItemOption.byKitPos)
        NTL_ASSERT(pBag, "Item not found")
        pStoneItemAttr = CNtlSobItemAttr(pStoneItem.GetSobAttr())

        if pItemOption.byKitRemainStack <= 0:
            CNtlSLEventGenerator.SobItemDelete(GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pStoneItem.GetSerialID(), pItemOption.byKitPlace, pItemOption.byKitPos)
        else:
            pStoneItemAttr.SetStackNum(pItemOption.byKitRemainStack)
    else:
        NTL_ASSERTFAIL("CNtlInventory::ItemChangeOptionSetEventHandler : Kit place is Wrong")

    if pItemOption.byItemPlace >= CONTAINER_TYPE_BAG_FIRST and pItemOption.byItemPlace <= CONTAINER_TYPE_BAG_LAST:
        pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hBagItem[pItemOption.byItemPlace - CONTAINER_TYPE_BAG1]))
        NTL_ASSERT(pBag, "Bag not found")
        pItem = pBag.GetChildItem(pItemOption.byItemPos)
        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        pItemAttr.SetOptionSet(pItemOption.pOptionSet)
    else:
        NTL_ASSERTFAIL("CNtlInventory::ItemChangeOptionSetEventHandler : Item place is Wrong")


    NTL_RETURNVOID()

def ItemChangeBattleAttributeEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlInventory::ItemChangeBattleAttributeEventHandler")

    pMsgData = SNtlEventSobItemChangeBattleAttribute(msg.pData)

    if pMsgData.byItemPlace >= CONTAINER_TYPE_BAG_FIRST and pMsgData.byItemPlace <= CONTAINER_TYPE_BAG_LAST:
        pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(m_hBagItem[pMsgData.byItemPlace - CONTAINER_TYPE_BAG1]))
        NTL_ASSERT(pBag, "Bag not found")
        pItem = pBag.GetChildItem(pMsgData.byItemPos)
        pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())

        pItemAttr.SetBattleAttribute(pMsgData.byBattleAttribute)
    else:
        NTL_ASSERTFAIL("CNtlInventory::ItemChangeBattleAttributeEventHandler : Upgrade place is Wrong")


    NTL_RETURNVOID()

def EquippedItemUpgradeAllEventHandler(self, msg) -> None:
    NTL_FUNCTION( "CNtlInventory::EquippedItemUpgradeAllEventHandler" )

    pEquippedItemUpgradeAll = SNtlEventSobEquippedItemUpgradeAll( msg.pData )

    for i in range(0, pEquippedItemUpgradeAll.byCount):
        if pEquippedItemUpgradeAll.abyUpgradeValue[i] == INVALID_BYTE:
            continue

        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetEquipItem( i ) ) )
        if not pItem:
            continue

        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
        pItemAttr.SetGrade( pEquippedItemUpgradeAll.abyUpgradeValue[i] )

        CNtlSLEventGenerator.SobEquipModelChange( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), i, pItemAttr.GetTblIdx(), pItemAttr.GetGrade(), pItemAttr.GetBattleAttribute())

def SetEquipItem(self, iIdx, hSerial) -> None:
    NTL_FUNCTION("CNtlInventory::SetEquipItem")

    NTL_ASSERT(IsVaildEquipItemIndex(iIdx), "Invalid equip item index")

    m_hEquipItem[iIdx] = hSerial

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if hSerial == INVALID_SERIAL_ID:
        CNtlSLEventGenerator.SobEquipModelChange(pSobAvatar.GetSerialID(), iIdx, INVALID_TBLIDX, 0, BATTLE_ATTRIBUTE_NONE)
    else:
        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )

        CNtlSLEventGenerator.SobEquipModelChange(pSobAvatar.GetSerialID(), iIdx, pSobItemAttr.GetTblIdx(), pSobItemAttr.GetGrade(), pSobItemAttr.GetBattleAttribute())

    NTL_RETURNVOID()

def GetEquipItem(self, iIdx) -> "SERIAL_HANDLE":
    if not IsVaildEquipItemIndex(iIdx):
        return INVALID_SERIAL_ID

    return m_hEquipItem[iIdx]

def FindEquipSlot(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_hEquipItem[i] == hSerial:
            return i

    return -1

def IsVaildEquipItemIndex(self, iIdx) -> "RwBool":
    if iIdx < 0 or iIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return False

    return True

def IsValidEquipItem(self, iIdx) -> "RwBool":
    if not IsVaildEquipItemIndex(iIdx):
        return False

    if m_hEquipItem[iIdx] == INVALID_SERIAL_ID:
        return False

    return True

def SetBagItem(self, iIdx, hSerial) -> None:
    NTL_ASSERT(IsValidBagItemIndex(iIdx), "Invalid bag item index")

    m_hBagItem[iIdx] = hSerial

def GetBagItem(self, iIdx) -> "SERIAL_HANDLE":
    if not IsValidBagItemIndex(iIdx):
        return INVALID_SERIAL_ID

    return m_hBagItem[iIdx]

def FindBagSlot(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if m_hBagItem[i] == hSerial:
            return i

    return -1

def IsValidBagItemIndex(self, iIdx) -> "RwBool":
    if iIdx < 0 or iIdx >= NTL_MAX_BAGSLOT_COUNT:
        return False

    return True

def IsValidBagItem(self, iIdx) -> "RwBool":
    if not IsValidBagItemIndex(iIdx):
        return False

    if m_hBagItem[iIdx] == INVALID_SERIAL_ID:
        return False

    return True

def SetScouterChildItem(self, iIdx, hSerial) -> None:
    pScouterItem = CNtlSobItem( GetNtlSobManager().GetSobObject( GetScouterItem() ) )

    pScouterItem.SetChildSerial( iIdx, hSerial )

def GetScouterItem(self, arg1) -> "SERIAL_HANDLE":
    hScouter = m_hEquipItem[EQUIP_SLOT_TYPE_SCOUTER-EQUIP_SLOT_TYPE_FIRST]
    NTL_ASSERT( hScouter != INVALID_SERIAL_ID, "CNtlInventory::GetScouterItem : Scouter is not present" )

    return hScouter

def InvalidItem(self, uiItemSerial) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # CNtlSobItem *pSobItem = reinterpret_cast<CNtlSobItem*>(GetNtlSobManager()->GetSobObject(uiItemSerial, TRUE));
    # if(pSobItem == NULL)
    # return;
    #
    # if(pSobItem->GetItemPosition() == CNtlSobItem::SIP_EQUIP)
    # {
    # CNtlPLItem *pPLItem = pSobItem->GetPLItem();
    # if(pPLItem)
    # m_pCharacter->SetChangeDefaultItem(pPLItem);
    #
    # pSobItem->DestroyItemModel();
    #
    # SetEquipItem(pSobItem->GetItemSlotIdx(), INVALID_SERIAL_ID);
    # }
    # else if(pSobItem->GetItemPosition() == CNtlSobItem::SIP_BAG)
    # {
    # SetBagItem(pSobItem->GetItemSlotIdx(), INVALID_SERIAL_ID);
    # }
    # else
    # {
    # CNtlSobItem *pSobParentItem = pSobItem->GetParentItem();
    # pSobParentItem->SetChildSerial(pSobItem->GetItemSlotIdx(), INVALID_SERIAL_ID);
    # }

def SetItemCooltimeInfo(self, uiFlag, fCoolTime) -> None:
    # Ensure the array is initialized
    if ITEM_COOL_TIME_GROUP_COUNT <= 0 or m_stCoolTimeGroup == None:
        std.cerr << "CoolTime group is not initialized properly." << std.endl
        return

    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        if uiFlag & m_stCoolTimeGroup[i].dwFlag:
            m_stCoolTimeGroup[i].fCoolTime = fCoolTime
            m_stCoolTimeGroup[i].fCurrentTime = 0.0

def UnsetItemCooltimeInfo(self, uiFlag) -> None:
    # Ensure the array is initialized
    if ITEM_COOL_TIME_GROUP_COUNT <= 0 or m_stCoolTimeGroup == None:
        std.cerr << "CoolTime group is not initialized properly." << std.endl
        return

    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        if uiFlag & m_stCoolTimeGroup[i].dwFlag:
            m_stCoolTimeGroup[i].fCoolTime = 0.0
            m_stCoolTimeGroup[i].fCurrentTime = 0.0

def GetFirstItemCooltimeInfo(self, uiFlag) -> "stCOOLTIMEDATA":
    # Ensure the array is correctly initialized and ITEM_COOL_TIME_GROUP_COUNT is valid
    if ITEM_COOL_TIME_GROUP_COUNT <= 0 or m_stCoolTimeGroup == None:
        # Log an error or handle accordingly
        std.cerr << "CoolTime group is not initialized properly." << std.endl
        return None

    for i in range(0, ITEM_COOL_TIME_GROUP_COUNT):
        # Debug output to inspect values
        std.cout << "Checking index " << i << ": uiFlag = " << uiFlag << ", dwFlag = " << m_stCoolTimeGroup[i].dwFlag << std.endl

        if uiFlag & m_stCoolTimeGroup[i].dwFlag:
            return &m_stCoolTimeGroup[i]  # Return the first matching cool time info

    # If no match was found, return nullptr
    return None

#/////////////////////////////////////////////////////////////////////////////////////////////
# avatar quest inventroy


def __init__(self):
    for i in range(0, MAX_QUEST_INVENTORY_SLOT):
        m_hSlotItem[i] = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        CreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobQuestItemAdd:
        AddEventHandler(pMsg)
    elif pMsg.Id == g_EventSobQuestItemDelete:
        DeleteEventHandler(pMsg)
    elif pMsg.Id == g_EventSobQuestItemUpdate:
        UpdateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobQuestItemMove:
        MoveEventHandler(pMsg)

def CreateEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlQuestInventory::CreateEventHandler")

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    for i in range(0, pAvatarInfo.sQuestInventoryInfo.byQuestItemCount):
        pQuestItemData = &pAvatarInfo.sQuestInventoryInfo.aQuestItemData[i]
        pSobObj = CNtlSLEventGenerator.SobQuestItemCreate(SLCLASS_SLOT_QUESTITEM, INVALID_SERIAL_ID, pQuestItemData.tblidx, pQuestItemData.byPos, pQuestItemData.byCurStackCount)

        pSobQuestItem = CNtlSobQuestItem(pSobObj)
        pSobQuestItem.SetOwnerID(pSobAvatar.GetSerialID())

        m_hSlotItem[pQuestItemData.byPos] = pSobQuestItem.GetSerialID()

    NTL_RETURNVOID()


def AddEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlQuestInventory::AddEventHandler")

    pSobQuestItemAdd = SNtlEventSobQuestItemAdd( pMsg.pData )

    pSobObj = CNtlSLEventGenerator.SobQuestItemCreate(SLCLASS_SLOT_QUESTITEM, INVALID_SERIAL_ID, pSobQuestItemAdd.uiQuestItemTblId, pSobQuestItemAdd.bySlotIdx, pSobQuestItemAdd.byStackCount)


    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobQuestItem = CNtlSobQuestItem(pSobObj)
    pSobQuestItem.SetOwnerID(pSobAvatar.GetSerialID())

    m_hSlotItem[pSobQuestItemAdd.bySlotIdx] = pSobQuestItem.GetSerialID()

    NTL_RETURNVOID()

def DeleteEventHandler(self, pMsg) -> None:
    pSobQuestItemDelete = SNtlEventSobQuestItemDelete( pMsg.pData )

    CNtlSLEventGenerator.SobDelete( m_hSlotItem[pSobQuestItemDelete.bySlotIdx] )
    m_hSlotItem[pSobQuestItemDelete.bySlotIdx] = INVALID_SERIAL_ID

def UpdateEventHandler(self, pMsg) -> None:
    pSobQuestItemUpdate = SNtlEventSobQuestItemUpdate( pMsg.pData )

    pItem = GetQuestItemFromIdx( pSobQuestItemUpdate.bySlotIdx )
    pItem.HandleEvents( pMsg )

def MoveEventHandler(self, pMsg) -> None:
    pSobQuestItemMove = SNtlEventSobQuestItemMove( pMsg.pData )

    hSrcSerial = m_hSlotItem[pSobQuestItemMove.bySrcSlotIdx]
    hDestSerial = m_hSlotItem[pSobQuestItemMove.byDestSlotIdx]

    m_hSlotItem[pSobQuestItemMove.bySrcSlotIdx] = hDestSerial
    m_hSlotItem[pSobQuestItemMove.byDestSlotIdx] = hSrcSerial

def GetQuestItemSerial(self, bySlotIdx) -> "SERIAL_HANDLE":
    if bySlotIdx < 0 or bySlotIdx >= MAX_QUEST_INVENTORY_SLOT:
        return INVALID_SERIAL_ID

    return m_hSlotItem[bySlotIdx]

def GetQuestItemFromIdx(self, bySlotIdx) -> "CNtlSobQuestItem":
    if bySlotIdx < 0 or bySlotIdx >= MAX_QUEST_INVENTORY_SLOT:
        return None

    if m_hSlotItem[bySlotIdx] == INVALID_SERIAL_ID:
        return None

    return CNtlSobQuestItem( GetNtlSobManager().GetSobObject(m_hSlotItem[bySlotIdx]) )

def GetQuestItemFromTable(self, uiQuestItemTblIdx) -> "CNtlSobQuestItem":
    for i in range(0, MAX_QUEST_INVENTORY_SLOT):
        if m_hSlotItem[i] == INVALID_SERIAL_ID:
            continue

        pSobQuestItem = CNtlSobQuestItem( GetNtlSobManager().GetSobObject(m_hSlotItem[i]) )
        pSobQuestItemAttr = CNtlSobQuestItemAttr( pSobQuestItem.GetSobAttr() )
        pQuestItemTbl = pSobQuestItemAttr.GetQuestItemTbl()

        if pQuestItemTbl.tblidx != uiQuestItemTblIdx:
            continue

        return pSobQuestItem

    return None

# tw: the item takes its new position in its bag, its old slot is cleared only if it still holds the item
# (another item may already have been moved there by this sort)
def ItemSortEventHandler(self, pMsg) -> None:
    pItemSort = SNtlEventSobItemSort(pMsg.pData)

    if pItemSort.byPlace < CONTAINER_TYPE_BAG_FIRST or pItemSort.byPlace > CONTAINER_TYPE_BAG_LAST:
        return

    pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(pItemSort.hItemSerialId))
    pBagSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetBagItem(pItemSort.byPlace - CONTAINER_TYPE_BAG1)))
    if pSobItem == None or pBagSobItem == None:
        DBO_FAIL("CNtlInventory::ItemSortEventHandler : item or bag instance is null")
        return

    iOldSlotIdx = pSobItem.GetItemSlotIdx()
    if iOldSlotIdx != pItemSort.bySlotIdx:
        pBagSobItem.SetChildSerial(pItemSort.bySlotIdx, pItemSort.hItemSerialId)

        if pBagSobItem.GetChildSerial(iOldSlotIdx) == pItemSort.hItemSerialId:
            pBagSobItem.SetChildSerial(iOldSlotIdx, INVALID_SERIAL_ID)

    pSobItem.HandleEvents(pMsg)
