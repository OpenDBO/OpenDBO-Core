# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/ComboInListView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/ComboInListView.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_COMBOINLISTVIEW_H__60972C62_A33C_11D1_9798_002018026B76__INCLUDED_)  (preprocessor? i barely know her)
AFX_COMBOINLISTVIEW_H__60972C62_A33C_11D1_9798_002018026B76__INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000
# ComboInListView.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# CComboInListView window

class CComboInListView(CComboBox):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self, iItem, iSubItem, plstItems): ...
    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CComboInListView)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # private:  (we are all consenting adults here)
    self.m_iItem: "int" = None
    self.m_iSubItem: "int" = None
    self.m_lstItems: "CStringList" = None
    self.m_bVK_ESCAPE: "BOOL" = None
    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CComboInListView)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnChar(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnNcDestroy(self) -> "afx_msg void": ...
    def OnCloseup(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_COMBOINLISTVIEW_H__60972C62_A33C_11D1_9798_002018026B76__INCLUDED_)
