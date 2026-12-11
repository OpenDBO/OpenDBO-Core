# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Instrumentation/interface/Profiler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Instrumentation/interface/Profiler.h` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PROFILER_INCLUDED  (preprocessor? i barely know her)
PROFILER_INCLUDED = True

from platform_common.Timer import *  # noqa: F403 (it is fine)

PROFILER_TIMER_SHIFT = 8

cProfile = object  # forward declaration (python: "what is a forward declaration")

from common.STL.vector import *  # noqa: F403 (it is fine)

class cProfile:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def init(self, id) -> None:
        m_children.clear()
        m_id=id
        m_time=0.0
        m_count=0
    self.m_id: "char" = None
    self.m_time: "double" = None
    self.m_count: "tSigned32" = None
    self.m_children: "list" = None
    def refChild(self, id) -> "cProfile": ...
    def addRemainderEntries(self) -> None: ...

PROFILE_OFFSET_LOW = 0
PROFILE_OFFSET_EXIT_SIZE = 1
PROFILE_OFFSET_ID = 1
PROFILE_OFFSET_ENTRY_SIZE = 1 + len(const char*) / len(tUnsigned32)
PROFILE_OFFSET_MAXIMUM_SIZE = PROFILE_OFFSET_ENTRY_SIZE

class cProfileBuffer:
    self.m_buffer: "list" = None
    self.m_pos: "tSigned32" = None
    self.m_last_valid_pos: "tSigned32" = None

    tUnsigned32 m_start_high, m_start_low
    self.m_was_stopped: "bool" = None
    tUnsigned32 m_stop_high, m_stop_low

    def build(self, start_pos, profile, overflow_counter) -> "tSigned32": ...

    def isExit(self, pos) -> "bool": ...
    def getTime(self, pos) -> "double": ...
    def incrementPastEntry(self, pos) -> None: ...
    def incrementPastExit(self, pos) -> None: ...
    def incrementPastEntry(self, pos, overflow_counter) -> None: ...
    def incrementPastExit(self, pos, overflow_counter) -> None: ...
    def getID(self, pos) -> "char": ...
    def isEndMarker(self, pos) -> "bool": ...
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def start(self, requested_buffer_size) -> None: ...
    def stop(self) -> None: ...

    def bufferFull(self) -> "bool": ...

    def bufferFilledBeforeStop(self) -> "bool":
        return bufferFull() and not m_was_stopped

    def getTotalTime(self) -> "double": ...

    def sectionEnters(self, id) -> None:
        if m_pos <= m_last_valid_pos:
            tUnsigned32 high, low
            DoRDTSC(high, low)
            low = ((low >> PROFILER_TIMER_SHIFT) | (high << (32 - PROFILER_TIMER_SHIFT)))
            m_buffer[m_pos + PROFILE_OFFSET_LOW] = (low & 0xfffffffe)
            *char(m_buffer[m_pos + PROFILE_OFFSET_ID]) = id
            m_pos += PROFILE_OFFSET_ENTRY_SIZE
    def sectionExits(self) -> None:
        if m_pos <= m_last_valid_pos:
            tUnsigned32 high, low
            DoRDTSC(high, low)
            low = ((low >> PROFILER_TIMER_SHIFT) | (high << (32 - PROFILER_TIMER_SHIFT)))
            m_buffer[m_pos+PROFILE_OFFSET_LOW] = (low | 1)
            m_pos+=PROFILE_OFFSET_EXIT_SIZE

    def build(self, profile) -> None: ...

    self._theInstance: "cProfileBuffer" = None
    def initInstance(self) -> None: ...
    def destroyInstance(self) -> None: ...

# #ifdef PROFILING_ON

class cProfilerScope:
    # public:  (we are all consenting adults here)
    def __init__(self, id):
        cProfileBuffer._theInstance.sectionEnters(id)
    def __del__(self):
        cProfileBuffer._theInstance.sectionExits()

PROFILER_ENTERS = lambda id: do{cProfileBuffer._theInstance.sectionEnters(id);}while(0)
PROFILER_EXITS = do{cProfileBuffer._theInstance.sectionExits();}while(0)
PROFILER_CHANGES = lambda id_after: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    {\
cProfileBuffer._theInstance.sectionExits();\
cProfileBuffer._theInstance.sectionEnters(id_after);\
while 0:
    PROFILER_SCOPE = lambda id: cProfilerScope profiler_scope_object(id);

    # #else

    PROFILER_ENTERS = lambda id: do{}while(0)
    PROFILER_EXITS = do{}while(0)
    PROFILER_CHANGES = lambda id_after: do{}while(0)
    PROFILER_SCOPE = lambda id: do{}while(0)

    # #endif

    PROFILER_START = lambda buffer_size: do{cProfileBuffer._theInstance.start(buffer_size);}while(0)
    PROFILER_STOP = do{cProfileBuffer._theInstance.stop();}while(0)

    # #endif // include guard PROFILER_INCLUDED
