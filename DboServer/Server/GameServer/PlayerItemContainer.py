# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/PlayerItemContainer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/PlayerItemContainer.cpp` (1328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from CPlayer.h_.._include_PlayerItemContainer import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from SetItemTable import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlPacketQG import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)


def __init__(self):
    m_map_CharItems.clear()
    memset(m_arr_ActiveBags, None, len(m_arr_ActiveBags))

    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        UnsetItemBrief(i)

    m_map_BankItems.clear()

    m_bIsUsingGuildBank = False
    m_dwGuildZeni = 0
    m_map_GuildBankItems.clear()

    m_bIsSorting = False

    m_dwDurationUpdateTick = 1000


def __del__(self):
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        pItem = it.second
        if pItem:
            g_pItemManager.RemoveItem(it.first)
            SAFE_DELETE(pItem)
        else:
            ERR_LOG(LOG_USER, "ERROR: inventory item does not exist \n")
    m_map_CharItems.clear()

    for it in range(m_map_BankItems.begin(), m_map_BankItems.end()):
        pItem = it.second
        if pItem:
            g_pItemManager.RemoveItem(it.first)
            SAFE_DELETE(pItem)
        else:
            ERR_LOG(LOG_USER, "ERROR: bank item does not exist \n")
    m_map_BankItems.clear()


def Init(self, pOwner) -> None:
    m_pOwner = pOwner


