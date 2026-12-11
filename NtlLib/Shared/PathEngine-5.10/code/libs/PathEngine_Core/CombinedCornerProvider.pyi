# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CombinedCornerProvider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/CombinedCornerProvider.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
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

# template <class T1, class T2>  (duck typing has entered the chat)
class cCombinedCornerProvider:
    self.base1: "T1" = None
    self.base2: "T2" = None
    # public:  (we are all consenting adults here)
    def __init__(self, base1, base2):
        base1(base1),
    def base2(self, base2):
        pass  # TODO(snake): port the rest of this
    def size(self) -> "tSigned32":
        return base1.size() + base2.size()
    def cornerFace(self, index) -> "tFace":
        if index < base1.size():
            return base1.cornerFace(index)
        return base2.cornerFace(index - base1.size())
    def cornerPoint(self, index) -> "tPoint":
        if index < base1.size():
            return base1.cornerPoint(index)
        return base2.cornerPoint(index - base1.size())
    def axisBefore(self, index) -> "tPoint":
        if index < base1.size():
            return base1.axisBefore(index)
        return base2.axisBefore(index - base1.size())
    def axisAfter(self, index) -> "tPoint":
        if index < base1.size():
            return base1.axisAfter(index)
        return base2.axisAfter(index - base1.size())
