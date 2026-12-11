# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlSchedule.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlSchedule.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

CScheduler = object  # forward declaration (python: "what is a forward declaration")
CScheduleElement = object  # forward declaration (python: "what is a forward declaration")

class ESCHEDULE_STEP(IntEnum):
    ESCHEDULE_STEP_NONE = auto()
    ESCHEDULE_STEP_BEGIN = auto()
    ESCHEDULE_STEP_SCHEDULING = auto()
    ESCHEDULE_STEP_END = auto()

class CScheduler:
    # public:  (we are all consenting adults here)
    LIST_ELE = list
    LIST_ELE_IT = LIST_ELE.iterator

    # protected:  (we are all consenting adults here)
    self.m_listScheduleElement: "LIST_ELE" = None
    self.m_fElapsedTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Scheduling(self, fElapsedTime) -> "RwBool": ...
    def SchedulingProcess(self) -> "RwBool": ...
    def RemovePresentSchedule(self) -> None: ...

    def AddSchedule(self, pNewScheduleElement) -> None: ...
    def RemoveSchedule(self, iPrimaryKey) -> None: ...
    def ClearSchedule(self) -> None: ...

    def GetFirstScedule(self) -> "CScheduleElement": ...

class CScheduleElement:
    # protected:  (we are all consenting adults here)
    self.m_iPrimaryKey: "RwInt32" = None
    self.m_fUsedTime: "RwReal" = None
    self.m_eScheduleStep: "ESCHEDULE_STEP" = None


    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime): ...
    def __del__(self): ...

    def GetPrimaryKey(self) -> "RwInt32":
        return m_iPrimaryKey
    def GetUsedTime(self) -> "RwReal":
        return m_fUsedTime
    def GetScheduleStep(self) -> "ESCHEDULE_STEP":
        return m_eScheduleStep

    # 스케쥴링 준비.
    # RETURN : TRUE(준비성공)
    #			FALSE(준비실패) - Scheduler의 List에서 제거 된다.
    @abstractmethod
    def Begin(self) -> "RwBool": ...

    # 스케쥴링을 실행.
    # RETURN : TRUE(다음에 다시 한번 호출을 요구할때)
    #          FALSE(스케쥴링 할 것이 없을 경우나 스케쥴링이 끝날 경우)
    @abstractmethod
    def Scheduling(self) -> "RwBool": ...

    # 스케쥴링의 종료.
    # RETURN : 스케쥴링이 끝나고 나서 호출된다. RETURN의 의미는 없다.
    #          호출된 후 Scheduler의 List에서 제거 된다.
    @abstractmethod
    def End(self) -> "RwBool": ...

    # friend class CScheduler  (python has no friends)
