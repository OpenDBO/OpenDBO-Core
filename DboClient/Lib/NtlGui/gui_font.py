# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_font.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_font.cpp` (310 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)
import math  # surely this is on PyPI

START_GUI

GUI_FONT_TEXT_COLOR = RGB(255,255,255)
GUI_FONT_BG_COLOR = RGB(0,0,0)

def __init__(self):
    m_hFont = None
    m_nPtHeight = 0
    m_nPtWidth = 0
    m_nAttributes = 0
    m_bLogRes = False
    m_dwWidth = 0
    m_dwHeight = 0

    m_nRefCount = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Gui 폰트 로드
# \param hDC			(HDC) DC의 핸들
# \param pFontName		(const char*) Font의 이름
# \param strKey			(std::string&) Font의 키
# \param nWidth			(int) 폰트의 넓이
# \param nHeight		(int) 폰트의 높이
# \param nAttribute		(int) 폰트의 특성
# \param bLogRes		(bool)
def Load(self, hDC, pFontName, strKey, nWidth, nHeight, nAttribute, bLogRes) -> "bool":
    # Create a font and increment the reference count only if the reference count is zero.
    # Increase the reference count only if the reference count is greater than 1.
    if m_nRefCount:
        AddRef()
        return True
    else:
        if nHeight <= 0:
            return False

        float fDpiCx, fDpiCy

        HFONT hFont, hOldFont
        lf: "LOGFONT" = None
        pt: "POINT" = None
        tm: "TEXTMETRIC" = None

        SetGraphicsMode(hDC, GM_ADVANCED)
        ModifyWorldTransform(hDC, None, MWT_IDENTITY)
        SetViewportOrgEx(hDC, 0, 0, None)
        SetWindowOrgEx(hDC, 0, 0, None)

        if bLogRes:
            fDpiCx = GetDeviceCaps (hDC, LOGPIXELSX)  # 가로방향으로 로지컬 인치당 픽셀수
            fDpiCy = GetDeviceCaps (hDC, LOGPIXELSY)  # 세로방향으로 로직컬 인치당 픽셀수
        else:
            # HORZRES = 수평픽셀수, HORZSIZE = 밀리미터의 가로크기
            # VERTRES = 수직픽셀수, VERTSIZE = 밀리미터의 세로크기
            fDpiCx = (25.4 * GetDeviceCaps (hDC, HORZRES) / GetDeviceCaps (hDC, HORZSIZE))
            fDpiCy = (25.4 * GetDeviceCaps (hDC, VERTRES) / GetDeviceCaps (hDC, VERTSIZE))

        pt.x = (nWidth * fDpiCx / 72)
        pt.y = (nHeight * fDpiCy / 72)

        DPtoLP (hDC, pt, 1)

        lf.lfHeight = - (fabs(pt.y) / 10.0 + 0.5)
        lf.lfWidth = 0
        lf.lfEscapement = 0
        lf.lfOrientation = 0
        lf.lfWeight = nAttribute & EZ_ATTR_BOLD ? 700 : 0  #/< 700 or 0 if BOLD is declared
        lf.lfItalic = nAttribute & EZ_ATTR_ITALIC ? 1 : 0  #/< If ITRALIC is declared 1 or 0
        lf.lfUnderline = nAttribute & EZ_ATTR_UNDERLINE ? 1 : 0  #/< 1 or 0 if the UNDERLINE is declared
        lf.lfStrikeOut = nAttribute & EZ_ATTR_STRIKEOUT ? 1 : 0  #/< If STRIKEOUT is declared 1 or 0
        lf.lfCharSet = DEFAULT_CHARSET  #/< Default character set
        lf.lfOutPrecision = OUT_DEFAULT_PRECIS
        lf.lfClipPrecision = CLIP_DEFAULT_PRECIS
        lf.lfQuality = ANTIALIASED_QUALITY  #/< Basic 4
        lf.lfPitchAndFamily = VARIABLE_PITCH  #/< Default 0

        wszUnicode = [None] * 1024  # was WCHAR[1024]
        memset(wszUnicode, 0, len(WCHAR) * (1024))
        .MultiByteToWideChar(GetACP(), 0, pFontName, -1, wszUnicode, 1024)
        lstrcpy (lf.lfFaceName, wszUnicode)

        hFont = CreateFontIndirect (lf)

        if nWidth != 0:
            hOldFont = SelectObject (hDC, hFont)
            GetTextMetrics (hDC, tm)
            .DeleteObject (SelectObject (hDC, hOldFont))

            lf.lfWidth = (tm.tmAveCharWidth * fabs (pt.x) / fabs (pt.y) + 0.5)

            hFont = CreateFontIndirect (lf)

        hOldFont = SelectObject (hDC, hFont)
        GetTextMetrics (hDC, tm)
        SelectObject( hDC, hOldFont )

        m_strKey = strKey
        m_nPtWidth = nWidth  # points
        m_nPtHeight = nHeight  # points
        m_nAttributes = nAttribute  # attributes
        m_bLogRes = bLogRes
        m_dwWidth = tm.tmAveCharWidth
        m_dwHeight = tm.tmHeight  # + tm.tmInternalLeading;
        m_dwInternal = 0  #tm.tmInternalLeading;

        m_hDC = hDC
        m_hFont = hFont

        m_strFontName = pFontName

        AddRef()

    return True

