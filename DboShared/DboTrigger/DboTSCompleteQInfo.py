# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCompleteQInfo.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSCompleteQInfo.cpp` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSCompleteQInfo import *  # noqa: F403 (it is fine)


#
# Completion quest info



def __init__(self):
    memset( m_stCQInfo, 0, len( sCOMPLETE_QUEST_INFO ) )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetCompletedQInfo(self, stCQInfo) -> None:
    memcpy( m_stCQInfo, stCQInfo, len( sCOMPLETE_QUEST_INFO ) )

def HasBeenClearQuest(self, tId) -> "bool":
    if tId >= eQUEST_ID_RANGE_QUEST_MAX:
        print( "Over the max quest id. Info[%d]. [%s]\n", tId, TS_CODE_TRACE() )
        return False

    c = m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE]
    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    if c & (eCOMPLETE_QUEST_STATE_CLEAR << nShift):
        return True

    return False

def SetClearQuest(self, tId, bOn) -> None:
    if tId >= eQUEST_ID_RANGE_QUEST_MAX:
        print( "Over the max quest id. Info[%d]. [%s]\n", tId, TS_CODE_TRACE() )
        return

    c = m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE]
    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    if bOn:
        c |= (eCOMPLETE_QUEST_STATE_CLEAR << nShift)
    else:
        c &= ~(eCOMPLETE_QUEST_STATE_CLEAR << nShift)

def SetAllFlagsClear(self, tId) -> None:
    if tId >= eQUEST_ID_RANGE_QUEST_MAX:
        CNtlTSLog.Log( "Over the max quest id. Info[%d]. [%s]", tId, TS_CODE_TRACE() )
        return

    c = m_stCQInfo.abyQCInfo[tId / eCOMPLETE_QUEST_QUEST_PER_BYTE]
    nShift = (tId % eCOMPLETE_QUEST_QUEST_PER_BYTE) * eCOMPLETE_QUEST_STATE_MAX

    c &= ~(eCOMPLETE_QUEST_STATE_CLEAR << nShift)

def InitQuest(self, tStartId, tEndId) -> None:
    for i in range(tStartId, tEndId):
        SetAllFlagsClear( i )


def GetCompletedQBitInfo(self, nPos) -> "sCOMPLETE_QUEST_BIT_INFO":
    #sCOMPLETE_QUEST_BIT_INFO* pabyQCBitInfo;
    #::CopyMemory( pabyQCBitInfo, &GetCompletedQInfo().abyQCInfo[ nPos * eCOMPLETE_QUEST_QUEST_PER_STRUCT ], sizeof(sCOMPLETE_QUEST_BIT_INFO) );
    return (sCOMPLETE_QUEST_BIT_INFO*)&m_stCQInfo.abyQCInfo[ nPos * eCOMPLETE_QUEST_QUEST_PER_STRUCT/eCOMPLETE_QUEST_QUEST_PER_BYTE ]
