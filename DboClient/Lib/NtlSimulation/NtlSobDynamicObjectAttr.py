# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObjectAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObjectAttr.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from ItemMixMachineTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# Simualtion
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pDynamicObjTbl = None
        m_byDynamicObjectType = eDBO_DYNAMIC_OBJECT_TYPE_NONE
        m_idxTableForType = INVALID_TBLIDX

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pDynamicObjectCreate = SNtlEventSobDynamicObjectCreate( pMsg.pData )

        # 1. Type 저장 TableIdx 저장
        m_byDynamicObjectType = pDynamicObjectCreate.byType
        m_idxTableForType = pDynamicObjectCreate.uiTableIndexForType

        # 2. Type 에 맞춰서 테이블을 꺼낸다.
        #  2-1. 이름을 세팅한다. ( 누구누구의 무슨무슨 머신을 고려해본다. )

        pDynamicObjectTbl = API_GetTableContainer().GetDynamicObjectTable()
        NTL_ASSERT(pDynamicObjectTbl, "CNtlSobDynamicObjectAttr::HandleEvents => Dynamic ObjectTable is null" )

        pDynamicObjTblData = None
        match m_byDynamicObjectType:
            case eDBO_DYNAMIC_OBJECT_TYPE_HOIPOI_MIX_MACHINE:
                pMachineTable = API_GetTableContainer().GetItemMixMachineTable()
                NTL_ASSERT( pMachineTable, "ItemMixMachine Table is null")

                pTblData = pMachineTable.FindData( m_idxTableForType )
                NTL_ASSERT( pTblData, "ItemMixMachine Table index is invalid." << m_idxTableForType )

                pDynamicObjTblData = pDynamicObjectTbl.FindData( pTblData.dynamicObjectTblidx )
                NTL_ASSERT( pDynamicObjTblData, "Dynamic object table index is invalid." << pTblData.dynamicObjectTblidx )

                pTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
                pTextTblData = sTEXT_TBLDAT( pTextTable.FindData( pTblData.name ) )

                if pTextTblData and pTextTblData.wstrText.size() > 0:
                    SetName(pTextTblData.wstrText.c_str())
                    SetNameCreate( True )
                else:
                    awcErrBuffer = [None] * 32  # was WCHAR[32]
                    swprintf_s( awcErrBuffer, 32, L"(ITEM_T_TBL)%d", pTblData.name )
                    SetName( awcErrBuffer )
                    SetNameCreate(True)

                SetNameColor(NTL_OBJ_NAME_COLOR)
            break
            case _:
                NTL_ASSERTFAIL( "Invalid dynamic object type - " << m_byDynamicObjectType )
            break

        if pDynamicObjTblData == None:
            NTL_ASSERTFAIL( "Dynamic Object Create Failed - Table data is invalid" )
            return

        SetDynamicObjectTbl( pDynamicObjTblData )

def SetDynamicObjectTbl(self, pDynamicObjTbl) -> None:
    m_pDynamicObjTbl = sDYNAMIC_OBJECT_TBLDAT( pDynamicObjTbl )

def GetDynamicObjectType(self) -> "RwUInt8":
    return m_byDynamicObjectType

def GetTableIndexForType(self) -> "TBLIDX":
    return m_idxTableForType
