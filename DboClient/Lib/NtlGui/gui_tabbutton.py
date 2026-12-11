# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tabbutton.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tabbutton.cpp` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_tabbutton_generic import *  # noqa: F403 (it is fine)
from gui_tabbutton import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////
# Constructors & Destructors

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CTabButton_Generic( self )

def __init__(self, rtRect, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( rtRect, pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CTabButton_Generic( self )

def __del__(self, arg1):
    NTL_DELETE( m_pImpl )

#//////////////////////////////////////////////////////////////////////////////
# Attributes:

def GetButtonCount(self, arg1) -> "INT":
    return m_pImpl.GetTabCount()

def GetSelectedButtonIndex(self, arg1) -> "INT":
    return m_pImpl.GetSelectedTabIndex()

def SetTabSurface(self, left, center, right, selectedleft, selectedcenter, selectedright, focusleft, focuscenter, focusright, line) -> "VOID":
    m_pImpl.m_Surface[CTabButton_Generic.LEFT] = left
    m_pImpl.m_Surface[CTabButton_Generic.CENTER] = center
    m_pImpl.m_Surface[CTabButton_Generic.RIGHT] = right
    m_pImpl.m_Surface[CTabButton_Generic.SEL_LEFT] = selectedleft
    m_pImpl.m_Surface[CTabButton_Generic.SEL_CENTER] = selectedcenter
    m_pImpl.m_Surface[CTabButton_Generic.SEL_RIGHT] = selectedright
    m_pImpl.m_Surface[CTabButton_Generic.FOC_LEFT] = focusleft
    m_pImpl.m_Surface[CTabButton_Generic.FOC_CENTER] = focuscenter
    m_pImpl.m_Surface[CTabButton_Generic.FOC_RIGHT] = focusright
    m_pImpl.m_Surface[CTabButton_Generic.LINE] = line

    m_pImpl.InitLine()

def SetTextColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pImpl.m_TextColor = RGB( ucRed, ucGreen, ucBlue )

def SetTextSelectedColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pImpl.m_SelTextColor = RGB( ucRed, ucGreen, ucBlue )

def SetTextFocusedColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pImpl.m_FocTextColor = RGB( ucRed, ucGreen, ucBlue )

def SetTextDisabledColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_pImpl.m_DisableTextColor = RGB( ucRed, ucGreen, ucBlue )

def SetTextAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucTextAlpha = ucAlpha

def SetTextSelectedAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucSelTextAlpha = ucAlpha

def SetTextFocusedAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucFocTextAlpha = ucAlpha

def SetTextDisabledAlpha(self, ucAlpha) -> "VOID":
    m_pImpl.m_ucDisableTextAlpha = ucAlpha

def SetFont(self, pFaceName, nHeight, nAttributes) -> "VOID":
    m_pImpl.m_strFontname = pFaceName
    m_pImpl.m_dwFontHeight = nHeight
    m_pImpl.m_dwFontAttr = nAttributes

def SetTextAlign(self, dwAlign) -> "VOID":
    m_pImpl.m_dwTextStyle = dwAlign

def SetTabTextMargin(self, nMarginX, nMarginY) -> "VOID":
    m_pImpl.m_nTextMarginX = nMarginX
    m_pImpl.m_nTextMarginY = nMarginY

def ApplyAttribute(self, arg1) -> "VOID":
    m_pImpl.ApplyAttribute()

def SetUnselTabWidth(self, nWidth, bRedraw=True */) -> "VOID":
    m_pImpl.m_nUnselWidth = nWidth

    if bRedraw:
        m_pImpl.CalcTabRect()

def SetOrient(self, bLeft, bRedraw=True */) -> "VOID":
    m_pImpl.m_bLeftOriented = bLeft

    if bRedraw:
        m_pImpl.CalcTabRect()

def AddTab(self, strTabText, bRedraw=True */) -> "INT":
    nRet = m_pImpl.AddTab( strTabText )

    if bRedraw:
        m_pImpl.CalcTabRect()

    return nRet

def AddTab(self, wstrTabText, bRedraw=True */) -> "INT":
    nRet = m_pImpl.AddTab( wstrTabText )

    if bRedraw:
        m_pImpl.CalcTabRect()

    return nRet

def ClearTab(self, arg1) -> "VOID":
    m_pImpl.ClearTab()

def SetFocusSound(self, szFocusSoundFIlename) -> "VOID":
    m_pImpl.m_strFocusSound = szFocusSoundFIlename

def SetClickSound(self, szClickSoundFilename) -> "VOID":
    m_pImpl.m_strClickSound = szClickSoundFilename

#//////////////////////////////////////////////////////////////////////////////
# Operations:

def SelectTab(self, nIndex, bDoCallBack=False */) -> "VOID":
    m_pImpl.SelectTab( nIndex, bDoCallBack )

def EnableTab(self, nIndex, bEnable=True */) -> "VOID":
    m_pImpl.EnableTab( nIndex, bEnable )

def ChangeTabText(self, nIndex, strText) -> "VOID":
    m_pImpl.ChangeTabText( nIndex, strText )

def ChangeTabText(self, nIndex, wstrText) -> "VOID":
    m_pImpl.ChangeTabText( nIndex, wstrText )

#//////////////////////////////////////////////////////////////////////////////
# Signals:

def SigSelected(self, arg1) -> "CSignal_v1<INT>":
    return m_pImpl.m_SigSelected

def SigSelectChanged(self, arg1) -> "CSignal_v2<INT,INT>":
    return m_pImpl.m_SigSelectChanged

#//////////////////////////////////////////////////////////////////////////////
# Callbacks:

END_GUI
