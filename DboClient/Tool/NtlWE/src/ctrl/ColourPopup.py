# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/ColourPopup.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/ColourPopup.cpp` (645 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ColourPopup.cpp : implementation file
#
# Written by Chris Maunder (Chris.Maunder@cbr.clw.csiro.au)
# Extended by Alexander Bischofberger (bischofb@informatik.tu-muenchen.de)
# Copyright (c) 1998.
#
# ColourPopup is a helper class for the colour picker control
# CColourPicker. Check out the header file or the accompanying
# HTML doc file for details.
#
# This code may be used in compiled form in any way you desire. This
# file may be redistributed unmodified by any means PROVIDING it is
# not sold for profit without the authors written consent, and
# providing that this notice and the authors name is included.
#
# This file is provided "as is" with no expressed or implied warranty.
# The author accepts no liability if it causes any damage to you or your
# computer whatsoever. It's free, so don't hassle me about it.
#
# Expect bugs.
#
# Please use and enjoy. Please let me know of any bugs/mods/improvements
# that you have found/implemented and I will fix/incorporate them into this
# file.

from stdafx import *  # noqa: F403 (it is fine)
from afxdlgs import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI
from ColourPicker import *  # noqa: F403 (it is fine)
from ColourPopup import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

TEXT_BOX_VALUE = -2 // Sorry about self hack...
MAX_COLOURS = 100


ColourTableEntry CColourPopup.m_crColours[] =





#///////////////////////////////////////////////////////////////////////////
# CColourPopup

def __init__(self):
    Initialise()

def __init__(self, p, crColour, pParentWnd, nID, szCustomText=None */):
    Initialise()

    m_crColour = m_crInitialColour = crColour
    if szCustomText != None:
        m_bShowCustom = True
        m_strCustomText = szCustomText
    else:
        m_bShowCustom = False
    m_pParent = pParentWnd

    CColourPopup.Create(p, crColour, pParentWnd, nID, szCustomText)

def Initialise(self) -> None:
    m_nNumColours = len(m_crColours)/len(ColourTableEntry)
    ASSERT(m_nNumColours <= MAX_COLOURS)
    if m_nNumColours > MAX_COLOURS:
        m_nNumColours = MAX_COLOURS

    m_nNumColumns = 0
    m_nNumRows = 0
    m_nBoxSize = 18
    m_nMargin = .GetSystemMetrics(SM_CXEDGE)
    m_nCurrentRow = -1
    m_nCurrentCol = -1
    m_nChosenColourRow = -1
    m_nChosenColourCol = -1
    m_strCustomText = _T("More Colors...")
    m_bShowCustom = True
    m_pParent = None
    m_crColour = m_crInitialColour = RGB(0,0,0)

    # Idiot check: Make sure the colour square is at least 5 x 5;
    if m_nBoxSize - 2*m_nMargin - 2 < 5:
        m_nBoxSize = 5 + 2*m_nMargin + 2

    # Create the font
    ncm: "NONCLIENTMETRICS" = None
    ncm.cbSize = len(NONCLIENTMETRICS)
    VERIFY(SystemParametersInfo(SPI_GETNONCLIENTMETRICS, len(NONCLIENTMETRICS), ncm, 0))
    m_Font.CreateFontIndirect(&(ncm.lfMessageFont))

    # Create the palette
    # struct  (no idea what this block is)
    if True:
        LogPalette: "LOGPALETTE" = None
        PalEntry = [None] * MAX_COLOURS  # was PALETTEENTRY[MAX_COLOURS]

    pLogPalette = (LOGPALETTE*) pal
    pLogPalette.palVersion = 0x300
    pLogPalette.palNumEntries = m_nNumColours

    for i in range(0, m_nNumColours):
        pLogPalette.palPalEntry[i].peRed = GetRValue(m_crColours[i].crColour)
        pLogPalette.palPalEntry[i].peGreen = GetGValue(m_crColours[i].crColour)
        pLogPalette.palPalEntry[i].peBlue = GetBValue(m_crColours[i].crColour)
        pLogPalette.palPalEntry[i].peFlags = 0

    m_Palette.CreatePalette(pLogPalette)

