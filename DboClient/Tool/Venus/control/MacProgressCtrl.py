# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/MacProgressCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/MacProgressCtrl.cpp` (635 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MacProgressCtrl.cpp : implementation file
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


from stdafx import *  # noqa: F403 (it is fine)
from MacProgressCtrl import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

IDT_INDETERMINATE = 100
IND_BAND_WIDTH = 20

# Funtion prototypes.
def LightenColor(crColor, byIncreaseVal) -> "COLORREF": ...
def DarkenColor(crColor, byReduceVal) -> "COLORREF": ...

#-------------------------------------------------------------------
#
def LightenColor(crColor, byIncreaseVal) -> "COLORREF":
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	crColor - References a COLORREF structure.
    #						byReduceVal - The amount to reduce the RGB values by.
    #
    # Remarks		:	Lightens a color by increasing the RGB values by the given number.
    #
if True:  # scoped block (python does not have those, so here is an if)
    byRed = GetRValue(crColor)
    byGreen = GetGValue(crColor)
    byBlue = GetBValue(crColor)

    if (byRed + byIncreaseVal) <= 255:
        byRed = BYTE(byRed + byIncreaseVal)
    if (byGreen + byIncreaseVal) <= 255:
        byGreen = BYTE(byGreen + byIncreaseVal)
    if (byBlue + byIncreaseVal) <= 255:
        byBlue = BYTE(byBlue + byIncreaseVal)

    return RGB(byRed, byGreen, byBlue)
# LightenColorref

#-------------------------------------------------------------------
#
def DarkenColor(crColor, byReduceVal) -> "COLORREF":
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	crColor - References a COLORREF structure.
    #						byReduceVal - The amount to reduce the RGB values by.
    #
    # Remarks		:	Darkens a color by reducing the RGB values by the given number.
    #
if True:  # scoped block (python does not have those, so here is an if)
    byRed = GetRValue(crColor)
    byGreen = GetGValue(crColor)
    byBlue = GetBValue(crColor)

    if byRed >= byReduceVal:
        byRed = BYTE(byRed - byReduceVal)
    if byGreen >= byReduceVal:
        byGreen = BYTE(byGreen - byReduceVal)
    if byBlue >= byReduceVal:
        byBlue = BYTE(byBlue - byReduceVal)

    return RGB(byRed, byGreen, byBlue)
# DarkenColorref

#///////////////////////////////////////////////////////////////////////////
# CMacProgressCtrl

#-------------------------------------------------------------------
#
def __init__(self):
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Standard constructor.
    #
if True:  # scoped block (python does not have those, so here is an if)
    m_bIndeterminate = False
    m_nIndOffset = 0
    m_crColor = .GetSysColor(COLOR_HIGHLIGHT)
    GetColors()
    CreatePens()
# CMacProgressCtrl

#-------------------------------------------------------------------
#
def __del__(self):
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	None.
    #
    # Remarks		:	None.
    #
if True:  # scoped block (python does not have those, so here is an if)
    DeletePens()
# ~CMacProgressCtrl


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CMacProgressCtrl)
    def ON_WM_PAINT():
        def ON_WM_TIMER():
            def ON_WM_ERASEBKGND():
                #}}AFX_MSG_MAP
                def END_MESSAGE_MAP():

                    #///////////////////////////////////////////////////////////////////////////
                    # CMacProgressCtrl message handlers

                    #-------------------------------------------------------------------
                    #
                    def OnPaint(self) -> None:
                        pass  # TODO(snake): port the rest of this
                        #
                        # Return Value:	None.
                        #
                        # Parameters	:	None.
                        #
                        # Remarks		:	The framework calls this member function when Windows
                        #						or an application makes a request to repaint a portion
                        #						of an application뭩 window.
                        #
                    if True:  # scoped block (python does not have those, so here is an if)
                        CPaintDC dcPaint(self)  # device context for painting
                        CRect rect, rectClient
                        GetClientRect(rectClient)
                        rect = rectClient
                        bVertical = GetStyle() & PBS_VERTICAL

                        # Create a memory DC for drawing.
                        dc: "CDC" = None
                        dc.CreateCompatibleDC(dcPaint)
                        nSavedDC = dc.SaveDC()
                        bmp: "CBitmap" = None
                        bmp.CreateCompatibleBitmap(dcPaint, rect.Width(), rect.Height())
                        pOldBmp = dc.SelectObject(bmp)

                        CBrush br1(m_crColorLightest)
                        CBrush br2(.GetSysColor(COLOR_3DFACE))
                        dc.FillRect(rect, br2)

                        int nLower, nUpper
                        GetRange(nLower, nUpper)

                        # Determine the size of the bar and draw it.
                        if bVertical:
                            if not m_bIndeterminate:
                                rect.top = rect.bottom - int((rect.Height() * float(GetPos() - nLower)) / float(nUpper - nLower))
                            dc.FillRect(rect, br1)
                            DrawVerticalBar(dc, rect)
                        else:
                            if not m_bIndeterminate:
                                rect.right = int((rect.Width() * float(GetPos() - nLower)) / float(nUpper - nLower))
                            dc.FillRect(rect, br1)
                            DrawHorizontalBar(dc, rect)

                        dcPaint.BitBlt(rectClient.left, rectClient.top, rectClient.Width(), rectClient.Height(), dc, rectClient.left, rectClient.top, SRCCOPY)

                        dc.SelectObject(pOldBmp)
                        dc.RestoreDC(nSavedDC)
                        dc.DeleteDC()
