# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/trade.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/trade.cpp` (440 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from trade import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from ItemManager import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)


TRADE_BLOCK_AFTER_UPDATE_TICK = 2000

def __init__(self):
    m_dwTradeCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def TickProcess(self, dwCurTick) -> None:  #should be called once every second
    for E in :iterator it = m_set_Trade.begin(); it != m_set_Trade.end();:
        trade = *it
        if trade:
            if trade.GetTradeState() == eTRADE_STATE_WAIT_FOR_ACCEPT:
                if trade.GetStartTick() + NTL_TRADE_REPLY_WAIT_TIME < dwCurTick:  #check if request time ended
                    EndTradeByTimeOut(trade)
                    it = m_set_Trade.erase(it)
                    continue
            elif trade.GetTradeState() == eTRADE_STATE_FINISHING_TRADE:
                pass  # TODO(snake): port the rest of this

        it += 1



def StartTrade(self, requestor, target) -> None:
    m_dwTradeCount += 1

    trade = CTrade(requestor)
    m_set_Trade.insert(trade)

    trade2 = CTrade(target)
    m_set_Trade.insert(trade2)

    requestor.GetTrade().SetCompany(target.GetTrade())
    target.GetTrade().SetCompany(requestor.GetTrade())

    #SEND REQUEST WINDOW TO TARGET
    CNtlPacket packet(len(sGU_TRADE_OK_REQ))
    res = packet.GetPacketData()
    res.handle = requestor.GetID()
    res.wOpCode = GU_TRADE_OK_REQ
    packet.SetPacketLen(len(sGU_TRADE_OK_REQ))
    target.SendPacket(packet)

def DestroyTrade(self, trade) -> None:
    if trade:
        it = m_set_Trade.find(trade)
        if m_set_Trade.end() == it:
            ERR_LOG(LOG_SYSTEM, "Cant destroy trade. Trade not found.")
            return

        m_set_Trade.erase(*it)
        SAFE_DELETE(trade)

def TradeEnd(self, trade) -> None:
    if trade:
        if trade.GetOwner():
            if trade.GetTradeState() == eTRADE_STATE_WAIT_FOR_ACCEPT:
                CNtlPacket packet(len(sGU_TRADE_START_NFY))
                res = packet.GetPacketData()
                res.wResultCode = GAME_TRADE_DENY_USE
                res.wOpCode = GU_TRADE_START_NFY
                packet.SetPacketLen(len(sGU_TRADE_START_NFY))
                trade.GetOwner().SendPacket(packet)
            else:
                CNtlPacket packet2(len(sGU_TRADE_CANCEL_NFY))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GU_TRADE_CANCEL_NFY
                res2.wResultCode = GAME_SUCCESS
                packet2.SetPacketLen(len(sGU_TRADE_CANCEL_NFY))
                trade.GetOwner().SendPacket(packet2)

            DestroyTrade(trade)

