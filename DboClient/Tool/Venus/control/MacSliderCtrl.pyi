# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/MacSliderCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/MacSliderCtrl.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_MACSLIDERCTRL_H__021A6935_B2FE_11D3_90FC_0020AFBC499D__INCLUDED_)  (preprocessor? i barely know her)
AFX_MACSLIDERCTRL_H__021A6935_B2FE_11D3_90FC_0020AFBC499D__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# MacSliderCtrl.h : header file
#
#	CMacSliderCtrl class, version 1.0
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
# CMacSliderCtrl window

class CMacSliderCtrl(CSliderCtrl):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)
    def SetChannelColor(self, crColor) -> None: ...
    def GetChannelColor(self) -> "COLORREF": ...
    def SetThumbColor(self, crColor) -> None: ...
    def GetThumbColor(self) -> "COLORREF": ...
    def SetSelectionColor(self, crColor) -> None: ...
    def GetSelectionColor(self) -> "COLORREF": ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CMacSliderCtrl)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CMacSliderCtrl)
    def OnCustomDraw(self, pNMHDR, pResult) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    def LightenColor(self, crColor, byIncreaseVal) -> "COLORREF": ...
    def DarkenColor(self, crColor, byReduceVal) -> "COLORREF": ...

    def DrawHorizontalThumb(self, pDC, rect) -> None: ...
    def DrawVerticalThumb(self, pDC, rect) -> None: ...
    def DrawChannel(self, pDC, rect, bHoriz) -> None: ...
    def DeletePens(self) -> None: ...
    def CreatePens(self) -> None: ...
    self.m_penThumb: "CPen" = None
    self.m_penThumbLight: "CPen" = None
    self.m_penThumbLighter: "CPen" = None
    self.m_penThumbDark: "CPen" = None
    self.m_penThumbDarker: "CPen" = None
    self.m_penDkShadow: "CPen" = None
    self.m_penShadow: "CPen" = None
    self.m_penHilight: "CPen" = None
    def GetColors(self) -> None: ...
    self.m_crSelection: "COLORREF" = None
    self.m_crChannel: "COLORREF" = None
    self.m_crThumb: "COLORREF" = None
    self.m_crThumbLight: "COLORREF" = None
    self.m_crThumbLighter: "COLORREF" = None
    self.m_crThumbDark: "COLORREF" = None
    self.m_crThumbDarker: "COLORREF" = None
    self.m_crDkShadow: "COLORREF" = None
    self.m_crShadow: "COLORREF" = None
    self.m_crHilight: "COLORREF" = None

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_MACSLIDERCTRL_H__021A6935_B2FE_11D3_90FC_0020AFBC499D__INCLUDED_)
