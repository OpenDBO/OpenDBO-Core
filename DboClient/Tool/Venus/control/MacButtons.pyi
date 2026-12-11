# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/MacButtons.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/MacButtons.h` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_MACBUTTONS_H__B9D2AA55_ABF4_11D3_90F4_0020AFBC499D__INCLUDED_)  (preprocessor? i barely know her)
AFX_MACBUTTONS_H__B9D2AA55_ABF4_11D3_90F4_0020AFBC499D__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

#///////////////////////////////////////////////////////////////////////////
#
# MacButtons.h : header file
#
# Feel free to modifiy and/or distribute this file, but
# do not remove this header.
#
# I would appreciate a notification of any bugs discovered or
# improvements that could be made.
#
# This file is provided "as is" with no expressed or implied warranty.
#
#///////////////////////////////////////////////////////////////////////////


CHECKBOX_HEIGHT = 12

TYPE_STANDARD = 0
TYPE_CHECKBOX = 1
TYPE_RADIO = 2
TYPE_MORE = 3

IMAGE_EFFECT_NONE = 0
IMAGE_EFFECT_RAISED = 1
IMAGE_EFFECT_SUNKEN = 2

CHECK_STYLE_CHECK = 0
CHECK_STYLE_CROSS = 1

#///////////////////////////////////////////////////////////////////////////
#
#	CMacButton class, version 2.0
#
#	Copyright (c) 1999 Paul Meidinger (pmmeidinger@yahoo.com)
#
#	History:
#		PMM	12/13/1999		Initial implementation.
#
#		PMM	12/29/1999		Minor changes made.
#
#///////////////////////////////////////////////////////////////////////////

class CMacButton(CButton):

    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)
    def SetCheck(self, nCheck) -> None: ...  # Sets the button's checked state
    def GetCheck(self) -> "int": ...  # Gets the button's checked state
    def SetBold(self, bBold=True) -> None: ...  # Sets the button's bold flag
    def GetBold(self) -> "BOOL": ...  # Gets the button's bold flag

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CMacButton)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    # protected:  (we are all consenting adults here)
    def PreSubclassWindow(self) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def SetImageEffect(self, nEffect) -> None: ...  # Sets the image effect
    def SetIcon(self, hIcon) -> "HICON": ...  # Sets the button's icon
    def SetBitmap(self, hBitmap) -> "HBITMAP": ...  # Sets the button's bitmap
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CMacButton)
    def OnSysColorChange(self) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # protected:  (we are all consenting adults here)
    self.m_bBold: "BOOL" = None
    self.m_nCheckStyle: "int" = None
    self.m_nImageEffect: "int" = None
    self.m_nType: "int" = None

    def DrawButton(self, lpDIS) -> None: ...
    def DrawCheckBox(self, pDC, rect, nStyle, nState) -> None: ...
    def DrawRadioButton(self, pDC, rect, nStyle, nState) -> None: ...

    def DrawPushLikeButton(self, pDC, rect, nStyle, nState) -> None: ...
    def DrawPressedPushButton(self, pDC, rect) -> None: ...
    def DrawUnpressedPushButton(self, pDC, rect) -> None: ...
    def DrawCornerShadows(self, pDC, rect) -> None: ...

    def DrawImage(self, pDC, rect, nStyle, nState) -> None: ...
    def DrawButtonText(self, pDC, rect, sText, nStyle, nState) -> None: ...

    def GetDitherBitmap(self, pDC, crColor1, crColo2) -> "HBITMAP": ...
    def GetCheckRect(self, rect, nStyle) -> "CRect": ...
    def RedrawCheck(self) -> None: ...

    def LightenColor(self, crColor, byIncreaseVal) -> "COLORREF": ...
    def DarkenColor(self, crColor, byReduceVal) -> "COLORREF": ...

    self.m_sizeImage: "CSize" = None
    self.m_hIcon: "HICON" = None
    self.m_hBitmap: "HBITMAP" = None

    self.m_bMouseDown: "BOOL" = None
    self.m_nCheck: "int" = None

    def CreatePens(self) -> None: ...
    def DeletePens(self) -> None: ...
    self.m_penHilight: "CPen" = None
    self.m_penFace: "CPen" = None
    self.m_penLiteFace: "CPen" = None
    self.m_penLiteShadow: "CPen" = None
    self.m_penShadow: "CPen" = None
    self.m_penDkShadow: "CPen" = None
    self.m_penDarkDkShadow: "CPen" = None

    def GetColors(self) -> None: ...
    self.m_crHilight: "COLORREF" = None
    self.m_crLiteFace: "COLORREF" = None
    self.m_crFace: "COLORREF" = None
    self.m_crLiteShadow: "COLORREF" = None
    self.m_crShadow: "COLORREF" = None
    self.m_crDkShadow: "COLORREF" = None
    self.m_crDarkDkShadow: "COLORREF" = None

    # private:  (we are all consenting adults here)
    def DrawStandardButton(self, pDC, rect, nStyle, nState) -> None: ...


