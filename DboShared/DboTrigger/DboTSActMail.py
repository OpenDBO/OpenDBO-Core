# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActMail.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActMail.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActMail import *  # noqa: F403 (it is fine)


#
# Mail action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_uiZeni = 0xffffffff
        m_byItemCount = 0xff
        m_uiItemTblidx = 0xffffffff
        m_taId = NTL_TS_TA_ID_INVALID
        m_dtIdx = 0xffffffff
        m_stIdx = 0xffffffff

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "dtidx" ):
        m_dtIdx = clProperty.GetValueAsInt( "dtidx" )
    if clProperty.IsExist( "itidx" ):
        m_uiItemTblidx = clProperty.GetValueAsInt( "itidx" )
    if clProperty.IsExist( "stidx" ):
        m_stIdx = clProperty.GetValueAsInt( "stidx" )
    if clProperty.IsExist( "icnt" ):
        m_byItemCount = clProperty.GetValueAsInt( "icnt" )
    if clProperty.IsExist( "taid" ):
        m_taId = clProperty.GetValueAsInt( "taid" )
    if clProperty.IsExist( "zenny" ):
        m_uiZeni = clProperty.GetValueAsInt( "zenny" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_dtIdx )
    clProperty.m_defProperty["dtidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiItemTblidx )
    clProperty.m_defProperty["itidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_stIdx )
    clProperty.m_defProperty["stidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_byItemCount )
    clProperty.m_defProperty["icnt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_taId )
    clProperty.m_defProperty["taid"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiZeni )
    clProperty.m_defProperty["zenny"] = g_NtlTSString
