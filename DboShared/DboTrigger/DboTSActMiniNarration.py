# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActMiniNarration.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActMiniNarration.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActMiniNarration import *  # noqa: F403 (it is fine)


#
# Mini narration


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiNarrationTblIdx( 0xffffffff )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "tidx" ):
        m_uiNarrationTblIdx = clProperty.GetValueAsInt( "tidx" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_uiNarrationTblIdx )
    clProperty.m_defProperty["tidx"] = g_NtlTSString
