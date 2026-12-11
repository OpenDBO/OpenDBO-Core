# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActTelecast.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActTelecast.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActTelecast import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eType( eTSTELECAST_TYPE_TIME ),
        m_uiNPCTblIdx( 0xffffffff ),
m_byMessageType( 0xff ),
m_uiSpeechTblIdx( 0xffffffff ),
m_uiDisplayTime( 0 )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetTelecastType( clProperty.GetValueAsInt( "type" ) )

    if clProperty.IsExist( "npcidx" ):
        SetNPCTableIndex( clProperty.GetValueAsInt( "npcidx" ) )

    if clProperty.IsExist( "msgtype" ):
        SetMessageType(clProperty.GetValueAsInt( "msgtype" ) )

    if clProperty.IsExist( "speechidx" ):
        SetSpeechTableIndex( clProperty.GetValueAsInt( "speechidx" ) )

    if clProperty.IsExist( "dsptime" ):
        SetDisplayTime( clProperty.GetValueAsInt( "dsptime" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetTelecastType() )
    clProperty.m_defProperty["type"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNPCTableIndex() )
    clProperty.m_defProperty["npcidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetMessageType() )
    clProperty.m_defProperty["msgtype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSpeechTableIndex() )
    clProperty.m_defProperty["speechidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetDisplayTime() )
    clProperty.m_defProperty["dsptime"] = g_NtlTSString
