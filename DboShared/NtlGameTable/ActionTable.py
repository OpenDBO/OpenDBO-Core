# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/ActionTable.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/ActionTable.cpp` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	ActionTable.cpp
#
#	Begin		:	2006-08-29
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Doo Sup, Chung   ( john@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from ActionTable import *  # noqa: F403 (it is fine)

from NtlSerializer import *  # noqa: F403 (it is fine)

const WCHAR* CActionTable.m_pwszSheetList[] =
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
        pNewAction = sACTION_TBLDAT
        if None == pNewAction:
            return None

        cpInfo: "CPINFO" = None
        if False == GetCPInfo(dwCodePage, cpInfo):
            del pNewAction
            return None

        m_dwCodePage = dwCodePage
        return pNewAction

    return None

def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool":
    if 0 == wcscmp(pwszSheetName, NTL_W("Table_Data_KOR")):
        pAction = pvTable
        if False != IsBadReadPtr(pAction, len(*pAction)):
            return False

        del pAction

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
        pAction = pvTable

        if 0 == wcscmp(pstrDataName.c_str(), NTL_W("Tblidx")):
            pAction.tblidx = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Validity_Able")):
            pAction.bValidity_Able = READ_BOOL(bstrData, pstrDataName.c_str())
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Type")):
            pAction.byAction_Type = READ_BYTE(bstrData, pstrDataName.c_str())

            if ACTION_TYPE_FIRST > pAction.byAction_Type or ACTION_TYPE_LAST < pAction.byAction_Type:
                _ASSERT(0)
                return False
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Action_Name")):
            pAction.Action_Name = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Icon_Name")):
            READ_STRING(bstrData, pAction.szIcon_Name, _countof(pAction.szIcon_Name))
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Note")):
            pAction.Note = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("Chat_Command_Index")):
            pAction.chat_Command_Index = READ_DWORD(bstrData)
        elif 0 == wcscmp(pstrDataName.c_str(), NTL_W("ETC_Action_Type")):
            pAction.byETC_Action_Type = READ_BYTE(bstrData, pstrDataName.c_str())
        else:
            CTable.CallErrorCallbackFunction(NTL_W("[File] : %s\n[Error] : Unknown field name found!(Field Name = %s)"), m_wszXmlFileName, pstrDataName.c_str())
            return False
    else:
        _ASSERT(0)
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
        pTableData = sACTION_TBLDAT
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
