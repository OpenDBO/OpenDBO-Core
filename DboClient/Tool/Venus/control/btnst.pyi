# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/btnst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/btnst.h` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#	Class:		CButtonST
#
#	Compiler:	Visual C++
#	Tested on:	Visual C++ 5.0
#
#	Version:	See GetVersionC() or GetVersionI()
#
#	Created:	xx/xxxx/1998
#	Updated:	19/September/1999
#
#	Author:		Davide Calabro'		davide_calabro@yahoo.com
#
# #ifndef _BTNST_H  (preprocessor? i barely know her)
_BTNST_H = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000

from DIB.H import *  # noqa: F403 (it is fine)

# CBtnST.h : header file
#

# Comment this if you don't want that CButtonST hilights itself
# also when the window is inactive (like happens in Internet Explorer)
##define ST_LIKEIE

# Comment this if you don't want to use CBtnMemDC class
ST_USE_MEMDC = True

#///////////////////////////////////////////////////////////////////////////
# CButtonST window

class CButtonST(CButton):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    class AnonymousEnum5870(IntEnum):
        ST_ALIGN_HORIZ = auto()
        ST_ALIGN_VERT = auto()
        ST_ALIGN_HORIZ_RIGHT = auto()

    # Attributes
    # public:  (we are all consenting adults here)
    self.POP_BTNIMAGE: "CDIB" = None
    self.PUSH_BTNIMAGE: "CDIB" = None
    self.Selected: "BOOL" = None

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CButtonST)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def PreSubclassWindow(self) -> None: ...
    def DefWindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def DrawTransparent(self, bRepaint=False) -> None: ...

    def GetDefault(self) -> "BOOL": ...

    def SetTooltipText(self, nId, bActivate=True) -> None: ...
    def SetTooltipText(self, spText, bActivate=True) -> None: ...
    def ActivateTooltip(self, bEnable=True) -> None: ...
    def GetTooltipText(self, spText) -> None: ...

    def SetBtnCursor(self, nCursorId=-1) -> "BOOL": ...

    def SetFlatFocus(self, bDrawFlatFocus, bRepaint=False) -> None: ...
    def GetFlatFocus(self) -> "BOOL": ...

    def SetDefaultActiveFgColor(self, bRepaint=False) -> None: ...
    def SetActiveFgColor(self, crNew, bRepaint=False) -> None: ...
    def GetActiveFgColor(self) -> "COLORREF": ...

    def SetDefaultActiveBgColor(self, bRepaint=False) -> None: ...
    def SetActiveBgColor(self, crNew, bRepaint=False) -> None: ...
    def GetActiveBgColor(self) -> "COLORREF": ...

    def SetDefaultInactiveFgColor(self, bRepaint=False) -> None: ...
    def SetInactiveFgColor(self, crNew, bRepaint=False) -> None: ...
    def GetInactiveFgColor(self) -> "COLORREF": ...

    def SetDefaultInactiveBgColor(self, bRepaint=False) -> None: ...
    def SetInactiveBgColor(self, crNew, bRepaint=False) -> None: ...
    def GetInactiveBgColor(self) -> "COLORREF": ...

    def SetShowText(self, bShow=True) -> None: ...
    def GetShowText(self) -> "BOOL": ...

    def SetAlign(self, nAlign) -> None: ...
    def GetAlign(self) -> "int": ...

    def SetFlat(self, bState=True) -> None: ...
    def GetFlat(self) -> "BOOL": ...

    def DrawBorder(self, bEnable=True) -> None: ...
    def SetIcon(self, nIconInId, nIconOutId=None) -> None: ...
    def SetIcon(self, hIconIn, hIconOut=None) -> None: ...

    def GetVersionI(self) -> "short": ...
    def GetVersionC(self) -> "char": ...

    def setBtnImage(self, uPopBitmapID, uPushBitmapID=None) -> None: ...

    def setSelect(self, Value) -> None:
        if Value != self.Selected:
            self.Selected = Value
            Invalidate()

    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CButtonST)
    def OnCaptureChanged(self, pWnd) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnSysColorChange(self) -> "afx_msg void": ...
    #}}AFX_MSG

    def CtlColor(self, pDC, nCtlColor) -> "afx_msg HBRUSH": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # private:  (we are all consenting adults here)
    def DrawTheIcon(self, pDC, title, rcItem, captionRect, IsPressed, IsDisabled) -> None: ...
    def InitToolTip(self) -> None: ...
    def PaintBk(self, pDC) -> None: ...

    self.m_nAlign: "int" = None
    self.m_bShowText: "BOOL" = None
    self.m_bDrawBorder: "BOOL" = None
    self.m_bIsFlat: "BOOL" = None
    self.m_MouseOnButton: "BOOL" = None
    self.m_bDrawFlatFocus: "BOOL" = None

    self.m_hCursor: "HCURSOR" = None
    self.m_ToolTip: "CToolTipCtrl" = None
    self.m_ToolTipString: "CString" = None

    self.m_hIconIn: "HICON" = None
    self.m_hIconOut: "HICON" = None
    self.m_cyIcon: "BYTE" = None
    self.m_cxIcon: "BYTE" = None

    self.m_dcBk: "CDC" = None
    self.m_bmpBk: "CBitmap" = None
    self.m_pbmpOldBk: "CBitmap" = None
    self.m_bDrawTransparent: "BOOL" = None

    self.m_bIsDefault: "BOOL" = None

    self.m_crInactiveBg: "COLORREF" = None
    self.m_crInactiveFg: "COLORREF" = None
    self.m_crActiveBg: "COLORREF" = None
    self.m_crActiveFg: "COLORREF" = None


