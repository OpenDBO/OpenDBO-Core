# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSRcvSvrEvt.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSRcvSvrEvt.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSRcvSvrEvt import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiEvtID( 0xffffffff )

def SetEvtID(self, uiEvtID) -> None:
    m_uiEvtID = uiEvtID

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "id" ):
        SetEvtID( clProperty.GetValueAsInt( "id" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetEvtID() )
    clProperty.m_defProperty["id"] = g_NtlTSString
