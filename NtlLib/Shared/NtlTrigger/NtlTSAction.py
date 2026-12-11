# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSAction.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSAction.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSAction import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)

#
# Action entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def SetActionId(self, taId) -> None:
        m_taId = taId

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "taid" ):
        SetActionId( clProperty.GetValueAsInt( "taid" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEntity.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetActionId() )
    clProperty.m_defProperty["taid"] = g_NtlTSString
