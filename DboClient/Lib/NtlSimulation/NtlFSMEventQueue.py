# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMEventQueue.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMEventQueue.cpp` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMEventQueue import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    #///////////////////////////////////////////////////////////////////////////////////////////////
    #///////////////////////////////////////////////////////////////////////////////////////////////

    def DEFINITION_MEMORY_POOL(arg0):

        def __init__(self):
            pass  # TODO(snake): port the rest of this


def __del__(self):
    RemoveAll()

def Push(self, pMsg, pData, iLen) -> None:
    NTL_FUNCTION("CNtlFSMEventQueue::Push")

    NTL_ASSERTE(iLen < NLT_FSM_EVENT_DATA_LEN)

    pEventData = NTL_NEW CNtlFSMEventData
    pEventData.msg.Id = pMsg.Id
    pEventData.msg.pData = pEventData.chData
    if iLen > 0 and pData != None:
        memcpy(pEventData.chData, pData, iLen)

    pEventData.iDataLen = iLen

    m_listEvent.push_back(pEventData)

    NTL_RETURNVOID()

def Pop(self) -> "CNtlFSMEventData":
    if m_listEvent.size() == 0:
        return None

    list.iterator it = m_listEvent.begin()
    pEventData = (*it)
    m_listEvent.erase(it)

    return pEventData

def RemoveAll(self) -> None:
    NTL_FUNCTION("CNtlFSMEventQueue::RemoveAll")

    list.iterator it
    for it in range(m_listEvent.begin(), m_listEvent.end()):
        pData = (*it)

        NTL_DELETE( pData )

    m_listEvent.clear()

    NTL_RETURNVOID()

def IsEventExist(self) -> "RwBool":
    if m_listEvent.empty():
        return False

    return True
