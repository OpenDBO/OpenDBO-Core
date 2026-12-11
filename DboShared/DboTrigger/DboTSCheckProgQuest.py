# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCheckProgQuest.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCheckProgQuest.cpp` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCheckProgQuest import *  # noqa: F403 (it is fine)


#
# Check progress quest condition


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_tQuestID( NTL_TS_T_ID_INVALID ), m_tNOT(FALSE)

def SetQuestID(self, tQID) -> None:
    m_tQuestID = tQID

def SetNOT(self, tNOT) -> None:
    m_tNOT = tNOT

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "qid" ):
        SetQuestID( clProperty.GetValueAsInt( "qid" ) )
    if clProperty.IsExist( "not" ):
        SetNOT( clProperty.GetValueAsInt( "not" ) )

def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSCond.TakeScriptDataForScript( clProperty )

    sprintf_s( g_NtlTSString, "%d", GetQuestID() )
    clProperty.m_defProperty["qid"] = g_NtlTSString

    sprintf_s( g_NtlTSString, "%d", GetNOT() )
    clProperty.m_defProperty["not"] = g_NtlTSString
