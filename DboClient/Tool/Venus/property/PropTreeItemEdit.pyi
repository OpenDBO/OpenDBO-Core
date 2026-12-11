# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/PropTreeItemEdit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/property/PropTreeItemEdit.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CPropTreeItemEdit
from PropTreeItem import *  # noqa: F403 (it is fine)

class CPropTreeItemEdit(CEdit, CPropTreeItem):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    class ValueFormat(IntEnum):
        ValueFormatText = auto()
        ValueFormatNumber = auto()
        ValueFormatFloatPointer = auto()


    # protected:  (we are all consenting adults here)
    self.m_sEdit: "CString" = None
    self.m_fValue: "float" = None

    self.m_nFormat: "ValueFormat" = None
    self.m_bPassword: "BOOL" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)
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



    # Set to specifify format of SetItemValue/GetItemValue
    def SetValueFormat(self, nFormat) -> None: ...

    # Set to TRUE for to use a password edit control
    def SetAsPassword(self, bPassword) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnGetDlgCode(self) -> "afx_msg UINT": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnEnKillfocus(self) -> "afx_msg void": ...
