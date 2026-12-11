# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickMob.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSClickMob.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSClickMob import *  # noqa: F403 (it is fine)


#
# Click Mob event


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiMobGroupIdx( 0xffffffff )

def SetMobGroupIdx(self, uiMobGroupIdx) -> None:
    m_uiMobGroupIdx = uiMobGroupIdx

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "mgidx" ):
        SetMobGroupIdx( clProperty.GetValueAsInt( "mgidx" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetMobGroupIdx() )
    clProperty.m_defProperty["mgidx"] = g_NtlTSString
