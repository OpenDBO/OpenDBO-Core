# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryTracking_Interface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/MemoryTracking_Interface.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
