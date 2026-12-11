# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/property/PropTree.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/property/PropTree.h` (233 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# pragma once: Python only imports a module once, so this is now a feature



CPropTree = object  # forward declaration (python: "what is a forward declaration")

from PropTreeList import *  # noqa: F403 (it is fine)
from PropTreeInfo import *  # noqa: F403 (it is fine)
from PropTreeItem import *  # noqa: F403 (it is fine)

from PropTreeItemStatic import *  # noqa: F403 (it is fine)
from PropTreeItemEdit import *  # noqa: F403 (it is fine)
from PropTreeItemCombo import *  # noqa: F403 (it is fine)
from PropTreeItemColor import *  # noqa: F403 (it is fine)
from PropTreeItemSlider import *  # noqa: F403 (it is fine)

# typedef BOOL (CALLBACK* ENUMPROPITEMPROC)(CPropTree*, CPropTreeItem*, LPARAM)


# CPropTree window styles
PTS_NOTIFY = 0x00000001

# CPropTree HitTest return codes
HTPROPFIRST = 50

HTLABEL = (HTPROPFIRST + 0)
HTCOLUMN = (HTPROPFIRST + 1)
HTEXPAND = (HTPROPFIRST + 2)
HTATTRIBUTE = (HTPROPFIRST + 3)
HTCHECKBOX = (HTPROPFIRST + 4)

# CPropTree WM_NOTIFY notification structure
@dataclass  # was a struct
class _NMPROPTREE:
    self.hdr: "NMHDR" = None
    self.pItem: "CPropTreeItem" = None
NMPROPTREE, *PNMPROPTREE, FAR *LPNMPROPTREE

# CPropTree specific Notification Codes
PTN_FIRST = (0-1100)

PTN_INSERTITEM = (PTN_FIRST-1)
PTN_DELETEITEM = (PTN_FIRST-2)
PTN_DELETEALLITEMS = (PTN_FIRST-3)
PTN_ITEMCHANGED = (PTN_FIRST-5)
PTN_ITEMBUTTONCLICK = (PTN_FIRST-6)
PTN_SELCHANGE = (PTN_FIRST-7)
PTN_ITEMEXPANDING = (PTN_FIRST-8)
PTN_COLUMNCLICK = (PTN_FIRST-9)
PTN_PROPCLICK = (PTN_FIRST-10)
PTN_CHECKCLICK = (PTN_FIRST-12)

# CPropTree

