# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/N3Slider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/property/N3Slider.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401






# pragma once: Python only imports a module once, so this is now a feature


class CBitmapDC(CDC):
    #public:
    self.bitmap: "CBitmap" = None
    self.OldBitmap: "CBitmap" = None
    self.m_pDC: "CDC" = None
    int m_cx,m_cy,x,y
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, pDC, cx, cy, bkColor, x=0, y=0):
        m_pDC=pDC
        m_cx=cx,m_cy=cy
        self.x=x,self.y=y
        CreateCompatibleDC(pDC)
        if bitmap.GetSafeHandle()==None:
            bitmap.CreateCompatibleBitmap(pDC,cx,cy)
        OldBitmap=SelectObject(bitmap)
        CBrush brush(bkColor)
        FillRect( CRect(0,0,cx,cy),brush)
        brush.DeleteObject()
    def Create(self, pDC, cx, cy, bkColor, x=0, y=0) -> None:
        m_pDC=pDC
        m_cx=cx,m_cy=cy
        self.x=x,self.y=y
        CreateCompatibleDC(pDC)
        if bitmap.GetSafeHandle()==None:
            bitmap.CreateCompatibleBitmap(pDC,cx,cy)
        OldBitmap=SelectObject(bitmap)
        CBrush brush(bkColor)
        FillRect( CRect(0,0,cx,cy),brush)
        brush.DeleteObject()
    def Release(self) -> None:
        SelectObject(OldBitmap)
        bitmap.DeleteObject()
        DeleteDC()
    CBitmapDC* operator.()
        return self

    # Allow usage as a pointer
    operator CBitmapDC*()
        return self

    def MemToDC(self) -> None:
        # Copy the offscreen bitmap onto the screen.
        m_pDC.BitBlt(x,y, m_cx,m_cy, self, 0, 0, SRCCOPY)
    def __del__(self):
        # Copy the offscreen bitmap onto the screen.
        m_pDC.BitBlt(x,y, m_cx,m_cy, self, 0, 0, SRCCOPY)

        #Swap back the original bitmap.
        SelectObject(OldBitmap)

# N3SlierFrame

class N3SlierFrame(CStatic):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_clrColor: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def SetColor(self, color) -> None: ...
    def GetColor(self) -> "COLORREF": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...



# N3Slider

class N3Slider(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    self.m_iMin: "int" = None
    self.m_iMax: "int" = None
    self.m_iPos: "int" = None
    self.m_clrFrom: "COLORREF" = None
    self.m_clrTo: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetRange(self, iMin, iMax) -> None: ...
    def SetColors(self, From, To) -> None: ...
    def GetRangeMin(self) -> "int":
        return m_iMin
    def GetRangeMax(self) -> "int":
        return m_iMax
    def GetPos(self) -> "int":
        return m_iPos
    def GetRangeSize(self) -> "int":
        return GetRangeMax()-GetRangeMin()
    def SetPos(self, nPos) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
