# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActEscort.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActEscort.cpp` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActEscort import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_bStart( true ),
        m_eEscortType( ESCORT_TYPE_UNDER_ESCORT ),
m_bTSShare( True ),
m_uiNPCTblIdx( 0xffffffff )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "start" ):
        SetEscortStart( clProperty.GetValueAsInt( "start" ) ? True : False)

    if clProperty.IsExist( "etype" ):
        SetEscortType( clProperty.GetValueAsInt( "etype" ) )

    if clProperty.IsExist( "tsshare" ):
        SetTSShare(clProperty.GetValueAsInt( "tsshare" ) ? True : False)

    if clProperty.IsExist( "tblidx" ):
        SetNPCTableIndex( clProperty.GetValueAsInt( "tblidx" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", IsEscortStart() ? 1 : 0 )
    clProperty.m_defProperty["start"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetEscortType() )
    clProperty.m_defProperty["etype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", IsTSShare() ? 1 : 0 )
    clProperty.m_defProperty["tsshare"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNPCTableIndex() )
    clProperty.m_defProperty["tblidx"] = g_NtlTSString
