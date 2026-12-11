# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/StringSlice.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/StringSlice.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.STL.string import *  # noqa: F403 (it is fine)

inline str
def StringSlice(s, i1, i2):
    if i2 > SizeL(s):
        i2 = SizeL(s)
    if i1 < 0:
        i1 = SizeL(s) - i1
    if i2 < 0:
        i2 = SizeL(s) - i2
    if i2 < i1:
        i2 = i1
    return s.substr(i1, i2 - i1)

inline str
def StringSlice(s, i1):
    return StringSlice(s, i1, SizeL(s))
