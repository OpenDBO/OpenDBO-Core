# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/PacketEvent.py

Python module, lovingly hand-ported from `NtlLib/Server/servercommon/PacketEvent.cpp` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from PacketEvent import *  # noqa: F403 (it is fine)
from NtlServerApp import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)
from NtlSession import *  # noqa: F403 (it is fine)


def __init__(self):
    Init()

def __del__(self):
    Destroy()


def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    ReleaseEvent()


def ReleaseEvent(self) -> None:
    while True:  # was: for(CPacketEventObj* j = (CPacketEventObj*)m_processQueue.PopFront(); j; j = (CPacketEventObj*)m_processQueue.PopFront())  TODO(snake): figure out what this loop does
        SAFE_DELETE(j)

    m_eventQueueMutex.Lock()

    while True:  # was: for(CPacketEventObj* j = (CPacketEventObj*)m_eventQueue.PopFront(); j; j = (CPacketEventObj*)m_eventQueue.PopFront())  TODO(snake): figure out what this loop does
        SAFE_DELETE(j)

    m_eventQueueMutex.Unlock()


def ProcessEventQueue(self) -> None:
    m_eventQueueMutex.Lock()

    m_eventQueue.Move(m_processQueue)

    m_eventQueueMutex.Unlock()

    ProcessEvent()


def PostEvent(self, pEvent) -> None:
    m_eventQueueMutex.Lock()
    m_eventQueue.PushBack(pEvent)
    m_eventQueueMutex.Unlock()

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)
def ProcessEvent(self) -> None:
    LARGE_INTEGER freq, start, end
    nPackets = m_processQueue.GetCount()

    QueryPerformanceFrequency(freq)
    QueryPerformanceCounter(start)

    while True:  # was: for(CPacketEventObj* pEvent = (CPacketEventObj*)m_processQueue.GetFirst(); pEvent; pEvent = (CPacketEventObj*)m_processQueue.GetFirst())  TODO(snake): figure out what this loop does
        #if this dont work fine then use version 2
        if pEvent.GetSession().GetUniqueHandle() != INVALID_HSESSION and pEvent.GetUniqueSessionID() == pEvent.GetSession().GetUniqueHandle():
            #	sNTLPACKETHEADER * pHeader = (sNTLPACKETHEADER *)pEvent->GetPacket()->GetPacketData();
            #	printf("pEvent->GetUniqueSessionID() %u, %s, wOpCode %u \n", pEvent->GetUniqueSessionID(), NtlGetPacketName(pHeader->wOpCode), pHeader->wOpCode);
            pEvent.Call()

        m_processQueue.PopFront()
        SAFE_DELETE(pEvent)

    QueryPerformanceCounter(end)

    fTimeDif = ((end.QuadPart - start.QuadPart)) * 1000. / (freq.QuadPart)
    if fTimeDif > 50.0:
        ERR_LOG(LOG_SYSTEM, "INFO: Processing session packets took longer than 50 ms. Duration (ms) required: %f, packets %u", fTimeDif, nPackets)
