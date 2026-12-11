# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/FlatButton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/FlatButton.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Self-drawn flat button -- dark background, accent-colored hover/press,
# no 3D bevel/native theme. Used for MainFrm's action bar (replacing the
# traditional dropdown menu) and ClassView's search Prev/Next buttons.
# A plain CButton subclass rather than BS_OWNERDRAW + parent WM_DRAWITEM
# plumbing -- it draws itself, the parent just creates it.
class CFlatButton(CButton):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Optional accent underline/highlight when this button represents the
    # "current" action -- unused today, available for later.
    def SetAccented(self, bAccented) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseLeave(self) -> "afx_msg void": ...
    def OnMouseHover(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    self.m_bHover: "bool" = None
    self.m_bPressed: "bool" = None
    self.m_bAccented: "bool" = None
    self.m_bTrackingMouse: "bool" = None
