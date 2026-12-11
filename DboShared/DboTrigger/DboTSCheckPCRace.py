# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckPCRace.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckPCRace.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckPCRace import *  # noqa: F403 (it is fine)


#
# Check pc race condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiRaceFlags( 0 )

def SetRaceFlags(self, uiRaceFlags) -> None:
    m_uiRaceFlags = uiRaceFlags

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "raceflg" ):
        SetRaceFlags( clProperty.GetValueAsInt( "raceflg" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetRaceFlags() )
    clProperty.m_defProperty["raceflg"] = g_NtlTSString