# OnPaint

#-------------------------------------------------------------------
#
def DrawHorizontalBar(self, pDC, rect) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	pDC - Specifies the device context object.
    #						rect - Specifies the rectangle of the progess bar.
    #
    # Remarks		:	Draws a horizontal progress bar.
    #
if True:  # scoped block (python does not have those, so here is an if)
    if not rect.Width():
        return

    nLeft = rect.left
    nTop = rect.top
    nBottom = rect.bottom

    # Assume we're not drawing the indeterminate state.
    pOldPen = pDC.SelectObject(m_penColorLight)

    if m_bIndeterminate:
        pOldPen = pDC.SelectObject(m_penColor)
        nNumBands = (rect.Width() / IND_BAND_WIDTH) + 2
        nHeight = rect.Height() + 1

        nAdjust = nLeft - IND_BAND_WIDTH + m_nIndOffset
        nXpos = 0
        nYpos1 = nTop + 1
        nYpos2 = nBottom - 2

        for i in range(0, nNumBands):
            nXpos = nAdjust + (i * IND_BAND_WIDTH)

            pDC.SelectObject(m_penColorDarker)
            pDC.MoveTo(nXpos + 1, nTop)
            pDC.LineTo(nXpos + nHeight, nBottom)

            pDC.SelectObject(m_penColorDark)
            pDC.MoveTo(nXpos + 2, nTop)
            pDC.LineTo(nXpos + nHeight + 1, nBottom)
            pDC.MoveTo(nXpos + 10, nTop)
            pDC.LineTo(nXpos + nHeight + 9, nBottom)

            pDC.SelectObject(m_penColor)
            pDC.MoveTo(nXpos + 3, nTop)
            pDC.LineTo(nXpos + nHeight + 2, nBottom)
            pDC.MoveTo(nXpos + 9, nTop)
            pDC.LineTo(nXpos + nHeight + 8, nBottom)

            pDC.SelectObject(m_penColorLight)
            pDC.MoveTo(nXpos + 4, nTop)
            pDC.LineTo(nXpos + nHeight + 3, nBottom)
            pDC.MoveTo(nXpos + 8, nTop)
            pDC.LineTo(nXpos + nHeight + 7, nBottom)

            pDC.SelectObject(m_penColorLighter)
            pDC.MoveTo(nXpos + 5, nTop)
            pDC.LineTo(nXpos + nHeight + 4, nBottom)
            pDC.MoveTo(nXpos + 7, nTop)
            pDC.LineTo(nXpos + nHeight + 6, nBottom)
        # for the number of bands
    # if indeterminate
    else:
        nRight = rect.right

        pDC.MoveTo(nLeft + 2, nBottom - 4)
        pDC.LineTo(nRight - 2, nBottom - 4)
        pDC.MoveTo(nLeft + 2, nTop + 2)
        pDC.LineTo(nRight - 2, nTop + 2)
        pDC.SetPixel(nLeft + 1, nBottom - 3, m_crColorLight)
        pDC.SetPixel(nLeft + 1, nTop + 1, m_crColorLight)

        pDC.SelectObject(m_penColorLighter)
        pDC.MoveTo(nLeft + 2, nBottom - 5)
        pDC.LineTo(nRight - 3, nBottom - 5)
        pDC.LineTo(nRight - 3, nTop + 3)
        pDC.LineTo(nLeft + 1, nTop + 3)
        pDC.SetPixel(nLeft + 1, nBottom - 4, m_crColorLighter)
        pDC.SetPixel(nLeft + 1, nTop + 2, m_crColorLighter)

        pDC.SelectObject(m_penColor)
        pDC.MoveTo(nLeft, nBottom - 1)
        pDC.LineTo(nLeft, nTop)
        pDC.LineTo(nLeft + 2, nTop)
        pDC.SetPixel(nLeft + 1, nBottom - 2, m_crColor)
        pDC.MoveTo(nLeft + 2, nBottom - 3)
        pDC.LineTo(nRight - 2, nBottom - 3)
        pDC.MoveTo(nLeft + 2, nTop + 1)
        pDC.LineTo(nRight - 1, nTop + 1)

        pDC.SelectObject(m_penColorDark)
        pDC.MoveTo(nLeft + 2, nBottom - 2)
        pDC.LineTo(nRight - 2, nBottom - 2)
        pDC.LineTo(nRight - 2, nTop + 1)
        pDC.MoveTo(nLeft + 2, nTop)
        pDC.LineTo(nRight, nTop)
        pDC.SetPixel(nLeft + 1, nBottom - 1, m_crColorDark)

        pDC.SelectObject(m_penColorDarker)
        pDC.MoveTo(nLeft + 2, nBottom - 1)
        pDC.LineTo(nRight - 1, nBottom - 1)
        pDC.LineTo(nRight - 1, nTop)

        pDC.SelectObject(m_penShadow)
        pDC.MoveTo(nRight, nTop)
        pDC.LineTo(nRight, nBottom)

        pDC.SelectObject(m_penLiteShadow)
        pDC.MoveTo(nRight + 1, nTop)
        pDC.LineTo(nRight + 1, nBottom)
    # if not indeterminate

    pDC.SelectObject(pOldPen)
