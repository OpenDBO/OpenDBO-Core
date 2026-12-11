# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContGAct.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContGAct.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContGAct import *  # noqa: F403 (it is fine)


#
# General action container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tcNextLinkId( NTL_TS_TC_ID_INVALID ),
        m_tcErrorLinkId( NTL_TS_TC_ID_INVALID )

def AttachNextLink(self, tcId) -> "bool":
    if NTL_TS_TC_ID_INVALID != m_tcNextLinkId:
        CNtlTSLog.Log( "The next link count of the general action container have only one. [%s]", TS_CODE_TRACE() )
        return False

    m_tcNextLinkId = tcId

    return True

def DetachNextLink(self) -> None:
    m_tcNextLinkId = NTL_TS_TC_ID_INVALID

def AttachErrorLink(self, tcId) -> "bool":
    if NTL_TS_TC_ID_INVALID != m_tcErrorLinkId:
        CNtlTSLog.Log( "The error link count of the general action container have only one. [%s]", TS_CODE_TRACE() )
        return False

    m_tcErrorLinkId = tcId

    return True

def DetachErrorLink(self) -> None:
    m_tcErrorLinkId = NTL_TS_TC_ID_INVALID

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "nextlnk" ):
        AttachNextLink( clProperty.GetValueAsInt( "nextlnk" ) )

    if clProperty.IsExist( "elnk" ):
        AttachErrorLink( clProperty.GetValueAsInt( "elnk" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetNextLinkID() )
    clProperty.m_defProperty["nextlnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetErrorLinkID() )
    clProperty.m_defProperty["elnk"] = g_NtlTSString
