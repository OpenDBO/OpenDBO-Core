# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActETimerE.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActETimerE.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActETimerE import *  # noqa: F403 (it is fine)


#
# Timer action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tcId( NTL_TS_TC_ID_INVALID ),
        m_taId( NTL_TS_TA_ID_INVALID )

def SetTCId(self, tcId) -> None:
    m_tcId = tcId

def SetTAId(self, taId) -> None:
    m_taId = taId

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "tceid" ):
        SetTCId( clProperty.GetValueAsInt( "tceid" ) )

    if clProperty.IsExist( "taeid" ):
        SetTAId( clProperty.GetValueAsInt( "taeid" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetTCId() )
    clProperty.m_defProperty["tceid"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTAId() )
    clProperty.m_defProperty["taeid"] = g_NtlTSString