def __del__(self):
    m_Font.DeleteObject()
    m_Palette.DeleteObject()

def Create(self, p, crColour, pParentWnd, nID, szCustomText=None */) -> "BOOL":
    ASSERT(pParentWnd and .IsWindow(pParentWnd.GetSafeHwnd()))
    ASSERT(pParentWnd.IsKindOf(RUNTIME_CLASS(CColourPicker)))

    m_pParent = pParentWnd
    m_crColour = m_crInitialColour = crColour

    # Get the class name and create the window
    szClassName = AfxRegisterWndClass(CS_CLASSDC|CS_SAVEBITS|CS_HREDRAW|CS_VREDRAW, 0, GetStockObject(LTGRAY_BRUSH),0)

    if not CWnd.CreateEx(0, szClassName, _T(""), WS_VISIBLE|WS_POPUP, p.x, p.y, 100, 100, pParentWnd.GetSafeHwnd(), 0, None):
        return False

    # Store the Custom text
    if szCustomText != None:
        m_strCustomText = szCustomText

    # Set the window size
    SetWindowSize()

    # Create the tooltips
    CreateToolTips()

    # Find which cell (if any) corresponds to the initial colour
    FindCellFromColour(crColour)

    # Capture all mouse events for the life of this window
    SetCapture()

    return True

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CColourPopup)
    def ON_WM_NCDESTROY():
        def ON_WM_LBUTTONUP():
            def ON_WM_PAINT():
                def ON_WM_MOUSEMOVE():
                    def ON_WM_KEYDOWN():
                        def ON_WM_QUERYNEWPALETTE():
                            def ON_WM_PALETTECHANGED():
                                #}}AFX_MSG_MAP
                                def END_MESSAGE_MAP():

                                    #///////////////////////////////////////////////////////////////////////////
                                    # CColourPopup message handlers

                                    # For tooltips
                                    def PreTranslateMessage(self, pMsg) -> "BOOL":
                                        m_ToolTip.RelayEvent(pMsg)
                                        return CWnd.PreTranslateMessage(pMsg)

# If an arrow key is pressed, then move the selection
def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    row = m_nCurrentRow,
    col = m_nCurrentCol

    if nChar == VK_DOWN:
        if row < 0:
            row = 0
            col = 0
        elif row < m_nNumRows-1:
            row += 1
        else:
            row = TEXT_BOX_VALUE
            col = TEXT_BOX_VALUE
        ChangeSelection(row, col)

    if nChar == VK_UP:
        if row < 0:
            row = m_nNumRows-1
            col = 0
        elif row > 0:
            row -= 1
        else:
            row = TEXT_BOX_VALUE
            col = TEXT_BOX_VALUE
        ChangeSelection(row, col)

    if nChar == VK_RIGHT:
        if col < 0:
            row = 0
            col = 0
        elif col < m_nNumColumns-1:
            col += 1
        else:
            col = 0
        ChangeSelection(row, col)

    if nChar == VK_LEFT:
        if col < 0:
            row = m_nNumRows-1
            col = m_nNumColumns-1
        elif col > 0:
            col -= 1
        else:
            col = m_nNumColumns-1
        ChangeSelection(row, col)

    if nChar == VK_ESCAPE:
        m_crColour = m_crInitialColour
        EndSelection(CPN_SELENDCANCEL)
        return

    if nChar == VK_RETURN:
        EndSelection(CPN_SELENDOK)
        return

    CWnd.OnKeyDown(nChar, nRepCnt, nFlags)

# auto-deletion
def OnNcDestroy(self) -> None:
    CWnd.OnNcDestroy()
    del self

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting

    # Draw colour cells
    for row in range(0, m_nNumRows):
        for col in range(0, m_nNumColumns):
            DrawCell(dc, row, col)

    # Draw custom text
    if m_bShowCustom:
        DrawCell(dc, TEXT_BOX_VALUE, TEXT_BOX_VALUE)

    # Draw raised window edge (ex-window style WS_EX_WINDOWEDGE is sposed to do this,
    # but for some reason isn't
    rect: "CRect" = None
    GetClientRect(rect)
    dc.DrawEdge(rect, EDGE_RAISED, BF_RECT)

