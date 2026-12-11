# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ColourPopup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ColourPopup.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_COLOURPOPUP_H__D0B75902_9830_11D1_9C0F_00A0243D1382__INCLUDED_)  (preprocessor? i barely know her)
AFX_COLOURPOPUP_H__D0B75902_9830_11D1_9C0F_00A0243D1382__INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000

from ......stdafx import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)

# ColourPopup.h : header file
#
# Written by Chris Maunder (Chris.Maunder@cbr.clw.csiro.au)
# Extended by Alexander Bischofberger (bischofb@informatik.tu-muenchen.de)
# Copyright (c) 1998.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed unmodified by any means PROVIDING it is
# not sold for profit without the authors written consent, and
# providing that this notice and the authors name is included. If
# the source code in  this file is used in any commercial application
# then a simple email would be nice.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage whatsoever.
# It's free - so you get what you pay for.


# CColourPopup messages
CPN_SELCHANGE = WM_USER + 1001 // Colour Picker Selection change
CPN_DROPDOWN = WM_USER + 1002 // Colour Picker drop down
CPN_CLOSEUP = WM_USER + 1003 // Colour Picker close up
CPN_SELENDOK = WM_USER + 1004 // Colour Picker end OK
CPN_SELENDCANCEL = WM_USER + 1005 // Colour Picker end (cancelled)

# forward declaration
CColourPicker = object  # forward declaration (python: "what is a forward declaration")

# To hold the colours and their names
# typedef struct  (no idea what this block is)
if True:
    crColour: "COLORREF" = None
    szName: "TCHAR" = None

#///////////////////////////////////////////////////////////////////////////
# CColourPopup window

class CColourPopup(CWnd):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, p, crColour, pParentWnd, nID, szCustomText=None): ...
    def Initialise(self) -> None: ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)
    def Create(self, p, crColour, pParentWnd, nID, szCustomText=None) -> "BOOL": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CColourPopup)
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def GetCellRect(self, row, col, rect) -> "BOOL": ...
    def FindCellFromColour(self, crColour) -> None: ...
    def SetWindowSize(self) -> None: ...
    def CreateToolTips(self) -> None: ...
    def ChangeSelection(self, row, col) -> None: ...
    def EndSelection(self, nMessage) -> None: ...
    def DrawCell(self, pDC, row, col) -> None: ...
    def GetColour(self, row, col) -> "COLORREF":
        return m_crColours[row*m_nNumColumns + col].crColour
    def GetColourName(self, row, col) -> "LPCTSTR":
        return m_crColours[row*m_nNumColumns + col].szName

    # protected attributes
    # protected:  (we are all consenting adults here)
    self.m_crColours = [None] * 0  # was ColourTableEntry[]
    self.m_nNumColours: "int" = None
    int m_nNumColumns, m_nNumRows
    int m_nBoxSize, m_nMargin
    int m_nCurrentRow, m_nCurrentCol
    int m_nChosenColourRow, m_nChosenColourCol
    self.m_bShowCustom: "BOOL" = None
    self.m_strCustomText: "CString" = None
    CRect m_TextRect, m_WindowRect
    self.m_Font: "CFont" = None
    self.m_Palette: "CPalette" = None
    COLORREF m_crInitialColour, m_crColour
    self.m_ToolTip: "CToolTipCtrl" = None
    self.m_pParent: "CWnd" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CColourPopup)
    def OnNcDestroy(self) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnQueryNewPalette(self) -> "afx_msg BOOL": ...
    def OnPaletteChanged(self, pFocusWnd) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_COLOURPOPUP_H__D0B75902_9830_11D1_9C0F_00A0243D1382__INCLUDED_)
