# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/ResourceListDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/ResourceListDlg.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# CResourceListDlg 대화 상자입니다.
from Control.PropTree import *  # noqa: F403 (it is fine)

class CResourceListDlg(CDialog):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9779(IntEnum):
        IDD = IDD_RESOURCELISTDLG

    class PROPERTY_ID(IntEnum):
        PROPERTY_NONE = -1

        PROPERTY_CAPTION = 0

    def DisplayList(self) -> None: ...  # List를 출력합니다.
    def SelectFirst(self) -> None: ...  # selects the first resource and shows its picture, as a click on it does
    def GetFocusID(self) -> "INT": ...

    # protected:  (we are all consenting adults here)
    def AddItem(self, strCaption, nIndex, pRoot) -> None: ...
    def ShowAttribute(self, pItem) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_PropertyTree: "CPropTree" = None
    self.m_bInitialized: "BOOL" = None

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnBnClickedRemoveResourcelist(self) -> "afx_msg void": ...
    def OnBnClickedSaveResourcelist(self) -> "afx_msg void": ...
    def OnBnClickedClearResourcelist(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    def OnNotify(self, wParam, lParam, pResult) -> "BOOL": ...