#///////////////////////////////////////////////////////////////////////////
#
#	CMacCheckBox class, version 2.0
#
#	Copyright (c) 1999, 2000 Paul M. Meidinger (pmmeidinger@yahoo.com)
#
# Thanks to:
#		Eric Hwang <erichw@21cn.com>
#			For fixing the problem that was not sending a message
#			to the parent when the button was clicked.
#
#	History:
#		PMM	12/13/1999		Initial implementation.
#
#		PMM	12/17/1999		Modified drawing code to use a memory DC.
#									Added CPen member variables in an attempt to
#									speed up drawing. Made other minor changes.
#
#		PMM	12/29/1999		Fixed a bug that would not send a message to the parent
#									when the button was clicked (fix by Eric Hwang). Added
#									code to draw a push-like button when that style is used.
#
#///////////////////////////////////////////////////////////////////////////

class CMacCheckBox(CMacButton):

    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CMacCheckBox)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    # protected:  (we are all consenting adults here)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def SetCheckStyle(self, nStyle=CHECK_STYLE_CHECK) -> None: ...  # Sets the check style
    def GetCheckStyle(self) -> "int": ...  # Gets the check style
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CMacCheckBox)
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyUp(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    #///////////////////////////////////////////////////////////////////////////
    #
    #	CMacRadioButton class, version 2.0
    #
    #	Copyright (c) 1999, 2000 Paul M. Meidinger (pmmeidinger@yahoo.com)
    #
    # Thanks to:
    #		Eric Hwang <erichw@21cn.com>
    #			For fixing the problem that was not sending a message
    #			to the parent when the button was clicked.
    #
    #	History:
    #		PMM	12/13/1999		Initial implementation.
    #
    #		PMM	12/17/1999		Modified drawing code to use a memory DC.
    #									Added CPen member variables in an attempt to
    #									speed up drawing. Made other minor changes.
    #
    #		PMM	12/29/1999		Fixed a bug that was not checking the radio
    #									and unchecking others when the space bar is pressed.
    #									Fixed a bug that would not send a message to the parent
    #									when the button was clicked (fix by Eric Hwang). Added
    #									code to draw a push-like button when that style is used.
    #
    #///////////////////////////////////////////////////////////////////////////

    class CMacRadioButton(CMacButton):

        # Construction
        # public:  (we are all consenting adults here)
        def __init__(self): ...

        # Attributes
        # public:  (we are all consenting adults here)

        # Operations
        # public:  (we are all consenting adults here)

        # Overrides
        # ClassWizard generated virtual function overrides
        #{{AFX_VIRTUAL(CMacRadioButton)
        # public:  (we are all consenting adults here)
        def DrawItem(self, lpDrawItemStruct) -> None: ...
        def PreTranslateMessage(self, pMsg) -> "BOOL": ...
        # protected:  (we are all consenting adults here)
        #}}AFX_VIRTUAL

        # Implementation
        # public:  (we are all consenting adults here)
        def __del__(self): ...

        # Generated message map functions
        # protected:  (we are all consenting adults here)
        #{{AFX_MSG(CMacRadioButton)
        def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
        def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
        def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
        def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
        def OnSysColorChange(self) -> "afx_msg void": ...
        def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
        def OnKeyUp(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
        def OnSetFocus(self, pOldWnd) -> "afx_msg void": ...
        #}}AFX_MSG

        def DECLARE_MESSAGE_MAP(self):
            pass  # TODO(snake): port the rest of this
            # private:  (we are all consenting adults here)
        def UncheckOtherRadios(self) -> None: ...


#///////////////////////////////////////////////////////////////////////////
#
#	CMacMoreButton class, version 2.0
#
#	Copyright (c) 2000 Paul M. Meidinger (pmmeidinger@yahoo.com)
#
#	History:
#		PMM	1/21/2000		Initial implementation.
#
#///////////////////////////////////////////////////////////////////////////

ALIGN_TEXT_LEFT = 0
ALIGN_TEXT_RIGHT = 1

class CMacMoreButton(CMacButton):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CMacMoreButton)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    # protected:  (we are all consenting adults here)
    def PreSubclassWindow(self) -> None: ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def SetTextAlign(self, nAlign) -> None: ...  # Sets the text alignment
    def GetMoreShown(self) -> "BOOL": ...  # Gets the flag specifying whether "more" is shown
    def SetColor(self, crColor) -> None: ...  # Sets the button color
    def __del__(self): ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    self.m_bDoEffect: "BOOL" = None
    #{{AFX_MSG(CMacMoreButton)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    self.m_nAlignText: "int" = None
    self.m_bMoreShown: "BOOL" = None
    self.m_bMouseDown: "BOOL" = None


#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ will insert additional declarations immediately before the previous line.

# #endif // !defined(AFX_MACBUTTONS_H__B9D2AA55_ABF4_11D3_90F4_0020AFBC499D__INCLUDED_)