# #ifdef ST_USE_MEMDC
#////////////////////////////////////////////////
# CBtnMemDC - memory DC
#
# Author: Keith Rule
# Email:  keithr@europa.com
# Copyright 1996-1997, Keith Rule
#
# You may freely use or modify this code provided this
# Copyright is included in all derived versions.
#
# History - 10/3/97 Fixed scrolling bug.
#                   Added print support.
#           25 feb 98 - fixed minor assertion bug
#
# This class implements a memory Device Context


#
# class CBtnMemDC : public CDC
# {
# public:
#
# // constructor sets up the memory DC
# CBtnMemDC(CDC* pDC) : CDC()
# {
# ASSERT(pDC != NULL);
#
# m_pDC = pDC;
# m_pOldBitmap = NULL;
# m_bMemDC = !pDC->IsPrinting();
#
# if (m_bMemDC)    // Create a Memory DC
# {
# pDC->GetClipBox(&m_rect);
# CreateCompatibleDC(pDC);
# m_bitmap.CreateCompatibleBitmap(pDC, m_rect.Width(), m_rect.Height());
# m_pOldBitmap = SelectObject(&m_bitmap);
# SetWindowOrg(m_rect.left, m_rect.top);
# }
# else        // Make a copy of the relevent parts of the current DC for printing
# {
# m_bPrinting = pDC->m_bPrinting;
# m_hDC       = pDC->m_hDC;
# m_hAttribDC = pDC->m_hAttribDC;
# }
# }
#
# // Destructor copies the contents of the mem DC to the original DC
# ~CBtnMemDC()
# {
# if (m_bMemDC)
# {
# // Copy the offscreen bitmap onto the screen.
# m_pDC->BitBlt(m_rect.left, m_rect.top, m_rect.Width(), m_rect.Height(), this, m_rect.left, m_rect.top, SRCCOPY);
#
# //Swap back the original bitmap.
# SelectObject(m_pOldBitmap);
# } else {
# // All we need to do is replace the DC with an illegal value,
# // this keeps us from accidently deleting the handles associated with
# // the CDC that was passed to the constructor.
# m_hDC = m_hAttribDC = NULL;
# }
# }
#
# // Allow usage as a pointer
# CBtnMemDC* operator->() {return this;}
#
# // Allow usage as a pointer
# operator CBtnMemDC*() {return this;}
#
# private:
# CBitmap  m_bitmap;      // Offscreen bitmap
# CBitmap* m_pOldBitmap;  // bitmap originally found in CBtnMemDC
# CDC*     m_pDC;         // Saves CDC passed in constructor
# CRect    m_rect;        // Rectangle of drawing area.
# BOOL     m_bMemDC;      // TRUE if CDC really is a Memory DC.
# };

#////////////////////////////////////////////////
# CBtnMemDC - memory DC
#
# Author: Keith Rule
# Email:  keithr@europa.com
# Copyright 1996-1999, Keith Rule
#
# You may freely use or modify this code provided this
# Copyright is included in all derived versions.
#
# History - 10/3/97 Fixed scrolling bug.
#                   Added print support. - KR
#
#           11/3/99 Fixed most common complaint. Added
#                   background color fill. - KR
#
#           11/3/99 Added support for mapping modes other than
#                   MM_TEXT as suggested by Lee Sang Hun. - KR
#
# This class implements a memory Device Context which allows
# flicker free drawing.

class CBtnMemDC(CDC):
    # private:  (we are all consenting adults here)
    self.m_bitmap: "CBitmap" = None  # Offscreen bitmap
    self.m_oldBitmap: "CBitmap" = None  # bitmap originally found in CBtnMemDC
    self.m_pDC: "CDC" = None  # Saves CDC passed in constructor
    self.m_rect: "CRect" = None  # Rectangle of drawing area.
    self.m_bMemDC: "BOOL" = None  # TRUE if CDC really is a Memory DC.
    # public:  (we are all consenting adults here)

    def __init__(self, pDC, pRect=None) : CDC():
        ASSERT(pDC != None)

        # Some initialization
        m_pDC = pDC
        m_oldBitmap = None
        m_bMemDC = not pDC.IsPrinting()

        # Get the rectangle to draw
        if pRect == None:
            pDC.GetClipBox(m_rect)
        else:
            m_rect = *pRect

        if m_bMemDC:
            # Create a Memory DC
            CreateCompatibleDC(pDC)
            pDC.LPtoDP(m_rect)

            m_bitmap.CreateCompatibleBitmap(pDC, m_rect.Width(), m_rect.Height())
            m_oldBitmap = SelectObject(m_bitmap)

            SetMapMode(pDC.GetMapMode())
            pDC.DPtoLP(m_rect)
            SetWindowOrg(m_rect.left, m_rect.top)
        else:
            # Make a copy of the relevent parts of the current DC for printing
            m_bPrinting = pDC.m_bPrinting
            m_hDC = pDC.m_hDC
            m_hAttribDC = pDC.m_hAttribDC

        # Fill background
        FillSolidRect(m_rect, pDC.GetBkColor())


    def __del__(self):
        if m_bMemDC:
            # Copy the offscreen bitmap onto the screen.
            m_pDC.BitBlt(m_rect.left, m_rect.top, m_rect.Width(), m_rect.Height(), self, m_rect.left, m_rect.top, SRCCOPY)

            #Swap back the original bitmap.
            SelectObject(m_oldBitmap)
        else:
            # All we need to do is replace the DC with an illegal value,
            # this keeps us from accidently deleting the handles associated with
            # the CDC that was passed to the constructor.
            m_hDC = m_hAttribDC = None

    # Allow usage as a pointer
    CBtnMemDC* operator.()
        return self

    # Allow usage as a pointer
    operator CBtnMemDC*()
        return self

# #endif

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Developer Studio will insert additional declarations immediately before the previous line.

# #endif
