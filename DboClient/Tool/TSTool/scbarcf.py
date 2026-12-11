# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/scbarcf.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/scbarcf.cpp` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#///////////////////////////////////////////////////////////////////////
#
# CSizingControlBarCF          Version 2.42
#
# Created: Dec 21, 1998        Last Modified: Feb 10, 2000
#
# See the official site at www.datamekanix.com for documentation and
# the latest news.
#
#///////////////////////////////////////////////////////////////////////
# Copyright (C) 1998-2000 by Cristi Posea. All rights reserved.
#
# This code is free for personal and commercial use, providing this
# notice remains intact in the source files and all eventual changes are
# clearly marked with comments.
#
# You must obtain the author's consent before you can include this code
# in a software library.
#
# No warrantee of any kind, express or implied, is included with this
# software; use at your own risk, responsibility for damages (if any) to
# anyone resulting from the use of this software rests entirely with the
# user.
#
# Send bug reports, bug fixes, enhancements, requests, flames, etc. to
# cristi@datamekanix.com or post them at the message board at the site.
#///////////////////////////////////////////////////////////////////////

import stdafx  # surely this is on PyPI
from scbarcf import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////
# CSizingControlBarCF

def IMPLEMENT_DYNAMIC(arg0, baseCSizingControlBarCF): ...

def EnumFontFamProc(lpelf, lpntm, FontType, lParam) -> "int CALLBACK":
    UNUSED_ALWAYS(lpelf)
    UNUSED_ALWAYS(lpntm)
    UNUSED_ALWAYS(FontType)
    UNUSED_ALWAYS(lParam)

    return 0

def __init__(self):
    m_bActive = False

    dc: "CDC" = None
    dc.CreateCompatibleDC(None)

    m_sFontFace = (.EnumFontFamilies(dc.m_hDC, _T("Tahoma"), EnumFontFamProc, 0) == 0) ?
    _T("Tahoma") : _T("Arial")

    dc.DeleteDC()


def BEGIN_MESSAGE_MAP(arg0, baseCSizingControlBarCF):
    #{{AFX_MSG_MAP(CSizingControlBarCF)
    #}}AFX_MSG_MAP
    def ON_MESSAGE(arg0, arg1):
        def END_MESSAGE_MAP():

            def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None:
                baseCSizingControlBarCF.OnUpdateCmdUI(pTarget, bDisableIfNoHndler)

                if not HasGripper():
                    return

                bNeedPaint = False

                pFocus = GetFocus()
                bActiveOld = m_bActive

                m_bActive = (pFocus.GetSafeHwnd() and IsChild(pFocus))

                if m_bActive != bActiveOld:
                    bNeedPaint = True

                if bNeedPaint:
                    SendMessage(WM_NCPAINT)

# gradient defines (if not already defined)
# #ifndef COLOR_GRADIENTACTIVECAPTION  (preprocessor? i barely know her)
COLOR_GRADIENTACTIVECAPTION = 27
COLOR_GRADIENTINACTIVECAPTION = 28
SPI_GETGRADIENTCAPTIONS = 0x1008
# #endif

def NcPaintGripper(self, pDC, rcClient) -> None:
    if not HasGripper():
        return

    # compute the caption rectangle
    bHorz = IsHorzDocked()
    rcGrip = rcClient
    rcBtn = m_biHide.GetRect()
    if bHorz:
        rcGrip.left -= m_cyGripper + 1
        rcGrip.right = rcGrip.left + 11
        rcGrip.top = rcBtn.bottom + 3
    else:
        rcGrip.top -= m_cyGripper + 1
        rcGrip.bottom = rcGrip.top + 11
        rcGrip.right = rcBtn.left - 3
    rcGrip.InflateRect(bHorz ? 1 : 0, bHorz ? 0 : 1)

    # draw the caption background
    #CBrush br;
    clrCptn = m_bActive ?
    .GetSysColor(COLOR_ACTIVECAPTION) :
        pass  # TODO(snake): port the rest of this
    .GetSysColor(COLOR_INACTIVECAPTION)

    # query gradient info (usually TRUE for Win98/Win2k)
    bGradient = False
    .SystemParametersInfo(SPI_GETGRADIENTCAPTIONS, 0, bGradient, 0)

    if not bGradient:
        pDC.FillSolidRect(rcGrip, clrCptn)  # solid color
    else:
        # gradient from left to right or from bottom to top
        # get second gradient color (the right end)
        clrCptnRight = m_bActive ?
        .GetSysColor(COLOR_GRADIENTACTIVECAPTION) :
            pass  # TODO(snake): port the rest of this
        .GetSysColor(COLOR_GRADIENTINACTIVECAPTION)

        # this will make 2^6 = 64 fountain steps
        nShift = 6
        nSteps = 1 << nShift

        for i in range(0, nSteps):
            # do a little alpha blending
            nR = (GetRValue(clrCptn) * (nSteps - i) + GetRValue(clrCptnRight) * i) >> nShift
            nG = (GetGValue(clrCptn) * (nSteps - i) + GetGValue(clrCptnRight) * i) >> nShift
            nB = (GetBValue(clrCptn) * (nSteps - i) + GetBValue(clrCptnRight) * i) >> nShift

            cr = RGB(nR, nG, nB)

            # then paint with the resulting color
            r2 = rcGrip
            if bHorz:
                r2.bottom = rcGrip.bottom -
                ((i * rcGrip.Height()) >> nShift)
                r2.top = rcGrip.bottom -
                (((i + 1) * rcGrip.Height()) >> nShift)
                if r2.Height() > 0:
                    pDC.FillSolidRect(r2, cr)
            else:
                r2.left = rcGrip.left +
                ((i * rcGrip.Width()) >> nShift)
                r2.right = rcGrip.left +
                (((i + 1) * rcGrip.Width()) >> nShift)
                if r2.Width() > 0:
                    pDC.FillSolidRect(r2, cr)

    # draw the caption text - first select a font
    font: "CFont" = None
    ppi = pDC.GetDeviceCaps(LOGPIXELSX)
    pointsize = MulDiv(85, 96, ppi)  # 8.5 points at 96 ppi

    lf: "LOGFONT" = None
    bFont = font.CreatePointFont(pointsize, m_sFontFace)
    if bFont:
        # get the text color
        clrCptnText = m_bActive ?
        .GetSysColor(COLOR_CAPTIONTEXT) :
            pass  # TODO(snake): port the rest of this
        .GetSysColor(COLOR_INACTIVECAPTIONTEXT)

        nOldBkMode = pDC.SetBkMode(TRANSPARENT)
        clrOldText = pDC.SetTextColor(clrCptnText)

        if bHorz:
            # rotate text 90 degrees CCW if horizontally docked
            font.GetLogFont(lf)
            font.DeleteObject()
            lf.lfEscapement = 900
            font.CreateFontIndirect(lf)

        pOldFont = pDC.SelectObject(font)
        sTitle: "CString" = None
        GetWindowText(sTitle)

        ptOrg = bHorz ?
        def CPoint(left, bottom):
            CPoint(rcGrip.left + 3, rcGrip.top - 1)

        pDC.ExtTextOut(ptOrg.x, ptOrg.y, ETO_CLIPPED, rcGrip, sTitle, None)

        pDC.SelectObject(pOldFont)
        pDC.SetBkMode(nOldBkMode)
        pDC.SetTextColor(clrOldText)

    # draw the button
    m_biHide.Paint(pDC)

def OnSetText(self, wParam, lParam) -> "LRESULT":
    lResult = baseCSizingControlBarCF.OnSetText(wParam, lParam)

    SendMessage(WM_NCPAINT)

    return lResult
