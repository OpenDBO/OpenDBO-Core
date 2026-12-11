# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ColourPicker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ColourPicker.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_COLOURPICKER_H__D0B75901_9830_11D1_9C0F_00A0243D1382__INCLUDED_)  (preprocessor? i barely know her)
AFX_COLOURPICKER_H__D0B75901_9830_11D1_9C0F_00A0243D1382__INCLUDED_ = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000

# ColourPicker.h : header file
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

from ColourPopup import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CColourPicker window

def DDX_ColourPicker(pDX, nIDC, crColour) -> "void AFXAPI": ...

#///////////////////////////////////////////////////////////////////////////
# CColourPicker window

CP_MODE_TEXT = 1 // edit text colour
CP_MODE_BK = 2 // edit background colour (default)

class CColourPicker(CButton):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1): ...

    # Attributes
    # public:  (we are all consenting adults here)
    def SetBkColour(self, crColourBk) -> None: ...
    def GetBkColour(self) -> "COLORREF":
        return m_crColourBk

    def SetTextColour(self, crColourText) -> None: ...
    def GetTextColour(self) -> "COLORREF":
        return m_crColourText

    def SetTrackSelection(self, bTracking=True) -> None:
        m_bTrackSelection = bTracking
    def GetTrackSelection(self) -> "BOOL":
        return m_bTrackSelection

    def SetSelectionMode(self, nMode) -> None:
        m_nSelectionMode = nMode
    def GetSelectionMode(self) -> "UINT":
        return m_nSelectionMode

    COLORREF GetColour() { return (m_nSelectionMode == CP_MODE_TEXT)?
    def GetTextColour(self):
        def SetColour(self, crColour) -> None:
            { (m_nSelectionMode == CP_MODE_TEXT)?
    def SetTextColour(self, crColour):

        self.m_bTextColorConvert: "BOOL" = None
    def GetTextColorConvert(self) -> "BOOL":
        return m_bTextColorConvert
    def SetTextColorConvert(self, bConvert) -> None:
        m_bTextColorConvert = bConvert
    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CColourPicker)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    # protected:  (we are all consenting adults here)
    def PreSubclassWindow(self) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    def SetWindowSize(self) -> None: ...

    # protected attributes
    # protected:  (we are all consenting adults here)
    BOOL m_bActive,  # Is the dropdown active?
    m_bTrackSelection  # track colour changes?
    self.m_crColourBk: "COLORREF" = None
    self.m_crColourText: "COLORREF" = None
    self.m_nSelectionMode: "UINT" = None
    self.m_ArrowRect: "CRect" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CColourPicker)
    def OnClicked(self) -> "afx_msg BOOL": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    #}}AFX_MSG
    def OnSelEndOK(self, lParam, wParam) -> "afx_msg LRESULT": ...
    def OnSelEndCancel(self, lParam, wParam) -> "afx_msg LRESULT": ...
    def OnSelChange(self, lParam, wParam) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_COLOURPICKER_H__D0B75901_9830_11D1_9C0F_00A0243D1382__INCLUDED_)