# DrawHorizontalBar

#-------------------------------------------------------------------
#
def DrawVerticalBar(self, pDC, rect) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	pDC - Specifies the device context object.
    #						rect - Specifies the rectangle of the progess bar.
    #
    # Remarks		:	Draws a vertical progress bar.
    #
if True:  # scoped block (python does not have those, so here is an if)
    nHeight = rect.Height()
    if not nHeight:
        return

    nLeft = rect.left
    nTop = rect.top
    nRight = rect.right
    nBottom = rect.bottom

    pOldPen = pDC.SelectObject(m_penColor)

    if m_bIndeterminate:
        nNumBands = (nHeight / IND_BAND_WIDTH) + 2
        nHeight = rect.Width() + 1

        nAdjust = nBottom - m_nIndOffset
        nXpos1 = nLeft
        nXpos2 = nRight + 1
        nYpos = nTop + 1

        for i in range(0, nNumBands):
            nYpos = nAdjust - (i * IND_BAND_WIDTH)

            pDC.SelectObject(m_penColorDarker)
            pDC.MoveTo(nXpos1, nYpos)
            pDC.LineTo(nXpos2, nYpos + nHeight)

            pDC.SelectObject(m_penColorDark)
            pDC.MoveTo(nXpos1, nYpos + 1)
            pDC.LineTo(nXpos2, nYpos + nHeight + 1)
            pDC.MoveTo(nXpos1, nYpos + 9)
            pDC.LineTo(nXpos2, nYpos + nHeight + 9)

            pDC.SelectObject(m_penColor)
            pDC.MoveTo(nXpos1, nYpos + 2)
            pDC.LineTo(nXpos2, nYpos + nHeight + 2)
            pDC.MoveTo(nXpos1, nYpos + 8)
            pDC.LineTo(nXpos2, nYpos + nHeight + 8)

            pDC.SelectObject(m_penColorLight)
            pDC.MoveTo(nXpos1, nYpos + 3)
            pDC.LineTo(nXpos2, nYpos + nHeight + 3)
            pDC.MoveTo(nXpos1, nYpos + 7)
            pDC.LineTo(nXpos2, nYpos + nHeight + 7)

            pDC.SelectObject(m_penColorLighter)
            pDC.MoveTo(nXpos1, nYpos + 4)
            pDC.LineTo(nXpos2, nYpos + nHeight + 4)
            pDC.MoveTo(nXpos1, nYpos + 6)
            pDC.LineTo(nXpos2, nYpos + nHeight + 6)
        # for the number of bands
    # if indeterminate
    else:
        if nHeight > 3:
            pDC.MoveTo(nLeft, nTop + 1)
            pDC.LineTo(nLeft, nTop)
            pDC.LineTo(nRight, nTop)
            pDC.MoveTo(nLeft + 1, nBottom - 2)
            pDC.LineTo(nLeft + 1, nTop + 1)
            pDC.MoveTo(nRight - 3, nBottom - 3)
            pDC.LineTo(nRight - 3, nTop + 1)
            pDC.SetPixel(nRight - 2, nTop + 1, m_crColor)

            pDC.SelectObject(m_penColorLight)
            pDC.MoveTo(nLeft + 2, nBottom - 3)
            pDC.LineTo(nLeft + 2, nTop + 1)
            pDC.MoveTo(nRight - 4, nBottom - 3)
            pDC.LineTo(nRight - 4, nTop + 1)
            pDC.SetPixel(nLeft + 1, nTop + 1, m_crColorLight)
            pDC.SetPixel(nRight - 3, nTop + 1, m_crColorLight)

            pDC.SelectObject(m_penColorLighter)
            pDC.MoveTo(nLeft + 3, nBottom - 3)
            pDC.LineTo(nLeft + 3, nTop + 1)
            pDC.MoveTo(nRight - 5, nBottom - 3)
            pDC.LineTo(nRight - 5, nTop + 1)
            pDC.SetPixel(nLeft + 2, nTop + 1, m_crColorLighter)
            pDC.SetPixel(nRight - 4, nTop + 1, m_crColorLighter)

            pDC.SelectObject(m_penColorDark)
            pDC.MoveTo(nLeft, nBottom - 1)
            pDC.LineTo(nLeft, nTop + 1)
            pDC.MoveTo(nLeft + 2, nBottom - 2)
            pDC.LineTo(nRight - 2, nBottom - 2)
            pDC.LineTo(nRight - 2, nTop + 1)
            pDC.SetPixel(nRight - 1, nTop + 1, m_crColorDark)

            pDC.SelectObject(m_penColorDarker)
            pDC.MoveTo(nLeft + 1, nBottom - 1)
            pDC.LineTo(nRight - 1, nBottom - 1)
            pDC.LineTo(nRight - 1, nTop + 1)
        else:
            CBrush br(m_crColor)
            pOldBrush = pDC.SelectObject(br)
            pDC.SelectObject(m_penColorDark)
            pDC.Rectangle(rect)
            pDC.SelectObject(pOldBrush)
    # if not indeterminate

    pDC.SelectObject(pOldPen)
