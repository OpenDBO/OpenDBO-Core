# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/PCTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/PCTable.cpp` (511 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	PCTable.cpp
#
#	Begin		:	2006-03-09
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CPCTable.m_pwszSheetList[] =
    NTL_W("Table_Data_KOR"),
    None

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, dwCodePage) -> "bool":
    return CTable.Create(dwCodePage)

def Destroy(self) -> None:
    .ZeroMemory(m_aPcTbldat, len(m_aPcTbldat))

def Init(self) -> None:
    ZeroMemory(m_aPcTbldat, len(m_aPcTbldat) )

def AllocNewTable(self, pwszSheetName, dwCodePage) -> None:
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pNewPC = sPC_TBLDAT
        if None == pNewPC:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewPC
            return None

        m_dwCodePage = dwCodePage
        return pNewPC

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pPC = pvTable
        if False != IsBadReadPtr(pPC, len(*pPC)):
            return False

        del pPC

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert( std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat) ).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE( 0 )
        return False

    #  [4/17/2006 zeroera] : 추가 : race, class, gender에 따른 tbldat 저장
    if False == SetPcTbldat( pTbldat.byRace, pTbldat.byClass, pTbldat.byGender, pTbldat ):
        _ASSERTE( 0 )
        m_mapTableList.erase(pTbldat.tblidx)
        return False


    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    pPC = pvTable

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Race")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byRace = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Gender")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byGender = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Class")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byClass = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Prior_Class_Tblidx")):
            pPC.prior_Class_Tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Class_Bit_Flag")):
            pPC.dwClass_Bit_Flag = READ_BITFLAG( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Model_Child")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRING(bstrData, pPC.szModel_Child, _countof(pPC.szModel_Child))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Model_Adult")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )

            READ_STRING(bstrData, pPC.szModel_Adult, _countof(pPC.szModel_Adult))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_LP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.dwBasic_LP = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_EP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_EP = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_RP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_RP = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Physical_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_Physical_Offence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Physical_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_Physical_Defence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Energy_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_Energy_Offence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Energy_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_Energy_Defence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Energy_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasic_Energy_Defence = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Str")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicStr = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Con")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicCon = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Foc")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicFoc = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Dex")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicDex = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Sol")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicSol = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Eng")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBasicEng = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_LP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_LP = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_EP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_EP = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_RP")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_RP = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Physical_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_Physical_Offence = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Physical_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_Physical_Defence = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Energy_Offence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_Energy_Offence = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Energy_Defence")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byLevel_Up_Energy_Defence = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Str")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Str = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Con")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Con = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Foc")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Foc = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Dex")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Dex = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Sol")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Sol = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Level_Up_Eng")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fLevel_Up_Eng = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Scale")):
            pPC.fScale = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Child_Run_Speed_Origin")):
            pPC.fChild_Run_Speed_Origin = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Child_Run_Speed")):
            pPC.fChild_Run_Speed = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Adult_Run_Speed_Origin")):
            pPC.fAdult_Run_Speed_Origin = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Adult_Run_Speed")):
            pPC.fAdult_Run_Speed = READ_FLOAT( bstrData, pstrDataName.c_str() )
        #		else if (0 == wcscmp(pstrDataName->c_str(), L"Radius"))
        #		{
        #			CheckNegativeInvalid( pstrDataName->c_str(), bstrData );
        #			pPC->fRadius = READ_FLOAT( bstrData, pstrDataName->c_str() );
        #		}
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Speed_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wAttack_Speed_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Type")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.byAttack_Type = READ_BYTE( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Range")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.fAttack_Range = READ_FLOAT( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Attack_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wAttack_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Dodge_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wDodge_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Block_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wBlock_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Curse_Success_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wCurse_Success_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Curse_Tolerance_Rate")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pPC.wCurse_Tolerance_Rate = READ_WORD( bstrData, pstrDataName.c_str() )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Basic_Aggro_Point")):
            pPC.wBasic_Aggro_Point = READ_WORD( bstrData, pstrDataName.c_str(), 0 )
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
#		Return	:	race, class, gender에 의한 table값 반환
#-----------------------------------------------------------------------------------
def GetPcTbldat(self, byRace, byClass, byGender) -> "sTBLDAT":
    if byRace > RACE_LAST:
        return None

    if byClass > PC_CLASS_LAST:
        return None

    if byGender > GENDER_LAST:
        return None


    return m_aPcTbldat[byRace][byClass][byGender]


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SetPcTbldat(self, byRace, byClass, byGender, pTbldat) -> "bool":
    if byRace > RACE_LAST:
        return False

    if byClass > PC_CLASS_LAST:
        return False

    if byGender > GENDER_LAST:
        return False

    # already registered?
    if None != m_aPcTbldat[byRace][byClass][byGender]:
        return False

    m_aPcTbldat[byRace][byClass][byGender] = pTbldat

    return True

def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool":
    if False == bReload:
        Reset()

    byMargin = 1
    serializer >> byMargin

    bLoop = True
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        pTableData = sPC_TBLDAT
        if None == pTableData:
            #- yoshiki : To log system!
            Destroy()
            return False

        if False == pTableData.LoadFromBinary(serializer):
            del pTableData
            bLoop = False
            break

        #		printf("pTableData->tblidx %d  dwWeightLimit %d \n", pTableData->tblidx, pTableData->dwWeightLimit);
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
