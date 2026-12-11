# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActBroadMsg.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSActBroadMsg.cpp` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSActBroadMsg import *  # noqa: F403 (it is fine)


#
# Broad msg action


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eExcuteType( eBROAD_MSG_EXCUTION_TYPE_TIME ),
        m_eUIDirType( eBROAD_MSG_UI_DIR_TYPE_NORMAL ),
m_eUIShowHideDirType( eBROAD_MSG_UI_SHOWHIDE_DIR_TYPE_NORMAL ),
m_eUIBalloonShapeType( eBROAD_MSG_UI_BALLOON_SHAPE_TYPE_BC_NORMAL ),
m_eUISpeechDirType( eBROAD_MSG_UI_SPEECH_DIR_TYPE_NORMAL ),
m_eOwnerCondition( eBROAD_MSG_OWNER_CONDITION_1 ),
m_eOwnerType( eBROAD_MSG_OWNER_TYPE_NPC ),
m_uiOwnerTblIdx( 0xffffffff ),
m_uiQTextTblIdx( 0xffffffff ),
m_uiDisplayTime( 0xffffffff )

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "et" ):
        m_eExcuteType = clProperty.GetValueAsInt( "et" )
    if clProperty.IsExist( "uidt" ):
        m_eUIDirType = clProperty.GetValueAsInt( "uidt" )
    if clProperty.IsExist( "uisht" ):
        m_eUIShowHideDirType = clProperty.GetValueAsInt( "uisht" )
    if clProperty.IsExist( "uibst" ):
        m_eUIBalloonShapeType = clProperty.GetValueAsInt( "uibst" )
    if clProperty.IsExist( "uisdt" ):
        m_eUISpeechDirType = clProperty.GetValueAsInt( "uisdt" )
    if clProperty.IsExist( "oc" ):
        m_eOwnerCondition = clProperty.GetValueAsInt( "oc" )
    if clProperty.IsExist( "ot" ):
        m_eOwnerType = clProperty.GetValueAsInt( "ot" )
    if clProperty.IsExist( "oidx" ):
        m_uiOwnerTblIdx = clProperty.GetValueAsInt( "oidx" )
    if clProperty.IsExist( "oqtidx" ):
        m_uiQTextTblIdx = clProperty.GetValueAsInt( "oqtidx" )
    if clProperty.IsExist( "dt" ):
        m_uiDisplayTime = clProperty.GetValueAsInt( "dt" )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSAction.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", m_eExcuteType )
    clProperty.m_defProperty["et"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eUIDirType )
    clProperty.m_defProperty["uidt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eUIShowHideDirType )
    clProperty.m_defProperty["uisht"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eUIBalloonShapeType )
    clProperty.m_defProperty["uibst"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eUISpeechDirType )
    clProperty.m_defProperty["uisdt"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eOwnerCondition )
    clProperty.m_defProperty["oc"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_eOwnerType )
    clProperty.m_defProperty["ot"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiOwnerTblIdx )
    clProperty.m_defProperty["oidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiQTextTblIdx )
    clProperty.m_defProperty["oqtidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", m_uiDisplayTime )
    clProperty.m_defProperty["dt"] = g_NtlTSString
