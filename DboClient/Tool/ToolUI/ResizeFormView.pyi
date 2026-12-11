# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/ResizeFormView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ToolUI/ResizeFormView.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI

#/ Where a corner of a control goes when the view grows: 0 keeps it, 1 moves it by the whole growth
@dataclass  # was a struct
class SResizePoint:
    self.fX: "float" = None
    self.fY: "float" = None

SZ_TOP_LEFT = [ 0.0, 0.0 ]
SZ_TOP_CENTER = [ 0.5, 0.0 ]
SZ_TOP_RIGHT = [ 1.0, 0.0 ]
SZ_MIDDLE_LEFT = [ 0.0, 0.5 ]
SZ_MIDDLE_CENTER = [ 0.5, 0.5 ]
SZ_MIDDLE_RIGHT = [ 1.0, 0.5 ]
SZ_BOTTOM_LEFT = [ 0.0, 1.0 ]
SZ_BOTTOM_CENTER = [ 0.5, 1.0 ]
SZ_BOTTOM_RIGHT = [ 1.0, 1.0 ]

#
# \ingroup ToolUI
# \brief Form view whose controls follow its size, anchored with SetResize
#
# Below the size of the dialog template the controls stay where the template put them
# and the view scrolls.
class CResizeFormView(CFormView):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self, nIDTemplate): ...

    #/ moves the top left and bottom right corners of the control by those parts of the growth
    def SetResize(self, nID, ptTopLeft, ptBottomRight) -> None: ...

    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnNotify(self, wParam, lParam, pResult) -> "BOOL": ...
    def OnCtlColor(self, pDC, pWnd, nCtlColor) -> "afx_msg HBRUSH": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class SResizeItem:
        self.nID: "UINT" = None
        self.ptTopLeft: "SResizePoint" = None
        self.ptBottomRight: "SResizePoint" = None
        self.rcTemplate: "CRect" = None  #/< in the coordinates of the dialog template

    def Reposition(self) -> None: ...

    self.m_vecItems: "list" = None
    self.m_sizeTemplate: "CSize" = None
