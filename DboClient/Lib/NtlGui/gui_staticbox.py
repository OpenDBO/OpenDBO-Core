# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_staticbox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_staticbox.cpp` (432 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_staticbox_generic import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pParent, pSurfaceManager, dwStyle=0 */, bDynamic=False */):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CStaticBox_Generic( self, dwStyle, bDynamic )

    m_SlotSetOptions = SigSetOptions().Connect( self, CStaticBox.OnSetOptions )
    m_SlotPaint = SigPaint().Connect( self, CStaticBox.OnPaint )
    m_SlotMove = SigMove().Connect( self, CStaticBox.OnMove )

def __init__(self, ptRect, pParent, pSurfaceManager, dwStyle, bDynamic=False */):
    super().__init__()  # was a C++ initializer list: CComponent( ptRect, pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CStaticBox_Generic( self, dwStyle, bDynamic )
    m_pImpl.CreateFont()

    m_SlotSetOptions = SigSetOptions().Connect( self, CStaticBox.OnSetOptions )
    m_SlotPaint = SigPaint().Connect( self, CStaticBox.OnPaint )
    m_SlotMove = SigMove().Connect( self, CStaticBox.OnMove )

def __del__(self, arg1):
    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetSurface(self, arg1) -> "list":
    return &m_pImpl.m_stlSurface

def GetText(self, arg1) -> "str":
    strText = m_pImpl.m_pBuffer.GetBuffer()
    return strText

def GetFitWidthToString(self, arg1) -> "INT":
    return m_pImpl.GetFitWidthToString()

def GetFitHeightToString(self, arg1) -> "INT":
    return m_pImpl.GetFitHeightToString()

def GetLineCount(self, arg1) -> "INT":
    return m_pImpl.m_listItem.size()

#///////////////////////////////////////////////////////////////////////////
# Operations:

def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID":
    m_pImpl.m_strFont = pFaceName
    m_pImpl.m_nFontH = nHeight
    m_pImpl.m_nFontAttribute = nAttributes
    m_pImpl.CreateFont( pFaceName, nHeight, nAttributes )

def SetText(self, text) -> "VOID":
    m_pImpl.SetText( text )

def SetText(self, text) -> "VOID":
    m_pImpl.SetText( text )

def SetText(self, number) -> "VOID":
    temp = [None] * GUI_NUMBER_BUFFER_SIZE  # was CHAR[GUI_NUMBER_BUFFER_SIZE]
    memset( temp, 0, GUI_NUMBER_BUFFER_SIZE )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    sprintf_s( temp, GUI_NUMBER_BUFFER_SIZE, "%d", number )
    # #else
    sprintf( temp, "%d", number )
    # #endif

    m_pImpl.SetText( temp )

def SetText(self, number) -> "VOID":
    temp = [None] * GUI_NUMBER_BUFFER_SIZE  # was CHAR[GUI_NUMBER_BUFFER_SIZE]
    memset( temp, 0, GUI_NUMBER_BUFFER_SIZE )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s( temp, GUI_NUMBER_BUFFER_SIZE, "%u", number )
    # #else
    sprintf( temp, "%u", number )
    # #endif

    m_pImpl.SetText( temp )

def AddText(self, text) -> "VOID":
    m_pImpl.AddText(text)

def AddText(self, text) -> "VOID":
    m_pImpl.AddText(text)

def AddText(self, number) -> "VOID":
    temp = [None] * GUI_NUMBER_BUFFER_SIZE  # was CHAR[GUI_NUMBER_BUFFER_SIZE]
    memset( temp, 0, GUI_NUMBER_BUFFER_SIZE )

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s( temp, GUI_NUMBER_BUFFER_SIZE, "%d", number )
    # #else
    sprintf( temp, "%d", number )
    # #endif

    m_pImpl.AddText( temp )

def AddText(self, number) -> "VOID":
    temp = [None] * GUI_NUMBER_BUFFER_SIZE  # was CHAR[GUI_NUMBER_BUFFER_SIZE]
    memset( temp, 0, GUI_NUMBER_BUFFER_SIZE )

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    sprintf_s( temp, GUI_NUMBER_BUFFER_SIZE, "%u", number )
    # #else
    sprintf( temp,"%u",number )
    # #endif

    m_pImpl.AddText( temp )

