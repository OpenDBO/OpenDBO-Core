# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/EventSystemTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/EventSystemTable.cpp` (232 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from EventSystemTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)



const WCHAR* CEventSystemTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    m_mapEventSystem.clear()

def Init(self) -> None:
    memset(m_abOnOff, False, len(m_abOnOff))
    m_mapEventSystem.clear()

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewHelp = sEVENT_SYSTEM_TBLDAT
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
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "), m_wszXmlFileName, pTbldat.tblidx)
        _ASSERTE(0)
        return False

    if pTbldat.bOnOff == False:
        return True

    m_abOnOff[pTbldat.byType] = True
    m_mapEventSystem.insert(EVENT_SYSTEM_VAL(pTbldat.byType, pTbldat))

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pHelp.tblidx = READ_DWORD(bstrData)


        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        return False

    return True


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sEVENT_SYSTEM_TBLDAT
        if None == pTableData:
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	wprintf(L"CEventSystemTable: Name:%s ", pTableData->wszName);
        #	printf("pTableData->tblidx %u, bOnOff %i, byType %u, tIndex %u, action %u, aIndex %u, byGroup %u\n", pTableData->tblidx, pTableData->bOnOff, pTableData->byType, pTableData->tIndex, pTableData->byAction, pTableData->aIndex, pTableData->byGroup);

        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    if not (False != bLoop): break  # end of do-while

    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin(); End() != iter; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        pTableData.SaveToBinary(serializer)

    return True


def IsOn(self, eEventSystemType) -> "bool":
    return m_abOnOff[eEventSystemType]


def EventBegin(self) -> "EVENT_SYSTEM_MAP.iterator":
    return m_mapEventSystem.begin()


def EventEnd(self) -> "EVENT_SYSTEM_MAP.iterator":
    return m_mapEventSystem.end()


def IsThisEventMob(self, tblidx) -> "bool":
    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin(); End() != iter; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        if pTableData.bOnOff == True and pTableData.tIndex == tblidx:
            return True

    return False
