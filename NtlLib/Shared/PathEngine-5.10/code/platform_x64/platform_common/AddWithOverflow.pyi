# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AddWithOverflow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/AddWithOverflow.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_ADD_WITH_OVERFLOW_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_ADD_WITH_OVERFLOW_INCLUDED = True

bool: "inline" = None
def AddWithOverflow(source1, source2, result):
    result = source1 + source2
    return result < source1
bool: "inline" = None
def AddWithOverflow(source1, source2, result):
    result = source1 + source2
    if source2 >= 0:
        return result < source1
    return result > source1
bool: "inline" = None
def SubtractWithOverflow(source1, source2, result):
    result = source1 - source2
    if source2 >= 0:
        return result > source1
    return result < source1

# #endif