def OnMouseMove(self, nFlags, point) -> None:
    int row, col

    # Translate points to be relative raised window edge
    point.x -= m_nMargin
    point.y -= m_nMargin

    # First check we aren't in text box
    if m_bShowCustom and m_TextRect.PtInRect(point):
        row = col = TEXT_BOX_VALUE  # Special value meaning Text Box (hack!)
    else:
        # Take into account text box
        if m_bShowCustom:
            point.y -= m_TextRect.Height()

        # Get the row and column
        row = point.y / m_nBoxSize,
        col = point.x / m_nBoxSize

        # In range? If not, default and exit
        if row < 0 or row >= m_nNumRows or col < 0 or col >= m_nNumColumns:
            CWnd.OnMouseMove(nFlags, point)
            return

    # OK - we have the row and column of the current selection (may be TEXT_BOX_VALUE)
    # Has the row/col selection changed? If yes, then redraw old and new cells.
    if row != m_nCurrentRow or col != m_nCurrentCol:
        ChangeSelection(row, col)

    CWnd.OnMouseMove(nFlags, point)

# End selection on LButtonUp
def OnLButtonUp(self, nFlags, point) -> None:
    CWnd.OnLButtonUp(nFlags, point)

    pos = GetMessagePos()
    point = CPoint(LOWORD(pos), HIWORD(pos))

    if m_WindowRect.PtInRect(point):
        EndSelection(CPN_SELENDOK)
    else:
        EndSelection(CPN_SELENDCANCEL)

#///////////////////////////////////////////////////////////////////////////
# CColourPopup implementation

def FindCellFromColour(self, crColour) -> None:
    for row in range(0, m_nNumRows):
        for col in range(0, m_nNumColumns):
            if GetColour(row, col) == crColour:
                m_nChosenColourRow = row
                m_nChosenColourCol = col
                return

    m_nChosenColourRow = TEXT_BOX_VALUE
    m_nChosenColourCol = TEXT_BOX_VALUE

# Gets the dimensions of the colour cell given by (row,col)
def GetCellRect(self, row, col, rect) -> "BOOL":
    if row < 0 or row >= m_nNumRows or col < 0 or col >= m_nNumColumns:
        return False

    rect.left = col*m_nBoxSize + m_nMargin
    rect.top = row*m_nBoxSize + m_nMargin

    # Move everything down if we are displaying text
    if m_bShowCustom:
        rect.top += (m_nMargin + m_TextRect.Height())

    rect.right = rect.left + m_nBoxSize
    rect.bottom = rect.top + m_nBoxSize

    return True

# Works out an appropriate size and position of this window
def SetWindowSize(self) -> None:
    TextSize: "CSize" = None

    # If we are showing a custom text area, get the font and text size.
    if m_bShowCustom:
        # Get the size of the custom text
        CClientDC dc(self)
        pOldFont = dc.SelectObject(m_Font)
        TextSize = dc.GetTextExtent(m_strCustomText) + CSize(2*m_nMargin,2*m_nMargin)
        dc.SelectObject(pOldFont)

        # Add even more space to draw the horizontal line
        TextSize.cy += 2*m_nMargin + 2

    # Get the number of columns and rows
    #m_nNumColumns = (int) sqrt((double)m_nNumColours);    // for a square window (yuk)
    m_nNumColumns = 8
    m_nNumRows = m_nNumColours / m_nNumColumns
    if m_nNumColours % m_nNumColumns:
        m_nNumRows += 1

    # Get the current window position, and set the new size
    rect: "CRect" = None
    GetWindowRect(rect)

    m_WindowRect.SetRect(rect.left, rect.top, rect.left + m_nNumColumns*m_nBoxSize + 2*m_nMargin, rect.top + m_nNumRows*m_nBoxSize + 2*m_nMargin)

    # if custom text, then expand window if necessary, and set text width as
    # window width
    if m_bShowCustom:
        m_WindowRect.bottom += (m_nMargin + TextSize.cy)
        if TextSize.cx > m_WindowRect.Width():
            m_WindowRect.right = m_WindowRect.left + TextSize.cx
        TextSize.cx = m_WindowRect.Width()-2*m_nMargin

        # Work out the text area
        m_TextRect.SetRect(m_nMargin, m_nMargin, m_nMargin+TextSize.cx, m_nMargin+TextSize.cy)

    # Need to check it'll fit on screen: Too far right?
    CSize ScreenSize(.GetSystemMetrics(SM_CXSCREEN), .GetSystemMetrics(SM_CYSCREEN))
    if m_WindowRect.right > ScreenSize.cx:
        m_WindowRect.OffsetRect(-(m_WindowRect.right - ScreenSize.cx), 0)

    # Too far left?
    if m_WindowRect.left < 0:
        m_WindowRect.OffsetRect( -m_WindowRect.left, 0)

    # Bottom falling out of screen?
    if m_WindowRect.bottom > ScreenSize.cy:
        ParentRect: "CRect" = None
        m_pParent.GetWindowRect(ParentRect)
        m_WindowRect.OffsetRect(0, -(ParentRect.Height() + m_WindowRect.Height()))

    # Set the window size and position
    MoveWindow(m_WindowRect, True)

