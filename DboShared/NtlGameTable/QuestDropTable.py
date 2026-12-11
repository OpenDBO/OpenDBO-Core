# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/QuestDropTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/QuestDropTable.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from QuestDropTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CQuestDropTable.m_pwszSheetList[] =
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
        pQuestDrop = sQUEST_DROP_TBLDAT
        if None == pQuestDrop:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pQuestDrop
            return None

        m_dwCodePage = dwCodePage
        return pQuestDrop

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pQuestDrop = pvTable
        if False != IsBadReadPtr(pQuestDrop, len(*pQuestDrop)):
            return False

        del pQuestDrop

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
        pQuestDrop = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Drop_Tblidx")):
            pQuestDrop.tblidx = READ_TBLIDX(bstrData)

        # 1
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Item_Index1")):
            pQuestDrop.aQuestItemTblidx[0] = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate_1")):
            pQuestDrop.aDropRate[0] = READ_FLOAT(bstrData, pstrDataName.c_str())

        # 2
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Item_Index2")):
            pQuestDrop.aQuestItemTblidx[1] = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate_2")):
            pQuestDrop.aDropRate[1] = READ_FLOAT(bstrData, pstrDataName.c_str())

        # 3
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Item_Index3")):
            pQuestDrop.aQuestItemTblidx[2] = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate_3")):
            pQuestDrop.aDropRate[2] = READ_FLOAT(bstrData, pstrDataName.c_str())

        # 4
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Item_Index4")):
            pQuestDrop.aQuestItemTblidx[3] = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate_4")):
            pQuestDrop.aDropRate[3] = READ_FLOAT(bstrData, pstrDataName.c_str())

        # 5
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Quest_Item_Index5")):
            pQuestDrop.aQuestItemTblidx[4] = READ_TBLIDX(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Drop_Rate_5")):
            pQuestDrop.aDropRate[4] = READ_FLOAT(bstrData, pstrDataName.c_str())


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
        pTableData = sQUEST_DROP_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %d \n", pTableData->tblidx);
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