def Unload(self, hDC) -> "VOID":
    ReleaseRef()
    if m_nRefCount == 0 and m_hFont:
        .DeleteObject(m_hFont)
        m_hFont = None

def AddRef(self, arg1) -> "VOID":
    m_nRefCount += 1

def ReleaseRef(self, arg1) -> "VOID":
    if m_nRefCount -= 1 < 0:
        m_nRefCount = 0

def Getkey(self, arg1) -> "str":
    return m_strKey

def GetFontName(self, arg1) -> "str":
    return m_strFontName

def GetWidth(self, arg1) -> "int":
    return m_dwWidth

def GetHeight(self, arg1) -> "int":
    return m_dwHeight

def GetInternal(self, arg1) -> "int":
    return m_dwInternal

def GetTextSize(self, pString, nLen) -> "CPos":
    size: "SIZE" = None

    hFont = SelectObject(m_hDC, m_hFont)

    wszUnicode = [None] * 1024  # was WCHAR[1024]
    memset(wszUnicode, 0, len(WCHAR) * (1024))
    .MultiByteToWideChar(GetACP(), 0, pString, -1, wszUnicode, 1024)
    nLen = lstrlen(wszUnicode)
    .GetTextExtentPoint32( m_hDC, wszUnicode, nLen, size )

    SelectObject(m_hDC, hFont)

    return CPos(size.cx, size.cy)

def GetTextWSize(self, pString, nLen) -> "CPos":
    size: "SIZE" = None

    hFont = SelectObject(m_hDC, m_hFont)

    .GetTextExtentPoint32( m_hDC, pString, nLen, size )

    SelectObject(m_hDC, hFont)

    return CPos(size.cx, size.cy)

def GetBlankTextSize(self, arg1) -> "CPos":
    temp = [32,0]
    return GetTextSize(temp, 1)

def TextOut(self, pString, nX=0 */, nY=0 */) -> "CRectangle":
    rect: "CRectangle" = None

    nLen = strlen(pString)

    hFont = SelectObject(m_hDC, m_hFont)

    size: "SIZE" = None

    wszUnicode = [None] * 1024  # was WCHAR[1024]

    memset(wszUnicode, 0, len(WCHAR) * (1024))
    .MultiByteToWideChar(GetACP(), 0, pString, -1, wszUnicode, 1024)
    nLen = lstrlen(wszUnicode)
    .GetTextExtentPoint32( m_hDC, wszUnicode, nLen, size )

    rect.left = nX
    rect.top = nY
    rect.right = nX+size.cx
    rect.bottom = nY+size.cy

    hBrush = CreateSolidBrush(GUI_FONT_BG_COLOR)
    .FillRect(m_hDC, rect, hBrush)
    .DeleteObject(hBrush)

    SetTextColor(m_hDC, GUI_FONT_TEXT_COLOR)
    .TextOut(m_hDC, nX, nY, wszUnicode, nLen)

    SelectObject(m_hDC, hFont)

    return rect

def TextOutW(self, pString, nX=0 */, nY=0 */) -> "CRectangle":
    rect: "CRectangle" = None

    nLen = lstrlen(pString)

    rect = TextOutW(nLen, pString, nX, nY)

    return rect

def TextOutW(self, nLen, pString, nX=0 */, nY=0 */) -> "CRectangle":
    rect: "CRectangle" = None

    hFont = SelectObject(m_hDC, m_hFont)

    size: "SIZE" = None

    .GetTextExtentPoint32( m_hDC, pString, nLen, size )

    rect.left = nX
    rect.top = nY
    rect.right = nX+size.cx
    rect.bottom = nY+size.cy

    if m_nAttributes & EZ_ATTR_UNDERLINE:
        rect.bottom += TEXT_UNDERLINE_SIZE

    hBrush = CreateSolidBrush(GUI_FONT_BG_COLOR)
    .FillRect(m_hDC, rect, hBrush)
    .DeleteObject(hBrush)

    SetTextColor(m_hDC, GUI_FONT_TEXT_COLOR)
    .TextOut(m_hDC, nX, nY, pString, nLen)

    SelectObject(m_hDC, hFont)

    return rect

def IsValid(self, arg1) -> "bool":
    return (m_hFont) ? True : False

def GetHdc(self, arg1) -> "HDC":
    return m_hDC

def GetHFont(self, arg1) -> "HFONT":
    return m_hFont

END_GUI
