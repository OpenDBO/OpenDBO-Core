# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/SurfaceListDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/SurfaceListDlg.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from Control.PropTree import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)

# CSurfaceListDlg 대화 상자입니다.

class CSurfaceListDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum528(IntEnum):
        IDD = IDD_SURFACELISTDLG

    class PROPERTY_ID(IntEnum):
        PROPERTY_NONE = -1

        PROPERTY_CAPTION = 0

    def DisplayList(self) -> None: ...  # List출력.
    def SelectFirst(self) -> None: ...  # selects the first surface and shows it, as a click on it does
    def GetFocusID(self) -> "INT": ...  # 0 이하면 없음.

    # protected:  (we are all consenting adults here)
    self.m_PropertyTree: "CPropTree" = None
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    # Internal Function
    def AddItem(self, strCaption, nIndex, pRoot) -> None: ...
    def ShowAttribute(self, pItem) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnBnClickedRemoveSurfacelist(self) -> "afx_msg void": ...
    def OnBnClickedSaveSurfacelist(self) -> "afx_msg void": ...
    def OnBnClickedClearSurfacelist(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def OnNotify(self, wParam, lParam, pResult) -> "BOOL": ...
