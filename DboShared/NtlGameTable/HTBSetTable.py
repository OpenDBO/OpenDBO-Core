# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/HTBSetTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/HTBSetTable.cpp` (309 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from HTBSetTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CHTBSetTable.m_pwszSheetList[] =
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
        pNewHTBSet = sHTB_SET_TBLDAT
        if None == pNewHTBSet:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewHTBSet
            return None

        m_dwCodePage = dwCodePage
        return pNewHTBSet

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHTBSet = pvTable
        if False != IsBadReadPtr(pHTBSet, len(*pHTBSet)):
            return False

        del pHTBSet

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == pTbldat.bValidity_Able:
        return False

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pHTBSet = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pHTBSet.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name_Text")):
            READ_STRINGW(bstrData, pHTBSet.wszNameText, _countof(pHTBSet.wszNameText))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            pHTBSet.bValidity_Able = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("PC_Class_Bit_Flag")):
            pHTBSet.dwPC_Class_Bit_Flag = READ_BITFLAG( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Slot_Index")):
            pHTBSet.bySlot_Index = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Skill_Grade")):
            pHTBSet.bySkill_Grade = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("HTB_Skill_Name")):
            pHTBSet.HTB_Skill_Name = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Icon_Name")):
            READ_STRING(bstrData, pHTBSet.szIcon_Name, _countof(pHTBSet.szIcon_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Need_EP")):
            pHTBSet.wNeed_EP = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_Train_Level")):
            pHTBSet.byRequire_Train_Level = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_Zenny")):
            pHTBSet.dwRequire_Zenny = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Next_Skill_Train_Exp")):
            pHTBSet.wNext_Skill_Train_Exp = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Cool_Time")):
            pHTBSet.wCool_Time = READ_WORD( bstrData, pstrDataName.c_str() )
            pHTBSet.dwCoolTimeInMilliSecs = pHTBSet.wCool_Time * 1000
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pHTBSet.Note = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Set_Count")):
            pHTBSet.bySetCount = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Stop_Point")):
            pHTBSet.byStop_Point = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("HTB_Type_"), wcslen(NTL_W("HTB_Type_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
                swprintf( szBuffer, 1024, NTL_W("HTB_Type_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pHTBSet.aHTBAction[ i ].bySkillType = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Skill_Tblidx_"), wcslen(NTL_W("Skill_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
                swprintf( szBuffer, 1024, NTL_W("Skill_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pHTBSet.aHTBAction[ i ].skillTblidx = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False

        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Require_SP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pHTBSet.wRequireSP = READ_WORD(bstrData, pstrDataName.c_str())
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
        pTableData = sHTB_SET_TBLDAT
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
