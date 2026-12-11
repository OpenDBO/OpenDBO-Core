# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/WBButton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/control/WBButton.h` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#if not defined(AFX_WBBUTTON_H__518122CF_358F_11D4_8F4F_00402656D980__INCLUDED_)
AFX_WBBUTTON_H__518122CF_358F_11D4_8F4F_00402656D980__INCLUDED_ = True

# #if _MSC_VER > 1000  (preprocessor? i barely know her)
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

CAutoFont = object  # forward declaration (python: "what is a forward declaration")
SAFE_DELETE = lambda p: { if(p) { del (p); (p)=None; } }

#////////////////////////////////////////////////
# CWBButton - Window Blinds like button class
#
# Author: Shinya Miyamoto
# Email:  s-miya@ops.dti.ne.jp
# Copyright 2000, Shinya Miyamoto
#
# You may freely use or modify this code provided this
# Copyright is included in all derived versions.
#
# This class implements a Window Blinds like button
class CWBButton(CButton):

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    # Bitmap Loding and Initialize
    self.LoadBitmaps: "bool" = None
    ( UINT id, int count, int TopHeight, int BottomHeight, int LeftWidth, int RightWidth )

    def setButtonCheck(self, Check) -> None: ...

    # Set Merigins
    def SetButtonDef(self, TopHeight, BottomHeight, LeftWidth, RightWidth) -> None: ...

    # protected:  (we are all consenting adults here)

    class mode(IntEnum):
        normal = 0
        select = 1
        focus = 2
        disable = 3

    class state(IntEnum):
        notInited = 0
        FileLoaded = 1
        BitmapInited = 2

    self.m_State: "int" = None
    self.m_Checked: "BOOL" = None

    # Bitmaps
    def InitBitmap(self, src, dist, index, count) -> "bool": ...
    def DrawBitmap(self, pDC, mode) -> None: ...

    self.m_RcId: "UINT" = None  # Resource ID
    self.m_NumofPics: "int" = None

    self.NormalBitmap: "CBitmap" = None
    self.SelectBitmap: "CBitmap" = None
    self.FocusBitmap: "CBitmap" = None
    self.DisableBitmap: "CBitmap" = None

    self.m_TopHeight: "int" = None  #= 8;
    self.m_BottomHeight: "int" = None  #= 8;
    self.m_LeftWidth: "int" = None  #= 8;
    self.m_RightWidth: "int" = None  # = 17;

    self.m_dwWidth: "int" = None
    self.m_dwHeight: "int" = None

    # Transpararent BackColor
    # protected:  (we are all consenting adults here)
    self.m_BkColor: "COLORREF" = None
    # public:  (we are all consenting adults here)
    def SetBackColor(self, color) -> None:
        m_BkColor = color
    def GetBackColor(self) -> "COLORREF":
        return m_BkColor

    #Fonts
    # protected:  (we are all consenting adults here)
    self.m_pFnt: "CAutoFont" = None

    # public:  (we are all consenting adults here)
    def SetTextFont(self, fnt) -> None: ...
    def SetTextFont(self, fnt) -> None: ...
    def GetTextFont(self) -> "CFont":
        return m_pFnt
    def GetTextAutoFont(self) -> "CAutoFont":
        return m_pFnt
    def SetFontColor(self, color) -> None: ...

    #{{AFX_VIRTUAL(CWBButton)
    # public:  (we are all consenting adults here)
    def DrawItem(self, lpDrawItemStruct) -> None: ...
    #}}AFX_VIRTUAL

    # public:  (we are all consenting adults here)
    def __del__(self): ...


    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CWBButton)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #ifndef ST_USE_MEMDC
    ST_USE_MEMDC = True

    #////////////////////////////////////////////////
    # CWBMemDC - memory DC
    #
    # Author: Keith Rule
    # Email:  keithr@europa.com
    # Copyright 1996-1997, Keith Rule
    #
    # You may freely use or modify this code provided this
    # Copyright is included in all derived versions.
    #
    # This class implements a memory Device Context

    class CWBMemDC(CDC):
        # private:  (we are all consenting adults here)
        self.m_bitmap: "CBitmap" = None
        self.m_oldBitmap: "CBitmap" = None
        self.m_pDC: "CDC" = None
        self.m_rcBounds: "CRect" = None
        # public:  (we are all consenting adults here)
        def __init__(self, pDC, CDC):
            CreateCompatibleDC(pDC)
            m_bitmap = CBitmap
            m_bitmap.CreateCompatibleBitmap(pDC, rcBounds.Width(), rcBounds.Height())
            m_oldBitmap = SelectObject(m_bitmap)
            m_pDC = pDC
            m_rcBounds = rcBounds
            #For some reason the background color is not correct,
            #so we use the button face color.
            color = .GetSysColor( COLOR_BTNFACE )
            CBrush bkg(color)
            FillRect(rcBounds, bkg)

        def __del__(self):
            m_pDC.BitBlt(m_rcBounds.left, m_rcBounds.top, m_rcBounds.Width(), m_rcBounds.Height(), self, m_rcBounds.left, m_rcBounds.top, SRCCOPY)
            SelectObject(m_oldBitmap)
            if m_bitmap != None:
                del m_bitmap
        # CWBMemDC* operator->()  (no idea what this block is)
        if True:
            return self

# #endif

#///////////////////////////////////////////////////////////////////////////

#{{AFX_INSERT_LOCATION}}
# Microsoft Visual C++ 궼멟뛱궻뮳멟궸믁돿궻먬뙻귩?볺궢귏궥갃

# #endif // !defined(AFX_WBBUTTON_H__518122CF_358F_11D4_8F4F_00402656D980__INCLUDED_)
