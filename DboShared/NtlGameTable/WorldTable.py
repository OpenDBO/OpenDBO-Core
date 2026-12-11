# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/WorldTable.cpp` (580 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	WorldTable.cpp
#
#	Begin		:	2006-03-09
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CWorldTable.m_pwszSheetList[] =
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
        pNewWorld = sWORLD_TBLDAT
        if None == pNewWorld:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewWorld
            return None

        m_dwCodePage = dwCodePage
        return pNewWorld

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pWorld = pvTable
        if False != IsBadReadPtr(pWorld, len(*pWorld)):
            return False

        del pWorld

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if CNtlVector.ZERO == pTbldat.vDefaultDir:
        pTbldat.vDefaultDir = CNtlVector.UNIT_X
    else:
        if False == (pTbldat.vDefaultDir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if CNtlVector.ZERO == pTbldat.vStart1Dir:
        pTbldat.vStart1Dir = CNtlVector.UNIT_X
    else:
        if False == (pTbldat.vStart1Dir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if CNtlVector.ZERO == pTbldat.vStart2Dir:
        pTbldat.vStart2Dir = CNtlVector.UNIT_X
    else:
        if False == (pTbldat.vStart2Dir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if CNtlVector.ZERO == pTbldat.outWorldDir:
        pTbldat.outWorldDir = CNtlVector.UNIT_X
    else:
        if False == (pTbldat.outWorldDir).SafeNormalize():
            _ASSERTE( 0 )
            return False

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pWorld = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRING(bstrData, pWorld.szName, _countof(pWorld.szName))
            READ_STRINGW(bstrData, pWorld.wszName, _countof(pWorld.wszName))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dynamic_Able")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.bDynamic = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dynamic_Create_Count")):
            pWorld.nCreateCount = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_Door_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.byDoorType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Mob_Spawn_Table_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW(bstrData, pWorld.wszMobSpawn_Table_Name, _countof(pWorld.wszMobSpawn_Table_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("NPC_Spawn_Table_Name")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW(bstrData, pWorld.wszNpcSpawn_Table_Name, _countof(pWorld.wszNpcSpawn_Table_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Object_Spawn_Table_Name")):
            READ_STRINGW(bstrData, pWorld.wszObjSpawn_Table_Name, _countof(pWorld.wszObjSpawn_Table_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_Start_Loc_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vStart.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_Start_Loc_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vStart.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_End_Loc_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vEnd.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_End_Loc_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vEnd.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Battle_Start_X")):
            pWorld.vBattleStartLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Battle_Start_Z")):
            pWorld.vBattleStartLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Battle_End_X")):
            pWorld.vBattleEndLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Battle_End_Z")):
            pWorld.vBattleEndLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutSide_Battle_Start_X")):
            pWorld.vOutSideBattleStartLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutSide_Battle_Start_Z")):
            pWorld.vOutSideBattleStartLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutSide_Battle_End_X")):
            pWorld.vOutSideBattleEndLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutSide_Battle_End_Z")):
            pWorld.vOutSideBattleEndLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spectator_Start_X")):
            pWorld.vSpectatorStartLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spectator_Start_Z")):
            pWorld.vSpectatorStartLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spectator_End_X")):
            pWorld.vSpectatorEndLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Spectator_End_Z")):
            pWorld.vSpectatorEndLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Loc_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Loc_Y")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultLoc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Loc_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Dir_X")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultDir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Dri_Y")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultDir.y = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Default_Dir_Z")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.vDefaultDir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start1_Point_Loc_X")):
            pWorld.vStart1Loc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start1_Point_Loc_Y")):
            pWorld.vStart1Loc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start1_Point_Loc_Z")):
            pWorld.vStart1Loc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start1_Point_Dir_X")):
            pWorld.vStart1Dir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start1_Point_Dir_Z")):
            pWorld.vStart1Dir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start2_Point_Loc_X")):
            pWorld.vStart2Loc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start2_Point_Loc_Y")):
            pWorld.vStart2Loc.y = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start2_Point_Loc_Z")):
            pWorld.vStart2Loc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start2_Point_Dir_X")):
            pWorld.vStart2Dir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start2_Point_Dir_Z")):
            pWorld.vStart2Dir.z = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Standard_Loc_X")):
            pWorld.vStandardLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Standard_Loc_Z")):
            pWorld.vStandardLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Field_Destory_Time")):
            pWorld.dwDestroyTimeInMilliSec = READ_DWORD( bstrData ) * 1000
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Split_Size")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.fSplitSize = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Night_Able")):
            pWorld.bNight_Able = READ_BOOL( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Static_Time")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.byStatic_Time = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("funcflag")):
            pWorld.wFuncFlag = READ_BITFLAG( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Rule_Type")):
            pWorld.byWorldRuleType = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Rule_Index")):
            pWorld.worldRuleTbldx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("OutField_Tblidx")):
            pWorld.outWorldTblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Out_Field_Loc_X")):
            pWorld.outWorldLoc.x = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Out_Field_Loc_Z")):
            pWorld.outWorldLoc.z = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Out_Field_Dir_X")):
            pWorld.outWorldDir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Out_Field_Dir_Z")):
            pWorld.outWorldDir.x = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ResourceFolder")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRINGW(bstrData, pWorld.wszResourceFolder, _countof(pWorld.wszResourceFolder))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("BGM_Rest_Time")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.fBGMRestTime = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("World_Resource_ID")):
            pWorld.dwWorldResourceID = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("FreeCamera_Height")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pWorld.fFreeCamera_Height = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Enter_Resource_Flash")):
            READ_STRINGW(bstrData, pWorld.wszEnterResourceFlash, _countof(pWorld.wszEnterResourceFlash))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Leave_Resource_Flash")):
            READ_STRINGW(bstrData, pWorld.wszLeaveResourceFlash, _countof(pWorld.wszLeaveResourceFlash))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("WPS_Link_Index")):
            pWorld.wpsLinkIndex = READ_TBLIDX(bstrData)

        #new
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Start_Point_Range")):
            pWorld.byStartPointRange = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Can_Fly")):
            pass  # TODO(snake): port the rest of this
            #			pWorld->bCanFly = READ_BOOL( bstrData, pstrDataName->c_str() );

        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("dragonball_have_rate_"), wcslen(NTL_W("dragonball_have_rate_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_WORLD_DRAGONBALLDROP):
                swprintf( szBuffer, 1024, NTL_W("dragonball_have_rate_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pWorld.abyDragonBallHaveRate[ i ] = READ_BYTE( bstrData, pstrDataName.c_str() )

                    bFound = True
                    break
            if False == bFound:
                CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
                return False
        elif 0 == wcsncmp(pstrDataName.c_str(), NTL_W("dragonball_drop_rate_"), wcslen(NTL_W("dragonball_drop_rate_")) ):
            bFound = False

            szBuffer = [ 0x00, ]
            for i in range(0, DBO_MAX_WORLD_DRAGONBALLDROP):
                swprintf( szBuffer, 1024, NTL_W("dragonball_drop_rate_%d"), i + 1 )

                if 0 == wcscmp(pstrDataName.c_str(), szBuffer):
                    pWorld.abyDragonBallDropRate[ i ] = READ_BYTE( bstrData, pstrDataName.c_str() )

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

        pTableData = sWORLD_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        if pTableData.tblidx == 1:
            pass  # TODO(snake): port the rest of this
            #	printf("pTableData->tblidx %d  %f %f\n", pTableData->tblidx, pTableData->vStart.x, pTableData->vStart.z);
            #	printf("pTableData->tblidx %d  %f %f\n", pTableData->tblidx, pTableData->vEnd.x, pTableData->vEnd.z);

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