def Format(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was CHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    vsprintf_s(text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vsprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.SetText( text )

def AddFormat(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was char[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    vsprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vsprintf( text, format, args )
    # #endif
    va_end(args)

    m_pImpl.AddText( text )

def Format(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    vswprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vswprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.SetText( text )

def AddFormat(self, format, *args) -> "VOID":
    text = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    args: "va_list" = None
    va_start( args, format )
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    vswprintf_s( text, GUI_TEXT_BUFFER_SIZE, format, args )
    # #else
    vswprintf( text, format, args )
    # #endif
    va_end( args )

    m_pImpl.AddText( text )

def SetTextColor(self, color, bRedraw=False */) -> "VOID":
    m_pImpl.m_Color = color

    if bRedraw:
        m_pImpl.DrawItem()

def SetTextColor(self, color, bkcolor, nBkMode, bRedraw=False */) -> "VOID":
    m_pImpl.m_Color = color
    m_pImpl.m_BkColor = bkcolor
    m_pImpl.m_nBkMode = nBkMode

    if bRedraw:
        m_pImpl.DrawItem()

def SetBkColor(self, bkcolor, bRedraw=False */) -> "VOID":
    m_pImpl.m_BkColor = bkcolor

    if bRedraw:
        m_pImpl.DrawItem()

def SetBkMode(self, nBkMode, bRedraw=False */) -> "VOID":
    m_pImpl.m_nBkMode = nBkMode

    if bRedraw:
        m_pImpl.DrawItem()

def SetTextAlpha(self, ucAlpha, bRedraw=False */) -> "VOID":
    m_pImpl.m_TextSurface.m_SnapShot.uAlpha = ucAlpha

    if bRedraw:
        m_pImpl.DrawItem()

def SetTextAlphaByRatio(self, ucAlpha, bRedraw=False */) -> "VOID":
    m_pImpl.m_TextSurface.m_SnapShot.uAlpha = ( m_pImpl.m_ucAlpha / 255.0 * ucAlpha )

    if bRedraw:
        m_pImpl.DrawItem()

def SetEffectMode(self, nMode, bRedraw=False */) -> "VOID":
    m_pImpl.SetEffectMode( nMode )

    if bRedraw:
        m_pImpl.DrawItem()

def SetEffectColor(self, color, bRedraw=False */) -> "VOID":
    m_pImpl.m_effectColor = color

    if bRedraw:
        m_pImpl.DrawItem()

def SetEffectValue(self, nValue, bRedraw=False */) -> "VOID":
    m_pImpl.SetEffectValue( nValue )

    if bRedraw:
        m_pImpl.DrawItem()

def SetTextStyle(self, dwStyle, bRedraw=False */) -> "VOID":
    m_pImpl.m_dwStyle = dwStyle

    if bRedraw:
        m_pImpl.DrawItem()

def SetMargin(self, nMarginX, nMarginY, bRedraw=False */) -> "VOID":
    m_pImpl.SetMargin( nMarginX, nMarginY )

    if bRedraw:
        m_pImpl.DrawItem()

def SetLineSpace(self, nLineSpace, bRedraw=False */) -> "VOID":
    m_pImpl.m_nLineSpace = nLineSpace

    if bRedraw:
        m_pImpl.DrawItem()

def SetDynamicMaxSize(self, nCX, nCY) -> "VOID":
    if m_pImpl.m_bDynamic:
        m_pImpl.m_nMaxCX = nCX
        m_pImpl.m_nMaxCY = nCY
        m_pImpl.SetTextSurface( GetScreenRect() )

def SetDynamicMinSize(self, nCX, nCY) -> "VOID":
    if m_pImpl.m_bDynamic:
        if m_pImpl.m_nMaxCX > nCX and m_pImpl.m_nMaxCY > nCY:
            m_pImpl.m_nMinCX = nCX
            m_pImpl.m_nMinCY = nCY

def Redraw(self, arg1) -> "VOID":
    m_pImpl.Redraw()

def Clear(self, arg1) -> "VOID":
    m_pImpl.Clear()

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_Original.rtRect
    rtScreen = GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    m_pImpl.m_stlSurface.push_back(surface)

def ResizeSurface(self, arg1) -> "VOID":
    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        pSurface = &(*the)
        rtScreen = GetScreenRect()

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

#///////////////////////////////////////////////////////////////////////////
# callback functions:

def OnSetOptions(self, options) -> "VOID":
    int i,nCount

    if options.Exists("surface_file"):
        file = options.GetValue("surface_file")
        pSurfaceManager = GetSurfaceManager()
        if pSurfaceManager:
            if options.Exists("surface"):
                nCount = options.Count("surface")
                for i in range(0, nCount):
                    AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))

    if options.Exists("text"):
        SetText(options.GetValue("text").c_str())

def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None
    if IsClipped():
        pClippingRect = GetClippingRect()

    stlPSurface = GetSurface()
    the: "list.iterator" = None

    for the in range(stlPSurface.begin(), stlPSurface.end()):
        g_GuiRenderer.RenderQueue(&((*the).m_SnapShot), (*the).m_pTexture, GetRenderTop(), (*the).m_fAngle, pClippingRect )

    m_pImpl.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    ResizeSurface()


END_GUI
