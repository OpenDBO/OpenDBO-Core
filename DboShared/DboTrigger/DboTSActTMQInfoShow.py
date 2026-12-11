# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTMQInfoShow.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActTMQInfoShow.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActTMQInfoShow import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eInfoType( INVALID_TIMEQUEST_INFORMATION_TYPE )

def SetTMQInfoType(self, eInfoType) -> None:
    m_eInfoType = eInfoType

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "itype" ):
        SetTMQInfoType( clProperty.GetValueAsInt( "itype" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetTMQInfoType() )
    clProperty.m_defProperty["itype"] = g_NtlTSString