def CreateToolTips(self) -> None:
    # Create the tool tip
    if not m_ToolTip.Create(self):
        return

    # Add a tool for each cell
    for row in range(0, m_nNumRows):
        for col in range(0, m_nNumColumns):
            rect: "CRect" = None
            if not GetCellRect(row, col, rect):
                continue
            m_ToolTip.AddTool(self, GetColourName(row, col), rect, 1)

def ChangeSelection(self, row, col) -> None:
    CClientDC dc(self)  # device context for drawing

    if (m_nCurrentRow >= 0 and m_nCurrentRow < m_nNumRows and m_nCurrentCol >= 0 and m_nCurrentCol < m_nNumColumns) or (m_nCurrentCol == TEXT_BOX_VALUE and m_nCurrentCol == TEXT_BOX_VALUE):
        # Set Current selection as invalid and redraw old selection (this way
        # the old selection will be drawn unselected)
        OldRow = m_nCurrentRow, OldCol = m_nCurrentCol
        m_nCurrentRow = m_nCurrentCol = -1
        DrawCell(dc, OldRow, OldCol)

    # Set the current selection as row/col and draw (it will be drawn selected)
    m_nCurrentRow = row
    m_nCurrentCol = col
    DrawCell(dc, m_nCurrentRow, m_nCurrentCol)

    # Store the current colour
    if m_nCurrentRow == TEXT_BOX_VALUE and m_nCurrentCol == TEXT_BOX_VALUE:
        m_pParent.SendMessage(CPN_SELCHANGE, m_crInitialColour, 0)
    else:
        m_crColour = GetColour(m_nCurrentRow, m_nCurrentCol)
        m_pParent.SendMessage(CPN_SELCHANGE, m_crColour, 0)

def EndSelection(self, nMessage) -> None:
    ReleaseCapture()

    # If custom text selected, perform a custom colour selection
    if nMessage != CPN_SELENDCANCEL and m_nCurrentCol == TEXT_BOX_VALUE and m_nCurrentRow == TEXT_BOX_VALUE:
        CColorDialog dlg(m_crInitialColour, CC_FULLOPEN | CC_ANYCOLOR, self)

        if dlg.DoModal() == IDOK:
            m_crColour = dlg.GetColor()
        else:
            m_crColour = m_crInitialColour

    if nMessage == CPN_SELENDCANCEL:
        m_crColour = m_crInitialColour

    m_pParent.SendMessage(nMessage, m_crColour, 0)

    DestroyWindow()

