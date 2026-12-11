# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActETimerS.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActETimerS.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActETimerS import *  # noqa: F403 (it is fine)


#
# Timer action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eExceptTimerSort( eEXCEPT_TIMER_SORT_LIMIT_TIMER ),
        m_uiTime( 0xffffffff ),
m_tgId( NTL_TS_TG_ID_INVALID )

def SetTimerSort(self, eExceptTimerSort) -> None:
    m_eExceptTimerSort = eExceptTimerSort

def SetTime(self, uiTime) -> None:
    m_uiTime = uiTime

def SetTGId(self, tgId) -> None:
    m_tgId = tgId

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "sort" ):
        SetTimerSort( clProperty.GetValueAsInt( "sort" ) )

    if clProperty.IsExist( "time" ):
        SetTime( clProperty.GetValueAsInt( "time" ) )

    if clProperty.IsExist( "tgid" ):
        SetTGId( clProperty.GetValueAsInt( "tgid" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetTimerSort() )
    clProperty.m_defProperty["sort"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTime() )
    clProperty.m_defProperty["time"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTGId() )
    clProperty.m_defProperty["tgid"] = g_NtlTSString
