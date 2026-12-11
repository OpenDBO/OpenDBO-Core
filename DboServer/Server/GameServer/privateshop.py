# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/privateshop.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/privateshop.cpp` (766 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from privateshop import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreatePrivateShop(self, ch) -> "CPrivateShop":
    if GetPrivateShop(ch.GetID()):
        return None

    pkShop = CPrivateShop
    pkShop.SetOwner(ch)

    m_map_pkShop.insert(std.make_pair(ch.GetID(), pkShop))
    return pkShop

def GetPrivateShop(self, hOwner) -> "CPrivateShop":
    it = m_map_pkShop.find(hOwner)

    if it == m_map_pkShop.end():
        return None

    return it.second

def DestroyPrivateShop(self, ch) -> "bool":
    pkShop = GetPrivateShop(ch.GetID())

    if not pkShop:
        ERR_LOG(LOG_USER, "Player %u destroy private shop. pkShop == NULL", ch.GetCharID())
        return False

    m_map_pkShop.erase(ch.GetID())
    del pkShop

    return True






# ------------------------------------------------------------------------------------
def __init__(self):
    shop_data.sSummaryPrivateShopData.bIsOwnerEmpty = True
    shop_data.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_NULL

def __del__(self):
    for e in :iterator it = m_set_guest.begin(); it != m_set_guest.end(); it += 1:
        ch = *it
        if ch and ch.IsInitialized():
            CNtlPacket packet(len(sGU_PRIVATESHOP_LEAVE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_PRIVATESHOP_LEAVE_NFY
            packet.SetPacketLen(len(sGU_PRIVATESHOP_LEAVE_NFY))
            ch.SendPacket(packet)

            ch.SetVisitPrivateShop(None)
    m_set_guest.clear()

    for e in :iterator it = m_map_items.begin(); it != m_map_items.end(); it += 1:
        shopitem = it.second
        if shopitem:
            item = m_pkPC.GetPlayerItemContainer().GetItem(shopitem.sItem.byPlace, shopitem.sItem.byPosition)
            if item:
                item.SetTrading(False)
            elif GetOwner():
                ERR_LOG(LOG_USER, "ERROR: USER %u COULD NOT FIND ITEM IN INVENTORY WHICH IS INSIDE PRIVATE SHOP!!", GetOwner().GetCharID())
        del shopitem

    m_map_items.clear()

def AddItem(self, invPlace, invPos, shopPos) -> None:
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_INSERT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ITEM_INSERT_RES

    if IsShopEditAble():
        if IsInvenContainer(invPlace):
            item = m_pkPC.GetPlayerItemContainer().GetItem(invPlace, invPos)
            if item:
                if item.CanPrivateshop():  #check if item can be put into private shop
                    if item.GetCount() > 0 and item.GetCount() <= item.GetTbldat().byMax_Stack:
                        if not GetItem(shopPos):  #check if slot already used
                            bFound = False
                            # Check if item already exist
                            for e in :iterator it = m_map_items.begin(); it != m_map_items.end(); it += 1:
                                pItemData = it.second

                                if item.GetItemID() == pItemData.sItem.itemId or item.GetID() == pItemData.hItem:
                                    bFound = True
                                    break

                            if bFound == False:
                                item.SetTrading(True)

                                res.sPrivateShopItemData.bIsSaveItem = False
                                res.sPrivateShopItemData.byPrivateShopInventorySlotPos = shopPos
                                res.sPrivateShopItemData.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL
                                res.sPrivateShopItemData.dwZenny = NTL_PRIVATESHOP_ITEM_BUY_ZENNY_DEFAULT
                                res.sPrivateShopItemData.hItem = item.GetID()
                                memcpy(res.sPrivateShopItemData.sItem, item.GetItemData(), len(sITEM_DATA))

                                psitemdata = sPRIVATESHOP_ITEM_DATA
                                memcpy(psitemdata, res.sPrivateShopItemData, len(sPRIVATESHOP_ITEM_DATA))
                                m_map_items.insert(std.make_pair(shopPos, psitemdata))
                            else:
                                ERR_LOG(LOG_USER, "Player: %u tried to put the same item multiple times into the private shop", m_pkPC.GetCharID())
                        else:
                            resultcode = GAME_PRIVATESHOP_PRIVATESHOP_INVENTORY_SLOT_ALREADY_ITEM
                    else:
                        resultcode = GAME_ITEM_STACK_FAIL
                else:
                    resultcode = GAME_PRIVATESHOP_ITEM_NOTVALID
            else:
                resultcode = GAME_PRIVATESHOP_ITEM_NULL
        else:
            resultcode = GAME_FAIL
    else:
        resultcode = GAME_PRIVATESHOP_NOTAUTH

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_INSERT_RES))
    m_pkPC.SendPacket(packet)

