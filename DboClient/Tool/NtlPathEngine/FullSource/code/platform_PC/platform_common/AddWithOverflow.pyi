# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/AddWithOverflow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/platform_PC/platform_common/AddWithOverflow.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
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
