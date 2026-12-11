# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlSchedule.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlSchedule.cpp` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from NtlSchedule import *  # noqa: F403 (it is fine)

def __init__(self):
    m_fElapsedTime = 0.0

def __del__(self):
    for it in range(m_listScheduleElement.begin(), m_listScheduleElement.end()):
        pScheduleElement = *it
        NTL_DELETE(pScheduleElement)
    m_listScheduleElement.clear()

def Scheduling(self, fElapsedTime) -> "RwBool":
    if not m_listScheduleElement.empty():
        m_fElapsedTime += fElapsedTime
        while m_fElapsedTime > 0.0:
            if GetFirstScedule():
                fTime = m_fElapsedTime - GetFirstScedule().GetUsedTime()
                if fTime > 0.0:
                    if SchedulingProcess():
                        m_fElapsedTime = fTime
                        continue
            break
        return True
    m_fElapsedTime = 0.0
    return False

def SchedulingProcess(self) -> "RwBool":
    pScheduleElement = None
    if m_listScheduleElement.empty():
        return False

    pScheduleElement = m_listScheduleElement.front()
    if pScheduleElement:
        match pScheduleElement.m_eScheduleStep:
            case ESCHEDULE_STEP_NONE:
                pScheduleElement.m_eScheduleStep = ESCHEDULE_STEP_BEGIN
            case ESCHEDULE_STEP_BEGIN:
                if not pScheduleElement.Begin():
                    RemovePresentSchedule()
                    break
            pScheduleElement.m_eScheduleStep = ESCHEDULE_STEP_SCHEDULING
            case ESCHEDULE_STEP_SCHEDULING:
                if pScheduleElement.Scheduling():
                    break
            pScheduleElement.m_eScheduleStep = ESCHEDULE_STEP_END
            case ESCHEDULE_STEP_END:
                pScheduleElement.End()
            RemovePresentSchedule()
            break
    return True

def RemovePresentSchedule(self) -> None:
    if not m_listScheduleElement.empty():
        pScheduleElement = m_listScheduleElement.front()
        NTL_DELETE(pScheduleElement)
        m_listScheduleElement.pop_front()

def AddSchedule(self, pNewScheduleElement) -> None:
    m_listScheduleElement.push_back(pNewScheduleElement)

def RemoveSchedule(self, iPrimaryKey) -> None:
    for it in range(m_listScheduleElement.begin(), m_listScheduleElement.end()):
        pScheduleElement = *it
        if iPrimaryKey == pScheduleElement.GetPrimaryKey():
            NTL_DELETE(pScheduleElement)
            m_listScheduleElement.erase(it)
            break

def ClearSchedule(self) -> None:
    for it in range(m_listScheduleElement.begin(), m_listScheduleElement.end()):
        pScheduleElement = *it
        NTL_DELETE(pScheduleElement)
    m_listScheduleElement.clear()

def GetFirstScedule(self) -> "CScheduleElement":
    if m_listScheduleElement.empty():
        return None
    return m_listScheduleElement.front()

#////////////////////////////////////////////////////////////////////////

def __init__(self, iPrimaryKey, fUsedTime):
    super().__init__()  # was a C++ initializer list: m_iPrimaryKey(iPrimaryKey)
    ,m_fUsedTime(fUsedTime)
,m_eScheduleStep(ESCHEDULE_STEP_NONE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

#////////////////////////////////////////////////////////////////////////
