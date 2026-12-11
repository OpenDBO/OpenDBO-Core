# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_outputbox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_outputbox.cpp` (463 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_outputbox import *  # noqa: F403 (it is fine)
from gui_outputbox_generic import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pParent, pSurfaceManager, dwStyle=0 */):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL ),m_pSBVer( NULL )
    m_pSBVer = NTL_NEW CScrollBar( self, pSurfaceManager )
    m_pSBVer.Show( False )

    m_pImpl = NTL_NEW COutputBox_Generic( self, 50, 0, 0, False, False, dwStyle )

    m_SlotSetOptions = SigSetOptions().Connect( self, COutputBox.OnSetOptions )

def __init__(self, rtRect, pParent, pSurfaceManager, nMarginX=0 */, nMarginY=0 */, nScrollSize=OUTPUTBOX_SCROLLBAR_SIZE */, bDynamicScrollBar=False */, bScrollBarLeft=False */, dwStyle=0 */):
    super().__init__()  # was a C++ initializer list: CComponent( rtRect, pParent,pSurfaceManager ), m_pImpl( NULL ),m_pSBVer( NULL )
    rtScroll: "CRectangle" = None
    CalcSubRect( rtScroll, nScrollSize, bScrollBarLeft )

    m_pSBVer = NTL_NEW CScrollBar( rtScroll, 0, 0, 0, self, pSurfaceManager )

    if not bDynamicScrollBar:
        m_pSBVer.SetRange( 0, 0 )
        m_pSBVer.Show( True )
    else:
        m_pSBVer.Show( False )

    m_pImpl = NTL_NEW COutputBox_Generic( self, 100, nMarginX, nMarginY, bDynamicScrollBar, bScrollBarLeft, dwStyle )

    if bScrollBarLeft:
        m_pImpl.m_nMarginX += nScrollSize

    m_SlotSetOptions = SigSetOptions().Connect( self, COutputBox.OnSetOptions )


def __del__(self, arg1):
    NTL_DELETE( m_pSBVer )
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetMaxLine(self, arg1) -> "INT":
    return m_pImpl.m_nMaxLine

def GetCurrentLineCount(self, arg1) -> "INT":
    return m_pImpl.m_listDrawItem.size()

def GetRowIndexOfTopLine(self, arg1) -> "INT":
    return m_pImpl.m_nScrollLine

def GetVisibleLineCount(self, arg1) -> "INT":
    return m_pImpl.m_nRowLimit

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

def GetVerticalScrollBar(self, arg1) -> "CScrollBar":
    return m_pSBVer

#///////////////////////////////////////////////////////////////////////////
# Operations:

def CreateFontStd(self, pFaceName, nHeight, nAttributes=0 */) -> "VOID":
    m_pImpl.CreateFont( pFaceName,nHeight,nAttributes )

