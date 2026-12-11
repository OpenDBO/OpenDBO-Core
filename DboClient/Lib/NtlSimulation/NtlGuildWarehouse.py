# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlGuildWarehouse.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlGuildWarehouse.cpp` (721 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlGuildWarehouse import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

def __init__(self):
    Clear()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlGuildWarehouse::Create")

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlGuildWarehouse::Destroy")

    Clear()

    NTL_RETURNVOID()

def Clear(self) -> None:
    m_hNPC = INVALID_SERIAL_ID
    memset(aWarehouseSlot, 0, len(aWarehouseSlot))
    m_uiZenny = 0

    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        for k in range(0, NTL_MAX_GUILD_ITEM_SLOT):
            DeleteGuildWarehouseItem(i, k)

def CreateSobItem(self, pParentItem, hOwner, pItemData, byPlace, byPos) -> "CNtlSobItem":
    # peessi ItemAttr : You can not keep a time limit item in the current warehouse, but you can move the item with ownership.
    pSobObj = CNtlSLEventGenerator.SobSlotItemCreate(pParentItem, SLCLASS_SLOT_ITEM, pItemData.hHandle, pItemData.pITEM_TBLDAT.tblidx, pItemData.sOptionSet, byPlace, byPos, pItemData.byStackcount, pItemData.byRank, pItemData.byGrade, pItemData.byCurDur, pItemData.bNeedToIdentify, pItemData.bNeedToIdentify, pItemData.byBattleAttribute, pItemData.byRestrictState, None, eDURATIONTYPE_NORMAL, 0, 0)

    pSobItem = CNtlSobItem(pSobObj)
    pSobItem.SetOwnerID(hOwner)

    return pSobItem

def CreateGuildWarehouseItem(self, byIndex, byPos, hSrcItem) -> None:
    pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSrcItem) )
    if not pSobItem:
        DBO_FAIL("Not exist sob item of handle : " << hSrcItem)
        return

    pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
    pITEM_TBLDAT = pSobItemAttr.GetItemTbl()
    if not pITEM_TBLDAT:
        DBO_FAIL("Not exist item table : " << hSrcItem)
        return

    if False == Logic_IsUsableIndex(byIndex, NTL_MAX_GUILD_BANK_COUNT):
        DBO_FAIL("Invalid index : " << byIndex)
        return

    if False == Logic_IsUsableIndex(byPos, NTL_MAX_GUILD_ITEM_SLOT):
        DBO_FAIL("Invalid index : " << byPos)
        return

    aWarehouseSlot[byIndex][byPos].hHandle = hSrcItem
    aWarehouseSlot[byIndex][byPos].pITEM_TBLDAT = pITEM_TBLDAT
    aWarehouseSlot[byIndex][byPos].byServerPlace = (byIndex + CONTAINER_TYPE_GUILD_FIRST)
    aWarehouseSlot[byIndex][byPos].byPos = byPos
    aWarehouseSlot[byIndex][byPos].byStackcount = pSobItemAttr.GetStackNum()
    aWarehouseSlot[byIndex][byPos].byRank = pSobItemAttr.GetRank()
    aWarehouseSlot[byIndex][byPos].byCurDur = pSobItemAttr.GetDur()
    aWarehouseSlot[byIndex][byPos].bNeedToIdentify = pSobItemAttr.IsNeedToIdentify()
    aWarehouseSlot[byIndex][byPos].byGrade = pSobItemAttr.GetGrade()
    aWarehouseSlot[byIndex][byPos].byBattleAttribute = pSobItemAttr.GetBattleAttribute()
    aWarehouseSlot[byIndex][byPos].byRestrictState = pSobItemAttr.GetRestrictState()

    memcpy(aWarehouseSlot[byIndex][byPos].sOptionSet, pSobItemAttr.GetOptionSet(), len(sITEM_OPTION_SET))