def DelItem(self, bySlot) -> None:
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_DELETE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ITEM_DELETE_RES

    if IsShopEditAble():
        shopitem = GetItem(bySlot)
        if shopitem:
            item = m_pkPC.GetPlayerItemContainer().GetItem(shopitem.sItem.byPlace, shopitem.sItem.byPosition)
            if item:
                item.SetTrading(False)
            else:
                ERR_LOG(LOG_HACK, "USER %u TRIED TO DELETE ITEM FROM PRIVATE SHOP WHICH DOES NOT EXIST ANYMORE!", GetOwner().GetCharID())

            memcpy(res.sPrivateShopItemData, shopitem, len(sPRIVATESHOP_ITEM_DATA))

            del shopitem
            m_map_items.erase(bySlot)
        else:
            resultcode = GAME_PRIVATESHOP_ITEM_NOTVALID
    else:
        resultcode = GAME_PRIVATESHOP_NOTAUTH

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_DELETE_RES))
    m_pkPC.SendPacket(packet)

def GetItem(self, bySlot) -> "sPRIVATESHOP_ITEM_DATA":
    it = m_map_items.find(bySlot)

    if m_map_items.end() == it:
        return None

    return it.second

def UpdatePrice(self, bySlot, dwNewPrice) -> None:
    resultcode = GAME_SUCCESS

    CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_UPDATE_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ITEM_UPDATE_RES

    if IsShopEditAble():
        if dwNewPrice <= NTL_MAX_USE_ZENI and dwNewPrice > 0:
            shopitem = GetItem(bySlot)
            if shopitem:
                res.byPrivateShopInventorySlotPos = bySlot
                res.dwZenny = dwNewPrice

                shopitem.dwZenny = dwNewPrice
            else:
                resultcode = GAME_PRIVATESHOP_ITEM_NOTVALID
        else:
            resultcode = GAME_FAIL
    else:
        resultcode = GAME_PRIVATESHOP_NOTAUTH

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_UPDATE_RES))
    m_pkPC.SendPacket(packet)

