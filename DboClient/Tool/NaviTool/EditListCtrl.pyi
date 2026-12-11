# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/EditListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/EditListCtrl.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_MYLIST_H__66BF5629_D02A_421B_9C9F_B7CBFE5D89DD__INCLUDED_)  (preprocessor? i barely know her)
AFX_MYLIST_H__66BF5629_D02A_421B_9C9F_B7CBFE5D89DD__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# MyList.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# CEditListCtrl window
from InPlaceEdit import *  # noqa: F403 (it is fine)

class CEditListCtrl(CListCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def HitTestEx(self, point, col) -> "int": ...
    def EditSubLabel(self, nItem, nCol) -> "CEdit": ...
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None: ...
    def OnVScroll(self, nSBCode, nPos, pScrollBar) -> None: ...
    # Attributes
    # public:  (we are all consenting adults here)
    self.m_ctrEdit: "CEdit" = None
    # Operations
    # public:  (we are all consenting adults here)
    def GetSubItemFromPt(self, point, nItem, nSubItem, rect) -> None: ...
    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CEditListCtrl)

    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CEditListCtrl)
    # NOTE - the ClassWizard will add and remove member functions here.
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnEndLabelEdit(self, pNMHDR, pResult) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_MYLIST_H__66BF5629_D02A_421B_9C9F_B7CBFE5D89DD__INCLUDED_)
