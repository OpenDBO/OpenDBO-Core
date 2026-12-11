# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSItemUse.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSItemUse.cpp` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSItemUse import *  # noqa: F403 (it is fine)


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_uiItemIdx( 0xffffffff ),
        m_eItemTargetType( eEVENT_ITEM_TARGET_TYPE_ALL ),
m_uiItemTargetIdx( 0xffffffff )

def SetItemIdx(self, uiItemIdx) -> None:
    m_uiItemIdx = uiItemIdx

def SetItemTargetType(self, eItemTargetType) -> None:
    m_eItemTargetType = eItemTargetType

def SetItemTargetIdx(self, uiItemTargetIdx) -> None:
    m_uiItemTargetIdx = uiItemTargetIdx

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "idx" ):
        SetItemIdx( clProperty.GetValueAsInt( "idx" ) )

    if clProperty.IsExist( "ttype" ):
        SetItemTargetType( clProperty.GetValueAsInt( "ttype" ) )

    if clProperty.IsExist( "tidx" ):
        SetItemTargetIdx( clProperty.GetValueAsInt( "tidx" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetItemIdx() )
    clProperty.m_defProperty["idx"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetItemTargetType() )
    clProperty.m_defProperty["ttype"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetItemTargetIdx() )
    clProperty.m_defProperty["tidx"] = g_NtlTSString
