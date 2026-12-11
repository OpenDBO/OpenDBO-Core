# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActNPCConv.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActNPCConv.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActNPCConv import *  # noqa: F403 (it is fine)


#
# NPC converation action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eNPCConvType( eNPCCONV_TYPE_DIALOGBOX ),
        m_uiNPCIdx( 0xffffffff ),
m_uiNPCConv( 0xffffffff )

def SetNPCConvType(self, eNPCConvType) -> None:
    m_eNPCConvType = eNPCConvType

def SetNPCConv(self, uiNPCConv) -> None:
    m_uiNPCConv = uiNPCConv

def SetNPCIdx(self, uiNPCIdx) -> None:
    m_uiNPCIdx = uiNPCIdx

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "idx" ):
        SetNPCIdx( clProperty.GetValueAsInt( "idx" ) )

    if clProperty.IsExist( "ctype" ):
        SetNPCConvType( clProperty.GetValueAsInt( "ctype" ) )

    if clProperty.IsExist( "conv" ):
        SetNPCConv( clProperty.GetValueAsInt( "conv" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetNPCIdx() )
    clProperty.m_defProperty["idx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNPCConvType() )
    clProperty.m_defProperty["ctype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNPCConv() )
    clProperty.m_defProperty["conv"] = g_NtlTSString
