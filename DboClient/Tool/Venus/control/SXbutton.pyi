# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/SXbutton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/SXbutton.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SXButton.cpp : implementation file
# Michael Santoro - msantoro@telerama.lm.com
#
#	Revision History
#	================
#	08-30-97	msantoro	Origional Code
#	11-09-97	msantoro	Added bitmap support
#  11-12-97	msantoro	Fixed drawing of too many focused buttons
#  05-18-98    saubrecht	Resource Cleanup
#///////////////////////////////////////////////////////////////////////////

# CSXButton window

# #ifndef _SXBUTTON_H  (preprocessor? i barely know her)
_SXBUTTON_H = True

SXBUTTON_CENTER = -1

class CSXButton(CButton):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # private:  (we are all consenting adults here)
    #	Positioning
    self.m_bUseOffset: "BOOL" = None
    self.m_pointImage: "CPoint" = None
    self.m_pointText: "CPoint" = None
    self.m_nImageOffsetFromBorder: "int" = None
    self.m_nTextOffsetFromImage: "int" = None

    #	Image
    self.m_hIcon: "HICON" = None
    self.m_hBitmap: "HBITMAP" = None
    self.m_hBitmapDisabled: "HBITMAP" = None
    int m_nImageWidth, m_nImageHeight

    #	Color Tab
    self.m_bColorTab: "char" = None
    self.m_crColorTab: "COLORREF" = None

    #	State
    self.m_bDefault: "BOOL" = None
    self.m_nOldAction: "UINT" = None
    self.m_nOldState: "UINT" = None


    # Operations
    # public:  (we are all consenting adults here)
    #	Positioning
    def SetImageOffset(self, nPixels) -> "int": ...
    def SetTextOffset(self, nPixels) -> "int": ...
    def SetImagePos(self, p) -> "CPoint": ...
    def SetTextPos(self, p) -> "CPoint": ...

    #	Image
    def SetIcon(self, nID, nWidth, nHeight) -> "BOOL": ...
    def SetBitmap(self, nID, nWidth, nHeight) -> "BOOL": ...
    def SetMaskedBitmap(self, nID, nWidth, nHeight, crTransparentMask) -> "BOOL": ...
    def HasImage(self) -> "BOOL":
        return ( (m_hIcon != 0) or (m_hBitmap != 0) )

    #	Color Tab
    def SetColorTab(self, crTab) -> None: ...

    #	State
    def SetDefaultButton(self, bState=True) -> "BOOL": ...

    # private:  (we are all consenting adults here)
    def SetBitmapCommon(self, nID, nWidth, nHeight, crTransparentMask, bUseMask) -> "BOOL": ...
    def CheckPointForCentering(self, p, nWidth, nHeight) -> None: ...
    def Redraw(self) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSXButton)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSXButton)
    def OnGetText(self, wParam, lParam) -> "afx_msg LRESULT": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #endif
    #///////////////////////////////////////////////////////////////////////////
