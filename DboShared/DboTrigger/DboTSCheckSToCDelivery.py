# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckSToCDelivery.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckSToCDelivery.cpp` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckSToCDelivery import *  # noqa: F403 (it is fine)


#
# Check SToC delivery condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        for i in range(0, MAX_CHECK_STOC_DELIVERTY_ITEM):
            m_uiItemIdx[i] = 0xffffffff
            m_nItemCnt[i] = 0

def SetItemIdx(self, nIdx, uiItemIdx) -> None:
    if nIdx < 0 or nIdx >= MAX_CHECK_STOC_DELIVERTY_ITEM:
        CNtlTSLog.Log( "CDboTSCheckSToCDelivery::SetItemIdx parameter wrong [%d]", nIdx )
        return

    m_uiItemIdx[nIdx] = uiItemIdx

def SetItemCnt(self, nIdx, nItemCnt) -> None:
    if nIdx < 0 or nIdx >= MAX_CHECK_STOC_DELIVERTY_ITEM:
        CNtlTSLog.Log( "CDboTSCheckSToCDelivery::SetItemCnt parameter wrong [%d]", nIdx )
        return

    m_nItemCnt[nIdx] = nItemCnt

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "iidx0" ):
        m_uiItemIdx[0] = clProperty.GetValueAsInt( "iidx0" )
    if clProperty.IsExist( "icnt0" ):
        m_nItemCnt[0] = clProperty.GetValueAsInt( "icnt0" )

    if clProperty.IsExist( "iidx1" ):
        m_uiItemIdx[1] = clProperty.GetValueAsInt( "iidx1" )
    if clProperty.IsExist( "icnt1" ):
        m_nItemCnt[1] = clProperty.GetValueAsInt( "icnt1" )

    if clProperty.IsExist( "iidx2" ):
        m_uiItemIdx[2] = clProperty.GetValueAsInt( "iidx2" )
    if clProperty.IsExist( "icnt2" ):
        m_nItemCnt[2] = clProperty.GetValueAsInt( "icnt2" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_uiItemIdx[0] )
    clProperty.m_defProperty["iidx0"] = g_NtlTSString
    sprintf_s( g_NtlTSString, "%d", m_nItemCnt[0] )
    clProperty.m_defProperty["icnt0"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiItemIdx[1] )
    clProperty.m_defProperty["iidx1"] = g_NtlTSString
    sprintf_s( g_NtlTSString, "%d", m_nItemCnt[1] )
    clProperty.m_defProperty["icnt1"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiItemIdx[2] )
    clProperty.m_defProperty["iidx2"] = g_NtlTSString
    sprintf_s( g_NtlTSString, "%d", m_nItemCnt[2] )
    clProperty.m_defProperty["icnt2"] = g_NtlTSString
