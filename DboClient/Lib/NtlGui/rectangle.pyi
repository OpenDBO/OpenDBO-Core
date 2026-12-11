# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/rectangle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/rectangle.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __RECTANGLE_H__  (preprocessor? i barely know her)
__RECTANGLE_H__ = True

from position import *  # noqa: F403 (it is fine)

class CRectangle(RECT):
    #int left, top, right, bottom;

    # public:  (we are all consenting adults here)

    def __init__(self):
        left=0, top=0, right=0, bottom=0
    def __init__(self, l, t, r, b):
        pass  # TODO(snake): port the rest of this
    def __init__(self, rect):
        pass  # TODO(snake): port the rest of this
    def __init__(self, LeftTop, RightBottom):
        pass  # TODO(snake): port the rest of this

    def SetRect(self, l, t, r, b) -> "VOID":
        pass  # TODO(snake): port the rest of this
    def SetRectWH(self, l, t, w, h) -> "VOID":
        pass  # TODO(snake): port the rest of this
    def SetCenterRect(self, x, y, w, h) -> "VOID":
        pass  # TODO(snake): port the rest of this

    def GetWidth(self, arg1) -> "int": ...
    def GetHeight(self, arg1) -> "int": ...
    def IsRectEmpty(self, arg1) -> "BOOL": ...
    def NormalizeRect(self, arg1) -> "VOID": ...
    def PtInRect(self, nX, nY) -> "BOOL": ...
    def PtInRect(self, ptPos) -> "BOOL": ...
    def GetCenterPosition(self, pX, pY) -> "VOID": ...

    # left+=nX,top+=nY,right+=nX,bottom+=nY
    def Offset(self, nX, nY) -> "VOID": ...

    def Collision(self, rect) -> "BOOL": ...

    operator LPRECT()
    operator LPCRECT() const

    self.operator = (const RECT& rect)
    self.operator = (const CRectangle& rect)
    self.operator = = (LPRECT rect) const
    BOOL operator != (LPRECT rect )const
    VOID operator += (LPRECT rect)
    VOID operator += (const CRectangle& rect)
    VOID operator -= (LPRECT rect)
    def __operator__2b__(self, rect) -> "CRectangle": ...
    def __operator__2d__(self, rect) -> "CRectangle": ...


# #endif
