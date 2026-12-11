# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContStart.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContStart.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContStart import *  # noqa: F403 (it is fine)


#
# Start container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_uiSTDiag = 0xffffffff

def SetSTDiag(self, uiSTDiag) -> None:
    m_uiSTDiag = uiSTDiag

def ApplyScriptDataForScript(self, clProperty) -> None:
    CDboTSContGCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "stdiag" ):
        SetSTDiag( clProperty.GetValueAsInt( "stdiag" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CDboTSContGCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetSTDiag() )
    clProperty.m_defProperty["stdiag"] = g_NtlTSString
