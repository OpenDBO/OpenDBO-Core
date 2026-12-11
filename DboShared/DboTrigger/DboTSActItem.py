# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActItem.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActItem.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActItem import *  # noqa: F403 (it is fine)


#
# Create quest item action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eItemType( eTSITEM_TYPE_CREATE )
        for i in range(0, eMAX_TS_ITEM_COUNT):
            m_stItemInfo[i].eItemSlotType = eTSITEM_SLOT_TYPE_BAG
            m_stItemInfo[i].uiItemIdx = 0xffffffff

def SetItemType(self, eItemType) -> None:
    m_eItemType = eItemType

def SetItemInfo(self, nIdx, stItemInfo) -> None:
    memcpy( m_stItemInfo[nIdx], stItemInfo, len(stTS_ITEM_INFO) )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetItemType( clProperty.GetValueAsInt( "type" ) )

    if clProperty.IsExist( "iidx0" ):
        m_stItemInfo[0].eItemSlotType = clProperty.GetValueAsInt( "stype0" )
        m_stItemInfo[0].uiItemIdx = clProperty.GetValueAsInt( "iidx0" )
    if clProperty.IsExist( "iidx1" ):
        m_stItemInfo[1].eItemSlotType = clProperty.GetValueAsInt( "stype1" )
        m_stItemInfo[1].uiItemIdx = clProperty.GetValueAsInt( "iidx1" )
    if clProperty.IsExist( "iidx2" ):
        m_stItemInfo[2].eItemSlotType = clProperty.GetValueAsInt( "stype2" )
        m_stItemInfo[2].uiItemIdx = clProperty.GetValueAsInt( "iidx2" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetItemType() )
    clProperty.m_defProperty["type"] = g_NtlTSString

    if 0xffffffff != m_stItemInfo[0].uiItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[0].eItemSlotType )
        clProperty.m_defProperty["stype0"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[0].uiItemIdx )
        clProperty.m_defProperty["iidx0"] = g_NtlTSString
    if 0xffffffff != m_stItemInfo[1].uiItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[1].eItemSlotType )
        clProperty.m_defProperty["stype1"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[1].uiItemIdx )
        clProperty.m_defProperty["iidx1"] = g_NtlTSString
    if 0xffffffff != m_stItemInfo[2].uiItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[2].eItemSlotType )
        clProperty.m_defProperty["stype2"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stItemInfo[2].uiItemIdx )
        clProperty.m_defProperty["iidx2"] = g_NtlTSString
