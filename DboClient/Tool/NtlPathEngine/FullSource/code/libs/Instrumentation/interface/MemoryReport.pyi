# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Instrumentation/interface/MemoryReport.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Instrumentation/interface/MemoryReport.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MEMORY_REPORTS_INCLUDED  (preprocessor? i barely know her)
MEMORY_REPORTS_INCLUDED = True

# #ifdef MEMORY_REPORTS_ON

from libs.Instrumentation.interface.Log import *  # noqa: F403 (it is fine)

def GetTotalMemoryAllocated() -> "tUnsigned32": ...

class cMemoryReportScope:
    self._allocatedAtStart: "tUnsigned32" = None
    self._id: "char" = None

    # public:  (we are all consenting adults here)

    def __init__(self, id):
        _allocatedAtStart = GetTotalMemoryAllocated()
        _id = id
    def __del__(self):
        allocated = GetTotalMemoryAllocated()
        if allocated > _allocatedAtStart:
            allocated -= _allocatedAtStart
            Log("MEMORY ALLOCATED FOR '")
        else:
            allocated = _allocatedAtStart - allocated
            Log("MEMORY FREED FOR '")
        Log(_id)
        Log("' = ")
        Log(allocated)
        Log("\n")

MEMORY_REPORT_SCOPE = lambda id: cMemoryReportScope memory_report_scope_object(id)

# #else // MEMORY_REPORTS_ON

MEMORY_REPORT_SCOPE = lambda id: do{}while(0)

# #endif // MEMORY_REPORTS_ON

# #endif // include guard
