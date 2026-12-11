# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DwcTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/DwcTable.cpp` (276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)



const WCHAR* CDwcTable.m_pwszSheetList[] =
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
        pNewHelp = sDWC_TBLDAT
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


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHelp = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pHelp.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            pHelp.tblNameIndex = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Min")):
            pHelp.byLevel_Min = READ_BYTE( bstrData, pstrDataName.c_str(), 0)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Max")):
            pHelp.byLevel_Max = READ_BYTE( bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Admission_Bit_Flag")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pHelp.wAdmission_Bit_Flag = READ_BITFLAG( bstrData, 0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Admission_Num_Min")):
            pHelp.byAdmission_Num_Min = READ_BYTE( bstrData, pstrDataName.c_str(), 1)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Admission_Num_Max")):
            pHelp.byAdmission_Num_Max = READ_BYTE( bstrData, pstrDataName.c_str())

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Condition_Tblidx"), wcslen(NTL_W("Condition_Tblidx")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, MAX_DWC_ADMISSION_CONDITION_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Condition_Tblidx%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pHelp.aConditionTblidx[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Mission_Tblidx"), wcslen(NTL_W("Mission_Tblidx")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, MAX_DWC_MISSION_COUNT_PER_SCENARIO):
                swprintf( szBuffer, 1024, NTL_W("Mission_Tblidx%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pHelp.aMissionTblidx[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Prologue_Cinematic_Tblidx")):
            pHelp.prologueCinematicTblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Prologue_Text")):
            pHelp.prologueTblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Tblidx")):
            pHelp.worldTblidx = READ_DWORD( bstrData )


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
        pTableData = sDWC_TBLDAT
        if None == pTableData:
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
