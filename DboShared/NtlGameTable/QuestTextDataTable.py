# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestTextDataTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/QuestTextDataTable.cpp` (230 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CQuestTextDataTable.m_pwszSheetList[] =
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
        pQuestTextData = sQUEST_TEXT_DATA_TBLDAT
        if None == pQuestTextData:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pQuestTextData
            return None

        m_dwCodePage = dwCodePage
        return pQuestTextData

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pQuestTextData = pvTable
        if False != IsBadReadPtr(pQuestTextData, len(*pQuestTextData)):
            return False

        del pQuestTextData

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


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pQuestTextData = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Text_Index")):
            pQuestTextData.tblidx = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Text")):
            if False == READ_STR( pQuestTextData.wstrText, bstrData):
                return False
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

def FindDataRange(self, tblBegin, tblEnd, vecRangeList) -> None:
    iter = m_mapTableList.begin()
    while True:  # was: for(; iter != m_mapTableList.end(); ++iter)  TODO(snake): figure out what this loop does
        tblIdx = iter.first

        if tblIdx < tblBegin:
            continue

        if tblIdx > tblEnd:
            break

        vecRangeList.push_back( iter.second )

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    while 0 < serializer.GetDataSize():
        pTableData = sQUEST_TEXT_DATA_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        wTextLength = 0
        if serializer.GetDataSize() < len(pTableData.tblidx) + len(wTextLength):
            #- yoshiki : To log system!
            return True
        serializer >> pTableData.tblidx
        serializer >> wTextLength

        #	printf("tblidx: %d, text-size: %d, text-length: %d \n", pTableData->tblidx, wTextLength, (int)(wTextLength * sizeof(WCHAR)));

        if serializer.GetDataSize() < (wTextLength * len(WCHAR)):
            return True

        pwszText = WCHAR[wTextLength + 1]
        if None == pwszText:
            return True
        serializer.Out(pwszText, wTextLength * len(WCHAR))
        pwszText[wTextLength] = NTL_W('\0')

        pTableData.wstrText = pwszText

        del pwszText

        #  [4/26/2008 zeroera] : 설명 : 실패하더라도 Load의 종료여부는 File Loading에서 결정한다
        if False == AddTable(pTableData, bReload, bUpdate):
            del pTableData

    return True

def SaveToBinary(self, serializer) -> "bool":
    serializer.Refresh()

    byMargin = 1
    serializer << byMargin

    iter: "TABLE.iterator" = None
    while True:  # was: for(iter = Begin() ; End() != iter ; iter++)  TODO(snake): figure out what this loop does
        pTableData = (iter.second)

        serializer << pTableData.tblidx
        serializer << ((pTableData.wstrText).size())
        serializer.In((pTableData.wstrText).c_str(), ((pTableData.wstrText).size() * len(WCHAR)))

    return True
