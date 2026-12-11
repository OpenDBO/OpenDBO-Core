# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActCustomEvt.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActCustomEvt.cpp` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActCustomEvt import *  # noqa: F403 (it is fine)


#
# Custom event action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiCustomEvtID( 0xffffffff )

def SetCustomEvtID(self, uiCustomEvtID) -> None:
    m_uiCustomEvtID = uiCustomEvtID

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "ceid" ):
        SetCustomEvtID( clProperty.GetValueAsInt( "ceid" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetCustomEvtID() )
    clProperty.m_defProperty["ceid"] = g_NtlTSString
