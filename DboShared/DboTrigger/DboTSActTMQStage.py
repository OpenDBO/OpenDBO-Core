# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTMQStage.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActTMQStage.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActTMQStage import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_byStage( 0xff )

def SetTMQStage(self, byStage) -> None:
    m_byStage = byStage

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "stage" ):
        SetTMQStage( clProperty.GetValueAsInt( "stage" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetTMQStage() )
    clProperty.m_defProperty["stage"] = g_NtlTSString