class CPropTree(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL": ...

    def GetNormalFont(self) -> "CFont": ...
    def GetBoldFont(self) -> "CFont": ...

    # Returns the root item of the tree
    def GetRootItem(self) -> "CPropTreeItem": ...

    # Returns the focused item or NULL for none
    def GetFocusedItem(self) -> "CPropTreeItem": ...

    # Enumerates an item and all its child items
    def EnumItems(self, pItem, proc, lParam=0) -> "BOOL": ...

    # Insert a created CPropTreeItem into the control
    def InsertItem(self, pItem, pParent=None) -> "CPropTreeItem": ...

    # Delete an item and ALL its children
    def DeleteItem(self, pItem) -> None: ...

    # Delete all items from the tree
    def DeleteAllItems(self) -> None: ...

    # Return the splitter position
    def GetColumn(self) -> "LONG": ...

    # Set the splitter position
    def SetColumn(self, nColumn) -> None: ...

    # Sets the focused item
    def SetFocusedItem(self, pItem) -> None: ...

    # Show or hide the info text
    def ShowInfoText(self, bShow=True) -> None: ...

    # Returns TRUE if the item is visible (its parent is expanded)
    def IsItemVisible(self, pItem) -> "BOOL": ...

    # Ensures that an item is visible
    def EnsureVisible(self, pItem) -> None: ...

    # do a hit test on the control (returns a HTxxxx code)
    def HitTest(self, pt) -> "LONG": ...

    def GetListScrollPos(self) -> "int": ...
    def SetListScrollPos(self, scrollpos) -> None: ...

    # find an item by a location
    def FindItem(self, pt) -> "CPropTreeItem": ...

    # find an item by item id
    def FindItem(self, nCtrlID) -> "CPropTreeItem": ...

    # protected:  (we are all consenting adults here)
    # Actual tree control
    self.m_List: "CPropTreeList" = None

    # Descriptive control
    self.m_Info: "CPropTreeInfo" = None

    # TRUE to show info control
    self.m_bShowInfo: "BOOL" = None

    # Height of the info control
    self.m_nInfoHeight: "LONG" = None

    # Root level tree item
    self.m_Root: "CPropTreeItem" = None

    # Linked list of visible items
    self.m_pVisbleList: "CPropTreeItem" = None

    # Pointer to the focused item (selected)
    self.m_pFocus: "CPropTreeItem" = None

    # PropTree scroll position. x = splitter position, y = vscroll position
    self.m_Origin: "CPoint" = None

    # auto generated last created ID
    self.m_nLastUID: "UINT" = None

    # Number of CPropTree controls in the current application
    self.s_nInstanceCount: "UINT" = None

    self.s_pNormalFont: "CFont" = None
    self.s_pBoldFont: "CFont" = None

    self.m_bDisableInput: "BOOL" = None

    # Used for enumeration
    self.s_pFound: "CPropTreeItem" = None

    # public:  (we are all consenting adults here)
    #
    # functions used by CPropTreeItem (you normally dont need to call these directly)
    #

    def AddToVisibleList(self, pItem) -> None: ...
    def ClearVisibleList(self) -> None: ...

    def SetOriginOffset(self, nOffset) -> None: ...
    def UpdatedItems(self) -> None: ...
    def UpdateMoveAllItems(self) -> None: ...
    def RefreshItems(self, pItem=None) -> None: ...

    # enable or disable tree input
    def DisableInput(self, bDisable=True) -> None: ...
    def IsDisableInput(self) -> "BOOL": ...

    def IsSingleSelection(self) -> "BOOL": ...

    def GetVisibleList(self) -> "CPropTreeItem": ...
    def GetCtrlParent(self) -> "CWnd": ...

    def GetOrigin(self) -> "POINT": ...

    def SelectItems(self, pItem, bSelect=True) -> None: ...

    # Focus on the first visible item
    def FocusFirst(self) -> "CPropTreeItem": ...

    # Focus on the last visible item
    def FocusLast(self) -> "CPropTreeItem": ...

    # Focus on the previous item
    def FocusPrev(self) -> "CPropTreeItem": ...

    # Focus on the next item
    def FocusNext(self) -> "CPropTreeItem": ...

    def SendNotify(self, nNotifyCode, pItem=None) -> "LRESULT": ...

    # protected:  (we are all consenting adults here)
    # Resize the child windows to fit the exact dimensions the CPropTree control
    def ResizeChildWindows(self, cx, cy) -> None: ...

    # Initialize global resources, brushes, fonts, etc.
    def InitGlobalResources(self) -> None: ...

    # Free global resources, brushes, fonts, etc.
    def FreeGlobalResources(self) -> None: ...

    # Recursive version of DeleteItem
    def Delete(self, pItem) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropTree)
    #}}AFX_VIRTUAL

    # Implementation
    # private:  (we are all consenting adults here)
    def EnumFindItem(self, pProp, pItem, lParam) -> "BOOL CALLBACK": ...
    def EnumSelectAll(self, arg1, pItem, lParam) -> "BOOL CALLBACK": ...
    def EnumMoveAll(self, arg1, pItem, arg3) -> "BOOL CALLBACK": ...
    def EnumRefreshAll(self, arg1, pItem, arg3) -> "BOOL CALLBACK": ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEnable(self, bEnable) -> "afx_msg void": ...
    def OnSysColorChange(self) -> "afx_msg void": ...
