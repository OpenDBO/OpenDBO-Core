# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSDialogOpen.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSDialogOpen.cpp` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSDialogOpen import *  # noqa: F403 (it is fine)


#
# DIALOG OPEN


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_byDialogOpenType( 0xff )



def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "dotype" ):
        m_byDialogOpenType = clProperty.GetValueAsInt( "dotype" )


def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_byDialogOpenType )
    clProperty.m_defProperty["dotype"] = g_NtlTSString
