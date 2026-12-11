# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActOpenInventory.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActOpenInventory.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActOpenInventory import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_bShow( true )

def SetShow(self, bShow) -> None:
    m_bShow = bShow

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "show" ):
        SetShow( clProperty.GetValueAsInt( "show" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetShow() )
    clProperty.m_defProperty["show"] = g_NtlTSString
