# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContEnd.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContEnd.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContEnd import *  # noqa: F403 (it is fine)


#
# End container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eEndType( eEND_TYPE_NOT_PROGRESS )

def SetEndType(self, eEndType) -> None:
    m_eEndType = eEndType

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetEndType( clProperty.GetValueAsInt( "type" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetEndType() )
    clProperty.m_defProperty["type"] = g_NtlTSString