# DrawVerticalBar

#-------------------------------------------------------------------
#
def OnEraseBkgnd(self, pDC) -> "BOOL":
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	Nonzero if it erases the background; otherwise 0.
    #
    # Parameters	:	pDC - Specifies the device-context object.
    #
    # Remarks		:	The framework calls this member function when the
    #						CWnd object background needs erasing (for example,
    #						when resized). It is called to prepare an invalidated
    #						region for painting.
    #
if True:  # scoped block (python does not have those, so here is an if)
    return True
# OnEraseBkgnd

#-------------------------------------------------------------------
#
def GetColors(self) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Calculates the lighter and darker colors, as well as
    #						the shadow colors.
    #
if True:  # scoped block (python does not have those, so here is an if)
    m_crColorLight = LightenColor(m_crColor, 51)
    m_crColorLighter = LightenColor(m_crColorLight, 51)
    m_crColorLightest = LightenColor(m_crColorLighter, 51)
    m_crColorDark = DarkenColor(m_crColor, 51)
    m_crColorDarker = DarkenColor(m_crColorDark, 51)
    m_crDkShadow = .GetSysColor(COLOR_3DDKSHADOW)
    m_crLiteShadow = .GetSysColor(COLOR_3DSHADOW)

    # Get a color halfway between COLOR_3DDKSHADOW and COLOR_3DSHADOW
    byRed3DDkShadow = GetRValue(m_crDkShadow)
    byRed3DLiteShadow = GetRValue(m_crLiteShadow)
    byGreen3DDkShadow = GetGValue(m_crDkShadow)
    byGreen3DLiteShadow = GetGValue(m_crLiteShadow)
    byBlue3DDkShadow = GetBValue(m_crDkShadow)
    byBlue3DLiteShadow = GetBValue(m_crLiteShadow)

    m_crShadow = RGB(byRed3DLiteShadow + ((byRed3DDkShadow - byRed3DLiteShadow) >> 1), byGreen3DLiteShadow + ((byGreen3DDkShadow - byGreen3DLiteShadow) >> 1), byBlue3DLiteShadow + ((byBlue3DDkShadow - byBlue3DLiteShadow) >> 1))
