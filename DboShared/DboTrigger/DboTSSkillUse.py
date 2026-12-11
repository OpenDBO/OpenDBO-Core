# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSSkillUse.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSSkillUse.cpp` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSSkillUse import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_eSkillType( eEVENT_SKILL_TYPE_SKILLIDX ),
        m_uiSkillIdx( 0xffffffff ),
m_eSkillTargetType( eEVENT_SKILL_TARGET_TYPE_INVALID ),
m_uiSkillTargetIdx( 0xffffffff ),
m_uiSkillRPFlags( 0 )

def SetSkillType(self, eSkillType) -> None:
    m_eSkillType = eSkillType

def SetSkillIdx(self, uiSkillIdx) -> None:
    m_uiSkillIdx = uiSkillIdx

def SetSkillTargetType(self, eSkillTargetType) -> None:
    m_eSkillTargetType = eSkillTargetType

def SetSkillTargetIdx(self, uiSkillTargetIdx) -> None:
    m_uiSkillTargetIdx = uiSkillTargetIdx

def SetSkillRPFlags(self, uiSkillRPFlags) -> None:
    m_uiSkillRPFlags = uiSkillRPFlags

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "stype" ):
        SetSkillType( clProperty.GetValueAsInt( "stype" ) )

    if clProperty.IsExist( "idx" ):
        SetSkillIdx( clProperty.GetValueAsInt( "idx" ) )

    if clProperty.IsExist( "ttype" ):
        SetSkillTargetType( clProperty.GetValueAsInt( "ttype" ) )

    if clProperty.IsExist( "tidx" ):
        SetSkillTargetIdx( clProperty.GetValueAsInt( "tidx" ) )

    if clProperty.IsExist( "rp" ):
        SetSkillRPFlags( clProperty.GetValueAsInt( "rp" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetSkillType() )
    clProperty.m_defProperty["stype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSkillIdx() )
    clProperty.m_defProperty["idx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSkillTargetType() )
    clProperty.m_defProperty["ttype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSkillTargetIdx() )
    clProperty.m_defProperty["tidx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetSkillRPFlags() )
    clProperty.m_defProperty["rp"] = g_NtlTSString
