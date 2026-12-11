# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ItemUpgradeRateNewTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ItemUpgradeRateNewTable.cpp` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from ItemUpgradeRateNewTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)


const WCHAR* CItemUpgradeRateNewTable.m_pwszSheetList[] =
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
    memset(m_aUpgradeRateNewTbldat, 0, len(m_aUpgradeRateNewTbldat))

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewHelp = sITEM_UPGRADE_RATE_NEW_TBLDAT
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

    # the client now loads this table too, keep a bad row from writing past the lookup array
    if pTbldat.byItem_Type < _countof(m_aUpgradeRateNewTbldat) and pTbldat.byGrade < NTL_ITEM_MAX_GRADE:
        if False == SetUpgradeRateNewTbldat(pTbldat.byItem_Type, pTbldat.byGrade, pTbldat):
            _ASSERTE(0)
            m_mapTableList.erase(pTbldat.tblidx)
            return False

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


def FindData(self, tblidx) -> "sTBLDAT":
    if 0 == tblidx:
        return None

    iter: "TABLEIT" = None
    iter = m_mapTableList.find(tblidx)
    if End() == iter:
        return None

    return (iter.second)


#-----------------------------------------------------------------------------------
#		Purpose	:	get upgrade rate by item grade and item type
#		Return	:	sITEM_UPGRADE_RATE_NEW_TBLDAT table data
#-----------------------------------------------------------------------------------
def GetUpgradeRateNewTbldat(self, byItem_Type, byGrade) -> "sTBLDAT":
    if byGrade >= NTL_ITEM_MAX_GRADE:
        return None

    if byItem_Type > 1:
        return None

    return m_aUpgradeRateNewTbldat[byItem_Type][byGrade]

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetUpgradeRateNewTbldat(self, byItem_Type, byGrade, pTbldat) -> "bool":

    m_aUpgradeRateNewTbldat[byItem_Type][byGrade] = pTbldat

    return True

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sITEM_UPGRADE_RATE_NEW_TBLDAT
        if None == pTableData:
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break
        #
        # printf("pTableData->tblidx %d |%d %d| %f | %f %f %f | %f | %f | \n", pTableData->tblidx, pTableData->byItem_Type, pTableData->byGrade, pTableData->fAdditional_Ability, pTableData->fHigh_Upgrade_Success_1, pTableData->fHigh_Upgrade_Success_2, pTableData->fHigh_Upgrade_Success_3, pTableData->fUnknown, pTableData->fUnknown2);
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
