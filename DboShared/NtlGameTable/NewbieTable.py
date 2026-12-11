# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/NewbieTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/NewbieTable.cpp` (513 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#***********************************************************************************
#
#	File		:	NewbieTable.cpp
#
#	Begin		:	2006-03-27
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo  Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CNewbieTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None
def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    .ZeroMemory(m_aNewbieTbldat, len(m_aNewbieTbldat))

def Init(self) -> None:
    ZeroMemory(m_aNewbieTbldat, len(m_aNewbieTbldat) )

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewSpawn = sNEWBIE_TBLDAT
        if None == pNewSpawn:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewSpawn
            return None

        m_dwCodePage = dwCodePage
        return pNewSpawn

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewbie = pvTable
        if False != IsBadReadPtr(pNewbie, len(*pNewbie)):
            return False

        del pNewbie

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pNewbie = pvTable

    if CNtlVector.ZERO == pNewbie.vSpawn_Dir:
        pNewbie.vSpawn_Dir = CNtlVector.UNIT_X
    else:
        if False == (pNewbie.vSpawn_Dir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if CNtlVector.ZERO == pNewbie.vBind_Dir:
        pNewbie.vBind_Dir = CNtlVector.UNIT_X
    else:
        if False == (pNewbie.vBind_Dir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pNewbie.tblidx, pNewbie)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pNewbie.tblidx )
        _ASSERTE( 0 )
        return False

    #  [6/7/2006 john] : 추가 : race, class 에 따른 tbldat 저장
    if False == SetNewbieTbldat( pNewbie.byRace, pNewbie.byClass, pNewbie ):
        _ASSERTE( 0 )
        m_mapTableList.erase(pNewbie.tblidx)
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewbie = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pNewbie.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Race")):
            pNewbie.byRace = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Class")):
            pNewbie.byClass = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Id")):
            pNewbie.world_Id = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tutorial_World_Tblidx")):
            pNewbie.tutorialWorld = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Loc_X")):
            pNewbie.vSpawn_Loc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Loc_Y")):
            pNewbie.vSpawn_Loc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Loc_Z")):
            pNewbie.vSpawn_Loc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Dir_X")):
            pNewbie.vSpawn_Dir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spawn_Dir_Z")):
            pNewbie.vSpawn_Dir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bind_Loc_X")):
            pNewbie.vBind_Loc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bind_Loc_Y")):
            pNewbie.vBind_Loc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bind_Loc_Z")):
            pNewbie.vBind_Loc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bind_Dir_X")):
            pNewbie.vBind_Dir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Bind_Dir_Z")):
            pNewbie.vBind_Dir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Item_Tblidx_"), wcslen(NTL_W("Item_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Item_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.aitem_Tblidx[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Position_"), wcslen(NTL_W("Position_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Position_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.abyPos[ i ] = READ_BYTE( bstrData, pstrDataName.c_str(), EQUIP_SLOT_TYPE_UNKNOWN )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Stack_Quantity_"), wcslen(NTL_W("Stack_Quantity_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_ITEM):
                swprintf( szBuffer, 1024, NTL_W("Stack_Quantity_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.abyStack_Quantity[ i ] = READ_BYTE( bstrData, pstrDataName.c_str(), 1 )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Skill_Tblidx_"), wcslen(NTL_W("Skill_Tblidx_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_SKILL):
                swprintf( szBuffer, 1024, NTL_W("Skill_Tblidx_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.aSkillTblidx[ i ] = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Quick_Tblidx"), wcslen(NTL_W("Quick_Tblidx")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_QUICKSLOT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Quick_Tblidx%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.asQuickData[ i ].tbilidx = READ_DWORD( bstrData )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Quick_Type"), wcslen(NTL_W("Quick_Type")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_QUICKSLOT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Quick_Type%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.asQuickData[ i ].byType = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("Quick_Position"), wcslen(NTL_W("Quick_Position")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, NTL_MAX_NEWBIE_QUICKSLOT_COUNT):
                swprintf( szBuffer, 1024, NTL_W("Quick_Position%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pNewbie.asQuickData[ i ].byQuickSlot = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break

            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Map_Name_Tblidx")):
            pNewbie.mapNameTblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("QItem_Tblidx_1")):
            pNewbie.qItemTblidx1 = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("QPosition_1")):
            pNewbie.byQPosition1 = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("QStack_Quantity_1")):
            pNewbie.byQStackQuantity1 = READ_BYTE( bstrData , pstrDataName.c_str() )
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
#		Purpose	:
#		Return	:	return tbl data using race and class
#-----------------------------------------------------------------------------------
def GetNewbieTbldat(self, byRace, byClass) -> "sTBLDAT":
    return m_aNewbieTbldat[byRace][byClass]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetNewbieTbldat(self, byRace, byClass, pTbldat) -> "bool":
    if byRace > RACE_LAST:
        return False

    if byClass > PC_CLASS_LAST:
        return False

    # already registered?
    if None != m_aNewbieTbldat[byRace][byClass]:
        return False

    m_aNewbieTbldat[byRace][byClass] = pTbldat

    return True

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sNEWBIE_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #	printf("NEWBIE TABLE: pTableData->tblidx %d %d\n", pTableData->tblidx, pTableData->wUnknown);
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
