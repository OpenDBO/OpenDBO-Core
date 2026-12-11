# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/PortalTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/PortalTable.cpp` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CPortalTable.m_pwszSheetList[] =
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
        pPortal = sPORTAL_TBLDAT
        if None == pPortal:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pPortal
            return None

        m_dwCodePage = dwCodePage
        return pPortal

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pPortal = pvTable
        if False != IsBadReadPtr(pPortal, len(*pPortal)):
            return False

        del pPortal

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
        pPortal = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pPortal.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Point_Name")):
            pPortal.dwPointName = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Point_Name_Text")):
            READ_STRING(bstrData, pPortal.szPointNameText, _countof(pPortal.szPointNameText))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World")):
            pPortal.worldId = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Grade")):
            pPortal.byGrade = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Loc_X")):
            pPortal.vLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Loc_Y")):
            pPortal.vLoc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Loc_Z")):
            pPortal.vLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dir_X")):
            pPortal.vDir.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dir_Z")):
            pPortal.vDir.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Map_X")):
            pPortal.vMap.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Map_Y")):
            pPortal.vMap.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Point_"), wcslen(NTL_W("Point_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_POINT_PORTAL):
                swprintf( szBuffer, 1024, NTL_W("Point_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pPortal.aPoint[ i ] = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break
            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Zeny_"), wcslen(NTL_W("Zeny_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_POINT_PORTAL):
                swprintf( szBuffer, 1024, NTL_W("Zeny_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pPortal.adwPointZenny[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break
            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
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

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sPORTAL_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("pTableData->tblidx %d %d\n", pTableData->tblidx, pTableData->dwUnknown);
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
