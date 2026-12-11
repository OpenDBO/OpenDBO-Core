# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContGCond.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContGCond.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContGCond import *  # noqa: F403 (it is fine)


#
# General condition container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tcYesId( NTL_TS_TC_ID_INVALID ),
        m_tcNoId( NTL_TS_TC_ID_INVALID ),
m_bRewardMark( False )

def SetRewardMark(self, bRewardMark) -> None:
    m_bRewardMark = bRewardMark

def AttachYesLinkID(self, tcId) -> "bool":
    if NTL_TS_TC_ID_INVALID != m_tcYesId:
        CNtlTSLog.Log( "the yes container have only one. Info[%d]. [%s]", tcId, TS_CODE_TRACE() )
        return False

    m_tcYesId = tcId

    return True

def DetachYesLinkID(self) -> None:
    m_tcYesId = NTL_TS_TC_ID_INVALID

def AttachNoLinkID(self, tcId) -> "bool":
    if NTL_TS_TC_ID_INVALID != m_tcNoId:
        CNtlTSLog.Log( "The no container have only one. Info[%d]. [%s]", tcId, TS_CODE_TRACE() )
        return False

    m_tcNoId = tcId

    return True

def DetachNoLinkID(self) -> None:
    m_tcNoId = NTL_TS_TC_ID_INVALID

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "yeslnk" ):
        AttachYesLinkID( clProperty.GetValueAsInt( "yeslnk" ) )

    if clProperty.IsExist( "nolnk" ):
        AttachNoLinkID( clProperty.GetValueAsInt( "nolnk" ) )

    if clProperty.IsExist( "rm" ):
        SetRewardMark( clProperty.GetValueAsInt( "rm" ) ? True : False )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetYesLinkID() )
    clProperty.m_defProperty["yeslnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNoLinkID() )
    clProperty.m_defProperty["nolnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", IsRewardMark() ? 1 : 0 )
    clProperty.m_defProperty["rm"] = g_NtlTSString
