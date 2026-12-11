# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/PropertiesWnd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/PropertiesWnd.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from FlatButton import *  # noqa: F403 (it is fine)

sTBLDAT = object  # forward declaration (python: "what is a forward declaration")

# Fixed right-hand panel: the Name/Value grid for whatever row is
# currently selected in CClassView. Plain child window -- not a
# dockable/floatable pane.
class CPropertiesWnd(CWnd):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self, pParentWnd, nID) -> "BOOL": ...

    def AdjustLayout(self) -> None: ...

    # Attributes
    # public:  (we are all consenting adults here)
    def SetVSDotNetLook(self, bSet) -> None:
        m_wndPropList.SetVSDotNetLook(bSet)
        m_wndPropList.SetGroupNameFullWidth(bSet)

    def LoadTableData(self, nTableType, pTbldat) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fntPropList: "CFont" = None
    self.m_wndPropList: "CMFCPropertyGridCtrl" = None

    # Replaces the old CMFCToolBar (IDR_PROPERTIES, a stock MFC-wizard
    # bitmap toolbar) -- its only two live buttons, Expand All and
    # alphabetic Sort, as flat buttons matching the rest of the tool
    # instead of a light-gray strip that would clash with the dark theme.
    self.m_btnExpandAll: "CFlatButton" = None
    self.m_btnSortAZ: "CFlatButton" = None

    self.m_nTableType: "int" = None
    self.m_pTbldat: "sTBLDAT" = None

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnExpandAllProperties(self) -> "afx_msg void": ...
    def OnSortProperties(self) -> "afx_msg void": ...
    def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
    def OnSettingChange(self, uFlags, lpszSection) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):

        def InitPropList(self) -> None: ...
    def SetPropListFont(self) -> None: ...
