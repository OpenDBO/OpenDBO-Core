# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/MemoryTracking_Interface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/MemoryTracking_Interface.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

def MemoryTrackingIsEnabled() -> "bool": ...
def GetTotalMemoryAllocated() -> "tUnsigned32": ...
def GetMaximumMemoryAllocated() -> "tUnsigned32": ...
def ResetMaximumMemoryAllocated() -> None: ...
def GetTotalNumberOfAllocations() -> "tUnsigned32": ...
