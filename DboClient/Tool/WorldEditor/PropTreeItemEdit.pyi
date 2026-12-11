# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemEdit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemEdit.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_PROPTREEITEMEDIT_H__642536B1_1162_4F99_B09D_9B1BD2CF88B6__INCLUDED_)  (preprocessor? i barely know her)
AFX_PROPTREEITEMEDIT_H__642536B1_1162_4F99_B09D_9B1BD2CF88B6__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropTreeItemEdit.h : header file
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
# CPropTreeItemEdit window

class CPropTreeItemEdit(CEdit, CPropTreeItem):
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


    class ValueFormat(IntEnum):
        ValueFormatText = auto()
        ValueFormatNumber = auto()
        ValueFormatFloatPointer = auto()

    # Set to specifify format of SetItemValue/GetItemValue
    def SetValueFormat(self, nFormat) -> None: ...

    # Set to TRUE for to use a password edit control
    def SetAsPassword(self, bPassword) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_sEdit: "CString" = None
    self.m_fValue: "float" = None

    self.m_nFormat: "ValueFormat" = None
    self.m_bPassword: "BOOL" = None

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropTreeItemEdit)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CPropTreeItemEdit)
    def OnGetDlgCode(self) -> "afx_msg UINT": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnKillfocus(self) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_PROPTREEITEMEDIT_H__642536B1_1162_4F99_B09D_9B1BD2CF88B6__INCLUDED_)
