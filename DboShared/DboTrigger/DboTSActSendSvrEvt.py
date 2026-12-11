# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActSendSvrEvt.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActSendSvrEvt.cpp` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActSendSvrEvt import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiType( 0 ),
        m_byTriggerType( TS_TYPE_INVALID ),
m_uiEvtID( 0xffffffff ),
m_uiTblIdx( 0xffffffff ),
m_uiEvtSendType( 0 ),
m_fEvtSendType_Radius( 0. )

def SetSvrEvtType(self, uiType) -> None:
    m_uiType = uiType

def SetSvrEvtTriggerType(self, byTriggerType) -> None:
    m_byTriggerType = byTriggerType

def SetSvrEvtID(self, uiEvtID) -> None:
    m_uiEvtID = uiEvtID

def SetTblIdx(self, uiTblIdx) -> None:
    m_uiTblIdx = uiTblIdx

def SetEvtSendType(self, uiEvtSendType) -> None:
    m_uiEvtSendType = uiEvtSendType

def SetEvtSendType_Radius(self, fRadius) -> None:
    m_fEvtSendType_Radius = fRadius

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "type" ):
        SetSvrEvtType( clProperty.GetValueAsInt( "type" ) )

    if clProperty.IsExist( "ttype" ):
        SetSvrEvtTriggerType( clProperty.GetValueAsInt( "ttype" ) )

    if clProperty.IsExist( "id" ):
        SetSvrEvtID( clProperty.GetValueAsInt( "id" ) )

    if clProperty.IsExist( "tblidx" ):
        SetTblIdx( clProperty.GetValueAsInt( "tblidx" ) )

    if clProperty.IsExist( "stype" ):
        SetEvtSendType( clProperty.GetValueAsInt( "stype" ) )

    if clProperty.IsExist( "stradius" ):
        SetEvtSendType_Radius( atof( clProperty.GetValue( "stradius" ).c_str() ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetSvrEvtType() )
    clProperty.m_defProperty["type"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSvrEvtTriggerType() )
    clProperty.m_defProperty["ttype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSvrEvtID() )
    clProperty.m_defProperty["id"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTblIdx() )
    clProperty.m_defProperty["tblidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetEvtSendType() )
    clProperty.m_defProperty["stype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%f", GetEvtSendType_Radius() )
    clProperty.m_defProperty["stradius"] = g_NtlTSString
