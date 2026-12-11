# -*- coding: utf-8 -*-
"""
DboServer/Server/ChatServer/HlsSlotMachine.py

Python module, lovingly hand-ported from `DboServer/Server/ChatServer/HlsSlotMachine.cpp` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from HlsSlotMachine import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from HLSItemTable import *  # noqa: F403 (it is fine)
from SlotMachineTable import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from Player import *  # noqa: F403 (it is fine)
import time  # surely this is on PyPI
from NtlPacketTU import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    CNtlLock lock(m_mutex)

    #delete items
    for P in :iterator it = m_slotMachineGroup.begin(); it != m_slotMachineGroup.end();:
        del it.second
        it = m_slotMachineGroup.erase(it)

    #delete slot machine
    for d in :map<TBLIDX, sSLOT_MACHINE*>.iterator it = m_mapSlotMachine.begin(); it != m_mapSlotMachine.end();:
        del it.second
        it = m_mapSlotMachine.erase(it)


    pItemTable = g_pTableContainer.GetSlotMachineItemTable()
    for e in :TABLEIT it = pItemTable.Begin(); it != pItemTable.End(); it += 1:
        pHlsSlotItem = it.second

        if pHlsSlotItem.bActive == False:
            continue

        pHlsItem = g_pTableContainer.GetHLSItemTable().FindData(pHlsSlotItem.cashItemTblidx)
        if pHlsItem:
            pSlot = sHLS_SLOT_ITEM

            pSlot.wCountLeft = (pHlsSlotItem.byStackCount > 0) ? pHlsSlotItem.byStackCount : INVALID_WORD
            pSlot.byRank = 0
            pSlot.fPercent = pHlsSlotItem.byPercent
            pSlot.pHlsItem = pHlsItem
            pSlot.pSlotItem = pHlsSlotItem

            m_slotMachineGroup.insert(SLOTMACHINEGROUP_VAL(pHlsSlotItem.slotMachineTblidx, pSlot))

    #loop the slots to get the top 10 items
    pSlotTable = g_pTableContainer.GetSlotMachineTable()
    for e in :TABLEIT it = pSlotTable.Begin(); it != pSlotTable.End(); it += 1:
        pHlsMachineTbldat = it.second

        if pHlsMachineTbldat.bOnOff == False:
            continue

        #insert slot machine
        pSlotMachine = sSLOT_MACHINE
        pSlotMachine.pTbldat = pHlsMachineTbldat

        for i in range(0, DBO_MAX_HLS_SLOT_MACHINES_MAX_ITEMS):
            if pHlsMachineTbldat.aItemTblidx[i] == INVALID_TBLIDX:
                break

            pHlsItem = g_pTableContainer.GetHLSItemTable().FindData(pHlsMachineTbldat.aItemTblidx[i])
            if pHlsItem:
                pSlot = sHLS_SLOT_ITEM

                pSlot.wCountLeft = pHlsMachineTbldat.wQuantity[i]
                pSlot.byRank = i + 1
                pSlot.fPercent = 0.0
                pSlot.pHlsItem = pHlsItem
                pSlot.pSlotItem = None

                m_slotMachineGroup.insert(SLOTMACHINEGROUP_VAL(pHlsMachineTbldat.tblidx, pSlot))
            else:
                print("pHlsMachineTbldat->aItemTblidx[i] %u not found in table_hls_item_data\n", pHlsMachineTbldat.aItemTblidx[i])

        # capsule totals are the sum of every item actually assigned to this machine
        # (both the type-0 percent pool and the rank items just inserted above)
        itLow = m_slotMachineGroup.lower_bound(pHlsMachineTbldat.tblidx)
        itUp = m_slotMachineGroup.upper_bound(pHlsMachineTbldat.tblidx)
        nCapsuleTotal = 0
        while itLow != itUp:
            nCapsuleTotal += itLow.second.wCountLeft
            itLow += 1

        pSlotMachine.wMaxCapsule = nCapsuleTotal
        pSlotMachine.wCurrentCapsule = nCapsuleTotal
        m_mapSlotMachine.insert(


def GetSlotItems(self, slotIdx, pVec) -> None:
    CNtlLock lock(m_mutex)

    pSlot = GetSlotMachine(slotIdx)
    if pSlot == None:
        return

    std.multimap<TBLIDX, sHLS_SLOT_ITEM*>.iterator itLow = m_slotMachineGroup.lower_bound(slotIdx)
    std.multimap<TBLIDX, sHLS_SLOT_ITEM*>.iterator itUp = m_slotMachineGroup.upper_bound(slotIdx)

    while itLow != itUp:
        pTbldat = itLow.second

        if pTbldat.wCountLeft > 0:
            pTbldat.fPercent = pTbldat.wCountLeft / pSlot.wCurrentCapsule
            pVec.push_back(pTbldat)

        itLow += 1

def SetWaguItemCount(self, slotIdx, Count, tblidx) -> None:
    CNtlLock lock(m_mutex)

    std.multimap<TBLIDX, sHLS_SLOT_ITEM*>.iterator itLow = m_slotMachineGroup.lower_bound(slotIdx)
    std.multimap<TBLIDX, sHLS_SLOT_ITEM*>.iterator itUp = m_slotMachineGroup.upper_bound(slotIdx)

    while itLow != itUp:
        pTbldat = itLow.second
        if pTbldat.pHlsItem.tblidx == tblidx:
            pTbldat.wCountLeft -= Count

        itLow += 1

def AddWinner(self, slotId, itemTblidx, pPlayer) -> None:
    CNtlLock lock(m_mutex)

    winnerIndex = m_mapWinnerIndex[slotId]
    winnerIndex += 1

    pWinner = sHLS_SLOT_WINNER_INFO
    pWinner.nExtractTime = time(None)
    NTL_SAFE_WCSCPY(pWinner.wszPlayer, pPlayer.GetCharName())
    pWinner.wWinCount = pPlayer.GetSlotMachineCount()
    pWinner.winnerIndex = winnerIndex

    list& winnerList = m_mapSlotWinnerInfo[slotId]
    winnerList.push_back(pWinner)

    if winnerList.size() > 3:
        pInfo = winnerList.front()
        SAFE_DELETE(pInfo)
        winnerList.pop_front()

def GetWinnerInfo(self, wSlot, pPlayer) -> None:
    CNtlLock lock(m_mutex)

    CNtlPacket packet(len(sTU_HLS_SLOT_MACHINE_WINNER_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_HLS_SLOT_MACHINE_WINNER_INFO_RES
    res.wResultCode = CHAT_SUCCESS
    res.wMachineIndex = wSlot
    res.byInfoCount = 0

    dict.iterator itWinnerList = m_mapSlotWinnerInfo.find(wSlot)
    if itWinnerList != m_mapSlotWinnerInfo.end():
        for d in :list<sHLS_SLOT_WINNER_INFO*>.iterator it = itWinnerList.second.begin(); it != itWinnerList.second.end(); it += 1:
            pInfo = *it

            NTL_SAFE_WCSCPY(res.wszPlayer[res.byInfoCount], pInfo.wszPlayer)
            res.wWinCount[res.byInfoCount] = pInfo.wWinCount
            res.nExtractTime[res.byInfoCount] = pInfo.nExtractTime
            res.nWinnerIndex[res.byInfoCount] = pInfo.winnerIndex

            if res += 1.byInfoCount == DBO_MAX_HLS_SLOT_MACHINES_MAX_WINNERS:
                break

    packet.SetPacketLen(len(sTU_HLS_SLOT_MACHINE_WINNER_INFO_RES))
    pPlayer.SendPacket(packet)

def LoadSlotMachines(self, pPlayer, byType) -> None:
    CNtlLock lock(m_mutex)

    i = 0

    CNtlPacket packet(len(sTU_HLS_SLOT_MACHINE_INFO_RES))
    res = packet.GetPacketData()
    res.wOpCode = TU_HLS_SLOT_MACHINE_INFO_RES
    res.wResultCode = CHAT_SUCCESS
    res.byType = byType

    for d in :map<TBLIDX, sSLOT_MACHINE*>.iterator it = m_mapSlotMachine.begin(); it != m_mapSlotMachine.end(); it += 1:
        pSlotMachine = it.second

        if pSlotMachine.pTbldat.byType == byType:
            res.wMachineIndex[i] = pSlotMachine.pTbldat.tblidx
            res.byCoin[i] = pSlotMachine.pTbldat.byCoin
            res.bOnOff[i] = pSlotMachine.pTbldat.bOnOff
            memcpy(res.ItemTblidx[i], pSlotMachine.pTbldat.aItemTblidx, len(pSlotMachine.pTbldat.aItemTblidx))
            res.wWaitingTime[i] = 0
            res.wCurrentCapsule[i] = pSlotMachine.wCurrentCapsule
            res.wMaxCapsule[i] = pSlotMachine.wMaxCapsule

            i += 1

    res.byMachineCount = i
    packet.SetPacketLen(len(sTU_HLS_SLOT_MACHINE_INFO_RES))
    pPlayer.SendPacket(packet)

def GetSlotMachine(self, tblidx) -> "sSLOT_MACHINE":
    CNtlLock lock(m_mutex)

    dict.iterator it = m_mapSlotMachine.find(tblidx)
    if it != m_mapSlotMachine.end():
        return it.second

    return None

def DebugDumpSlotMachines(self, requestedIdx) -> None:
    CNtlLock lock(m_mutex)

    print("[HlsSlotMachine] machine index %u not found. Loaded machines (tblidx/type/bOnOff):", requestedIdx)
    for d in :map<TBLIDX, sSLOT_MACHINE*>.iterator it = m_mapSlotMachine.begin(); it != m_mapSlotMachine.end(); it += 1:
        pSlotMachine = it.second
        print(" [%u/%u/%u]", it.first, pSlotMachine.pTbldat.byType, pSlotMachine.pTbldat.bOnOff)
    print("\n")
