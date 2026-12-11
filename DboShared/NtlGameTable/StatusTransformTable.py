# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/StatusTransformTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/StatusTransformTable.cpp` (275 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	StatusTransformTable.cpp
#
#	Begin		:	2006-12-26
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)
##include "NtlDebug.h"

#- yoshiki : Let's consider of implementing NtlAssert series.
##include "NtlAssert.h"

const WCHAR* CStatusTransformTable.m_pwszSheetList[] =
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
        pNewStatusTransform = sSTATUS_TRANSFORM_TBLDAT
        if None == pNewStatusTransform:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewStatusTransform
            return None

        m_dwCodePage = dwCodePage
        return pNewStatusTransform

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pStatusTransform = pvTable
        if False != IsBadReadPtr(pStatusTransform, len(*pStatusTransform)):
            return False

        del pStatusTransform

        return True

    return False

def AddTable(self, pvTable, bReload, bUpdate) -> "bool":
    UNREFERENCED_PARAMETER(bReload)
    UNREFERENCED_PARAMETER(bUpdate)

    pTbldat = pvTable

    if False == m_mapTableList.insert(std.pair<TBLIDX, sTBLDAT*>(pTbldat.tblidx, pTbldat)).second:
        CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\r\n Table Tblidx[%u] is Duplicated "),m_wszXmlFileName, pTbldat.tblidx )
        _ASSERTE(0)
        return False

    return True

def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool":
    pStatusTransform = pvTable

    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            CheckNegativeInvalid( pstrDataName.c_str(), bstrData )
            pStatusTransform.tblidx = READ_DWORD( bstrData )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("LP_Transform")):
            pStatusTransform.fLP_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("EP_Transform")):
            pStatusTransform.fEP_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Physical_Offence_Transform")):
            pStatusTransform.fPhysical_Offence_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Energy_Offence_Transform")):
            pStatusTransform.fEnergy_Offence_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Physical_Defence_Transform")):
            pStatusTransform.fPhysical_Defence_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Energy_Defence_Transform")):
            pStatusTransform.fEnergy_Defence_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Run_Speed_Transform")):
            pStatusTransform.fRun_Speed_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Speed_Transform")):
            pStatusTransform.fAttack_Speed_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Rate_Transform")):
            pStatusTransform.fAttack_Rate_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Dodge_Rate_Transform")):
            pStatusTransform.fDodge_Rate_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Block_Rate_Transform")):
            pStatusTransform.fBlock_Rate_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Curse_Success_Transform")):
            pStatusTransform.fCurse_Success_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Curse_Tolerance_Transform")):
            pStatusTransform.fCurse_Tolerance_Transform = READ_FLOAT( bstrData, pstrDataName.c_str(), 1.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Attack_Range_Change")):
            pStatusTransform.fAttack_Range_Change = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("LP_Consume_Rate")):
            pStatusTransform.fLP_Consume_Rate = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("EP_Consume_Rate")):
            pStatusTransform.fEP_Consume_Rate = READ_FLOAT( bstrData, pstrDataName.c_str(), 0.0 )
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Duration")):
            pStatusTransform.dwDuration = READ_DWORD( bstrData )
            pStatusTransform.dwDurationInMilliSecs = (pStatusTransform.dwDuration * 1000)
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
        pTableData = sSTATUS_TRANSFORM_TBLDAT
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