def AddItem(self, pItem) -> None:
    rItemData = pItem.GetItemData()

    #add duration item (if it is required)
    if rItemData.nUseEndTime > 0:
        m_mapItemsWithDuration.insert(

    match rItemData.byPlace:
        case CONTAINER_TYPE_BAGSLOT:
            if pItem.IsBag():
                InsertActiveBag(rItemData.byPosition, pItem)
                InsertItem(pItem.GetID(), pItem)
            else:
                ERR_LOG(LOG_USER, "ERROR: Item has Place 0 but is not a bag !!!")
        break

        case CONTAINER_TYPE_BAG1:
            case CONTAINER_TYPE_BAG2:
                case CONTAINER_TYPE_BAG3:
                    case CONTAINER_TYPE_BAG4:
                        case CONTAINER_TYPE_BAG5:
                            InsertItem(pItem.GetID(), pItem)
        break

        case CONTAINER_TYPE_EQUIP:
            InsertItem(pItem.GetID(), pItem)

            m_sItemBrief[rItemData.byPosition].byBattleAttribute = rItemData.byBattleAttribute
            m_sItemBrief[rItemData.byPosition].byGrade = rItemData.byGrade
            m_sItemBrief[rItemData.byPosition].byRank = rItemData.byRank
            m_sItemBrief[rItemData.byPosition].tblidx = rItemData.itemNo

            pItem.SetEquipped(True)
        break

        case CONTAINER_TYPE_BANKSLOT:
            case CONTAINER_TYPE_BANK1:
                case CONTAINER_TYPE_BANK2:
                    case CONTAINER_TYPE_BANK3:
                        case CONTAINER_TYPE_BANK4:
                            InsertBankItem(pItem.GetID(), pItem)
        break

        case CONTAINER_TYPE_GUILD1:
            case CONTAINER_TYPE_GUILD2:
                case CONTAINER_TYPE_GUILD3:
                    InsertGuildBankItem(pItem.GetID(), pItem)
        break

        case _:
            ERR_LOG(LOG_USER, "ERROR: Invalid Place. Place = %u, ItemID = %I64u", rItemData.byPlace, pItem.GetItemID())
            break

def MoveItem(self, pItem, byCurPlace, byNewPlace, byOldPos, byNewPos) -> None:
    #check if move item inventory <-> inventory
    if (IsInvenContainer(byCurPlace) or IsBagContainer(byCurPlace) or IsEquipContainer(byCurPlace)) and (IsInvenContainer(byNewPlace) or IsBagContainer(byNewPlace) or IsEquipContainer(byNewPlace)):
        return

    #check if move item bank <-> bank
    elif IsBankContainer(byCurPlace) and IsBankContainer(byNewPlace):
        return

    #check if move item guild bank <-> guild bank
    elif IsGuildContainer(byCurPlace) and IsGuildContainer(byNewPlace):
        return

    #remove from old place
    if IsInvenContainer(byCurPlace) or IsBagContainer(byCurPlace) or IsEquipContainer(byCurPlace):
        m_map_CharItems.erase(pItem.GetID())

    elif IsBankContainer(byCurPlace):
        m_map_BankItems.erase(pItem.GetID())

    elif IsGuildContainer(byCurPlace):
        m_map_GuildBankItems.erase(pItem.GetID())

    #add to new place
    if IsInvenContainer(byNewPlace) or IsBagContainer(byNewPlace) or IsEquipContainer(byNewPlace):
        m_map_CharItems.insert(

    elif IsBankContainer(byNewPlace):
        m_map_BankItems.insert(

    elif IsGuildContainer(byNewPlace):
        m_map_GuildBankItems.insert(


def GetItem(self, byPlace, byPos) -> "CItem":
    if IsBagContainer(byPlace) or IsInvenContainer(byPlace) or IsEquipContainer(byPlace):  #check if place is from bag/inventory. Search char items
        for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
            itemdata = it.second
            if itemdata.GetPlace() == byPlace and itemdata.GetPos() == byPos:
                return itemdata

        return None

    elif IsBankContainer(byPlace):  #check if place is from bank. Search bank items
        for it in range(m_map_BankItems.begin(), m_map_BankItems.end()):
            itemdata = it.second
            if itemdata.GetPlace() == byPlace and itemdata.GetPos() == byPos:
                return itemdata

        return None

    elif IsGuildContainer(byPlace):
        for it in range(m_map_GuildBankItems.begin(), m_map_GuildBankItems.end()):
            itemdata = it.second
            if itemdata.GetPlace() == byPlace and itemdata.GetPos() == byPos:
                return itemdata

        return None

    return None

def RemoveItem(self, byPlace, hHandle) -> None:
    m_mapItemsWithDuration.erase(hHandle)  #remove from duration

    if IsBagContainer(byPlace) or IsInvenContainer(byPlace) or IsEquipContainer(byPlace):  #check if place is from bag/inventory. Search char items
        m_map_CharItems.erase(hHandle)
        return

    elif IsBankContainer(byPlace):  #check if place is from bank. Search bank items
        m_map_BankItems.erase(hHandle)
        return

    elif IsGuildContainer(byPlace):
        m_map_GuildBankItems.erase(hHandle)
        return

    ERR_LOG(LOG_USER, "ERROR: Could not remove item. User %u, place %u, handle %u \n", byPlace, hHandle)

def InsertItem(self, hHandle, item) -> None:
    m_map_CharItems.insert(std.make_pair(hHandle, item))


def GetItem(self, hHandle) -> "CItem":
    it = m_map_CharItems.find(hHandle)

    if m_map_CharItems.end() == it:
        return None

    return it.second

def GetItemByIdx(self, itemTblidx) -> "CItem":
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        itemdata = it.second
        if itemdata.GetTblidx() == itemTblidx:
            return itemdata

    return None

def GetItem(self, itemId) -> "CItem":
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        itemdata = it.second
        if itemdata.GetItemID() == itemId:
            return itemdata

    return None

def CheckStackItem(self, itemidx, byCount, byMaxStack, byRestrictState) -> "CItem":
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        itemdata = it.second

        if itemdata.IsLocked() == False and itemdata.NeedToIdentify() == False and itemdata.GetRestrictState() == byRestrictState and itemdata.GetTblidx() == itemidx and itemdata.GetCount() + byCount <= byMaxStack:
            return itemdata

    return None

def DeleteAllItems(self) -> None:
    nInfiniteLoop = 0

    while True:  # was: for(auto it = m_map_CharItems.begin(); it != m_map_CharItems.end();)  TODO(snake): figure out what this loop does
        nInfiniteLoop += 1
        if nInfiniteLoop > 1000:
            ERR_LOG(LOG_SYSTEM, "INFINITE LOOP DETECTED")

        item = it.second
        if item.GetPlace() == CONTAINER_TYPE_BAG1 or item.GetPlace() == CONTAINER_TYPE_BAG2 or item.GetPlace() == CONTAINER_TYPE_BAG3 or item.GetPlace() == CONTAINER_TYPE_BAG4 or item.GetPlace() == CONTAINER_TYPE_BAG5:
            item.SetCount(0, False, True)
            it = m_map_CharItems.begin()
        else:
            it += 1


def GetEmptyInventory(self) -> "std.pair<BYTE, BYTE>":
    for byBagPos in range(0, NTL_MAX_BAGSLOT_COUNT):  #loop bags
        pBag = m_arr_ActiveBags[byBagPos]

        if pBag and pBag.IsExpired() == False:  #check if bag exist
            if pBag.GetPlace() == 0 and pBag.GetPos() == byBagPos:
                for bypos in range(0, pBag.GetBagSize()):  #loop pos inside bag
                    bag_check = GetItem(byBagPos + 1, bypos)  #check if item exist on that pos inside bag
                    if bag_check == None and IsInventoryReserved(byBagPos + 1, bypos) == False:
                        return std.make_pair(byBagPos + 1, bypos)  #byBagPos + 1 == free inventory place
            else:
                ERR_LOG(LOG_USER, "ERROR: Player %u has bag in array but place %u/pos %u dont match. byBagPos = %u. pos should be same as byBagPos!!", m_pOwner.GetCharID(), pBag.GetPlace(), pBag.GetPos(), byBagPos)

    return std.make_pair(INVALID_BYTE, INVALID_BYTE)


def CountBags(self) -> "BYTE":
    bags = 0
    for byBagPos in range(0, NTL_MAX_BAGSLOT_COUNT):
        pBag = m_arr_ActiveBags[byBagPos]
        if pBag and pBag.IsExpired() == False:
            if pBag.GetPlace() == 0 and pBag.GetPos() == byBagPos:
                bags += 1
            else:
                ERR_LOG(LOG_USER, "ERROR: Player %u has bag in array but place %u/pos %u dont match. byBagPos = %u. pos should be same as byBagPos!!", m_pOwner.GetCharID(), pBag.GetPlace(), pBag.GetPos(), byBagPos)

    return bags


def CountEmptyInventory(self) -> "BYTE":
    count = 0

    for byBagPos in range(0, NTL_MAX_BAGSLOT_COUNT):  #loop bags
        pBag = m_arr_ActiveBags[byBagPos]

        if pBag and pBag.IsExpired() == False:  #check if bag exist
            if pBag.GetPlace() == 0 and pBag.GetPos() == byBagPos:
                for bypos in range(0, pBag.GetBagSize()):  #loop through the bag to find free pos
                    if GetItem(byBagPos + 1, bypos) == None and IsInventoryReserved(byBagPos + 1, bypos) == False:  #check if item exist on that pos
                        count += 1
            else:
                ERR_LOG(LOG_USER, "ERROR: Player %u has bag in array but place %u/pos %u dont match. byBagPos = %u. pos should be same as byBagPos!!", m_pOwner.GetCharID(), pBag.GetPlace(), pBag.GetPos(), byBagPos)

    return count


def IsBagEmpty(self, byBagPos) -> "bool":
    if byBagPos >= NTL_MAX_BAGSLOT_COUNT:
        return False

    pBag = m_arr_ActiveBags[byBagPos]  #get bag
    if pBag == None or pBag.IsExpired() == True:  #check if bag exist
        False  #bag dont exist, return false.

    if pBag.GetPlace() == 0 and pBag.GetPos() == byBagPos:
        for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
            pItem = it.second
            if pItem.GetPlace() == byBagPos + 1:
                return False
    else:
        ERR_LOG(LOG_USER, "ERROR: Player %u has bag in array but place %u/pos %u dont match. byBagPos = %u. pos should be same as byBagPos!!", m_pOwner.GetCharID(), pBag.GetPlace(), pBag.GetPos(), byBagPos)
        return False

    return True


def HasRequiredItem(self, itemTblidx, byCount, nMaxLoopCount=ITEM_BULK_DELETE_COUNT*/) -> "bool":
    nCount = 0
    nLoop = 0
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        item = it.second

        if item.IsLocked() == False and item.IsTrading() == False and item.GetTblidx() == itemTblidx:  #check if its bag & check if in use
            nCount += item.GetCount()

            if nCount >= byCount:
                return True

            if nLoop += 1 >= nMaxLoopCount:
                break

    return nCount >= byCount


def RemoveRequiredItem(self, itemTblidx, byCount, rbyUpdateCount, rbyDeleteCount, apUpdate, apDelete) -> "bool":
    count = byCount
    it = m_map_CharItems.begin()

    nloopCount = 0

    while it != m_map_CharItems.end():
        nloopCount += 1

        if nloopCount > 5000:
            ERR_LOG(LOG_SYSTEM, "INFINITE LOOP FOUND")

        item = it.second
        if item.IsLocked() == False and item.IsTrading() == False and item.GetTblidx() == itemTblidx:  #check if its bag & check if in use
            if item.GetCount() > count:
                item.SetCount(item.GetCount() - count, False, False)

                apUpdate[rbyUpdateCount].byPlace = item.GetPlace()
                apUpdate[rbyUpdateCount].byPos = item.GetPos()
                apUpdate[rbyUpdateCount].byStack = item.GetCount()
                apUpdate[rbyUpdateCount += 1].nItemID = item.GetItemID()

                count = 0
                break
            else:
                apDelete[rbyDeleteCount].byPlace = item.GetPlace()
                apDelete[rbyDeleteCount].byPos = item.GetPos()
                apDelete[rbyDeleteCount].hItem = item.GetID()
                apDelete[rbyDeleteCount += 1].itemId = item.GetItemID()

                count -= item.GetCount()
                item.SetCount(0, False, False)
                it = m_map_CharItems.begin()  #restart loop because one item removed
        else:
            it += 1

    return count == 0

def GetMissingDragonball(self) -> "TBLIDX":
    existingBallIdx = [ 200001,200002,200003,200004,200005,200006,200007 ]

    vecRandBallIdx: "list" = None

    for i in range(0, NTL_ITEM_MAX_DRAGONBALL):
        pItem = GetItemByIdx(existingBallIdx[i])
        if pItem == None:
            vecRandBallIdx.push_back(existingBallIdx[i])

    if vecRandBallIdx.size() == 0:
        return 200008

    nRand = RandomRange(0, vecRandBallIdx.size() - 1)
    return vecRandBallIdx[nRand]

def IsInventoryReserved(self, byPlace, byPos) -> "bool":
    for d in :pair<BYTE, BYTE>>.iterator it = m_vecReservedInventory.begin(); it != m_vecReservedInventory.end(); it += 1:
        std.pair<BYTE, BYTE> pair = *it

        if pair.first == byPlace and pair.second == byPos:
            return True

    return False

def AddReservedInventory(self, byPlace, byPos) -> None:
    m_vecReservedInventory.push_back(std.make_pair(byPlace, byPos))

def RemoveReservedInventory(self, byPlace, byPos) -> None:
    for d in :pair<BYTE, BYTE>>.iterator it = m_vecReservedInventory.begin(); it != m_vecReservedInventory.end(); it += 1:
        std.pair<BYTE, BYTE> pair = *it

        if pair.first == byPlace and pair.second == byPos:
            m_vecReservedInventory.erase(it)
            break

from NtlPacketGU import *  # noqa: F403 (it is fine)
#--------------------------------------------------------------------------------------//
#		SORT INVENTORY
#--------------------------------------------------------------------------------------//
# tw: byInventoryType 0/1 = bags, 2 = private bank, 3 = guild bank (not supported). Every container is sorted on its own:
# stacks of the same item are merged first, then the items are ordered and packed to the front of the container.
def SortItemLess(pA, pB) -> "bool":
    pTblA = pA.GetTbldat()
    pTblB = pB.GetTbldat()

    if pTblA.byItem_Type != pTblB.byItem_Type:
        return pTblA.byItem_Type < pTblB.byItem_Type

    if pA.GetTblidx() != pB.GetTblidx():
        return pA.GetTblidx() < pB.GetTblidx()

    if pA.GetRank() != pB.GetRank():
        return pA.GetRank() > pB.GetRank()

    if pA.GetGrade() != pB.GetGrade():
        return pA.GetGrade() > pB.GetGrade()

    if pA.GetCount() != pB.GetCount():
        return pA.GetCount() > pB.GetCount()

    return pA.GetPos() < pB.GetPos()

# only identical stacks are merged: same item, rank, restriction and duration
def CanMergeStack(pA, pB) -> "bool":
    if pA.GetTblidx() != pB.GetTblidx() or pA.GetTbldat().byMax_Stack <= 1:
        return False

    if pA.NeedToIdentify() or pB.NeedToIdentify():
        return False

    return pA.GetRank() == pB.GetRank() and pA.GetRestrictState() == pB.GetRestrictState() and
    pA.GetDurationtype() == pB.GetDurationtype() and pA.GetUseEndTime() == pB.GetUseEndTime()

def SortInventory(self, byInventoryType, hNpcHandle) -> None:
    app = g_pApp

    if m_bIsSorting:
        SendSortInventoryRes(GAME_FAIL, byInventoryType)
        return

    vecPlace: "list" = None

    if byInventoryType == 0 or byInventoryType == 1:
        for i in range(0, NTL_MAX_BAGSLOT_COUNT):
            if GetActiveBag(i):
                vecPlace.push_back(CONTAINER_TYPE_BAG1 + i)
    elif byInventoryType == 2:
        if not m_pOwner.IsUsingBank() or not m_pOwner.IsBankLoaded():
            SendSortInventoryRes(GAME_FAIL, byInventoryType)
            return

        # the shared (account) bank page is not sorted
        vecPlace.push_back(CONTAINER_TYPE_BANK1)
        vecPlace.push_back(CONTAINER_TYPE_BANK2)
        vecPlace.push_back(CONTAINER_TYPE_BANK3)
    else:
        SendSortInventoryRes(GAME_FAIL, byInventoryType)
        return

    CNtlPacket pQry(len(sGQ_INVENTORY_SORT_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_INVENTORY_SORT_REQ
    rQry.handle = m_pOwner.GetID()
    rQry.charId = m_pOwner.GetCharID()
    rQry.byInventoryType = byInventoryType
    rQry.byCount = 0

    list vecLock

    for d in :vector<BYTE>.iterator it_Place = vecPlace.begin(); it_Place != vecPlace.end(); it_Place += 1:
        byPlace = *it_Place

        # items waiting to be created there would land on a moved item
        for d in :pair<BYTE, BYTE>>.iterator it_Reserved = m_vecReservedInventory.begin(); it_Reserved != m_vecReservedInventory.end(); it_Reserved += 1:
            if it_Reserved.first == byPlace:
                SendSortInventoryRes(GAME_ITEM_IS_LOCK, byInventoryType)
                return

        dict& rMap = IsBankContainer(byPlace) ? m_map_BankItems : m_map_CharItems

        list vecItem
        for d in :unordered_map<HOBJECT, CItem*>.iterator it = rMap.begin(); it != rMap.end(); it += 1:
            pItem = it.second
            if pItem.GetPlace() != byPlace:
                continue

            if pItem.IsLocked(False) or pItem.IsTrading():
                SendSortInventoryRes(GAME_ITEM_IS_LOCK, byInventoryType)
                return

            vecItem.push_back(pItem)

        if vecItem.empty():
            continue

        std.sort(vecItem.begin(), vecItem.end(), SortItemLess)

        # merge stacks into the first ones, emptied stacks are deleted
        vecCount: "list" = None
        for i in range(0, vecItem.size()):
            vecCount.push_back(vecItem[i].GetCount())

        for i in range(0, vecItem.size()):
            nMaxStack = vecItem[i].GetTbldat().byMax_Stack

            for j in range(i + 1, vecItem.size() and vecCount[i] > 0 and vecCount[i] < nMaxStack):
                if vecCount[j] == 0 or not CanMergeStack(vecItem[i], vecItem[j]):
                    continue

                nMove = min(nMaxStack - vecCount[i], vecCount[j])
                vecCount[i] += nMove
                vecCount[j] -= nMove

        byNewPos = 0
        for i in range(0, vecItem.size()):
            if rQry.byCount >= NTL_MAX_SORT_ITEM:
                SendSortInventoryRes(GAME_FAIL, byInventoryType)
                return

            pItem = vecItem[i]

            rData = rQry.aItem[rQry.byCount += 1]
            rData.itemId = pItem.GetItemID()
            rData.hItem = pItem.GetID()
            rData.byPlace = byPlace
            rData.byOldPos = pItem.GetPos()
            rData.byStack = vecCount[i]
            rData.bDelete = vecCount[i] == 0
            rData.byPos = rData.bDelete ? pItem.GetPos() : byNewPos += 1

            vecLock.push_back(pItem)

    # nothing can move or change until the query server saved the sort
    for d in :vector<CItem*>.iterator it = vecLock.begin(); it != vecLock.end(); it += 1:
        (*it).SetLocked(True)

    m_bIsSorting = True

    pQry.SetPacketLen(len(sGQ_INVENTORY_SORT_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)

def OnSortInventoryRes(self, pRes) -> None:
    m_bIsSorting = False

    CNtlPacket packet(len(sGU_INVENTORY_SORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_INVENTORY_SORT_RES
    res.wResultCode = pRes.wResultCode == GAME_SUCCESS ? GAME_SUCCESS : GAME_FAIL
    res.byInventoryType = pRes.byInventoryType
    res.byContainerCount = 0

    for i in range(0, pRes.byCount):
        rData = pRes.aItem[i]
        bBank = IsBankContainer(rData.byPlace)

        pItem = bBank ? GetBankItem(rData.hItem) : GetItem(rData.hItem)
        if pItem == None:
            continue

        pItem.SetLocked(False)

        if pRes.wResultCode != GAME_SUCCESS:
            continue

        # the container the item belongs to in the client packet
        pContainer = None
        for c in range(0, res.byContainerCount):
            if res.aContainer[c].byPlace == rData.byPlace:
                pContainer = res.aContainer[c]

        if pContainer == None:
            if res.byContainerCount >= NTL_MAX_SORT_CONTAINER:
                continue

            pContainer = res.aContainer[res.byContainerCount += 1]
            pContainer.byPlace = rData.byPlace
            pContainer.byMoveCount = 0
            pContainer.byDelCount = 0

        if rData.bDelete:
            if pContainer.byDelCount < NTL_MAX_BAG_ITEM_SLOT:
                pContainer.delItem[pContainer.byDelCount].hItem = rData.hItem
                pContainer.delItem[pContainer.byDelCount].byPos = rData.byOldPos
                pContainer.byDelCount += 1

            RemoveItem(rData.byPlace, rData.hItem)
            g_pItemManager.DestroyItem(pItem)
            continue

        pItem.SetPos(rData.byPos)
        pItem.SetStackCount(rData.byStack)

        if pContainer.byMoveCount < NTL_MAX_BAG_ITEM_SLOT:
            pContainer.moveItem[pContainer.byMoveCount].hItem = rData.hItem
            pContainer.moveItem[pContainer.byMoveCount].byStack = rData.byStack
            pContainer.moveItem[pContainer.byMoveCount].byPos = rData.byPos
            pContainer.byMoveCount += 1

    packet.SetPacketLen(len(sGU_INVENTORY_SORT_RES))
    m_pOwner.SendPacket(packet)

def SendSortInventoryRes(self, wResultCode, byInventoryType) -> None:
    CNtlPacket packet(len(sGU_INVENTORY_SORT_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_INVENTORY_SORT_RES
    res.wResultCode = wResultCode
    res.byInventoryType = byInventoryType
    res.byContainerCount = 0
    packet.SetPacketLen(len(sGU_INVENTORY_SORT_RES))
    m_pOwner.SendPacket(packet)

def ProcessItemWithDuration(self, dwTickDiff) -> None:
    m_dwDurationUpdateTick = UnsignedSafeDecrease<DWORD>(m_dwDurationUpdateTick, dwTickDiff)

    if m_dwDurationUpdateTick == 0:
        m_dwDurationUpdateTick = 1000
        #	printf("m_mapItemsWithDuration.size() %u \n", (int)m_mapItemsWithDuration.size());
        app = g_pApp
        curTime = app.GetTime()

        for d in :map<HOBJECT, CItem*>.iterator it = m_mapItemsWithDuration.begin(); it != m_mapItemsWithDuration.end();:
            pItem = it.second
            if pItem:
                if pItem.GetUseEndTime() <= curTime:
                    it = m_mapItemsWithDuration.erase(it)

                    pItem.SetUseEndTime(0)
                    pItem.SetLocked(True)

                    #		printf("pItem->GetTbldat()->byDurationType %u \n", pItem->GetTbldat()->byDurationType);
                    if pItem.GetTbldat().byDurationType == eDURATIONTYPE_FLATSUM:
                        CNtlPacket pQry(len(sGQ_ITEM_CHANGE_DURATIONTIME_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_ITEM_CHANGE_DURATIONTIME_REQ
                        rQry.charId = m_pOwner.GetCharID()
                        rQry.handle = m_pOwner.GetID()
                        memcpy(rQry.sItem, pItem.GetItemData(), len(sITEM_DATA))
                        pQry.SetPacketLen(len(sGQ_ITEM_CHANGE_DURATIONTIME_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)
                    else:
                        CNtlPacket pQry(len(sGQ_ITEM_GRADEINIT_BY_COUPON_REQ))
                        rQry = pQry.GetPacketData()
                        rQry.wOpCode = GQ_ITEM_GRADEINIT_BY_COUPON_REQ
                        rQry.handle = m_pOwner.GetID()
                        rQry.charId = m_pOwner.GetCharID()
                        rQry.itemId = pItem.GetItemID()
                        rQry.byItemPlace = pItem.GetPlace()
                        rQry.byItemPos = pItem.GetPos()
                        rQry.byRestrictState = ITEM_RESTRICT_STATE_TYPE_NONE
                        pQry.SetPacketLen(len(sGQ_ITEM_GRADEINIT_BY_COUPON_REQ))
                        app.SendTo(app.GetQueryServerSession(), pQry)

                    continue

            it += 1

def AddItemDuration(self, hHandle, pItem) -> None:
    m_mapItemsWithDuration.insert(

def HasItemInDuration(self, hHandle) -> "bool":
    if m_mapItemsWithDuration.find(hHandle) != m_mapItemsWithDuration.end():
        return True

    return False


def SetItemBrief(self, byPos, pItemData) -> None:
    m_sItemBrief[byPos].byBattleAttribute = pItemData.byBattleAttribute
    m_sItemBrief[byPos].byGrade = pItemData.byGrade
    m_sItemBrief[byPos].tblidx = pItemData.itemNo


def UnsetItemBrief(self, byPos) -> None:
    m_sItemBrief[byPos].tblidx = INVALID_TBLIDX

def CopyItemBrief(self, pBrief) -> None:
    memcpy(pBrief, m_sItemBrief, len(m_sItemBrief))


def OnDecreaseEquipmentDurability(self, pbyDur, rbyApplyCount) -> None:
    for it in range(m_map_CharItems.begin(), m_map_CharItems.end()):
        item = it.second
        if item.GetPlace() == CONTAINER_TYPE_EQUIP and item.GetDurability() > 0:
            itemTbl = item.GetTbldat()
            pbyDur[item.GetPos()] = itemTbl.byDurability

            if item.GetPos() >= EQUIP_SLOT_TYPE_HAND and item.GetPos() <= EQUIP_SLOT_TYPE_SCOUTER:
                if itemTbl.byDurability != INVALID_BYTE:
                    byNewDurability = UnsignedSafeDecrease<BYTE>(item.GetDurability(), 20)
                    item.SetDurability(byNewDurability)

                    rbyApplyCount += 1

                    pbyDur[item.GetPos()] = byNewDurability

def CopyBaseItemAttributesTo(self, avt) -> None:
    for a in range(0, EQUIP_SLOT_TYPE_BOOTS + 1):
        item = GetItem(CONTAINER_TYPE_EQUIP, a)
        if item and item.GetDurability() > 0:
            pItemTbldat = item.GetTbldat()
            if pItemTbldat:
                #Only add offence from hand and not sub weapon
                if item.GetPos() == EQUIP_SLOT_TYPE_HAND:
                    if pItemTbldat.wPhysical_Offence != INVALID_WORD:
                        avt.wPhysicalOffence += Dbo_GetFinalOffence(pItemTbldat.wPhysical_Offence, item.GetGrade())

                    if pItemTbldat.wEnergy_Offence != INVALID_WORD:
                        avt.wEnergyOffence += Dbo_GetFinalOffence(pItemTbldat.wEnergy_Offence, item.GetGrade())

                if pItemTbldat.wAttack_Speed_Rate != INVALID_WORD:
                    avt.wAttackSpeedRate = pItemTbldat.wAttack_Speed_Rate

                if pItemTbldat.wPhysical_Defence != INVALID_WORD:
                    avt.wPhysicalDefence += Dbo_GetFinalDefence(pItemTbldat.wPhysical_Defence, item.GetGrade())

                if pItemTbldat.wEnergy_Defence != INVALID_WORD:
                    avt.wEnergyDefence += Dbo_GetFinalDefence(pItemTbldat.wEnergy_Defence, item.GetGrade())

                if pItemTbldat.fAttack_Range_Bonus != INVALID_FLOAT:
                    avt.fAttackRange += pItemTbldat.fAttack_Range_Bonus

# only equipment has a weight in the item table, broken items are still worn so they count too
def GetEquippedWeight(self) -> "DWORD":
    dwWeight = 0

    for a in range(0, EQUIP_SLOT_TYPE_COUNT):
        item = GetItem(CONTAINER_TYPE_EQUIP, a)
        if item and item.GetTbldat():
            dwWeight += item.GetTbldat().dwWeight

    return dwWeight

def CopyItemAttributesTo(self, pCharAtt) -> None:
    vecSetWeapon: "list" = None  #gloves, sub weapon & necklace
    vecSetArmor: "list" = None

    nSetEarringCount = 0
    setEarringIdx = [None] * NTL_SET_ITEM_SEMI_COUNT  # was sITEM_TBLDAT[NTL_SET_ITEM_SEMI_COUNT]  #semi because we can only have max 2
    memset(setEarringIdx, None, len(setEarringIdx))

    nSetRingCount = 0
    setRingIdx = [None] * NTL_SET_ITEM_SEMI_COUNT  # was sITEM_TBLDAT[NTL_SET_ITEM_SEMI_COUNT]  #semi because we can only have max 2
    memset(setRingIdx, None, len(setRingIdx))

    # set again below if a usable sub weapon is equipped
    m_pOwner.GetCharAtt().SetSubWeaponBattleAttributeOffence(BATTLE_ATTRIBUTE_NONE)

    #	for (auto it = m_map_CharItems.begin(); it != m_map_CharItems.end(); it++)
    for a in range(0, EQUIP_SLOT_TYPE_COUNT):
        item = GetItem(CONTAINER_TYPE_EQUIP, a)
        if item /*item.GetPlace() == CONTAINER_TYPE_EQUIP*/ and item.GetDurability() > 0:
            pinvitemdata = item.GetTbldat()
            if pinvitemdata:
                if item.GetPos() == EQUIP_SLOT_TYPE_HAND:
                    m_pOwner.GetCharAtt().SetBattleAttributeOffence(item.GetBattleAttribute())

                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetWeapon.push_back(pinvitemdata.set_Item_Tblidx)
                elif item.GetPos() == EQUIP_SLOT_TYPE_SUB_WEAPON:
                    m_pOwner.GetCharAtt().SetSubWeaponBattleAttributeOffence(item.GetBattleAttribute())

                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetWeapon.push_back(pinvitemdata.set_Item_Tblidx)
                elif item.GetPos() == EQUIP_SLOT_TYPE_JACKET:
                    m_pOwner.GetCharAtt().SetBattleAttributeDefence(item.GetBattleAttribute())

                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetArmor.push_back(pinvitemdata.set_Item_Tblidx)
                elif item.GetPos() == EQUIP_SLOT_TYPE_PANTS:
                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetArmor.push_back(pinvitemdata.set_Item_Tblidx)
                elif item.GetPos() == EQUIP_SLOT_TYPE_BOOTS:
                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetArmor.push_back(pinvitemdata.set_Item_Tblidx)
                elif item.GetPos() == EQUIP_SLOT_TYPE_NECKLACE:
                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        vecSetWeapon.push_back(pinvitemdata.set_Item_Tblidx)  #neck count as weapon
                elif item.GetPos() == EQUIP_SLOT_TYPE_EARRING_1 or item.GetPos() == EQUIP_SLOT_TYPE_EARRING_2:
                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        setEarringIdx[nSetEarringCount += 1] = pinvitemdata
                elif item.GetPos() == EQUIP_SLOT_TYPE_RING_1 or item.GetPos() == EQUIP_SLOT_TYPE_RING_2:
                    if pinvitemdata.set_Item_Tblidx != INVALID_TBLIDX:
                        setRingIdx[nSetRingCount += 1] = pinvitemdata


                if item.GetPos() >= EQUIP_SLOT_TYPE_COSTUME_SET:  # dogi ball
                    for i in range(6, NTL_MAX_RANDOM_OPTION_IN_ITEM):  # dogi ball effect is on pos 6 and 7
                        if item.GetOptionSet().GetRandomOptionIndex(i) != INVALID_WORD and item.GetOptionSet().GetRandomOptionValue(i) > 0:
                            pItemEnchantTbldat = g_pTableContainer.GetItemEnchantTable().FindData(item.GetOptionSet().GetRandomOptionIndex(i))
                            if pItemEnchantTbldat:
                                effectcode = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pItemEnchantTbldat.seTblidx)
                                if effectcode != INVALID_SYSTEM_EFFECT_CODE:
                                    Dbo_SetRandomOptionValues(pCharAtt, effectcode, item.GetOptionSet().GetRandomOptionValue(i))
                                else:
                                    ERR_LOG(LOG_GENERAL, "error g_pTableContainer->GetSystemEffectTable()->GetEffectCodeWithTblidx(optionTbldat->system_Effect[i]) NOT FOUND \n")
                        else:
                            break

                #defined option
                for i in range(0, NTL_MAX_OPTION_IN_ITEM):
                    if item.GetOptionSet().aOptionTblidx[i] != INVALID_TBLIDX:
                        optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(item.GetOptionSet().aOptionTblidx[i])
                        if optionTbldat:
                            for ii in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                                if optionTbldat.system_Effect[ii] == INVALID_TBLIDX:
                                    break

                                effectcode = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[ii])
                                if effectcode != INVALID_SYSTEM_EFFECT_CODE:
                                    Dbo_SetAvatarAttributeValue(pCharAtt, effectcode, optionTbldat.nValue[ii], optionTbldat.bAppliedInPercent[ii])
                                else:
                                    ERR_LOG(LOG_GENERAL, "error g_pTableContainer->GetSystemEffectTable()->GetEffectCodeWithTblidx(optionTbldat->system_Effect[i]) NOT FOUND \n")
                    else:
                        break

                #random option
                for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
                    if item.GetOptionSet().GetRandomOptionIndex(i) != INVALID_WORD and item.GetOptionSet().GetRandomOptionValue(i) > 0:
                        pItemEnchantTbldat = g_pTableContainer.GetItemEnchantTable().FindData(item.GetOptionSet().GetRandomOptionIndex(i))
                        if pItemEnchantTbldat:
                            effectcode = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pItemEnchantTbldat.seTblidx)
                            if effectcode != INVALID_SYSTEM_EFFECT_CODE:
                                Dbo_SetRandomOptionValues(pCharAtt, effectcode, item.GetOptionSet().GetRandomOptionValue(i))
                            else:
                                ERR_LOG(LOG_GENERAL, "error g_pTableContainer->GetSystemEffectTable()->GetEffectCodeWithTblidx(optionTbldat->system_Effect[i]) NOT FOUND \n")
                    else:
                        break


    #weapon set
    if vecSetWeapon.size() >= NTL_SET_ITEM_SEMI_COUNT:  #only check if we have at least two items
        for i in range(0, NTL_SET_ITEM_SEMI_COUNT):  #only need 2 loops because max count is 3 and there is no reason to check 3x
            setIdx = vecSetWeapon[i]
            nFoundCount = std.count(vecSetWeapon.begin(), vecSetWeapon.end(), setIdx)

            if nFoundCount == NTL_SET_ITEM_SOLO_COUNT and vecSetWeapon.size() == 2:  #if found only 1 and we only have 2 items then we can break loop
                break
            elif nFoundCount == NTL_SET_ITEM_SOLO_COUNT:  #else if size is 3 and we found only 1 then continue.
                continue

            if nFoundCount >= NTL_SET_ITEM_SEMI_COUNT:  #check if 2 or more. Because if we have full set, then the semi set will be calculated too
                pSetItemTbldat = g_pTableContainer.GetSetItemTable().FindData(setIdx)
                optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(pSetItemTbldat.semiSetOption)

                #always only have 1 effect code
                Dbo_SetAvatarAttributeValue(pCharAtt, g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[0]), optionTbldat.nValue[0], optionTbldat.bAppliedInPercent[0])

                break

    #armor set
    if vecSetArmor.size() >= NTL_SET_ITEM_SEMI_COUNT:  #only check if we have at least two items
        bSemi = False
        bFull = False

        for i in range(0, NTL_SET_ITEM_SEMI_COUNT):  #only need 2 loops because max count is 3 and there is no reason to check 3x
            setIdx = vecSetArmor[i]
            nFoundCount = std.count(vecSetArmor.begin(), vecSetArmor.end(), setIdx)

            if nFoundCount == NTL_SET_ITEM_SOLO_COUNT and vecSetArmor.size() == 2:  #if found only 1 and we only have 2 items then we can break loop
                break
            elif nFoundCount == NTL_SET_ITEM_SOLO_COUNT:  #else if size is 3 and we found only 1 then continue.
                continue

            if nFoundCount >= NTL_SET_ITEM_SEMI_COUNT and bSemi == False:  #check if 2 or more. Because if we have full set, then the semi set will be calculated too
                bSemi = True

                pSetItemTbldat = g_pTableContainer.GetSetItemTable().FindData(setIdx)
                optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(pSetItemTbldat.semiSetOption)

                #always only have 1 effect code
                Dbo_SetAvatarAttributeValue(pCharAtt, g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[0]), optionTbldat.nValue[0], optionTbldat.bAppliedInPercent[0])

            if nFoundCount == NTL_SET_ITEM_FULL_COUNT and bFull == False:  #check if found all
                bFull = True

                pSetItemTbldat = g_pTableContainer.GetSetItemTable().FindData(setIdx)
                optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(pSetItemTbldat.fullSetOption)

                #always only have 1 effect code
                Dbo_SetAvatarAttributeValue(pCharAtt, g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[0]), optionTbldat.nValue[0], optionTbldat.bAppliedInPercent[0])

                break  #break loop here if we have full set.

    #earring set
    if nSetEarringCount == NTL_SET_ITEM_SEMI_COUNT:  #check if 2 earring exist with set tblidx
        if setEarringIdx[0] and setEarringIdx[1] and (setEarringIdx[0].tblidx != setEarringIdx[1].tblidx) and (setEarringIdx[0].set_Item_Tblidx == setEarringIdx[1].set_Item_Tblidx):  #check if earring set complete && check if both not the same item
            pSetItemTbldat = g_pTableContainer.GetSetItemTable().FindData(setEarringIdx[0].set_Item_Tblidx)
            if pSetItemTbldat:
                optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(pSetItemTbldat.semiSetOption)
                if optionTbldat:
                    #always only have 1 effect code
                    Dbo_SetAvatarAttributeValue(pCharAtt, g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[0]), optionTbldat.nValue[0], optionTbldat.bAppliedInPercent[0])
                else:
                    ERR_LOG(LOG_GENERAL, "ERROR: Could not find sITEM_OPTION_TBLDAT. Tblidx %u, Item Tblidx %u", pSetItemTbldat.semiSetOption, setEarringIdx[0].tblidx)
            else:
                ERR_LOG(LOG_GENERAL, "ERROR: Could not find sSET_ITEM_TBLDAT. SetTblidx %u, ItemTblidx %u", setEarringIdx[0].set_Item_Tblidx, setEarringIdx[0].tblidx)

    #ring set
    if nSetRingCount == NTL_SET_ITEM_SEMI_COUNT:  #check if 2 ring exist with set tblidx
        if setRingIdx[0] and setRingIdx[1] and (setRingIdx[0].tblidx != setRingIdx[1].tblidx) and (setRingIdx[0].set_Item_Tblidx == setRingIdx[1].set_Item_Tblidx):  #check if earring set complete && check if both not the same item
            pSetItemTbldat = g_pTableContainer.GetSetItemTable().FindData(setRingIdx[0].set_Item_Tblidx)
            if pSetItemTbldat:
                optionTbldat = g_pTableContainer.GetItemOptionTable().FindData(pSetItemTbldat.semiSetOption)
                if optionTbldat:
                    #always only have 1 effect code
                    Dbo_SetAvatarAttributeValue(pCharAtt, g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(optionTbldat.system_Effect[0]), optionTbldat.nValue[0], optionTbldat.bAppliedInPercent[0])
                else:
                    ERR_LOG(LOG_GENERAL, "ERROR: Could not find sITEM_OPTION_TBLDAT. Tblidx %u, Item Tblidx %u", pSetItemTbldat.semiSetOption, setRingIdx[0].tblidx)


            else:
                ERR_LOG(LOG_GENERAL, "ERROR: Could not find sSET_ITEM_TBLDAT. SetTblidx %u, ItemTblidx %u", setRingIdx[0].set_Item_Tblidx, setRingIdx[0].tblidx)

def WearGenderRequiredItem(self, byNewGender) -> "bool":
    for a in range(0, EQUIP_SLOT_TYPE_COUNT):
        item = GetItem(CONTAINER_TYPE_EQUIP, a)
        if item and item.GetPlace() == CONTAINER_TYPE_EQUIP:
            pItemData = item.GetTbldat()
            if pItemData:
                if pItemData.dwNeed_Gender_Bit_Flag > 0 and BIT_FLAG_TEST(MAKE_BIT_FLAG(byNewGender), pItemData.dwNeed_Gender_Bit_Flag) == False:
                    return True

    return False

def InsertBankItem(self, hHandle, item) -> None:
    m_map_BankItems.insert(std.make_pair(hHandle, item))

def GetBankItem(self, hHandle) -> "CItem":
    it = m_map_BankItems.find(hHandle)
    if it != m_map_BankItems.end():
        return it.second

    return None

def FreeGuildBank(self) -> None:
    m_dwGuildZeni = 0

    for it in range(m_map_GuildBankItems.begin(), m_map_GuildBankItems.end()):
        pItem = it.second
        pItem.SetOwner(None)
        g_pItemManager.DestroyItem(pItem)
    m_map_GuildBankItems.clear()