def DeleteGuildWarehouseItem(self, byIndex, byPos) -> None:
    if False == Logic_IsUsableIndex(byIndex, NTL_MAX_GUILD_BANK_COUNT):
        DBO_FAIL("Invalid index : " << byIndex)
        return

    if False == Logic_IsUsableIndex(byPos, NTL_MAX_GUILD_ITEM_SLOT):
        DBO_FAIL("Invalid index : " << byPos)
        return

    memset(aWarehouseSlot[byIndex][byPos], 0, len(sGuildWarehouseSlot))

    aWarehouseSlot[byIndex][byPos].hHandle = INVALID_SERIAL_ID
    aWarehouseSlot[byIndex][byPos].byServerPlace = (CONTAINER_TYPE_GUILD_FIRST + byIndex)
    aWarehouseSlot[byIndex][byPos].byPos = byPos

def SetGuildWarehouseItem(self, hHandle, byIndex, byPos, rItemData) -> None:
    if False == Logic_IsUsableIndex(byIndex, NTL_MAX_GUILD_BANK_COUNT):
        DBO_FAIL("Invalid index : " << byIndex)
        return

    if False == Logic_IsUsableIndex(byPos, NTL_MAX_GUILD_ITEM_SLOT):
        DBO_FAIL("Invalid index : " << byPos)
        return

    aWarehouseSlot[byIndex][byPos] = rItemData
    aWarehouseSlot[byIndex][byPos].hHandle = hHandle
    aWarehouseSlot[byIndex][byPos].byServerPlace = (CONTAINER_TYPE_GUILD_FIRST + byIndex)
    aWarehouseSlot[byIndex][byPos].byPos = byPos

def GetZenny(self) -> "RwUInt32":
    return m_uiZenny

def GetNPCHandle(self) -> "SERIAL_HANDLE":
    return m_hNPC

def GetItem(self, byIndex, byPos) -> "sGuildWarehouseSlot":
    if False == Logic_IsUsableIndex(byIndex, NTL_MAX_GUILD_BANK_COUNT):
        DBO_FAIL("Invalid index : " << byIndex)
        return None

    if False == Logic_IsUsableIndex(byPos, NTL_MAX_GUILD_ITEM_SLOT):
        DBO_FAIL("Invalid index : " << byPos)
        return None

    return &aWarehouseSlot[byIndex][byPos]

def GetItem(self, hItem) -> "sGuildWarehouseSlot":
    for i in range(0, NTL_MAX_GUILD_BANK_COUNT):
        for k in range(0, NTL_MAX_GUILD_ITEM_SLOT):
            if hItem == aWarehouseSlot[i][k].hHandle:
                return &aWarehouseSlot[i][k]

    return None

def CanUseGuileWarehouse(self) -> "RwBool":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        DBO_FAIL("Not exist avatar instance")
        return False

    pGuild = pAvatar.GetGuild()

    if pGuild.IsGuildMaster( pAvatar.GetCharID() ) or pGuild.IsSecondGuildMaster( pAvatar.GetCharID() ):
        if pGuild.IsExistFunction(DBO_GUILD_FUNCTION_WAREHOUSE):
            return True

    return False

