# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/Splash.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/Splash.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CG: This file was added by the Splash Screen component.

# #ifndef _SPLASH_SCRN_  (preprocessor? i barely know her)
_SPLASH_SCRN_ = True

# Splash.h : header file
#

#///////////////////////////////////////////////////////////////////////////
#   Splash Screen class
from VenusImage import *  # noqa: F403 (it is fine)

class CSplashWnd(CWnd):
    # Construction
    # protected:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes:
    # public:  (we are all consenting adults here)
    self.m_Image: "CVenusImage" = None

    # Operations
    # public:  (we are all consenting adults here)
    def EnableSplashScreen(self, bEnable=True) -> None: ...
    def ShowSplashScreen(self, pParentWnd=None, filename=None) -> None: ...
    def PreTranslateAppMessage(self, pMsg) -> "BOOL": ...
    def DestroySplashWnd(self) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSplashWnd)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    def PostNcDestroy(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def Create(self, pParentWnd=None, filename=None) -> "BOOL": ...
    def HideSplashScreen(self) -> None: ...
    self.c_bShowSplashWnd: "BOOL" = None
    self.c_pSplashWnd: "CSplashWnd" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSplashWnd)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    # #endif
