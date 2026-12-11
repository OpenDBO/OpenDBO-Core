# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObjectAttr.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObjectAttr.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from ObjectTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simualtion
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pTriggerObjTbl = None


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pTriggerObjectCreate = SNtlEventSobTriggerObjectCreate(pMsg.pData)
        uiWorldTblId = Logic_GetActiveWorldTableId()
        pObjectTbl = API_GetTableContainer().GetObjectTable(uiWorldTblId)
        NTL_ASSERT(pObjectTbl, "CNtlSobTriggerObjectAttr::HandleEvents => acitve world object table is null ( world table id - " << uiWorldTblId << " )")

        pObjectTblData = sOBJECT_TBLDAT( pObjectTbl.FindData(pTriggerObjectCreate.uiTriggerObjectTblid) )
        NTL_ASSERT(pObjectTblData, "CNtlSobTriggerObjectAttr::HandleEvents => object table is null ( trigger object id - " << pTriggerObjectCreate.uiTriggerObjectTblid << " )")

        SetTriggerObjectTbl(pObjectTblData)

        pTextTable = API_GetTableContainer().GetTextAllTable().GetObjectTbl()
        pTextTblData = sTEXT_TBLDAT( pTextTable.FindData( m_pTriggerObjTbl.dwName ) )

        if pTextTblData:
            if pTextTblData.wstrText.size() > 0:
                SetName(pTextTblData.wstrText.c_str())
            else:
                SetNameCreate(False)
        else:
            SetNameCreate(False)

        SetNameColor(NTL_OBJ_NAME_COLOR)

def SetTriggerObjectTbl(self, pTriggerObjTbl) -> None:
    m_pTriggerObjTbl = sOBJECT_TBLDAT(pTriggerObjTbl)

    SetRadius(pTriggerObjTbl.fRadius)


def IsHaveOperating(self) -> "RwBool":
    if m_pTriggerObjTbl == None:
        return False

    if m_pTriggerObjTbl.objectDirectionIndex == INVALID_DWORD:
        return False

    return True
