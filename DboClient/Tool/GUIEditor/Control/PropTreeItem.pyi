# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeItem.h` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# pragma once: Python only imports a module once, so this is now a feature

class _XPropTreeItem_ControlType(IntEnum):
    _XPTI_ControlType_Base = 0
    _XPTI_ControlType_Static = auto()
    _XPTI_ControlType_Edit = auto()
    _XPTI_ControlType_Color = auto()
    _XPTI_ControlType_Combo = auto()
    _XPTI_ControlType_Slider = auto()

from DIB import *  # noqa: F403 (it is fine)

CPropTree = object  # forward declaration (python: "what is a forward declaration")

class CPropTreeItem:
    # public:  (we are all consenting adults here)
    self.m_ControlType: "_XPropTreeItem_ControlType" = None

    # protected:  (we are all consenting adults here)
    # CPropTree class that this class belongs
    self.m_pProp: "CPropTree" = None

    # TreeItem label name
    self.m_sLabel: "CString" = None

    # Descriptive info text
    self.m_sInfo: "CString" = None

    # TreeItem location
    self.m_loc: "CPoint" = None

    # TreeItem attribute size
    self.m_rc: "CRect" = None

    # user defined LPARAM value
    self.m_lParam: "LPARAM" = None

    # ID of control item (should be unique)
    self.m_nCtrlID: "UINT" = None

    # private:  (we are all consenting adults here)
    class TreeItemStates(IntEnum):
        TreeItemSelected = 0x00000001
        TreeItemExpanded = 0x00000002
        TreeItemCheckbox = 0x00000004
        TreeItemChecked = 0x00000008
        TreeItemActivated = 0x00000010
        TreeItemReadOnly = 0x00000020

    # TreeItem state
    self.m_dwState: "DWORD" = None

    # TRUE if item is activated
    self.m_bActivated: "BOOL" = None

    # TRUE if item has been commited once (activation)
    self.m_bCommitOnce: "BOOL" = None

    # Rectangle position of the expand button (if contains one)
    self.m_rcExpand: "CRect" = None

    # Rectangle position of the check box (if contains one)
    self.m_rcCheckbox: "CRect" = None

    # link pointers
    self.m_pParent: "CPropTreeItem" = None
    self.m_pSibling: "CPropTreeItem" = None
    self.m_pChild: "CPropTreeItem" = None
    self.m_pVis: "CPropTreeItem" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # TreeItem states
    def IsExpanded(self) -> "BOOL": ...
    def IsSelected(self) -> "BOOL": ...
    def IsChecked(self) -> "BOOL": ...
    def IsReadOnly(self) -> "BOOL": ...
    def IsActivated(self) -> "BOOL": ...

    def Select(self, bSelect=True) -> None: ...
    def Expand(self, bExpand=True) -> None: ...
    def Check(self, bCheck=True) -> None: ...
    def ReadOnly(self, bReadOnly=True) -> None: ...

    # Returns true if the item has a checkbox
    def IsCheckBox(self) -> "BOOL": ...

    # Pass in true, for the item to have a checkbox
    def HasCheckBox(self, bCheckbox=True) -> None: ...

    # Returns TRUE if the point is on the expand button
    def HitExpand(self, pt) -> "BOOL": ...

    # Returns TRUE if the point is on the check box
    def HitCheckBox(self, pt) -> "BOOL": ...

    # Returns TRUE if the item is on the root level. Root level items don't have attribute areas
    def IsRootLevel(self) -> "BOOL": ...

    # Returns the total height of the item and all its children
    def GetTotalHeight(self) -> "LONG": ...

    # Set the items label text
    def SetLabelText(self, sLabel) -> None: ...

    # Return the items label text
    def GetLabelText(self) -> "LPCTSTR": ...

    # Set the items info (description) text
    def SetInfoText(self, sInfo) -> None: ...

    # Get the items info (description) text
    def GetInfoText(self) -> "LPCTSTR": ...

    # Set the item's ID
    def SetCtrlID(self, nCtrlID) -> None: ...

    # Return the item's ID
    def GetCtrlID(self) -> "UINT": ...

    # draw the item's non attribute area
    def DrawItem(self, pDC, rc, x, y) -> "LONG": ...

    # call to mark attribute changes
    def CommitChanges(self) -> None: ...

    # call to activate item attribute
    def Activate(self) -> None: ...

    #
    # Overrideables
    #

    # The attribute area needs drawing
    def DrawAttribute(self, pDC, rc) -> None: ...

    # Return the height of the item
    def GetHeight(self) -> "LONG": ...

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

    #
    # Usually only CPropTree should calls these
    #

    def SetPropOwner(self, pProp) -> None: ...

    # Return the location of the PropItem
    def GetLocation(self) -> "POINT": ...

    # TreeItem link pointer access
    def GetParent(self) -> "CPropTreeItem": ...
    def GetSibling(self) -> "CPropTreeItem": ...
    def GetChild(self) -> "CPropTreeItem": ...
    def GetNextVisible(self) -> "CPropTreeItem": ...

    def SetParent(self, pParent) -> None: ...
    def SetSibling(self, pSibling) -> None: ...
    def SetChild(self, pChild) -> None: ...
    def SetNextVisible(self, pVis) -> None: ...


g_ExpandIcon = [None] * 4  # was CDIB[4]
def InitializeExpandIconImage(pDC) -> None: ...
