# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/MacProgressCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/MacProgressCtrl.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_MACPROGRESSCTRL_H__603BBF44_B19C_11D3_90FA_0020AFBC499D__INCLUDED_)  (preprocessor? i barely know her)
AFX_MACPROGRESSCTRL_H__603BBF44_B19C_11D3_90FA_0020AFBC499D__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# MacProgressCtrl.h : header file
#
#	CMacProgressCtrl class, version 1.0
#
#	Copyright (c) 1999 Paul M. Meidinger (pmmeidinger@yahoo.com)
#
# Feel free to modifiy and/or distribute this file, but
# do not remove this header.
#
# I would appreciate a notification of any bugs discovered or
# improvements that could be made.
#
# This file is provided "as is" with no expressed or implied warranty.
#
#	History:
#		PMM	12/21/1999		Initial implementation.

#///////////////////////////////////////////////////////////////////////////
# CMacProgressCtrl window

class CMacProgressCtrl(CProgressCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CMacProgressCtrl)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def GetIndeterminate(self) -> "BOOL": ...
    def SetIndeterminate(self, bIndeterminate=True) -> None: ...
    def GetColor(self) -> "COLORREF": ...
    def SetColor(self, crColor) -> None: ...
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CMacProgressCtrl)
    def OnPaint(self) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    self.m_nIndOffset: "int" = None
    self.m_bIndeterminate: "BOOL" = None
    def DrawVerticalBar(self, pDC, rect) -> None: ...
    def DrawHorizontalBar(self, pDC, rect) -> None: ...
    def DeletePens(self) -> None: ...
    def CreatePens(self) -> None: ...
    self.m_penColor: "CPen" = None
    self.m_penColorLight: "CPen" = None
    self.m_penColorLighter: "CPen" = None
    self.m_penColorDark: "CPen" = None
    self.m_penColorDarker: "CPen" = None
    self.m_penDkShadow: "CPen" = None
    self.m_penShadow: "CPen" = None
    self.m_penLiteShadow: "CPen" = None
    def GetColors(self) -> None: ...
    self.m_crColor: "COLORREF" = None
    self.m_crColorLight: "COLORREF" = None
    self.m_crColorLighter: "COLORREF" = None
    self.m_crColorLightest: "COLORREF" = None
    self.m_crColorDark: "COLORREF" = None
    self.m_crColorDarker: "COLORREF" = None
    self.m_crDkShadow: "COLORREF" = None
    self.m_crShadow: "COLORREF" = None
    self.m_crLiteShadow: "COLORREF" = None

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_MACPROGRESSCTRL_H__603BBF44_B19C_11D3_90FA_0020AFBC499D__INCLUDED_)
