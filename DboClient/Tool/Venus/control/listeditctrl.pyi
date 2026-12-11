# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/listeditctrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/listeditctrl.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_LISTEDITCTRL_H__3C02B0B1_A395_11D1_9799_002018026B76__INCLUDED_)  (preprocessor? i barely know her)
AFX_LISTEDITCTRL_H__3C02B0B1_A395_11D1_9799_002018026B76__INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000
# ListEditCtrl.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# CListEditCtrl window

class CListEditCtrl(CEdit):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self, iItem, iSubItem, sInitText): ...
    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)
    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CListEditCtrl)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    # private:  (we are all consenting adults here)
    self.m_iItem: "int" = None
    self.m_iSubItem: "int" = None
    self.m_strInitText: "CString" = None
    self.m_bVK_ESCAPE: "BOOL" = None
    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CListEditCtrl)
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnNcDestroy(self) -> "afx_msg void": ...
    def OnChar(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_LISTEDITCTRL_H__3C02B0B1_A395_11D1_9799_002018026B76__INCLUDED_)
