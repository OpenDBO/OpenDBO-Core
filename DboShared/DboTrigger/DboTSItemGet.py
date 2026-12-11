# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSItemGet.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSItemGet.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSItemGet import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiItemIdx( 0xffffffff )

def SetItemIdx(self, uiItemIdx) -> None:
    m_uiItemIdx = uiItemIdx

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "idx" ):
        SetItemIdx( clProperty.GetValueAsInt( "idx" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetItemIdx() )
    clProperty.m_defProperty["idx"] = g_NtlTSString
