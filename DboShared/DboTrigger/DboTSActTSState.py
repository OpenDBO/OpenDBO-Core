# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTSState.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActTSState.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActTSState import *  # noqa: F403 (it is fine)


#
# TS state update action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eStateType( eTSSTATE_TYPE_ADD ),
        m_wTSState( 0 )

def SetType(self, eType) -> None:
    m_eStateType = eType

def SetTSState(self, wTSState) -> None:
    m_wTSState = wTSState

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetType( clProperty.GetValueAsInt( "type" ) )

    if clProperty.IsExist( "state" ):
        SetTSState( clProperty.GetValueAsInt( "state" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetType() )
    clProperty.m_defProperty["type"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTSState() )
    clProperty.m_defProperty["state"] = g_NtlTSString
