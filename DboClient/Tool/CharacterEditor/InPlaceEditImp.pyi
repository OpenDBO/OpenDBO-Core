# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceEditImp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceEditImp.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(_INPLACEEDITIMP_H)  (preprocessor? i barely know her)
_INPLACEEDITIMP_H = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# InPlaceEditImp.h : header file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

#///////////////////////////////////////////////////////////////////////////
# CInPlaceEditImp

class CInPlaceEditImp(CEdit):
    def __init__(self, d): ...
    self.operator = (const CInPlaceEditImp& d)

    # public:  (we are all consenting adults here)
    def __init__(self, srtInitText): ...
    def __del__(self): ...

    # Attributes
    def SetText(self, strText) -> None: ...

    # Operations
    def ProcessData(self) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CInPlaceEditImp)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CInPlaceEditImp)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # Data
        # protected:  (we are all consenting adults here)
    self.m_strInitText: "CString" = None

def __init__(self, strInitText):
    super().__init__()  # was a C++ initializer list: m_strInitText(strInitText)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def ProcessData(self) -> None:
    pass  # TODO(snake): port the rest of this

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(_INPLACEEDITIMP_H)