def DrawCell(self, pDC, row, col) -> None:
    # This is a special hack for the text box
    if m_bShowCustom and row == TEXT_BOX_VALUE and row == TEXT_BOX_VALUE:
        # The extent of the actual text button
        TextButtonRect = m_TextRect
        TextButtonRect.bottom -= (2*m_nMargin+2)

        # Fill background
        #if ( (m_nChosenColourRow == row && m_nChosenColourCol == col)
        #    && !(m_nCurrentRow == row && m_nCurrentCol == col) )
        #    pDC->FillSolidRect(m_TextRect, ::GetSysColor(COLOR_3DHILIGHT));
        #else
        pDC.FillSolidRect(m_TextRect, .GetSysColor(COLOR_3DFACE))

        # Draw button
        #if (m_nChosenColourRow == row && m_nChosenColourCol == col)
        #    pDC->DrawEdge(TextButtonRect, EDGE_SUNKEN, BF_RECT);
        #else
        if m_nCurrentRow == row and m_nCurrentCol == col:
            pDC.DrawEdge(TextButtonRect, EDGE_RAISED, BF_RECT)


        # Draw custom text
        pOldFont = pDC.SelectObject(m_Font)
        pDC.DrawText(m_strCustomText, TextButtonRect, DT_CENTER | DT_VCENTER | DT_SINGLELINE)
        pDC.SelectObject(pOldFont)

        # Draw horizontal line
        pDC.FillSolidRect(m_TextRect.left+2*m_nMargin, m_TextRect.bottom-m_nMargin-2, m_TextRect.Width()-4*m_nMargin, 1, .GetSysColor(COLOR_3DSHADOW))
        pDC.FillSolidRect(m_TextRect.left+2*m_nMargin, m_TextRect.bottom-m_nMargin-1, m_TextRect.Width()-4*m_nMargin, 1, .GetSysColor(COLOR_3DHILIGHT))

        return

    # row/col in range?
    ASSERT(row >= 0 and row < m_nNumRows)
    ASSERT(col >= 0 and col < m_nNumColumns)

    # Select and realize the palette
    pOldPalette: "CPalette" = None
    if pDC.GetDeviceCaps(RASTERCAPS) & RC_PALETTE:
        pOldPalette = pDC.SelectPalette(m_Palette, False)
        pDC.RealizePalette()

    rect: "CRect" = None
    if not GetCellRect(row, col, rect):
        return

    # fill background
    if (m_nChosenColourRow == row and m_nChosenColourCol == col) and not (m_nCurrentRow == row and m_nCurrentCol == col):
        pDC.FillSolidRect(rect, .GetSysColor(COLOR_3DHILIGHT))
    else:
        pDC.FillSolidRect(rect, .GetSysColor(COLOR_3DFACE))

    # Draw button
    if m_nChosenColourRow == row and m_nChosenColourCol == col:
        pDC.DrawEdge(rect, EDGE_SUNKEN, BF_RECT)
    elif m_nCurrentRow == row and m_nCurrentCol == col:
        pDC.DrawEdge(rect, EDGE_RAISED, BF_RECT)

    # Draw raised edge if selected
    if m_nCurrentRow == row and m_nCurrentCol == col:
        pDC.DrawEdge(rect, EDGE_RAISED, BF_RECT)

    CBrush brush(PALETTERGB(GetRValue(GetColour(row, col)), GetGValue(GetColour(row, col)), GetBValue(GetColour(row, col)) ))
    pen: "CPen" = None
    pen.CreatePen(PS_SOLID, 1, .GetSysColor(COLOR_3DSHADOW))

    pOldBrush = pDC.SelectObject(brush)
    pOldPen = pDC.SelectObject(pen)

    # Draw the cell colour
    rect.DeflateRect(m_nMargin+1, m_nMargin+1)
    pDC.Rectangle(rect)

    # restore DC and cleanup
    pDC.SelectObject(pOldBrush)
    pDC.SelectObject(pOldPen)
    brush.DeleteObject()
    pen.DeleteObject()

    if pDC.GetDeviceCaps(RASTERCAPS) & RC_PALETTE:
        pDC.SelectPalette(pOldPalette, False)

def OnQueryNewPalette(self) -> "BOOL":
    Invalidate()
    return CWnd.OnQueryNewPalette()

def OnPaletteChanged(self, pFocusWnd) -> None:
    CWnd.OnPaletteChanged(pFocusWnd)

    if pFocusWnd.GetSafeHwnd() != GetSafeHwnd():
        Invalidate()
