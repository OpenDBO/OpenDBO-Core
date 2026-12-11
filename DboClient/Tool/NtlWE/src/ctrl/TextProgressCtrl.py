# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/TextProgressCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/TextProgressCtrl.cpp` (462 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextProgressCtrl.cpp : implementation file
#
# Written by Chris Maunder (cmaunder@mail.com)
# Copyright 1998.
#
# TextProgressCtrl is a drop-in replacement for the standard
# CProgressCtrl that displays text in a progress control.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed by any means PROVIDING it is not sold for
# profit without the authors written consent, and providing that this
# notice and the authors name is included. If the source code in
# this file is used in any commercial application then an email to
# the me would be nice.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage to your
# computer or anything else vaguely within it's vicinity.
#
# Expect bugs.
#
# Please use and enjoy. Please let me know of any bugs/mods/improvements
# that you have found/implemented and I will fix/incorporate them into this
# file.

#///////////////////////////////////////////////////////////////////////////
# Revision History - by PJ Arends (pja@telus.net)
# July 1, 2001 - added functionality to set font to parent windows font
# July 15, 2001 - added SetTextColour() and GetTextColour() functions
# August 2, 2001 - Added functionality where the control now responds to
#                 PBM_* Progress bar messages. Now the control can be
#                 controlled by sending messages to its HWND.
#                - added PBM_SETTEXTCOLOR and PBM_SETSHOWTEXT messages
#                - added the ability to call GetPos() via OnGetPos()
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from TextProgressCtrl import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif


# #ifndef _MEMDC_H_
#////////////////////////////////////////////////
# CMemDC - memory DC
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
#
# This class implements a memory Device Context

class CMemDC(CDC):
    # public:  (we are all consenting adults here)

    # constructor sets up the memory DC
    def __init__(self, CDC):
        ASSERT(pDC != None)

        m_pDC = pDC
        m_pOldBitmap = None
        m_bMemDC = not pDC.IsPrinting()

        if m_bMemDC:  # Create a Memory DC
            pDC.GetClipBox(m_rect)
            CreateCompatibleDC(pDC)
            m_bitmap.CreateCompatibleBitmap(pDC, m_rect.Width(), m_rect.Height())
            m_pOldBitmap = SelectObject(m_bitmap)
            SetWindowOrg(m_rect.left, m_rect.top)
        else:  # Make a copy of the relevent parts of the current DC for printing
            m_bPrinting = pDC.m_bPrinting
            m_hDC = pDC.m_hDC
            m_hAttribDC = pDC.m_hAttribDC

    # Destructor copies the contents of the mem DC to the original DC
    def __del__(self):
        if m_bMemDC:
            # Copy the offscreen bitmap onto the screen.
            m_pDC.BitBlt(m_rect.left, m_rect.top, m_rect.Width(), m_rect.Height(), self, m_rect.left, m_rect.top, SRCCOPY)

            #Swap back the original bitmap.
            SelectObject(m_pOldBitmap)
        else:
            # All we need to do is replace the DC with an illegal value,
            # this keeps us from accidently deleting the handles associated with
            # the CDC that was passed to the constructor.
            m_hDC = m_hAttribDC = None

    # Allow usage as a pointer
    CMemDC* operator.()

    # Allow usage as a pointer
    operator CMemDC*()

    # private:  (we are all consenting adults here)
    self.m_bitmap: "CBitmap" = None  # Offscreen bitmap
    self.m_pOldBitmap: "CBitmap" = None  # bitmap originally found in CMemDC
    self.m_pDC: "CDC" = None  # Saves CDC passed in constructor
    self.m_rect: "CRect" = None  # Rectangle of drawing area.
    self.m_bMemDC: "BOOL" = None  # TRUE if CDC really is a Memory DC.

# #endif



#///////////////////////////////////////////////////////////////////////////
# CTextProgressCtrl

