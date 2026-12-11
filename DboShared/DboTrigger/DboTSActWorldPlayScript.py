# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActWorldPlayScript.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActWorldPlayScript.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActWorldPlayScript import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_bStart( true ),
        m_bUserOutFailed( False ),
m_uiScriptID( 0xffffffff )

def SetStart(self, bStart) -> None:
    m_bStart = bStart

def SetUserOutFailed(self, bUserOutFailed) -> None:
    m_bUserOutFailed = bUserOutFailed

def SetScriptID(self, uiScriptID) -> None:
    m_uiScriptID = uiScriptID

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "start" ):
        SetStart( clProperty.GetValueAsInt( "start" ) ? True : False )

    if clProperty.IsExist( "uof" ):
        SetUserOutFailed( clProperty.GetValueAsInt( "uof" ) ? True : False )

    if clProperty.IsExist( "sid" ):
        SetScriptID( clProperty.GetValueAsInt( "sid" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", IsStart() ? 1 : 0 )
    clProperty.m_defProperty["start"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", IsUserOutFailed() ? 1 : 0 )
    clProperty.m_defProperty["uof"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetScriptID() )
    clProperty.m_defProperty["sid"] = g_NtlTSString
