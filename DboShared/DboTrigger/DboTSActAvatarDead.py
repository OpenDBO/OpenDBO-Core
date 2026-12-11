# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActAvatarDead.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActAvatarDead.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActAvatarDead import *  # noqa: F403 (it is fine)


#
# avatar dead action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_ucStart( 0xff ),
        m_TaIdx( NTL_TS_TA_ID_INVALID )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "start" ):
        m_ucStart = clProperty.GetValueAsInt( "start" )
    if clProperty.IsExist( "taid" ):
        m_TaIdx = clProperty.GetValueAsInt( "taid" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_ucStart )
    clProperty.m_defProperty["start"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_TaIdx )
    clProperty.m_defProperty["taid"] = g_NtlTSString