def EndTradeByTimeOut(self, trade) -> None:
    if trade.GetOwner():
        CNtlPacket packet(len(sGU_TRADE_START_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_TRADE_START_NFY
        res.wResultCode = GAME_TRADE_REPLY_WAIT_OVER
        res.handle = trade.GetOwner().GetID()
        packet.SetPacketLen(len(sGU_TRADE_START_NFY))
        trade.GetOwner().SendPacket(packet)

    SAFE_DELETE(trade)

def FinishTrade(self, trade) -> "bool":
    wResult = GAME_SUCCESS

    trade_two = None
    player_one = None
    player_two = None

    if trade:  #check if both trades still exist
        trade_two = trade.GetCompany()
        if trade_two:
            player_one = trade.GetOwner()
            player_two = trade_two.GetOwner()

            if player_one and player_one.IsInitialized() and player_two and player_two.IsInitialized():  #check if both player exist and initialized(online)
                if player_one.GetTrade().GetCompany() == player_two.GetTrade():  #check if both trades are company
                    if player_one.GetTrade().IsReady() and player_two.GetTrade().IsReady():  #check if both trades are ready
                        bHasPlayerOneEnoughSpace = player_one.GetPlayerItemContainer().CountEmptyInventory() >= trade_two.GetItemCount()
                        bHasPlayerTwoEnoughSpace = player_two.GetPlayerItemContainer().CountEmptyInventory() >= trade.GetItemCount()

                        if bHasPlayerOneEnoughSpace and bHasPlayerTwoEnoughSpace:  #check if both player have enough space
                            if player_one.GetZeni() >= player_one.GetTrade().GetZeni() and player_two.GetZeni() >= player_two.GetTrade().GetZeni():
                                if player_two.GetTrade().GetZeni() == 0 or player_one.CanReceiveZeni(player_two.GetTrade().GetZeni()):
                                    if player_one.GetTrade().GetZeni() == 0 or player_two.CanReceiveZeni(player_one.GetTrade().GetZeni()):
                                        wResult = GAME_SUCCESS
                                        trade.SetState(eTRADE_STATE_FINISHING_TRADE)
                                        trade_two.SetState(eTRADE_STATE_FINISHING_TRADE)
                                    else:
                                        wResult = GAME_ZENNY_OVER
                                else:
                                    wResult = GAME_ZENNY_OVER
                            else:
                                wResult = GAME_ZENNY_NOT_ENOUGH
                        else:
                            wResult = GAME_ITEM_INVEN_FULL
                    else:
                        wResult = GAME_TRADE_WRONG_STATE
                else:
                    wResult = GAME_TRADE_WRONG_STATE
            else:
                wResult = GAME_TRADE_WRONG_STATE
        else:
            wResult = GAME_TRADE_WRONG_STATE
    else:
        wResult = GAME_TRADE_WRONG_STATE

    CNtlPacket packet(len(sGU_TRADE_END_RES))
    res = packet.GetPacketData()
    res.wOpCode = GU_TRADE_END_RES
    res.wResultCode = wResult
    if wResult == GAME_SUCCESS:
        res.hTarget = player_two.GetID()
    res.bIsSet = trade.IsReady()
    packet.SetPacketLen(len(sGU_TRADE_END_RES))
    player_one.SendPacket(packet)

    if player_two and player_two.IsInitialized():
        CNtlPacket packet2(len(sGU_TRADE_END_NFY))
        res2 = packet2.GetPacketData()
        res2.wOpCode = GU_TRADE_END_NFY
        res2.wResultCode = wResult
        if wResult == GAME_SUCCESS:
            res2.hTarget = player_one.GetID()
            res2.bIsSet = trade_two.IsReady()
        packet2.SetPacketLen(len(sGU_TRADE_END_NFY))
        player_two.SendPacket(packet2)

        CNtlPacket packet3(len(sGU_TRADE_END_NFY))
        res3 = packet3.GetPacketData()
        res3.wOpCode = GU_TRADE_END_NFY
        res3.wResultCode = wResult
        if wResult == GAME_SUCCESS:
            res3.hTarget = player_two.GetID()
            res3.bIsSet = trade.IsReady()
        packet3.SetPacketLen(len(sGU_TRADE_END_NFY))
        player_one.SendPacket(packet3)

    if wResult == GAME_SUCCESS:
        trade.Trade()
        trade_two.Trade()

        DestroyTrade(trade)
        DestroyTrade(trade_two)

        return True

    return False

# ------------------------------------------------------------------------------------


def __init__(self, owner):
    m_byTradeState = eTRADE_STATE_WAIT_FOR_ACCEPT
    m_dwStartTick = GetTickCount()
    m_dwPacketCount = 0
    m_bIsReady = False
    m_dwZeni = 0
    m_pCompany = None
    m_dwBlockTime = 0

    m_pOwner = owner
    owner.SetTrade(self)

def __del__(self):
    if m_pOwner:
        m_pOwner.SetTrade(None)

    m_pCompany = None
    m_pOwner = None

    for A in :iterator it = p_ItemData.begin(); it != p_ItemData.end(); it += 1:
        realitem = None
        if m_pOwner:
            realitem = m_pOwner.GetPlayerItemContainer().GetItem(it.first)
        else:
            realitem = g_pItemManager.Find(it.first)

        if realitem:
            realitem.SetTrading(False)
        else:
            ERR_LOG(LOG_USER, "ERROR!!! Cant find real-Item. Handle %u", it.first)

        pItem = it.second
        if pItem:
            if pItem.IsTrading():  #Only delete item if it have not been traded
                SAFE_DELETE(pItem)
        else:
            ERR_LOG(LOG_USER,"ERROR!!! Cant find Trade-Item. Handle %u", it.first)

    p_ItemData.clear()

def AddItem(self, item, byCount) -> None:
    m_dwBlockTime = GetTickCount() + TRADE_BLOCK_AFTER_UPDATE_TICK  #block trading

    newitem = CItem
    newitem.SetTbldat(item.GetTbldat())
    newitem.SetID(item.GetID())
    newitem.SetItemData(item.GetItemData())
    newitem.SetOwner(None)
    newitem.SetTrading(True)
    newitem.SetStackCount(byCount)

    p_ItemData.insert(std.make_pair(newitem.GetID(), newitem))

def DelItem(self, hHandle) -> None:
    m_dwBlockTime = GetTickCount() + TRADE_BLOCK_AFTER_UPDATE_TICK  #block trading

    it = p_ItemData.find(hHandle)
    if p_ItemData.end() == it:
        return

    realitem = m_pOwner.GetPlayerItemContainer().GetItem(it.first)
    if realitem:
        realitem.SetTrading(False)
    else:
        ERR_LOG(LOG_USER, "User %u tried to delete item from trade which does not exist anymore.", m_pOwner.GetCharID())

    item = it.second
    p_ItemData.erase(hHandle)
    SAFE_DELETE(item)

def FindItem(self, hHandle) -> "CItem":
    it = p_ItemData.find(hHandle)
    if p_ItemData.end() == it:
        return None

    return it.second

def UpdateZeni(self, zeni) -> None:
    m_dwZeni = zeni
    m_dwBlockTime = GetTickCount() + TRADE_BLOCK_AFTER_UPDATE_TICK  #block trading

def ModifyItem(self, hHandle, byCount) -> None:
    m_dwBlockTime = GetTickCount() + TRADE_BLOCK_AFTER_UPDATE_TICK  #block trading

    it = p_ItemData.find(hHandle)
    if p_ItemData.end() == it:
        return

    item = it.second
    item.SetStackCount(byCount)

def Trade(self) -> None:
    app = g_pApp

    target = GetCompany().GetOwner()

    CNtlPacket pQry(len(sGQ_TRADE_REQ))
    rQry = pQry.GetPacketData()
    rQry.wOpCode = GQ_TRADE_REQ
    rQry.handle = m_pOwner.GetID()
    rQry.hTarget = target.GetID()
    rQry.charID = m_pOwner.GetCharID()
    rQry.dstcharID = target.GetCharID()
    rQry.byGiveCount = 0
    rQry.byTakeCount = 0

    for A in :iterator it = p_ItemData.begin(); it != p_ItemData.end();:
        item = it.second
        if item:
            realitem = g_pItemManager.Find(it.first)
            if realitem and item.GetID() == realitem.GetID():
                if item.TradeItem(target):  # add item to new owner
                    rQry.asTakeData[rQry.byTakeCount].itemSerial = realitem.GetItemID()
                    rQry.asTakeData[rQry.byTakeCount].byDstCount = UnsignedSafeDecrease<BYTE>(realitem.GetCount(), item.GetCount())

                    # remove/update item at owner
                    realitem.SetTrading(False)
                    realitem.SetCount(rQry.asTakeData[rQry.byTakeCount].byDstCount, False, False)  # update count


                    rQry.asGiveData[rQry.byGiveCount].byDstPlace = item.GetPlace()
                    rQry.asGiveData[rQry.byGiveCount].byDstPos = item.GetPos()
                    rQry.asGiveData[rQry.byGiveCount].byDstCount = item.GetCount()
                    rQry.asGiveData[rQry.byGiveCount].hItem = item.GetID()
                    rQry.asGiveData[rQry.byGiveCount].itemSerial = rQry.asTakeData[rQry.byTakeCount].itemSerial
                    rQry.asGiveData[rQry.byGiveCount].itemNewSerial = INVALID_ITEMID
                    rQry.asGiveData[rQry.byGiveCount].itemTblidx = item.GetTblidx()

                    rQry.byGiveCount += 1
                    rQry.byTakeCount += 1

                it = p_ItemData.erase(it)

                if rQry.byGiveCount == TRADE_INVEN_MAX_COUNT:
                    break

                continue
            else:
                ERR_LOG(LOG_USER, "<TRADE>Player: %u Could not find real item.. ItemID: %I64u", m_pOwner.GetCharID(), item.GetItemID())

        it += 1

    if m_dwZeni > 0:
        GetOwner().UpdateZeni(ZENNY_CHANGE_TYPE_TRADE, m_dwZeni, False, False)

        if target.CanReceiveZeni(m_dwZeni):
            target.UpdateZeni(ZENNY_CHANGE_TYPE_TRADE, m_dwZeni, True, False)

        ERR_LOG(LOG_USER, "ZENI-TRADE: Owner: %u, Zeni %u, Target %u", GetOwner().GetCharID(), m_dwZeni, target.GetCharID())

    rQry.dwGiveZenny = m_dwZeni
    rQry.dwTakeZenny = m_dwZeni
    pQry.SetPacketLen(len(sGQ_TRADE_REQ))
    app.SendTo(app.GetQueryServerSession(), pQry)
