# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckBudokaiState.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckBudokaiState.cpp` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckBudokaiState import *  # noqa: F403 (it is fine)
from NtlBudokai import *  # noqa: F403 (it is fine)


#
# Check Budokai state condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eMode( eTS_BUDOKAI_MODE_ALL ),
        m_eState( eTS_BUDOKAI_STATE_OPEN )

def SetMode(self, eMode) -> None:
    m_eMode = eMode

def SetState(self, eState) -> None:
    m_eState = eState

def IsConditionYes(self, eBUDOKAI_STATE) -> "bool":
    if eTS_BUDOKAI_STATE_OPEN == m_eState:
        if eTS_BUDOKAI_MODE_ALL == m_eMode:
            if True == IsBudokaiOpen( byState):
                return True
        elif eTS_BUDOKAI_MODE_ADULT == m_eMode:
            if BUDOKAI_TYPE_ADULT == GetBudokaiType( byState ) and True == IsBudokaiOpen( byState):
                return True
        elif eTS_BUDOKAI_MODE_CHILD == m_eMode:
            if BUDOKAI_TYPE_JUNIOR == GetBudokaiType( byState ) and True == IsBudokaiOpen( byState):
                return True
    elif eTS_BUDOKAI_STATE_CLOSE == m_eState:
        if eTS_BUDOKAI_MODE_ALL == m_eMode:
            if False == IsBudokaiOpen( byState):
                return True
        elif eTS_BUDOKAI_MODE_ADULT == m_eMode:
            if BUDOKAI_TYPE_ADULT == GetBudokaiType( byState ) and False == IsBudokaiOpen( byState):
                return True
        elif eTS_BUDOKAI_MODE_CHILD == m_eMode:
            if BUDOKAI_TYPE_JUNIOR == GetBudokaiType( byState ) and False == IsBudokaiOpen( byState):
                return True

    return False

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "md" ):
        SetMode( clProperty.GetValueAsInt( "md" ) )
    if clProperty.IsExist( "st" ):
        SetState( clProperty.GetValueAsInt( "st" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetMode() )
    clProperty.m_defProperty["md"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetState() )
    clProperty.m_defProperty["st"] = g_NtlTSString
