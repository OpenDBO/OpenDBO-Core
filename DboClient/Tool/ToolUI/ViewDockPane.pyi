# -*- coding: utf-8 -*-
"""
DboClient/Tool/ToolUI/ViewDockPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ToolUI/ViewDockPane.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#
# \ingroup ToolUI
# \brief Docking pane that holds one of the pane views
#
# The view is shown and hidden with the pane, so it gets WM_SHOWWINDOW when the pane opens or
# its tab comes up.
class CViewDockPane(CDockablePane):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...

    #/ the caption is the string resource of nID
    def Create(self, pFrame, nID, pViewClass, size, dwAlign) -> "BOOL": ...

    def GetView(self) -> "CView":
        return m_pView

    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    self.m_pFrame: "CFrameWnd" = None
    self.m_pViewClass: "CRuntimeClass" = None
    self.m_pView: "CView" = None
