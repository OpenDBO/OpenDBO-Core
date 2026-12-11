# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckLvl.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckLvl.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckLvl import *  # noqa: F403 (it is fine)


#
# Check level condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_nMinLvl( 0 ),
        m_nMaxLvl( 0 )

def SetMinLvl(self, nLvl) -> None:
    m_nMinLvl = nLvl

def SetMaxLvl(self, nLvl) -> None:
    m_nMaxLvl = nLvl

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "minlvl" ):
        SetMinLvl( clProperty.GetValueAsInt( "minlvl" ) )

    if clProperty.IsExist( "maxlvl" ):
        SetMaxLvl( clProperty.GetValueAsInt( "maxlvl" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetMinLvl() )
    clProperty.m_defProperty["minlvl"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetMaxLvl() )
    clProperty.m_defProperty["maxlvl"] = g_NtlTSString