def OpenShop(self, bIsOwnerEmpty, byNoticeSize, wcNotice, wcPrivateShopName) -> None:
    if wcslen(wcNotice) >= NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE or wcslen(wcPrivateShopName) > NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE:
        CNtlPacket packet(len(sGU_PRIVATESHOP_OPEN_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_OPEN_RES
        res.wResultCode = GAME_FAIL
        packet.SetPacketLen(len(sGU_PRIVATESHOP_OPEN_RES))
        m_pkPC.SendPacket(packet)

        ERR_LOG(LOG_GENERAL, "ERROR PRIVATE-SHOP NOTICE OR NAME TOO LONG. Notice-size %u, name-size %u, Player %u", wcslen(wcNotice), wcslen(wcPrivateShopName), m_pkPC.GetCharID())

        return

    wResultCode = GAME_SUCCESS

    if IsShopEditAble() == False:
        wResultCode = GAME_PRIVATESHOP_NOTAUTH

    CNtlPacket packet(len(sGU_PRIVATESHOP_OPEN_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_OPEN_RES
    res.wResultCode = wResultCode
    res.byNoticeSize = byNoticeSize
    wcscpy_s(res.wcNotice, NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1, wcNotice)
    res.sSummaryPrivateShopData.bIsOwnerEmpty = bIsOwnerEmpty
    res.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_OPEN
    wcscpy_s(res.sSummaryPrivateShopData.wcPrivateShopName, NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1, wcPrivateShopName)
    packet.SetPacketLen(len(sGU_PRIVATESHOP_OPEN_RES))
    m_pkPC.SendPacket(packet)

    if wResultCode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_PRIVATESHOP_OPEN_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PRIVATESHOP_OPEN_NFY
        res2.hOwner = m_pkPC.GetID()
        res2.sSummaryPrivateShopData.bIsOwnerEmpty = bIsOwnerEmpty
        res2.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_OPEN
        wcscpy_s(res2.sSummaryPrivateShopData.wcPrivateShopName, NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1, wcPrivateShopName)
        packet2.SetPacketLen(len(sGU_PRIVATESHOP_OPEN_NFY))
        m_pkPC.Broadcast(packet2)

        shop_data.byNoticeSize = byNoticeSize
        wcscpy_s(shop_data.wcNotice, NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1, wcNotice)
        shop_data.sSummaryPrivateShopData.bIsOwnerEmpty = bIsOwnerEmpty
        shop_data.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_OPEN
        wcscpy_s(shop_data.sSummaryPrivateShopData.wcPrivateShopName, NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1, wcPrivateShopName)
        shop_data.hOwner = m_pkPC.GetID()

        m_pkPC.SendCharStatePrivateShop(bIsOwnerEmpty, PRIVATESHOP_STATE_OPEN, wcPrivateShopName)


def CloseShop(self) -> None:
    shop_data.sSummaryPrivateShopData.byShopState = PRIVATESHOP_STATE_CLOSE

    #remove all viewers
    for e in :iterator it = m_set_guest.begin(); it != m_set_guest.end(); it += 1:
        ch = *it
        if ch:
            CNtlPacket packet(len(sGU_PRIVATESHOP_LEAVE_NFY))
            res = packet.GetPacketData()
            res.wOpCode = GU_PRIVATESHOP_LEAVE_NFY
            packet.SetPacketLen(len(sGU_PRIVATESHOP_LEAVE_NFY))
            ch.SendPacket(packet)

            ch.SetVisitPrivateShop(None)
    m_set_guest.clear()

    #unset selected items
    for e in :iterator it2 = m_map_selectedItems.begin(); it2 != m_map_selectedItems.end(); it2 += 1:
        #reset item state
        item = it2.first
        item.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL

        #send to all that item has been unselected
        CNtlPacket packet2(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PRIVATESHOP_ITEM_SELECT_NFY
        res2.byPrivateShopInventorySlotPos = item.byPrivateShopInventorySlotPos
        res2.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL
        packet2.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))
        m_pkPC.SendPacket(packet2)
    m_map_selectedItems.clear()

def IsShopEditAble(self) -> "bool":
    if shop_data.sSummaryPrivateShopData.byShopState == PRIVATESHOP_STATE_CLOSE or shop_data.sSummaryPrivateShopData.byShopState == PRIVATESHOP_STATE_NONE or shop_data.sSummaryPrivateShopData.byShopState == PRIVATESHOP_STATE_NULL:
        return True

    return False


def BroadcastGuests(self, pPacket, pException=None*/) -> None:
    for e in :iterator it = m_set_guest.begin(); it != m_set_guest.end(); it += 1:
        ch = *it
        if ch and ch.IsInitialized():
            if ch == pException:
                continue

            ch.SendPacket(pPacket)


def EnterShop(self, visitor) -> None:
    resultcode = GAME_SUCCESS

    #Only allow open shop while standing
    if m_pkPC.GetCharStateID() != CHARSTATE_PRIVATESHOP or m_pkPC.GetCombatMode():
        m_pkPC.GetClientSession().SendResultcode(GAME_CHAR_IS_WRONG_STATE)
        resultcode = GAME_FAIL
    elif IsInBattleArena(m_pkPC.GetWorldTblidx(), m_pkPC.GetCurLoc()) or m_pkPC.IsPvpZone():
        m_pkPC.GetClientSession().SendResultcode(GAME_PRIVATESHOP_PRIVATESHOP_NOT_CREATE_PLACE)
        resultcode = GAME_FAIL
    elif visitor.GetVisitPrivateShop():  #check if visitor already watch a private shop
        resultcode = GAME_PRIVATESHOP_VISITOR_ALREADYENTER
    elif shop_data.sSummaryPrivateShopData.byShopState != PRIVATESHOP_STATE_OPEN:
        resultcode = GAME_PRIVATESHOP_NOTRUNSTATE

    if resultcode == GAME_SUCCESS:
        m_set_guest.insert(visitor)
        visitor.SetVisitPrivateShop(self)

        #//Show items
        for e in :iterator it = m_map_items.begin(); it != m_map_items.end(); it += 1:
            shopitem = it.second
            if shopitem:
                CNtlPacket packet2(len(sGU_PRIVATESHOP_ITEM_DATA_INFO))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_PRIVATESHOP_ITEM_DATA_INFO
                res2.hOwnerID = m_pkPC.GetID()
                res2.wResultCode = GAME_SUCCESS
                memcpy(res2.sPrivateShopItemData, shopitem, len(sPRIVATESHOP_ITEM_DATA))
                packet2.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_DATA_INFO))
                visitor.SendPacket(packet2)

    CNtlPacket packet(len(sGU_PRIVATESHOP_ENTER_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ENTER_RES
    res.wResultCode = resultcode
    memcpy(res.sPrivateShopData, shop_data, len(sPACKET_PRIVATESHOP_SHOP_DATA))
    packet.SetPacketLen(len(sGU_PRIVATESHOP_ENTER_RES))
    visitor.SendPacket(packet)

def LeaveShop(self, visitor, bIsLogout) -> None:
    if bIsLogout == False:
        CNtlPacket packet(len(sGU_PRIVATESHOP_LEAVE_RES))
        res = packet.GetPacketData()
        res.wOpCode = GU_PRIVATESHOP_LEAVE_RES
        res.wResultCode = GAME_SUCCESS
        packet.SetPacketLen(len(sGU_PRIVATESHOP_LEAVE_RES))
        visitor.SendPacket(packet)

        visitor.SetVisitPrivateShop(None)

    m_set_guest.erase(visitor)

    #unset selected items
    for e in :iterator it = m_map_selectedItems.begin(); it != m_map_selectedItems.end();:
        if it.second == visitor.GetID():
            #reset item state
            item = it.first
            item.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL

            #send to all that item has been unselected
            CNtlPacket packet2(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GU_PRIVATESHOP_ITEM_SELECT_NFY
            res2.byPrivateShopInventorySlotPos = item.byPrivateShopInventorySlotPos
            res2.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL
            packet2.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))

            #send to shop owner
            m_pkPC.SendPacket(packet2)
            #send to all viewers
            BroadcastGuests(packet2)

            it = m_map_selectedItems.erase(it)
            continue

        it += 1

def SelectItem(self, byPos, byNewItemState, visitor) -> None:
    resultcode = GAME_SUCCESS

    if shop_data.sSummaryPrivateShopData.byShopState != PRIVATESHOP_STATE_OPEN:
        resultcode = GAME_PRIVATESHOP_NOTRUNSTATE

    item = None

    CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_SELECT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ITEM_SELECT_RES

    if resultcode == GAME_SUCCESS:
        res.byPrivateShopInventorySlotPos = byPos

        item = GetItem(byPos)
        if item:
                match byNewItemState:
                    case sPRIVATESHOP_ITEM_DATA::
                        eITEMSTATE.PRIVATESHOP_GENERAL:
                            pass  # TODO(snake): port the rest of this
                        if item.byItemState == sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
                            resultcode = GAME_PRIVATESHOP_VISITOR_SELECTITEM_ALREADY
                        elif item.byItemState != sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL:
                            resultcode = GAME_FAIL
                        else:
                            res.byItemState = byNewItemState
                            item.byItemState = byNewItemState
                    break
                    case sPRIVATESHOP_ITEM_DATA::
                        eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
                            pass  # TODO(snake): port the rest of this
                        if item.dwZenny > visitor.GetZeni():
                            resultcode = GAME_ZENNY_NOT_ENOUGH
                        elif item.byItemState != sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL:
                            resultcode = GAME_PRIVATESHOP_VISITOR_SELECTITEM_NULL
                        else:
                            res.byItemState = byNewItemState
                            item.byItemState = byNewItemState
                    break
                    case sPRIVATESHOP_ITEM_DATA::
                        eITEMSTATE.PRIVATESHOP_VISITOR_UNSELECT_ITEM:
                            pass  # TODO(snake): port the rest of this
                        if item.byItemState != sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
                            resultcode = GAME_PRIVATESHOP_VISITOR_SELECTITEM_NULL
                        else:
                            # check if the real owner unselect the item
                            bFound = False
                            for e in :iterator it = m_map_selectedItems.begin(); it != m_map_selectedItems.end(); it += 1:
                                if it.first.hItem == item.hItem:
                                    bFound = True
                                    if it.second != visitor.GetID():
                                        resultcode = GAME_FAIL
                                    else:
                                        m_map_selectedItems.erase(it)

                                    break

                            if bFound == False:
                                resultcode = GAME_FAIL

                        if resultcode == GAME_SUCCESS:
                            res.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_UNSELECT_ITEM
                            item.byItemState = sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_GENERAL
                    break

                    case _:
                        resultcode = GAME_FAIL
                        break

        else:
            resultcode = GAME_PRIVATESHOP_VISITOR_SELECTITEM_NULL

    res.wResultCode = resultcode
    packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_SELECT_RES))
    visitor.SendPacket(packet)

    if resultcode == GAME_SUCCESS:
        if item.byItemState == sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
            m_map_selectedItems.insert(SelectedItemsMapType.value_type(item, visitor.GetID()))

        CNtlPacket packet2(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PRIVATESHOP_ITEM_SELECT_NFY
        res2.byPrivateShopInventorySlotPos = byPos
        res2.byItemState = byNewItemState
        packet2.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_SELECT_NFY))
        m_pkPC.SendPacket(packet2)

        BroadcastGuests(packet2, visitor)  #send to all viewers

