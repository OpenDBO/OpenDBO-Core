# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSSlotMachine.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSSlotMachine.cpp` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSSlotMachine import *  # noqa: F403 (it is fine)


#
# Slot machine


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "st" ):
        m_iSt = clProperty.GetValueAsInt( "st" )


def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_iSt )
    clProperty.m_defProperty["st"] = g_NtlTSString
