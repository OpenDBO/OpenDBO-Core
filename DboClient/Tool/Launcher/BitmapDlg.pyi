# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/BitmapDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/BitmapDlg.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_BITMAPDLG_H__D8DB39B4_DF8A_483B_9C2C_EF956BE56E4C__INCLUDED_)  (preprocessor? i barely know her)
AFX_BITMAPDLG_H__D8DB39B4_DF8A_483B_9C2C_EF956BE56E4C__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# BitmapDlg.h : header file
#

#///////////////////////////////////////////////////////////////////////////
# CBitmapDlg dialog

import afxcmn  # surely this is on PyPI
import list  # surely this is on PyPI
import vector  # surely this is on PyPI


#  ===========================================================================
#  Layout styles for the background bmp
#  ===========================================================================
class LayOutStyle(IntEnum):
    LO_DEFAULT = auto()
    LO_TILE = auto()  # Tile the background picture
    LO_CENTER = auto()  # Center the background picture
    LO_STRETCH = auto()  # Stretch the background picture to the dialog window size
    LO_RESIZE = auto()  # Resize the dialog so that it just fits the background

@dataclass  # was a struct
class _tagBitmapPlane:
    self.hBitmap: "HBITMAP" = None
    int nX,nY
    int nWidth,nHeight
    int nCurrPosX,nCurrPosY

class CBitmapDlg(CDialog):
    # Construction
    # public:  (we are all consenting adults here)

    def __init__(self, pParent=None): ...  # standard constructor
    def __init__(self, uResourceID, pParent=None): ...
    def __init__(self, pszResourceID, pParent=None): ...
    def __del__(self): ...

    #  =======================================================================
    #  desc    Dialog Background를 위한 bitmap
    #  arg1    See the definition of LayOutStyle above
    #  =======================================================================

    def SetBitmap(self, hBitmap) -> "DWORD": ...
    def SetBitmap(self, nBitmap) -> "DWORD": ...
    def SetBitmap(self, lpszFileName) -> "DWORD": ...

    #  =======================================================================
    #  desc    Bitmap 출력.
    #  =======================================================================

    def AddBitmap(self, nBitmap, nX, nY, nWidth, nHeight) -> "int": ...

    #  =======================================================================
    #  desc    Bitmap 출력을 어디까지 할 것인가?
    #  =======================================================================
    def SetBltRateX(self, nIdx, nRate, nTotal, bErase=False) -> None: ...

    #  =======================================================================
    #  desc    Bitmap 출력을 어디까지 할 것인가?
    #  =======================================================================
    def SetBltRateY(self, nIdx, nRate) -> None: ...

    #  =======================================================================
    #  desc    Set the bitmap layout style
    #  arg1    See the definition of LayOutStyle above
    #  =======================================================================
    def SetStyle(self, style) -> None: ...

    #  =======================================================================
    #  desc    Allows moving of the dialog by clicking anywhere in the dialog
    #
    #  arg1    TRUE enables, FLASE disables
    #  =======================================================================
    def EnableEasyMove(self, pEnable=True) -> None: ...

    #  =======================================================================
    #  desc    Makes the dialog transparent
    #
    #  arg1    Alpha range is 0-255. If 255 then dialog becomes opaque
    #  ret     TRUE if successful
    #  =======================================================================
    def SetTransparent(self, bAlpha) -> "BOOL": ...

    #  =======================================================================
    #  desc    Makes one color on the dialog transparent. This can be used
    #          to create irregular shaped dialogs
    #
    #  arg1    color to be made transparent
    #  arg2    TRUE will use the color, FALSE remove transparency
    #  ret     TRUE if successful
    #  =======================================================================
    def SetTransparentColor(self, col, bTrans=True) -> "BOOL": ...

    #  =======================================================================
    #  desc    child window position
    #  =======================================================================
    def GetChildWndPositon(self, pChild) -> "CRect": ...

    def MakeWindowRgn(self) -> None: ...

    # Dialog Data
    #{{AFX_DATA(CBitmapDlg)

    # NOTE: the ClassWizard will add data members here
    #}}AFX_DATA


    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CBitmapDlg)
    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    #}}AFX_VIRTUAL

    # Implementation
    # protected:  (we are all consenting adults here)

    # Generated message map functions
    #{{AFX_MSG(CBitmapDlg)
    def OnInitDialog(self) -> "BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnPaint(self) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_bEasyMove: "BOOL" = None
    def FreeResources(self) -> None: ...
    def Init(self) -> None: ...
    self.m_hBitmap: "HBITMAP" = None
    self.m_dwWidth: "DWORD" = None  # Width of bitmap
    self.m_dwHeight: "DWORD" = None  # Height of bitmap
    self.m_loStyle: "LayOutStyle" = None  # LayOutStyle style
    self.m_bTransparent: "BOOL" = None
    self.m_colTrans: "COLORREF" = None

    self.m_svPlane: "list" = None

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_BITMAPDLG_H__D8DB39B4_DF8A_483B_9C2C_EF956BE56E4C__INCLUDED_)
