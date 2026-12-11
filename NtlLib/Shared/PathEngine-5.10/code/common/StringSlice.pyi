# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/StringSlice.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/StringSlice.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