def HandleEvents(self, pMsg) -> "VOID":
    NTL_FUNCTION("CNtlGuildWarehouse::HandleEvents")

    if pMsg.Id == g_EventGuildWarehouse:
        pEvent = SNtlGuildWarehouse(pMsg.pData)

        match pEvent.byMessage:
            case GUILD_WAREHOUSE_EVENT_START:
                m_hNPC = pEvent.uiParam
                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_START)
                break
            case GUILD_WAREHOUSE_EVENT_END:
                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_END)
                Clear()
                break
            case GUILD_WAREHOUSE_EVENT_SET_ZENNY:
                m_uiZenny = pEvent.uiParam
                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ZENNY, m_uiZenny)
                break
            case GUILD_WAREHOUSE_EVENT_ADD_ZENNY:
                m_uiZenny += pEvent.uiParam
                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ZENNY, m_uiZenny)
                break
            case GUILD_WAREHOUSE_EVENT_SUB_ZENNY:
                m_uiZenny -= pEvent.uiParam
                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ZENNY, m_uiZenny)
                break
    elif pMsg.Id == g_EventGuildWarehouseItemInfo:
        pEvent = SNtlGuildWarehouseItemInfo(pMsg.pData)
        pITEM_PROFILE = sITEM_PROFILE(pEvent.pData)
        byIndex = (pEvent.byPlace - CONTAINER_TYPE_GUILD_FIRST)

        if False == Logic_IsUsableIndex(byIndex, NTL_MAX_GUILD_BANK_COUNT):
            DBO_FAIL("Invalid index : " << byIndex)
            NTL_RETURNVOID()

        for i in range(0, pEvent.byItemCount):
            pITEM_TBLDAT = Logic_GetItemDataFromTable(pITEM_PROFILE.tblidx)
            if not pITEM_TBLDAT:
                DBO_FAIL("g_EventGuildWarehouseItemInfo, Not exist item table of index : " << pITEM_PROFILE.tblidx)
                continue

            if False == Logic_IsUsableIndex(pITEM_PROFILE.byPos, NTL_MAX_GUILD_ITEM_SLOT):
                DBO_FAIL("Invalid index : " << pITEM_PROFILE.byPos)
                continue

            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].hHandle = pITEM_PROFILE.handle
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].pITEM_TBLDAT = pITEM_TBLDAT
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byServerPlace = pITEM_PROFILE.byPlace
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byPos = pITEM_PROFILE.byPos
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byStackcount = pITEM_PROFILE.byStackcount
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byRank = pITEM_PROFILE.byRank
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byCurDur = pITEM_PROFILE.byCurDur
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].bNeedToIdentify = pITEM_PROFILE.bNeedToIdentify
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byGrade = pITEM_PROFILE.byGrade
            aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].byBattleAttribute = pITEM_PROFILE.byBattleAttribute


            memcpy(aWarehouseSlot[byIndex][pITEM_PROFILE.byPos].sOptionSet, pITEM_PROFILE.sOptionSet, len(sITEM_OPTION_SET))

            pITEM_PROFILE += 1
    elif pMsg.Id == g_EventGuildWarehouseItemMove:
        ItemMoveEventHandler(pMsg)
    elif pMsg.Id == g_EventGuildWarehouseItemStackMove:
        ItemStackMoveEventHandler(pMsg)

    NTL_RETURNVOID()

def CreateEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlGuildWarehouse::::CreateEventHandler")

    NTL_RETURNVOID()

def DeleteEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlGuildWarehouse::::DeleteEventHandler")

    NTL_RETURNVOID()

