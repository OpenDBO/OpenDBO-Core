# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemGroupListTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ItemGroupListTable.cpp` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ItemGroupListTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)


const WCHAR* CItemGroupListTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    pass  # TODO(snake): port the rest of this

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewHelp = sITEM_GROUP_LIST_TBLDAT
        if None == pNewHelp:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewHelp
            return None

        m_dwCodePage = dwCodePage
        return pNewHelp

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable
        if False != IsBadReadPtr(pHelp, len(*pHelp)):
            return False

        del pHelp

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    if pTbldat.mob_Index != INVALID_TBLIDX and pTbldat.mob_Index > 0:
        AddItemGroupListByMobTblidx(pTbldat.mob_Index, pTbldat)
    elif pTbldat.dwWorld_Rule_Type != INVALID_DWORD and pTbldat.dwWorld_Rule_Type > 0:
        AddItemGroupListByWorldRuleType(pTbldat.dwWorld_Rule_Type, pTbldat.byLevel, pTbldat)

    if pTbldat.dwMob_Type != INVALID_DWORD and pTbldat.dwMob_Type > 0:
        AddItemGroupListByMobType(pTbldat.dwMob_Type, pTbldat.byLevel, pTbldat)

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pHelp.tblidx = READ_DWORD( bstrData )


        else:

            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True

def AddItemGroupListByWorldRuleType(self, dwWorldRuleType, byMaxLevel, ItemGroupList) -> None:
    for byWorldRuleType in range(0, GAMERULE_TYPE_COUNT):
        if byWorldRuleType >= dwWorldRuleType:
            break

        if (dwWorldRuleType & (1 << byWorldRuleType)) != 0:
            m_mmapItemGroupByWorldRuleType[byWorldRuleType].insert(itemWorldRuleGroup.value_type(byMaxLevel, ItemGroupList))

def AddItemGroupListByMobType(self, dwMobType, byMaxLevel, ItemGroupList) -> None:
    for k in range(0, MOB_TYPE_COUNT):
        if (dwMobType & ( 1 << k)) != 0:
            m_mmapItemGroupByMobType[k].insert(itemMobTypeGroup.value_type(byMaxLevel, ItemGroupList))

def AddItemGroupListByMobTblidx(self, mobTblidx, ItemGroupList) -> None:
    m_mmapItemGroupByMobTblidx.insert(itemMobTblidxGroup.value_type(mobTblidx, ItemGroupList))


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)

def AccumulateItemGroupListByWorldRuleType(self, byMobLevel, byWorldRuleType, byMaxItemLevel, rdequeItemGroupList) -> None:
    if byWorldRuleType >= GAMERULE_TYPE_COUNT:
        return

    list tempDeque
    byTryLevelMin = 0
    if byMobLevel >= 5:
        byTryLevelMin = byMobLevel - 5

    lower = m_mmapItemGroupByWorldRuleType[byWorldRuleType].lower_bound(byTryLevelMin)

    while True:  # was: for(; lower != m_mmapItemGroupByWorldRuleType[byWorldRuleType].end(); lower++)  TODO(snake): figure out what this loop does
        tbldat = lower.second

        if tbldat.byLevel > byMaxItemLevel or tbldat.byLevel - byTryLevelMin > 10:
            break

        tempDeque.push_back(tbldat)

    if tempDeque.size() > 0:
        rdequeItemGroupList.push_back(tempDeque[RandomRange(0, (tempDeque.size() - 1))])

def AccumulateItemGroupListByMobType(self, byMobLevel, byMobType, byMaxItemLevel, rdequeItemGroupList) -> None:
    if byMobType >= MOB_TYPE_COUNT:
        return

    byTryLevelMin = 0
    if byMobLevel >= 5:
        byTryLevelMin = byMobLevel - 5

    list tempDeque
    lower = m_mmapItemGroupByMobType[byMobType].lower_bound(byTryLevelMin)

    while True:  # was: for(; lower != m_mmapItemGroupByMobType[byMobType].end(); lower++)  TODO(snake): figure out what this loop does
        tbldat = lower.second

        if tbldat.byLevel > byMaxItemLevel or tbldat.byLevel - byTryLevelMin > 10:
            break

        tempDeque.push_back(tbldat)

    if tempDeque.size() > 0:
        rdequeItemGroupList.push_back(tempDeque[RandomRange(0, (tempDeque.size() - 1))])


def AccumulateItemGroupListByMobTblidx(self, byMobLevel, mobTblidx, rdequeItemGroupList) -> None:
    byTryLevelMin = 0, byTryLevelMax = 0

    if byMobLevel >= 5:
        if byMobLevel <= 250:
            byTryLevelMin = byMobLevel - 5
            byTryLevelMax = byMobLevel + 5
        else:
            byTryLevelMin = byMobLevel - 5
            byTryLevelMax = INVALID_BYTE
    else:
        byTryLevelMin = 0
        byTryLevelMax = byMobLevel + 5


    iterLowerBound = m_mmapItemGroupByMobTblidx.lower_bound(mobTblidx)
    iterUpperBound = m_mmapItemGroupByMobTblidx.upper_bound(mobTblidx)

    for p in :iterator iter = iterLowerBound; iter != iterUpperBound; iter += 1:
        pItemGroupListTableData = iter.second
        bIsTableDataCandidate = False

        if pItemGroupListTableData.byLevel == INVALID_BYTE:
            bIsTableDataCandidate = True
        elif byTryLevelMin <= pItemGroupListTableData.byLevel and byTryLevelMax >= pItemGroupListTableData.byLevel:
            bIsTableDataCandidate = True

        if bIsTableDataCandidate:
            rdequeItemGroupList.push_back(pItemGroupListTableData)


def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sITEM_GROUP_LIST_TBLDAT
        if None == pTableData:
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("CItemGroupListTable: pTableData->tblidx %d \n", pTableData->tblidx);
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    if not (False != bLoop): break  # end of do-while

    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True