def __init__(self):
    m_nPos = 0
    m_nStepSize = 1
    m_nMax = 100
    m_nMin = 0
    m_bShowText = True
    m_strText.Empty()
    m_crBarClr = CLR_DEFAULT
    m_crBgClr = CLR_DEFAULT
    m_crTextClr = CLR_DEFAULT

    m_nBarWidth = -1

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CTextProgressCtrl)
    def ON_WM_ERASEBKGND():
        def ON_WM_PAINT():
            def ON_WM_SIZE():
                #}}AFX_MSG_MAP
                def ON_MESSAGE(arg0, arg1):
                    def ON_MESSAGE(arg0, arg1):
                        def ON_MESSAGE(arg0, arg1):
                            def ON_MESSAGE(arg0, arg1):
                                def ON_MESSAGE(arg0, arg1):
                                    def ON_MESSAGE(arg0, arg1):
                                        def ON_MESSAGE(arg0, arg1):
                                            def ON_MESSAGE(arg0, arg1):
                                                def ON_MESSAGE(arg0, arg1):
                                                    def ON_MESSAGE(arg0, arg1):
                                                        def ON_MESSAGE(arg0, arg1):
                                                            def ON_MESSAGE(arg0, arg1):
                                                                def ON_MESSAGE(arg0, arg1):
                                                                    def ON_MESSAGE(arg0, arg1):
                                                                        def END_MESSAGE_MAP():

                                                                            #///////////////////////////////////////////////////////////////////////////
                                                                            # CTextProgressCtrl message handlers

                                                                            def OnSetText(self, arg1, szText) -> "LRESULT":
                                                                                result = Default()

                                                                                if (not szText and m_strText.GetLength()) or (szText and (m_strText != szText)):
                                                                                    m_strText = szText
                                                                                    Invalidate()

                                                                                return result

def OnGetText(self, cchTextMax, szText) -> "LRESULT":
    if not _tcsncpy(szText, m_strText, cchTextMax):
        return 0
    else:
        return min(cchTextMax, m_strText.GetLength())

def OnEraseBkgnd(self, pDC) -> "BOOL":
    return True

def OnSize(self, nType, cx, cy) -> None:
    CProgressCtrl.OnSize(nType, cx, cy)

    m_nBarWidth = -1  # Force update if SetPos called

def OnPaint(self) -> None:
    if m_nMin >= m_nMax:
        return

    COLORREF crBarColour, crBgColour

    crBarColour = (m_crBarClr == CLR_DEFAULT)? .GetSysColor(COLOR_HIGHLIGHT) : m_crBarClr
    crBgColour = (m_crBgClr == CLR_DEFAULT)? .GetSysColor(COLOR_WINDOW) : m_crBgClr

    CRect LeftRect, RightRect, ClientRect
    GetClientRect(ClientRect)

    Fraction = (m_nPos - m_nMin) / ((m_nMax - m_nMin))

    CPaintDC PaintDC(self)  # device context for painting
    CMemDC dc(PaintDC)
    #CPaintDC dc(this);    // device context for painting (if not double buffering)

    dc.SelectObject(GetParent().GetFont())  # pja July 1, 2001

    # Draw Bar
    LeftRect = RightRect = ClientRect

    # #ifdef PBS_VERTICAL
    dwStyle = GetStyle()
    if dwStyle & PBS_VERTICAL:
        LeftRect.top = LeftRect.bottom - ((LeftRect.bottom - LeftRect.top)*Fraction)
        RightRect.bottom = LeftRect.top
    else:
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        LeftRect.right = LeftRect.left + ((LeftRect.right - LeftRect.left)*Fraction)
        RightRect.left = LeftRect.right
    dc.FillSolidRect(LeftRect, crBarColour)
    dc.FillSolidRect(RightRect, crBgColour)

    # Draw Text if not vertical
    if m_bShowText #ifdef PBS_VERTICAL and (dwStyle & PBS_VERTICAL) == 0 #endif:
        str: "CString" = None
        if m_strText.GetLength():
            str = m_strText
        else:
            str.Format("%d%%", (Fraction*100.0))

        dc.SetBkMode(TRANSPARENT)

        dwTextStyle = DT_CENTER | DT_VCENTER | DT_SINGLELINE

        # If we are drawing vertical, then create a new verticla font
        # based on the current font (only works with TrueType fonts)
        CFont font, *pOldFont = None
        # #ifdef PBS_VERTICAL
        if dwStyle & PBS_VERTICAL:
            lf: "LOGFONT" = None
            GetFont().GetLogFont(lf)
            lf.lfEscapement = lf.lfOrientation = 900
            font.CreateFontIndirect(lf)
            pOldFont = dc.SelectObject(font)

            dwTextStyle = DT_VCENTER|DT_CENTER|DT_SINGLELINE
        # #endif

        rgn: "CRgn" = None
        rgn.CreateRectRgn(LeftRect.left, LeftRect.top, LeftRect.right, LeftRect.bottom)
        dc.SelectClipRgn(rgn)
        dc.SetTextColor(m_crTextClr == CLR_DEFAULT ? crBgColour : m_crTextClr)
        dc.DrawText(str, ClientRect, dwTextStyle)

        rgn.DeleteObject()
        rgn.CreateRectRgn(RightRect.left, RightRect.top, RightRect.right, RightRect.bottom)
        dc.SelectClipRgn(rgn)
        dc.SetTextColor(m_crTextClr == CLR_DEFAULT ? crBarColour : m_crTextClr)
        dc.DrawText(str, ClientRect, dwTextStyle)

        if pOldFont:
            dc.SelectObject(pOldFont)
            font.DeleteObject()

