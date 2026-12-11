# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActQItem.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActQItem.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActQItem import *  # noqa: F403 (it is fine)


#
# Create quest item action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eQItemType( eQITEM_TYPE_CREATE )
        for i in range(0, eMAX_TS_QITEM_COUNT):
            m_stQItemInfo[i].uiQItemIdx = 0xffffffff
            m_stQItemInfo[i].nQItemCnt = 0
            m_stQItemInfo[i].fProbability = 1.

def SetQItemType(self, eQItemType) -> None:
    m_eQItemType = eQItemType

def SetQItemInfo(self, nIdx, stQItemInfo) -> None:
    memcpy( m_stQItemInfo[nIdx], stQItemInfo, len(stTS_QITEM_INFO) )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetQItemType( clProperty.GetValueAsInt( "type" ) )

    if clProperty.IsExist( "iidx0" ):
        m_stQItemInfo[0].uiQItemIdx = clProperty.GetValueAsInt( "iidx0" )
        m_stQItemInfo[0].nQItemCnt = clProperty.GetValueAsInt( "icnt0" )
        m_stQItemInfo[0].fProbability = clProperty.IsExist( "iprob0" ) ? atof( clProperty.GetValue( "iprob0" ).c_str() ) : 1.
    if clProperty.IsExist( "iidx1" ):
        m_stQItemInfo[1].uiQItemIdx = clProperty.GetValueAsInt( "iidx1" )
        m_stQItemInfo[1].nQItemCnt = clProperty.GetValueAsInt( "icnt1" )
        m_stQItemInfo[1].fProbability = clProperty.IsExist( "iprob1" ) ? atof( clProperty.GetValue( "iprob1" ).c_str() ) : 1.
    if clProperty.IsExist( "iidx2" ):
        m_stQItemInfo[2].uiQItemIdx = clProperty.GetValueAsInt( "iidx2" )
        m_stQItemInfo[2].nQItemCnt = clProperty.GetValueAsInt( "icnt2" )
        m_stQItemInfo[2].fProbability = clProperty.IsExist( "iprob2" ) ? atof( clProperty.GetValue( "iprob2" ).c_str() ) : 1.

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetQItemType() )
    clProperty.m_defProperty["type"] = g_NtlTSString

    if 0xffffffff != m_stQItemInfo[0].uiQItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[0].uiQItemIdx )
        clProperty.m_defProperty["iidx0"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[0].nQItemCnt )
        clProperty.m_defProperty["icnt0"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%f", m_stQItemInfo[0].fProbability )
        clProperty.m_defProperty["iprob0"] = g_NtlTSString
    if 0xffffffff != m_stQItemInfo[1].uiQItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[1].uiQItemIdx )
        clProperty.m_defProperty["iidx1"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[1].nQItemCnt )
        clProperty.m_defProperty["icnt1"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%f", m_stQItemInfo[1].fProbability )
        clProperty.m_defProperty["iprob1"] = g_NtlTSString
    if 0xffffffff != m_stQItemInfo[2].uiQItemIdx:
        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[2].uiQItemIdx )
        clProperty.m_defProperty["iidx2"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%d", m_stQItemInfo[2].nQItemCnt )
        clProperty.m_defProperty["icnt2"] = g_NtlTSString

        sprintf_s( g_NtlTSString, "%f", m_stQItemInfo[2].fProbability )
        clProperty.m_defProperty["iprob2"] = g_NtlTSString
