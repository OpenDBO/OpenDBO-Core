# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTWaitTS.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActTWaitTS.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActTWaitTS import *  # noqa: F403 (it is fine)


#
# Time wait TS action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiWTime( 0xffffffff )

def SetWaitTime(self, uiWTime) -> None:
    m_uiWTime = uiWTime

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "time" ):
        SetWaitTime( clProperty.GetValueAsInt( "time" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetWaitTime() )
    clProperty.m_defProperty["time"] = g_NtlTSString
