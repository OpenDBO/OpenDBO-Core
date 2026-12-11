# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckInNPC.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckInNPC.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckInNPC import *  # noqa: F403 (it is fine)


#
# Check in area


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_uiNPCIdx = 0xffffffff
        m_nRadius = 15

def SetNPCIndex(self, uiNPCIdx) -> None:
    m_uiNPCIdx = uiNPCIdx

def SetRadius(self, nRadius) -> None:
    m_nRadius = nRadius

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "idx" ):
        SetNPCIndex( clProperty.GetValueAsInt( "idx" ) )

    if clProperty.IsExist( "rad" ):
        SetRadius( clProperty.GetValueAsInt( "rad" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetNPCIndex() )
    clProperty.m_defProperty["idx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetRadius() )
    clProperty.m_defProperty["rad"] = g_NtlTSString