def AddText(self, text) -> "VOID":
    m_pImpl.AddText( text, m_pImpl.m_dwTextColor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, text, textcolor) -> "VOID":
    m_pImpl.AddText( text, textcolor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, text, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID":
    m_pImpl.AddText( text, textcolor, nEffectMode, effectcolor, nEffectValue )

def AddText(self, text) -> "VOID":
    m_pImpl.AddText( text, m_pImpl.m_dwTextColor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, text, textcolor) -> "VOID":
    m_pImpl.AddText( text, textcolor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, text, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID":
    m_pImpl.AddText( text, textcolor, nEffectMode, effectcolor, nEffectValue )

def AddText(self, number) -> "VOID":
    AddText( number, m_pImpl.m_dwTextColor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, number, textcolor) -> "VOID":
    AddText( number, textcolor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def AddText(self, number, textcolor, nEffectMode, effectcolor, nEffectValue) -> "VOID":
    temp = [None] * GUI_NUMBER_BUFFER_SIZE  # was CHAR[GUI_NUMBER_BUFFER_SIZE]
    memset( temp, 0, GUI_NUMBER_BUFFER_SIZE )

    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )  (preprocessor? i barely know her)
    sprintf_s( temp, GUI_NUMBER_BUFFER_SIZE, "%d", number )
    # #else
    sprintf( temp, "%d", number )
    # #endif

    m_pImpl.AddText( temp, textcolor, nEffectMode, effectcolor, nEffectValue )

def Format(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was CHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vsprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vsprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, m_pImpl.m_dwTextColor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def Format(self, textcolor, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was CHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vsprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vsprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, textcolor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def Format(self, textcolor, nEffectMode, effectcolor, nEffectValue, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was CHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vsprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vsprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, textcolor, nEffectMode, effectcolor, nEffectValue )

def Format(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vswprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vswprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, m_pImpl.m_dwTextColor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def Format(self, textcolor, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vswprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vswprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, textcolor, m_pImpl.m_nTextEffectMode, m_pImpl.m_dwTextEffectColor, m_pImpl.m_nTextEffectValue )

def Format(self, textcolor, nEffectMode, effectcolor, nEffectValue, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined( _MSC_VER ) && ( _MSC_VER >= 1400 )
    vswprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vswprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text, textcolor, nEffectMode, effectcolor, nEffectValue )

def SetMaxLine(self, nLine) -> "VOID":
    m_pImpl.m_nMaxLine = nLine

def SetMarginY(self, nMarginY) -> "VOID":
    m_pImpl.m_nMarginY = nMarginY
    m_pImpl.VisibleLineCount()

def SetMarginX(self, nMarginX) -> "VOID":
    m_pImpl.m_nMarginX = nMarginX

    # peessi : 문제 있는 코드. 오른쪽도 덩달아 줄어버린다.
    if m_pImpl.m_bScrollbarLeftLine:
        m_pImpl.m_nMarginX += m_pSBVer.GetWidth()

def SetLineSpace(self, nLineSpace) -> "VOID":
    m_pImpl.m_nInterval = nLineSpace
    #m_pImpl->VisibleLineCount();

def SetTextColor(self, color) -> "VOID":
    m_pImpl.m_dwTextColor = color

def SetBkColor(self, color) -> "VOID":
    m_pImpl.m_dwBkColor = color

def SetTextEffectColor(self, color) -> "VOID":
    m_pImpl.m_dwTextEffectColor = color

def GetTextColor(self, arg1) -> "COLORREF":
    return m_pImpl.m_dwTextColor

def GetBkColor(self, arg1) -> "COLORREF":
    return m_pImpl.m_dwBkColor

def GetTextEffectColor(self, arg1) -> "COLORREF":
    return m_pImpl.m_dwTextEffectColor

def SetBkMode(self, nBkMode) -> "VOID":
    m_pImpl.m_nBkMode = nBkMode

def SetTextEffectMode(self, nMode) -> "VOID":
    m_pImpl.m_nTextEffectMode = nMode

def Clear(self, arg1) -> "VOID":
    m_pImpl.Clear()

def AddSurface(self, surface) -> "VOID":
    m_pImpl.AddSurface( surface )

def ShowScrollBar(self, bShow) -> "VOID":
    m_pSBVer.Show( bShow )

def FirstLine(self, arg1) -> "VOID":
    m_pImpl.FirstLine()

def PrevLine(self, arg1) -> "VOID":
    m_pImpl.PrevLine()

def NextLine(self, arg1) -> "VOID":
    m_pImpl.NextLine()

def LastLine(self, arg1) -> "VOID":
    m_pImpl.LastLine()

def SetLine(self, nLine) -> None:
    m_pImpl.SetLine(nLine)

def SetScrollBarLeftLine(self, bScrollBarLeft) -> "VOID":
    m_pImpl.SetScrollBarLeft( bScrollBarLeft )

#///////////////////////////////////////////////////////////////////////////
# Implementations:

def CalcSubRect(self, pSBRect, nScrollSize, bScrollBarLeft) -> "VOID":
    *pSBRect = GetClientRect()

    if bScrollBarLeft:
        pSBRect.right = pSBRect.left + nScrollSize
    else:
        pSBRect.left = pSBRect.right - nScrollSize

def CalcSubRect(self, pSBRect, nScrollSize, nScrollMarginTop, nScrollMarginBottom, bScrollBarLeft) -> "VOID":
    *pSBRect = GetClientRect()

    if bScrollBarLeft:
        pSBRect.right = pSBRect.left + nScrollSize
    else:
        pSBRect.left = pSBRect.right - nScrollSize

    pSBRect.top = pSBRect.top + nScrollMarginTop
    pSBRect.bottom = pSBRect.bottom - nScrollMarginBottom

#///////////////////////////////////////////////////////////////////////////
# callback functions:

def OnSetOptions(self, options) -> "VOID":
    nScrollBarWidth = 0
    suboptions = options

    suboptions.RemoveOption( "x" )
    suboptions.RemoveOption( "y" )
    suboptions.RemoveOption( "width" )
    suboptions.RemoveOption( "height" )
    suboptions.RemoveOption( "surface" )

    if options.Exists( "scrollbar_width" ):
        nScrollBarWidth = suboptions.GetValueAsInt( "scrollbar_width" )
    else:
        nScrollBarWidth = OUTPUTBOX_SCROLLBAR_SIZE

    m_pImpl.m_nScrollBarWidth = nScrollBarWidth

    if not options.Exists( "slider_height" ):
        suboptions.AddOption( "slider_height", nScrollBarWidth )
    if not options.Exists( "slider_width" ):
        suboptions.AddOption( "slider_width", nScrollBarWidth )

    rtScrollBar: "CRectangle" = None
    nScrollBarMarginTop = 0
    nScrollBarMarginBottom = 0

    if options.Exists( "scrollbar_margin_top" ):
        nScrollBarMarginTop = options.GetValueAsInt( "scrollbar_margin_top" )

    if options.Exists( "scrollbar_margin_bottom" ):
        nScrollBarMarginBottom = options.GetValueAsInt( "scrollbar_margin_bottom" )

    m_pImpl.m_nScrollBarMarginTop = nScrollBarMarginTop
    m_pImpl.m_nScrollBarMarginBottom = nScrollBarMarginBottom

    # CalcSubRect( &rtScrollBar, nScrollBarWidth, m_pImpl->m_bScrollbarLeftLine );
    CalcSubRect( rtScrollBar, nScrollBarWidth, nScrollBarMarginTop, nScrollBarMarginBottom, m_pImpl.m_bScrollbarLeftLine )

    suboptions.AddOption( "x", rtScrollBar.left )
    suboptions.AddOption( "y", rtScrollBar.top )
    suboptions.AddOption( "width", rtScrollBar.GetWidth() )
    suboptions.AddOption( "height", rtScrollBar.GetHeight() )

    m_pSBVer.SigSetOptions()( suboptions )

    # 여백조정.
    if m_pImpl.m_bScrollbarLeftLine:
        m_pImpl.m_nMarginX += nScrollBarWidth

    # scrollbar setting
    if not m_pImpl.m_bDynamicScrollBar and ( m_pImpl.m_dwStyle & COMP_VER_SCROLL ):
        m_pSBVer.SetRange( 0, 0 )
        m_pSBVer.SetValue( 0 )
        m_pSBVer.Show( True )

def ResizeScrollBar(self) -> "VOID":
    CRectangle rtScroll(0,0,0,0)
    # CalcSubRect( &rtScrollBar, nScrollBarWidth, m_pImpl->m_bScrollbarLeftLine );
    CalcSubRect( rtScroll, m_pImpl.m_nScrollBarWidth, m_pImpl.m_nScrollBarMarginTop, m_pImpl.m_nScrollBarMarginBottom, m_pImpl.m_bScrollbarLeftLine )

    m_pSBVer.SetPosition( rtScroll )
    m_pSBVer.ResizeButton()
    m_pSBVer.ResizeSurfaceLayout()
    m_pSBVer.ResizeSurfaceSlider()


END_GUI
