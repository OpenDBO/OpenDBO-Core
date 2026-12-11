# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/property/PropTreeItemCombo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/property/PropTreeItemCombo.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CPropTreeItemCombo
from PropTreeItem import *  # noqa: F403 (it is fine)

class CPropTreeItemCombo(CComboBox, CPropTreeItem):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_lComboData: "LPARAM" = None
    self.m_nDropHeight: "LONG" = None

    # Operations
    # protected:  (we are all consenting adults here)
    def FindCBData(self, lParam) -> "LONG": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    # Attributes
    # public:  (we are all consenting adults here)
    def SetCurSelText(self, szText) -> None: ...

    # The attribute area needs drawing
    def DrawAttribute(self, pDC, rc) -> None: ...

    # Retrieve the item's attribute value
    def GetItemValue(self) -> "LPARAM": ...

    # Set the item's attribute value
    def SetItemValue(self, lParam) -> None: ...

    # Called when attribute area has changed size
    def OnMove(self) -> None: ...

    # Called when the item needs to refresh its data
    def OnRefresh(self) -> None: ...

    # Called when the item needs to commit its changes
    def OnCommit(self) -> None: ...

    # Called to activate the item
    def OnActivate(self) -> None: ...

    # Create your combo box with your specified styles
    def CreateComboBox(self, dwStyle=WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST) -> "BOOL": ...

    # Create combo box with TRUE/FALSE selections
    def CreateComboBoxBool(self) -> "BOOL": ...

    # Set the height for the dropdown combo box
    def SetDropDownHeight(self, nDropHeight) -> None: ...

    # Get the height of the dropdown combo box
    def GetDropDownHeight(self) -> "LONG": ...
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCbnSelchange(self) -> "afx_msg void": ...
    def OnCbnKillfocus(self) -> "afx_msg void": ...