def ItemMoveEventHandler(self, pMsg) -> None:
    NTL_FUNCTION("CNtlGuildWarehouse::::ItemMoveEventHandler")

    pEvent = SNtlGuildWarehouseItemMove(pMsg.pData)
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    # 길드 창고에서 아이템을.....
    if CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST:
        bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)

        if CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

            sTemp = aWarehouseSlot[bySrcIndex][pEvent.bySrcPos]
            SetGuildWarehouseItem(pEvent.hDestItem, bySrcIndex, pEvent.bySrcPos, aWarehouseSlot[byDestIndex][pEvent.byDestPos])
            SetGuildWarehouseItem(pEvent.hSrcItem, byDestIndex, pEvent.byDestPos, sTemp)

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
        elif CONTAINER_TYPE_BAGSLOT == pEvent.byDestPlace:
            pInventory = pAvatar.GetInventory()
            tempSrcSlotData = aWarehouseSlot[bySrcIndex][pEvent.bySrcPos]

            # src place
            if pEvent.hDestItem != INVALID_SERIAL_ID:
                CreateGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos, pEvent.hDestItem)
            else:
                DeleteGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos)

            # dest place
            CNtlSLEventGenerator.SobDelete( pEvent.hDestItem )

            CreateSobItem(None, pAvatar.GetSerialID(), tempSrcSlotData, CONTAINER_TYPE_BAGSLOT, pEvent.byDestPos)

            pInventory.SetBagItem(pEvent.byDestPos, pEvent.hSrcItem)

            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
        elif CONTAINER_TYPE_BAG_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
            pInventory = pAvatar.GetInventory()
            hDestParent = pInventory.GetBagItem(pEvent.byDestPlace - CONTAINER_TYPE_BAG_FIRST)
            pDestParentBagSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject( hDestParent ) )

            if not pDestParentBagSobItem:
                DBO_FAIL("CONTAINER_TYPE_BAG_FIRST <= pEvent->byDestPlace dest parent item instance is null !!!. dest item handle is " << hDestParent)
                NTL_RETURNVOID()

            if aWarehouseSlot[bySrcIndex][pEvent.bySrcPos].hHandle == INVALID_SERIAL_ID:
                DBO_FAIL("Not exist item of Pos : " << pEvent.bySrcPos << " in Place : " << bySrcIndex)
                NTL_RETURNVOID()

            tempSrcSlotData = aWarehouseSlot[bySrcIndex][pEvent.bySrcPos]

            # src place
            if pEvent.hDestItem != INVALID_SERIAL_ID:
                CreateGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos, pEvent.hDestItem)
            else:
                DeleteGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos)

            # dest place
            CNtlSLEventGenerator.SobDelete( pEvent.hDestItem )

            CreateSobItem(pDestParentBagSobItem, pAvatar.GetSerialID(), tempSrcSlotData, pEvent.byDestPlace, pEvent.byDestPos)

            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
        elif CONTAINER_TYPE_EQUIP == pEvent.byDestPlace:
            tempSrcSlotData = aWarehouseSlot[bySrcIndex][pEvent.bySrcPos]

            # src place
            if pEvent.hDestItem != INVALID_SERIAL_ID:
                CreateGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos, pEvent.hDestItem)
            else:
                DeleteGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos)

            # dest place
            CNtlSLEventGenerator.SobDelete( pEvent.hDestItem )

            pInventory = pAvatar.GetInventory()

            CreateSobItem(None, pAvatar.GetSerialID(), tempSrcSlotData, CONTAINER_TYPE_EQUIP, pEvent.byDestPos)

            pInventory.SetEquipItem(pEvent.byDestPos, tempSrcSlotData.hHandle)

            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
    # Items from the guild warehouse elsewhere ....
    elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
        byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

        # dest place
        tempDestSlotData = aWarehouseSlot[byDestIndex][pEvent.byDestPos]
        CreateGuildWarehouseItem(byDestIndex, pEvent.byDestPos, pEvent.hSrcItem)
        CNtlSLEventGenerator.SobDelete( pEvent.hSrcItem )

        if pEvent.bySrcPlace == CONTAINER_TYPE_BAGSLOT:
            pInventory = pAvatar.GetInventory()

            if pEvent.hDestItem != INVALID_SERIAL_ID:
                pDestSobItem = CreateSobItem(None, pAvatar.GetSerialID(), tempDestSlotData, pEvent.bySrcPlace, pEvent.bySrcPos)
                if not pDestSobItem:
                    DBO_FAIL("pEvent->bySrcPlace == CONTAINER_TYPE_BAGSLOT, Can not create sob item of handle : " << aWarehouseSlot[byDestIndex][pEvent.byDestPos].hHandle)
                    NTL_RETURNVOID()

            pInventory.SetBagItem(pEvent.bySrcPos, pEvent.hDestItem)
        elif CONTAINER_TYPE_BAG_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_BAG_LAST:
            pInventory = pAvatar.GetInventory()
            byBagIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_BAG_FIRST)
            pParentItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem(byBagIndex)) )

            if not pParentItem:
                DBO_FAIL("Not exist sob item of handle : " << pInventory.GetBagItem(byBagIndex))
                NTL_RETURNVOID()

            pParentItem.SetChildSerial( pEvent.bySrcPos, pEvent.hDestItem )

            if pEvent.hDestItem != INVALID_SERIAL_ID:
                pDestSobItem = CreateSobItem(pParentItem, pAvatar.GetSerialID(), tempDestSlotData, pEvent.bySrcPlace, pEvent.bySrcPos)
                if not pDestSobItem:
                    DBO_FAIL("CONTAINER_TYPE_BAG_FIRST <= pEvent->bySrcPlac, Can not create sob item of handle : " << aWarehouseSlot[byDestIndex][pEvent.byDestPos].hHandle)
                    NTL_RETURNVOID()
        elif CONTAINER_TYPE_EQUIP == pEvent.bySrcPlace:
            pInventory = pAvatar.GetInventory()

            if pEvent.hDestItem != INVALID_SERIAL_ID:
                pDestSobItem = CreateSobItem(None, pAvatar.GetSerialID(), tempDestSlotData, pEvent.bySrcPlace, pEvent.bySrcPos)
                if not pDestSobItem:
                    DBO_FAIL("CONTAINER_TYPE_EQUIP == pEvent->bySrcPlace, Can not create sob item of handle : " << aWarehouseSlot[byDestIndex][pEvent.byDestPos].hHandle)
                    NTL_RETURNVOID()

            pInventory.SetEquipItem(pEvent.bySrcPos, pEvent.hDestItem)

        CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
        CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)

    NTL_RETURNVOID()