def BuyItem(self, byPos, visitor) -> None:
    resultcode = GAME_SUCCESS
    qwTotalPrice = 0  #must be bigger than DWORD otherwise if people select items which have total price over DWORD limit then there will be a bug
    set buyitemset

    #calculate price and check if visitor has enough zeni
    for i in range(0, NTL_MAX_BUY_SHOPPING_CART):
        if byPos[i] == INVALID_BYTE:
            continue

        item = GetItem(byPos[i])
        if item and item.byItemState == sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
            for e in :iterator iter = m_map_selectedItems.begin(); iter != m_map_selectedItems.end(); iter += 1:
                if iter.first.hItem == item.hItem and iter.second == visitor.GetID() and iter.first.byItemState == sPRIVATESHOP_ITEM_DATA.eITEMSTATE.PRIVATESHOP_VISITOR_SELECT_ITEM:
                    qwTotalPrice += item.dwZenny
                    buyitemset.insert(item)

                    break
        else:
            ERR_LOG(LOG_GENERAL, "Could not find item. pos %u. Buyer id %u", byPos[i], visitor.GetCharID())
            resultcode = GAME_FAIL
            break

    itemcount = buyitemset.size()

    if shop_data.sSummaryPrivateShopData.byShopState != PRIVATESHOP_STATE_OPEN:
        resultcode = GAME_PRIVATESHOP_NOTRUNSTATE
    #check if buyer has enough zeni
    elif qwTotalPrice > visitor.GetZeni():
        resultcode = GAME_PRIVATESHOP_VISITOR_NOT_MONEY
    #check if seller can receive the zeni
    elif not m_pkPC.CanReceiveZeni(qwTotalPrice):
        resultcode = GAME_PRIVATESHOP_OWNER_MONEY_FULL

    #check inventory if zeni check didnt fail
    if resultcode == GAME_SUCCESS:
        if visitor.GetPlayerItemContainer().CountEmptyInventory() < itemcount:
            resultcode = GAME_PRIVATESHOP_VISITOR_NOT_INVENTORY_EMPTY

    CNtlPacket packet(len(sGU_PRIVATESHOP_ITEM_BUYING_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_PRIVATESHOP_ITEM_BUYING_RES
    res.wResultCode = resultcode

    if resultcode == GAME_SUCCESS:
        CNtlPacket packet2(len(sGU_PRIVATESHOP_ITEM_BUYING_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_PRIVATESHOP_ITEM_BUYING_NFY
        res2.hPrivateShopOwner = m_pkPC.GetID()

        x = 0
        for d in :set< sPRIVATESHOP_ITEM_DATA* >.iterator it = buyitemset.begin(); it != buyitemset.end();:
            item = *it

            updateItem = g_pItemManager.SwitchOwner(m_pkPC, visitor, item.hItem)
            if updateItem:
                # We need to delete here because item place and pos gets updated in SwitchOwner
                #del item from seller
                m_pkPC.GetPlayerItemContainer().RemoveItem(item.sItem.byPlace, item.hItem)
                #del from seller end

                # do this before we update sItem
                memcpy(res2.sPrivateShopItemData[x], item, len(sPRIVATESHOP_ITEM_DATA))

                updateItem.SetTrading(False)
                item.sItem = updateItem.GetItemData()
                memcpy(res.sPrivateShopItemData[x], item, len(sPRIVATESHOP_ITEM_DATA))
                x += 1
                it += 1
            else:
                ERR_LOG(LOG_SYSTEM, "item is null")
                qwTotalPrice = UnsignedSafeDecrease<QWORD>(qwTotalPrice, item.dwZenny)  #remove price from non-found item
                #erase from shop
                for e in :iterator iter = m_map_selectedItems.begin(); iter != m_map_selectedItems.end(); iter += 1:
                    if iter.first.hItem == item.hItem:
                        m_map_selectedItems.erase(iter)
                        break
                m_map_items.erase(item.byPrivateShopInventorySlotPos)
                SAFE_DELETE(item)
                #
                it = buyitemset.erase(it)

        res.byBuyItemCount = res2.byBuyItemCount = x

        packet2.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_BUYING_NFY))
        m_pkPC.SendPacket(packet2)
        BroadcastGuests(packet2, visitor)  #send to all viewers

    packet.SetPacketLen(len(sGU_PRIVATESHOP_ITEM_BUYING_RES))
    visitor.SendPacket(packet)


    if resultcode == GAME_SUCCESS:
        app = g_pApp

        #Deduct zenny from buyer
        visitor.UpdateZeni(ZENNY_CHANGE_TYPE_PRIVATESHOP_ITEM_BUY, qwTotalPrice, False, False)
        #add zenny to seller
        m_pkPC.UpdateZeni(ZENNY_CHANGE_TYPE_PRIVATESHOP_ITEM_SELL, qwTotalPrice, True, False)

        CNtlPacket pQry(len(sGQ_PRIVATESHOP_ITEM_BUYING_REQ))
        qRes = pQry.GetPacketData()
        qRes.wOpCode = GQ_PRIVATESHOP_ITEM_BUYING_REQ
        qRes.handle = visitor.GetID()
        qRes.hTarget = m_pkPC.GetID()
        qRes.charID_From = m_pkPC.GetCharID()
        qRes.charID_To = visitor.GetCharID()
        qRes.dwAllZenny = qwTotalPrice

        #clear bought items
        for d in :set< sPRIVATESHOP_ITEM_DATA* >.iterator it = buyitemset.begin(); it != buyitemset.end(); it += 1:
            item = *it

            qRes.asEmpty[qRes.byCount].byPlace = item.sItem.byPlace
            qRes.asEmpty[qRes.byCount].byPos = item.sItem.byPosition
            qRes.asEmpty[qRes.byCount].itemID = item.sItem.itemId
            qRes.byCount += 1

            ERR_LOG(LOG_GENERAL, "<PRIVATE-SHOP>Player %u bought Item %I64u(idx: %u) from Owner %u for Zeni: %u. Shop ID %u. Shop Pos %u", visitor.GetCharID(), item.sItem.itemId, item.sItem.itemNo, GetOwner().GetCharID(), item.dwZenny, GetOwner().GetID(), item.byPrivateShopInventorySlotPos)


            for e in :iterator iter = m_map_selectedItems.begin(); iter != m_map_selectedItems.end(); iter += 1:
                if iter.first.hItem == item.hItem:
                    m_map_selectedItems.erase(iter)
                    break

            m_map_items.erase(item.byPrivateShopInventorySlotPos)
            SAFE_DELETE(item)
            #del from shop end

        pQry.SetPacketLen(len(sGQ_PRIVATESHOP_ITEM_BUYING_REQ))
        app.SendTo(app.GetQueryServerSession(), pQry)
