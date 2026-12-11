# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSScoutUse.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSScoutUse.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSScoutUse import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiItemIdx( 0xffffffff ),
        m_eTargetType( eEVENT_SCOUTER_TARGET_TYPE_ALL ),
m_uiTargetIdx( 0xffffffff )

def SetItemIdx(self, uiItemIdx) -> None:
    m_uiItemIdx = uiItemIdx

def SetTargetType(self, eTargetType) -> None:
    m_eTargetType = eTargetType

def SetTargetIdx(self, uiTargetIdx) -> None:
    m_uiTargetIdx = uiTargetIdx

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "idx" ):
        SetItemIdx( clProperty.GetValueAsInt( "idx" ) )

    if clProperty.IsExist( "tt" ):
        SetTargetType( clProperty.GetValueAsInt( "tt" ) )

    if clProperty.IsExist( "tidx" ):
        SetTargetIdx( clProperty.GetValueAsInt( "tidx" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetItemIdx() )
    clProperty.m_defProperty["idx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTargetType() )
    clProperty.m_defProperty["tt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTargetIdx() )
    clProperty.m_defProperty["tidx"] = g_NtlTSString