def ItemStackMoveEventHandler(self, msg) -> None:
    NTL_FUNCTION("CNtlGuildWarehouse::::ItemStackMoveEventHandler")

    bDivideTwo = False
    pEvent = SNtlGuildWarehouseItemStackMove(msg.pData)
    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if CONTAINER_TYPE_BAG_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_BAG_LAST:
        pInventory = pAvatar.GetInventory()
        byBagIndex = (pEvent.byDestPlace - CONTAINER_TYPE_BAG_FIRST)
        pDestBag = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem(byBagIndex) ) )

        if not pDestBag:
            DBO_FAIL("Not exist bag of index : " << byBagIndex)
            NTL_RETURNVOID()

        if pDestBag.GetChildSerial( pEvent.byDestPos ) == INVALID_SERIAL_ID:
            bDivideTwo = True
    elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
        if aWarehouseSlot[pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST][pEvent.byDestPos].hHandle == INVALID_SERIAL_ID:
            bDivideTwo = True

    # When divided in two
    if bDivideTwo:
        # Divides an item in a guild warehouse by two
        if CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST:
            # src place
            bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)
            aWarehouseSlot[bySrcIndex][pEvent.bySrcPos].byStackcount = pEvent.bySrcStackCount
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)

            # dest place
            if CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
                byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

                SetGuildWarehouseItem(pEvent.hDestItem, byDestIndex, pEvent.byDestPos, aWarehouseSlot[bySrcIndex][pEvent.bySrcPos])
                aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount

                CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
            else:
                rDestItem = aWarehouseSlot[bySrcIndex][pEvent.bySrcPos]

                # Create Item
                # peessiItemAttr : You can't keep timed items in the current warehouse, but you can move your owned items.
                CNtlSLEventGenerator.SobItemAdd( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), pEvent.hDestItem, rDestItem.pITEM_TBLDAT.tblidx, rDestItem.sOptionSet, pEvent.byDestPlace, pEvent.byDestPos, pEvent.byDestStackCount, rDestItem.byRank, rDestItem.byGrade, rDestItem.byCurDur, rDestItem.pITEM_TBLDAT.byDurability, rDestItem.bNeedToIdentify, rDestItem.byBattleAttribute, rDestItem.byRestrictState, None, eDURATIONTYPE_NORMAL, 0, 0 )

        # Divide the Sob object into two
        elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            pSrcSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pEvent.hSrcItem) )
            if not pSrcSobItem:
                DBO_FAIL("CONTAINER_TYPE_GUILD_FIRST <= pEvent->byDestPlace, Not exist sob item of handle : " << pEvent.hSrcItem)
                NTL_RETURNVOID()

            pSrcSobItemAttr = CNtlSobItemAttr( pSrcSobItem.GetSobAttr() )
            pSrcSobItemAttr.SetStackNum(pEvent.bySrcStackCount)

            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)
            CreateGuildWarehouseItem(byDestIndex, pEvent.byDestPos, pEvent.hSrcItem)
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].hHandle = pEvent.hDestItem

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())

    # 하나로 합쳐질 때
    elif pEvent.bySrcStackCount == 0:
        if CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST and CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)
            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            DeleteGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos)

            # dest place
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
        elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST:
            pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pEvent.hDestItem) )
            if not pDestSobItem:
                DBO_FAIL("CONTAINER_TYPE_GUILD_FIRST <= pEvent->bySrcPlace, Not exist sob item of handle : " << pEvent.hDestItem)
                NTL_RETURNVOID()

            pDestSobItemAttr = CNtlSobItemAttr( pDestSobItem.GetSobAttr() )
            bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            DeleteGuildWarehouseItem(bySrcIndex, pEvent.bySrcPos)

            # dest place
            pDestSobItemAttr.SetStackNum(pEvent.byDestStackCount)

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
        elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            CNtlSLEventGenerator.SobItemDelete( pAvatar.GetSerialID(), pEvent.hSrcItem, pEvent.bySrcPlace, pEvent.bySrcPos )

            # dest place
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())

    # 둘 다 존재할 때
    else:
        if CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST and CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)
            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            aWarehouseSlot[bySrcIndex][pEvent.bySrcPos].byStackcount = pEvent.bySrcStackCount

            # dest place
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
        elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.bySrcPlace and pEvent.bySrcPlace <= CONTAINER_TYPE_GUILD_LAST:
            pDestSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pEvent.hDestItem) )
            if not pDestSobItem:
                DBO_FAIL("CONTAINER_TYPE_GUILD_FIRST <= pEvent->bySrcPlace, Not exist sob item of handle : " << pEvent.hDestItem)
                NTL_RETURNVOID()

            pDestSobItemAttr = CNtlSobItemAttr( pDestSobItem.GetSobAttr() )
            bySrcIndex = (pEvent.bySrcPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            aWarehouseSlot[bySrcIndex][pEvent.bySrcPos].byStackcount = pEvent.bySrcStackCount

            # dest place
            pDestSobItemAttr.SetStackNum(pEvent.byDestStackCount)

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, bySrcIndex, pEvent.bySrcPos)
            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())
        elif CONTAINER_TYPE_GUILD_FIRST <= pEvent.byDestPlace and pEvent.byDestPlace <= CONTAINER_TYPE_GUILD_LAST:
            pSrcSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pEvent.hSrcItem) )
            if not pSrcSobItem:
                DBO_FAIL("CONTAINER_TYPE_GUILD_FIRST <= pEvent->byDestPlace, Not exist sob item of handle : " << pEvent.hSrcItem)
                NTL_RETURNVOID()

            pSrcSobItemAttr = CNtlSobItemAttr( pSrcSobItem.GetSobAttr() )
            byDestIndex = (pEvent.byDestPlace - CONTAINER_TYPE_GUILD_FIRST)

            # src place
            pSrcSobItemAttr.SetStackNum(pEvent.bySrcStackCount)

            # dest place
            aWarehouseSlot[byDestIndex][pEvent.byDestPos].byStackcount = pEvent.byDestStackCount

            CNtlSLEventGenerator.GuildWarehouseNotify(GUILD_WAREHOUSE_EVENT_SET_ITEM, byDestIndex, pEvent.byDestPos)
            CNtlSLEventGenerator.SobUpdate(pAvatar.GetSerialID(), EVENT_AIUT_ITEM, pAvatar.GetSerialID())

    NTL_RETURNVOID()
