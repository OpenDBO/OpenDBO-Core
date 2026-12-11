# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContProposal.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContProposal.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContProposal import *  # noqa: F403 (it is fine)


#
# Proposal container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_bDspSummary = True

        m_uiTitle = 0xffffffff
        m_uiArea = 0xffffffff
        m_uiGoal = 0xffffffff
        m_uiGrade = 0xffffffff
        m_eGradeType = eGRADE_TYPE_INVALID
        m_uiSort = 0xffffffff
        m_uiContents = 0xffffffff
        m_tcReward = NTL_TS_TC_ID_INVALID

        m_tcOk = NTL_TS_TC_ID_INVALID
        m_tcCancel = NTL_TS_TC_ID_INVALID

def SetDisplaySummary(self, bShow) -> None:
    m_bDspSummary = bShow

def SetTitle(self, uiTitle) -> None:
    m_uiTitle = uiTitle

def SetArea(self, uiArea) -> None:
    m_uiArea = uiArea

def SetGoal(self, uiGoal) -> None:
    m_uiGoal = uiGoal

def SetGrade(self, uiGrade) -> None:
    m_uiGrade = uiGrade

def SetGradeType(self, eGradeType) -> None:
    m_eGradeType = eGradeType

def SetSort(self, uiSort) -> None:
    m_uiSort = uiSort

def SetContents(self, uiContents) -> None:
    m_uiContents = uiContents

def SetReward(self, tcId) -> None:
    m_tcReward = tcId

def SetOkLink(self, tcId) -> None:
    m_tcOk = tcId

def SetCancelLink(self, tcId) -> None:
    m_tcCancel = tcId

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "ds" ):
        SetDisplaySummary( clProperty.GetValueAsInt( "ds" ) ? True : False )

    if clProperty.IsExist( "title" ):
        SetTitle( clProperty.GetValueAsInt( "title" ) )

    if clProperty.IsExist( "area" ):
        SetArea( clProperty.GetValueAsInt( "area" ) )

    if clProperty.IsExist( "goal" ):
        SetGoal( clProperty.GetValueAsInt( "goal" ) )

    if clProperty.IsExist( "grade" ):
        SetGrade( clProperty.GetValueAsInt( "grade" ) )

    if clProperty.IsExist( "gtype" ):
        SetGradeType( clProperty.GetValueAsInt( "gtype" ) )

    if clProperty.IsExist( "sort" ):
        SetSort( clProperty.GetValueAsInt( "sort" ) )

    if clProperty.IsExist( "cont" ):
        SetContents( clProperty.GetValueAsInt( "cont" ) )

    if clProperty.IsExist( "rwd" ):
        SetReward( clProperty.GetValueAsInt( "rwd" ) )

    if clProperty.IsExist( "oklnk" ):
        SetOkLink( clProperty.GetValueAsInt( "oklnk" ) )
    if clProperty.IsExist( "cancellnk" ):
        SetCancelLink( clProperty.GetValueAsInt( "cancellnk" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetDisplaySummary() ? 1 : 0 )
    clProperty.m_defProperty["ds"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetTitle() )
    clProperty.m_defProperty["title"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetArea() )
    clProperty.m_defProperty["area"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetGoal() )
    clProperty.m_defProperty["goal"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetGrade() )
    clProperty.m_defProperty["grade"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetGradeType() )
    clProperty.m_defProperty["gtype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSort() )
    clProperty.m_defProperty["sort"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetContents() )
    clProperty.m_defProperty["cont"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetReward() )
    clProperty.m_defProperty["rwd"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetOkLink() )
    clProperty.m_defProperty["oklnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetCancelLink() )
    clProperty.m_defProperty["cancellnk"] = g_NtlTSString
