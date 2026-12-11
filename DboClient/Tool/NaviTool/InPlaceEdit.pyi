# -*- coding: utf-8 -*-
"""
DboClient/Tool/NaviTool/InPlaceEdit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NaviTool/InPlaceEdit.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


class CInPlaceEdit(CEdit):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self, iItem, iSubItem, sInitText): ...
    # Attributes
    # public:  (we are all consenting adults here)
    # Operations
    # public:  (we are all consenting adults here)
    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CInPlaceEdit)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL
    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CInPlaceEdit)
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnNcDestroy(self) -> "afx_msg void": ...
    def OnChar(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    self.m_iItem: "int" = None
    self.m_iSubItem: "int" = None
    self.m_sInitText: "CString" = None
    self.m_bESC: "BOOL" = None  # ESC 키가 눌렸는지 나타내기 위해
