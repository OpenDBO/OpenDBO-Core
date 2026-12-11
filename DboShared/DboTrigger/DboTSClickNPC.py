# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSClickNPC.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSClickNPC.cpp` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSClickNPC import *  # noqa: F403 (it is fine)


#
# Click NPC event


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def GetNPCIdx(self) -> "int":
    m_itNPCIdx = m_defNPCIdx.begin()
    if m_itNPCIdx == m_defNPCIdx.end():
        return 0
    return *m_itNPCIdx

def NextNPCIdx(self) -> "int":
    m_itNPCIdx += 1
    if m_itNPCIdx == m_defNPCIdx.end():
        return 0
    return *m_itNPCIdx

def AttachNPCIdx(self, NPCId) -> "bool":
    if INVALID_TBLIDX == NPCId:
        print( "Can not attach the invalid NPC id. ParamInfo[%d]. [%s]", NPCId, TS_CODE_TRACE() )
        return False

    m_defNPCIdx.push_back( NPCId )

    return True

def DetachNPCIdx(self, NPCId) -> None:
    if INVALID_TBLIDX == NPCId:
        print( "Can not detach the invalid NPC id. ParamInfo[%d]. [%s]", NPCId, TS_CODE_TRACE() )
        return

    it = std.find( m_defNPCIdx.begin(), m_defNPCIdx.end(), NPCId )
    if it != m_defNPCIdx.end():
        m_defNPCIdx.erase( it )
    else:
        print( "Can not find the NPC id. ParamInfo[%d]. [%s]", NPCId, TS_CODE_TRACE() )

def ParsingNPCIdx(self, strContents) -> "bool":
    strNum: "str" = None

    cit = strContents.begin()
    while True:  # was: for(; cit != strContents.end(); ++cit)  TODO(snake): figure out what this loop does
        if ';' == *cit:
            m_defNPCIdx.push_back( atoi( strNum.c_str() ) )
            strNum.clear()
        elif ' ' == *cit:
            continue
        elif '0' > *cit or '9' < *cit:
            m_defNPCIdx.clear()

            print( "The link info must have to be NUMERIC" )

            return False
        else:
            strNum += *cit

    if not strNum.empty():
        m_defNPCIdx.push_back( atoi( strNum.c_str() ) )

    return True

def ApplyScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.ApplyScriptDataForScript( clProperty )

    if clProperty.IsExist( "npcidx" ):
        strNextnpcid = clProperty.GetValue( "npcidx" )
        ParsingNPCIdx( strNextnpcid )


def TakeScriptDataForScript(self, clProperty) -> None:
    CNtlTSEvent.TakeScriptDataForScript( clProperty )

    if not m_defNPCIdx.empty():
        strPreLnk: "str" = None
        it = m_defNPCIdx.begin()
        while True:  # was: for(; it != m_defNPCIdx.end(); ++it)  TODO(snake): figure out what this loop does
            sprintf_s( g_NtlTSString, "%d", *it )
            strPreLnk += g_NtlTSString
            strPreLnk += "
            "

        clProperty.m_defProperty["npcidx"] = strPreLnk
