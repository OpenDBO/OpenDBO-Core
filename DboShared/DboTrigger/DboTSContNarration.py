# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContNarration.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSContNarration.cpp` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSContNarration import *  # noqa: F403 (it is fine)


#
# Narration container


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_eProgState = eNARRATION_PROGRESS_STATE_START
        m_eOwnerType = eNARRATION_OWNER_NPC
        m_uiOwnerIdx = 0xffffffff
        m_eOwnerState = eNARRATION_OWNER_STATE_1
        m_eDialogDirType = eNARRATION_DIALOG_DIR_TYPE_NORMAL
        m_uiDialog = 0xffffffff
        m_eGUIType = eNARRATION_GUI_TYPE_NORMAL
        m_uiMaxLifeTime = 0xffffffff

        m_tcOkLink = NTL_TS_TC_ID_INVALID
        m_tcCancelLink = NTL_TS_TC_ID_INVALID
        m_tcLogInLink = NTL_TS_TC_ID_INVALID

def SetProgressState(self, eState) -> None:
    m_eProgState = eState

def SetOwnerType(self, eType) -> None:
    m_eOwnerType = eType

def SetOwnerIdx(self, uiIdx) -> None:
    m_uiOwnerIdx = uiIdx

def SetOwnerState(self, eState) -> None:
    m_eOwnerState = eState

def SetDialogDirType(self, eType) -> None:
    m_eDialogDirType = eType

def SetDialog(self, uiDialog) -> None:
    m_uiDialog = uiDialog

def SetGUIType(self, eType) -> None:
    m_eGUIType = eType

def SetMaxLifeTime(self, uiMaxLifeTime) -> None:
    m_uiMaxLifeTime = uiMaxLifeTime

def SetOkLink(self, tcId) -> None:
    m_tcOkLink = tcId

def SetCancelLink(self, tcId) -> None:
    m_tcCancelLink = tcId

def SetLogInLink(self, tcId) -> None:
    m_tcLogInLink = tcId

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "pt" ):
        SetProgressState( clProperty.GetValueAsInt( "pt" ) )

    if clProperty.IsExist( "ot" ):
        SetOwnerType( clProperty.GetValueAsInt( "ot" ) )

    if clProperty.IsExist( "oi" ):
        SetOwnerIdx( clProperty.GetValueAsInt( "oi" ) )

    if clProperty.IsExist( "os" ):
        SetOwnerState( clProperty.GetValueAsInt( "os" ) )

    if clProperty.IsExist( "dt" ):
        SetDialogDirType( clProperty.GetValueAsInt( "dt" ) )

    if clProperty.IsExist( "dg" ):
        SetDialog( clProperty.GetValueAsInt( "dg" ) )

    if clProperty.IsExist( "gt" ):
        SetGUIType( clProperty.GetValueAsInt( "gt" ) )

    if clProperty.IsExist( "mlt" ):
        SetMaxLifeTime( clProperty.GetValueAsInt( "mlt" ) )

    if clProperty.IsExist( "oklnk" ):
        SetOkLink( clProperty.GetValueAsInt( "oklnk" ) )

    if clProperty.IsExist( "cancellnk" ):
        SetCancelLink( clProperty.GetValueAsInt( "cancellnk" ) )

    if clProperty.IsExist( "lilnk" ):
        SetLogInLink( clProperty.GetValueAsInt( "lilnk" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCont.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetProgressState() )
    clProperty.m_defProperty["pt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetOwnerType() )
    clProperty.m_defProperty["ot"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetOwnerIdx() )
    clProperty.m_defProperty["oi"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetOwnerState() )
    clProperty.m_defProperty["os"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetDialogDirType() )
    clProperty.m_defProperty["dt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetDialog() )
    clProperty.m_defProperty["dg"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetGUIType() )
    clProperty.m_defProperty["gt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetMaxLifeTime() )
    clProperty.m_defProperty["mlt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetOkLink() )
    clProperty.m_defProperty["oklnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetCancelLink() )
    clProperty.m_defProperty["cancellnk"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetLogInLink() )
    clProperty.m_defProperty["lilnk"] = g_NtlTSString