# GetColors

#-------------------------------------------------------------------
#
def SetColor(self, crColor) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	crColor - New color.
    #
    # Remarks		:	Sets the progress	bar control's color. The lighter
    #						darker colors are recalculated, and the pens recreated.
    #
if True:  # scoped block (python does not have those, so here is an if)
    m_crColor = crColor
    GetColors()
    CreatePens()
    RedrawWindow()
# SetColor

#-------------------------------------------------------------------
#
def GetColor(self) -> "COLORREF":
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	The current color.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Returns the progress bar control's current color.
    #
if True:  # scoped block (python does not have those, so here is an if)
    return m_crColor
# GetColor

#-------------------------------------------------------------------
#
def CreatePens(self) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Deletes the pen objects, if necessary, and creates them.
    #
if True:  # scoped block (python does not have those, so here is an if)
    DeletePens()

    m_penColorLight.CreatePen(PS_SOLID, 1, m_crColorLight)
    m_penColorLighter.CreatePen(PS_SOLID, 1, m_crColorLighter)
    m_penColor.CreatePen(PS_SOLID, 1, m_crColor)
    m_penColorDark.CreatePen(PS_SOLID, 1, m_crColorDark)
    m_penColorDarker.CreatePen(PS_SOLID, 1, m_crColorDarker)
    m_penDkShadow.CreatePen(PS_SOLID, 1, m_crDkShadow)
    m_penShadow.CreatePen(PS_SOLID, 1, m_crShadow)
    m_penLiteShadow.CreatePen(PS_SOLID, 1, m_crLiteShadow)
# CreatePens

#-------------------------------------------------------------------
#
def DeletePens(self) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Deletes the pen objects.
    #
if True:  # scoped block (python does not have those, so here is an if)
    if m_penColorLight.m_hObject:
        m_penColorLight.DeleteObject()
    if m_penColorLighter.m_hObject:
        m_penColorLighter.DeleteObject()
    if m_penColor.m_hObject:
        m_penColor.DeleteObject()
    if m_penColorDark.m_hObject:
        m_penColorDark.DeleteObject()
    if m_penColorDarker.m_hObject:
        m_penColorDarker.DeleteObject()
    if m_penDkShadow.m_hObject:
        m_penDkShadow.DeleteObject()
    if m_penShadow.m_hObject:
        m_penShadow.DeleteObject()
    if m_penLiteShadow.m_hObject:
        m_penLiteShadow.DeleteObject()
# DeletePens

#-------------------------------------------------------------------
#
def SetIndeterminate(self, bIndeterminate) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	bIndeterminate - Specifies the indeterminate state.
    #
    # Remarks		:	Sets the indeterminate flag.
    #
if True:  # scoped block (python does not have those, so here is an if)
    m_bIndeterminate = bIndeterminate

    if m_bIndeterminate:
        rect: "CRect" = None
        GetClientRect(rect)
        m_nIndOffset = 0

        RedrawWindow()
        SetTimer(IDT_INDETERMINATE, 25, None)
    else:
        KillTimer(IDT_INDETERMINATE)
        RedrawWindow()
# SetIndeterminate

#-------------------------------------------------------------------
#
def GetIndeterminate(self) -> "BOOL":
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	m_bIndeterminate.
    #
    # Parameters	:	None.
    #
    # Remarks		:	Returns m_bIndeterminate.
    #
if True:  # scoped block (python does not have those, so here is an if)
    return m_bIndeterminate
# GetIndeterminate

#-------------------------------------------------------------------
#
def OnTimer(self, nIDEvent) -> None:
    pass  # TODO(snake): port the rest of this
    #
    # Return Value:	None.
    #
    # Parameters	:	nIDEvent - Specifies the identifier of the timer.
    #
    # Remarks		:	The framework calls this member function after each
    #						interval specified in the SetTimer member function used
    #						to install a timer.
    #
if True:  # scoped block (python does not have those, so here is an if)
    # Increment the indeterminate bar offset and redraw the window.
    if nIDEvent == IDT_INDETERMINATE:
        KillTimer(nIDEvent)

        if m_nIndOffset += 1 > IND_BAND_WIDTH - 1:
            m_nIndOffset = 0
        RedrawWindow()

        SetTimer(IDT_INDETERMINATE, 25, None)
# OnTimer
