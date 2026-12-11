# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/position.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/position.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __POSITION_H__  (preprocessor? i barely know her)
__POSITION_H__ = True

class CPos:
    # public:  (we are all consenting adults here)

    int x,y

    # public:  (we are all consenting adults here)

    def __init__(self):
        x = 0, y = 0
    def __init__(self, ptX, ptY):
        x=ptX,y=ptY
    def __init__(self, point):
        x=point.x,y=point.y


    def SetPos(self, nX, nY) -> "VOID":
        pass  # TODO(snake): port the rest of this

    def Offset(self, nX, nY) -> "VOID": ...

    self.operator = = (const POINT& point) const
    self.operator = = (const CPos& point) const
    BOOL operator != (const POINT& point)const
    BOOL operator != (const CPos& point)const
    VOID operator += (const POINT& point)
    VOID operator += (const CPos& point)
    VOID operator -= (const POINT& point)
    VOID operator -= (const CPos& point)
    def __operator__2b__(self, point) -> "CPos": ...
    def __operator__2b__(self, point) -> "CPos": ...
    def __operator__2d__(self, point) -> "CPos": ...
    def __operator__2d__(self, point) -> "CPos": ...


# #endif