#///////////////////////////////////////////////////////////////////////////
# CTextProgressCtrl operations

def OnSetShowText(self, bShow, arg2) -> "HRESULT":
    SetShowText(bShow)

    return S_OK

def SetShowText(self, bShow) -> None:
    if .IsWindow(m_hWnd) and m_bShowText != bShow:
        Invalidate()

    m_bShowText = bShow

def OnSetRange(self, arg1, range) -> "LRESULT":
    OnSetRange32(LOWORD(range), HIWORD(range))

    return S_OK

def OnSetRange32(self, Lower, Upper) -> "LRESULT":
    m_nMax = Upper
    m_nMin = Lower

    return S_OK

def OnGetRange(self, Type, range) -> "LRESULT":
    bType = Type
    pRange = range
    if pRange:
        pRange.iHigh = m_nMax
        pRange.iLow = m_nMin
    return (bType ? m_nMin : m_nMax)

#
# void CTextProgressCtrl::GetRange(int& nLower, int& nUpper) const
# {
# nUpper = m_nMax;
# nLower = m_nMin;
# }

def OnGetPos(self, arg1, arg2) -> "LRESULT":
    return m_nPos

def OnSetPos(self, newPos, arg2) -> "LRESULT":
    if not .IsWindow(m_hWnd):
        return -1

    nPos = newPos

    nOldPos = m_nPos
    m_nPos = nPos

    rect: "CRect" = None
    GetClientRect(rect)

    Fraction = (m_nPos - m_nMin) / ((m_nMax - m_nMin))
    nBarWidth = (Fraction * rect.Width())

    if nBarWidth != m_nBarWidth:
        m_nBarWidth = nBarWidth
        RedrawWindow()

    return nOldPos

def OnStepIt(self, arg1, arg2) -> "LRESULT":
    return SetPos(m_nPos + m_nStepSize)

def OnOffsetPos(self, nPos, arg2) -> "LRESULT":
    return SetPos(m_nPos + nPos)

def OnSetStep(self, nStep, arg2) -> "LRESULT":
    nOldStep = m_nStepSize
    m_nStepSize = nStep
    return nOldStep

def OnSetBarColor(self, arg1, Colour) -> "LRESULT":
    return SetBarColour(Colour)

def SetBarColour(self, crBarClr=CLR_DEFAULT*/) -> "COLORREF":
    if .IsWindow(m_hWnd):
        Invalidate()

    crOldBarClr = m_crBarClr
    m_crBarClr = crBarClr
    return crOldBarClr

def GetBarColour(self) -> "COLORREF":
    return m_crBarClr

def OnSetBkColor(self, arg1, Colour) -> "LRESULT":
    return SetBgColour(Colour)

def SetBgColour(self, crBgClr=CLR_DEFAULT*/) -> "COLORREF":
    if .IsWindow(m_hWnd):
        Invalidate()

    crOldBgClr = m_crBgClr
    m_crBgClr = crBgClr
    return crOldBgClr

def GetBgColour(self) -> "COLORREF":
    return m_crBgClr

def OnSetTextColor(self, arg1, Colour) -> "LRESULT":
    return SetTextColour(Colour)

def SetTextColour(self, crTextClr=CLR_DEFAULT*/) -> "COLORREF":
    if .IsWindow(m_hWnd):
        Invalidate()

    crOldTextClr = m_crTextClr
    m_crTextClr = crTextClr
    return crOldTextClr

def GetTextColour(self) -> "COLORREF":
    return m_crTextClr
