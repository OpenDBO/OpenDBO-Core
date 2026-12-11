# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemCombo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemCombo.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_PROPTREEITEMCOMBO_H__9916BC6F_751F_4B15_996F_3C9F6334A259__INCLUDED_)  (preprocessor? i barely know her)
AFX_PROPTREEITEMCOMBO_H__9916BC6F_751F_4B15_996F_3C9F6334A259__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropTreeItemCombo.h : header file
#
#  Copyright (C) 1998-2001 Scott Ramsay
#	sramsay@gonavi.com
#	http://www.gonavi.com
#
#  This material is provided "as is", with absolutely no warranty expressed
#  or implied. Any use is at your own risk.
#
#  Permission to use or copy this software for any purpose is hereby granted
#  without fee, provided the above notices are retained on all copies.
#  Permission to modify the code and to distribute modified code is granted,
#  provided the above notices are retained, and a notice that the code was
#  modified is included with the above copyright notice.
#
#	If you use this code, drop me an email.  I'd like to know if you find the code
#	useful.

from PropTreeItem import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CPropTreeItemCombo window

class CPropTreeItemCombo(CComboBox, CPropTreeItem):
    # Construction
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

    # Create your combo box with your specified styles
    def CreateComboBox(self, dwStyle=WS_CHILD|WS_VSCROLL|CBS_SORT|CBS_DROPDOWNLIST) -> "BOOL": ...

    # Create combo box with TRUE/FALSE selections
    def CreateComboBoxBool(self) -> "BOOL": ...

    # Set the height for the dropdown combo box
    def SetDropDownHeight(self, nDropHeight) -> None: ...

    # Get the height of the dropdown combo box
    def GetDropDownHeight(self) -> "LONG": ...

    # protected:  (we are all consenting adults here)
    self.m_lComboData: "LPARAM" = None
    self.m_nDropHeight: "LONG" = None

    # Operations
    # protected:  (we are all consenting adults here)
    def FindCBData(self, lParam) -> "LONG": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropTreeItemCombo)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CPropTreeItemCombo)
    def OnSelchange(self) -> "afx_msg void": ...
    def OnKillfocus(self) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_PROPTREEITEMCOMBO_H__9916BC6F_751F_4B15_996F_3C9F6334A259__INCLUDED_)
