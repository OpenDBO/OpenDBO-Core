# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/SplashScreenEx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/SplashScreenEx.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SplashScreenEx.cpp : header file
# by John O'Byrne 01/10/2002

# pragma once: Python only imports a module once, so this is now a feature

CSS_FADEIN = 0x0001
CSS_FADEOUT = 0x0002
CSS_FADE = CSS_FADEIN | CSS_FADEOUT
CSS_SHADOW = 0x0004
CSS_CENTERSCREEN = 0x0008
CSS_CENTERAPP = 0x0010
CSS_HIDEONCLICK = 0x0020

CSS_TEXT_NORMAL = 0x0000
CSS_TEXT_BOLD = 0x0001
CSS_TEXT_ITALIC = 0x0002
CSS_TEXT_UNDERLINE = 0x0004

# typedef BOOL (WINAPI* FN_ANIMATE_WINDOW)(HWND,DWORD,DWORD)

# CSplashScreenEx

class CSplashScreenEx(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pWndParent, szText=None, dwTimeout=2000, dwStyle=CSS_FADE | CSS_CENTERSCREEN | CSS_SHADOW) -> "BOOL": ...
    def SetBitmap(self, nBitmapID, red=-1, green=-1, blue=-1) -> "BOOL": ...
    def SetBitmap(self, szFileName, red=-1, green=-1, blue=-1) -> "BOOL": ...

    def Show(self) -> None: ...
    def Hide(self) -> None: ...

    def SetText(self, szText) -> None: ...
    def SetTextFont(self, szFont, nSize, nStyle) -> None: ...
    def SetTextDefaultFont(self) -> None: ...
    def SetTextColor(self, crTextColor) -> None: ...
    def SetTextRect(self, rcText) -> None: ...
    def SetTextFormat(self, uTextFormat) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fnAnimateWindow: "FN_ANIMATE_WINDOW" = None
    self.m_pWndParent: "CWnd" = None
    self.m_bitmap: "CBitmap" = None
    self.m_myFont: "CFont" = None
    self.m_hRegion: "HRGN" = None

    self.m_dwStyle: "DWORD" = None
    self.m_dwTimeout: "DWORD" = None
    self.m_strText: "CString" = None
    self.m_rcText: "CRect" = None
    self.m_uTextFormat: "UINT" = None
    self.m_crTextColor: "COLORREF" = None

    self.m_nBitmapWidth: "int" = None
    self.m_nBitmapHeight: "int" = None
    self.m_nxPos: "int" = None
    self.m_nyPos: "int" = None

    def CreateRgnFromBitmap(self, hBmp, color) -> "HRGN": ...
    def DrawWindow(self, pDC) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnPrintClient(self, wParam, lParam) -> "LRESULT": ...
    # protected:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def PostNcDestroy(self) -> None: ...
