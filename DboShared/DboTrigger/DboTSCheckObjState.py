# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckObjState.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckObjState.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckObjState import *  # noqa: F403 (it is fine)


#
# Check level condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_uiWorldIdx = 0xffffffff
        m_uiObjIdx = 0xffffffff
        m_eObjMainState = eMAIN_STATE_IGNORE
        m_eObjectShowHide = SUB_STATE_OBJECT_IGNORE

def SetWorldIdx(self, uiWorldIdx) -> None:
    m_uiWorldIdx = uiWorldIdx

def SetObjectIdx(self, uiObjectIdx) -> None:
    m_uiObjIdx = uiObjectIdx

def SetObjectMainState(self, eObjectMainState) -> None:
    m_eObjMainState = eObjectMainState

def SetObjectShowHide(self, eObjectShowHide) -> None:
    m_eObjectShowHide = eObjectShowHide

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "widx" ):
        SetWorldIdx( clProperty.GetValueAsInt( "widx" ) )

    if clProperty.IsExist( "oidx" ):
        SetObjectIdx( clProperty.GetValueAsInt( "oidx" ) )

    if clProperty.IsExist( "mstate" ):
        SetObjectMainState( clProperty.GetValueAsInt( "mstate" ) )

    if clProperty.IsExist( "osh" ):
        SetObjectShowHide( clProperty.GetValueAsInt( "osh" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetWorldIdx() )
    clProperty.m_defProperty["widx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetObjectIdx() )
    clProperty.m_defProperty["oidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetObjectMainState() )
    clProperty.m_defProperty["mstate"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetObjectShowHide() )
    clProperty.m_defProperty["osh"] = g_NtlTSString
