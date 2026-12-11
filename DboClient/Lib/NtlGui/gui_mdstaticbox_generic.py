# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_mdstaticbox_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_mdstaticbox_generic.cpp` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_mdstaticbox_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

FIXVALUE = 0

START_GUI

MDSTATICBOX_TEXTURE_EFFECT_MARGIN = 4

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pSelf):
    super().__init__()  # was a C++ initializer list: m_pMDStaticBox( pSelf ), m_uniBuffer( 0 )
    m_dwStyle = 0
    m_colorText = DEFAULT_TEXTCOLOR
    m_colorBK = DEFAULT_BKCOLOR
    m_nBkMode = DEFAULT_BKMODE
    m_colorEffect = DEFAULT_TEXTEFFECTCOLOR
    m_nEffectMode = DEFAULT_TEXTEFFECTMODE
    m_nEffectValue = 0

    m_nMinCX = 0
    m_nMinCY = 0
    m_nMarginX = 0
    m_nMarginY = 0
    m_nInterval = 5
    m_dwDefaultFont = 0

    m_nCursorX = 0
    m_nCursorY = 0
    m_nMaxWidth = m_pMDStaticBox.GetWidth()
    m_nMaxHeight= m_pMDStaticBox.GetHeight()
    m_nTotalItemCY = 0

    m_nTextureWidth = 0
    m_nTextureHeight = 0

    m_nLineCount = 0

    m_uniBuffer.SetSizeCalcEnable()

    m_SlotSetOptions = m_pMDStaticBox.SigSetOptions().Connect( self, CMDStaticBox_Generic.OnSetOptions )
    m_SlotMove = m_pMDStaticBox.SigMove().Connect( self, CMDStaticBox_Generic.OnMove )
    m_SlotPaint = m_pMDStaticBox.SigPaint().Connect( self, CMDStaticBox_Generic.OnPaint )
    m_SlotSetAlpha = m_pMDStaticBox.SigSetAlpha().Connect( self, CMDStaticBox_Generic.OnSetAlpha )
    m_SlotSetColor = m_pMDStaticBox.SigSetColor().Connect( self, CMDStaticBox_Generic.OnSetColor )


def __del__(self):
    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    list.iterator it

    for it in range(m_vecFont.begin(), m_vecFont.end()):
        if (*it):
            g_FontMgr.DeleteGuiFont( (*it) )
            (*it) = None
    m_vecFont.clear()

    ClearItem()

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def IsFontAvailable(self, dwIndex) -> "BOOL":
    nFontCount = m_vecFont.size()

    if dwIndex >= nFontCount or not nFontCount:
        return False

    return True

#///////////////////////////////////////////////////////////////////////////
# Operation:

def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX, bAttachPrevLine) -> "VOID":
    strName = szName
    list.iterator it = FindItem( strName, m_listItem )
    pItem = None
    pPrevItem = FindLastItem( m_listItem )

    if not IsFontAvailable( dwFontIndex ):
        return

    if it == m_listItem.end():
        pItem = NTL_NEW CMDStaticBox_Item( szText, szName, nX, 0, 0, 0, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle, bAttachPrevLine )
        m_listItem.push_back( pItem )
    else:
        pItem = *it
        FixMaxWidthHeight( pItem )
        pItem.ClearSubItem()
        pItem.SetValue( szText, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle, bAttachPrevLine )
        pItem.SetPos( nX, 0 )
        pItem.SetSize( 0, 0 )

    DetectLineFeed( pItem, pPrevItem, False )

def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue) -> "VOID":
    strName = szName
    list.iterator it = FindItem( strName, m_listXYItem )
    pItem = None

    if not IsFontAvailable( dwFontIndex ):
        return

    if it == m_listXYItem.end():
        pItem = NTL_NEW CMDStaticBox_Item( szText, szName, nX, nY, 0, 0, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle )
        m_listXYItem.push_back( pItem )
    else:
        pItem = *it
        pItem.ClearSubItem()
        pItem.SetValue( szText, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle )
        pItem.SetPos( nX, nY )
        pItem.SetSize( 0, 0 )

    DetectLineFeed( pItem, None, True )

def SetBlankLine(self, nCY=-1 */) -> "VOID":
    if nCY < 0:
        if not IsFontAvailable( m_dwDefaultFont ):
            return

        m_uniBuffer.SetFont( m_vecFont[m_dwDefaultFont] )
        nCY = m_vecFont[m_dwDefaultFont].GetHeight()

    m_listItem.push_back( NTL_NEW CMDStaticBox_Item( L"", "", 0, 0, 0, nCY, m_dwDefaultFont, m_colorText, m_colorEffect, m_nEffectMode, m_nEffectValue, m_dwStyle ) )
    CalcMaxWidthHeight( 0, nCY, 0, False )

def DeleteItem(self, szName) -> "VOID":
    list.iterator it
    strname = szName

    for it in range(m_listItem.begin(), m_listItem.end()):
        if (*it).m_strName == strname:
            m_nTotalItemCY -= (*it).m_nCY

            NTL_DELETE( *it )

            m_listItem.erase( it )

            return

    for it in range(m_listXYItem.begin(), m_listXYItem.end()):
        if (*it).m_strName == strname:
            NTL_DELETE( *it )

            m_listXYItem.erase( it )

            return

def ClearItem(self, arg1) -> "VOID":
    m_nLineCount = 0
    m_nTotalItemCY = 0
    m_nMaxWidth = 0
    m_nMaxHeight = 0

    list.iterator it
    for it in range(m_listXYItem.begin(), m_listXYItem.end()):
        NTL_DELETE( *it )
    m_listXYItem.clear()

    for it in range(m_listItem.begin(), m_listItem.end()):
        NTL_DELETE( *it )
    m_listItem.clear()

def DrawText(self, arg1) -> "VOID":
    rtPrint: "CRectangle" = None
    rtBound: "CRectangle" = None
    pItem = None
    pPrevItem = None

    m_nCursorX = 0
    m_nCursorY = 0

    CreateTexture()
    RecalcPosition()

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

    list.iterator it

    for it in range(m_listItem.begin(), m_listItem.end()):
        pItem = (*it)
        DrawItem( pItem, pPrevItem )

        list.iterator itt
        pChildItem = None

        for itt in range(pItem.m_listChildItem.begin(), pItem.m_listChildItem.end()):
            pChildItem = (*itt)
            DrawItem( pChildItem, None )

        pPrevItem = pItem

    for it in range(m_listXYItem.begin(), m_listXYItem.end()):
        pItem = (*it)
        DrawXYItem( pItem, None )

        list.iterator itt
        pChildItem = None
        pChildPrevItem = pItem

        for itt in range(pItem.m_listChildItem.begin(), pItem.m_listChildItem.end()):
            pChildItem = (*itt)
            DrawXYItem( pChildItem, pChildPrevItem )
            pChildPrevItem = pChildItem

def AddFont(self, pFontName, nHeight, nAttributes) -> "INT":
    pFont = g_FontMgr.CreateGuiFont( pFontName, nHeight, nAttributes )

    if pFont:
        m_vecFont.push_back( pFont )

    return ( m_vecFont.size() - 1 )

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = m_pMDStaticBox.GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

    m_listSurface.push_back( surface )

#///////////////////////////////////////////////////////////////////////////
# Implementation

def CalcMaxWidthHeight(self, nCX, nCY, nY, bXY) -> "VOID":
    nMaxHeight = 0

    if nCY:
        m_nLineCount += 1

    if bXY:
        nMaxHeight = nY + nCY
    else:
        m_nTotalItemCY += nCY

        if m_nLineCount > 1:
            nMaxHeight = m_nTotalItemCY + m_nInterval * ( m_nLineCount - 1 )
        else:
            nMaxHeight = m_nTotalItemCY

    m_nMaxWidth = max( m_nMaxWidth, nCX )
    m_nMaxHeight = max( m_nMaxHeight, nMaxHeight )

def FixMaxWidthHeight(self, pItem) -> "VOID":
    nLine = pItem.m_listChildItem.size() + 1

    if pItem.m_bAttachPrevLine:
        nLine -= 1

    m_nLineCount -= nLine
    m_nTotalItemCY -= nLine * pItem.m_nCY
    m_nMaxHeight = m_nTotalItemCY + m_nInterval * ( m_nLineCount - 1 )

def DetectLineFeed(self, pItem, pPrevItem, bXY) -> "VOID":
    bFirstLineFeed = True
    nCX = 0, nCY = 0
    nPos = 0, nPointerPos = 0, nPointer = 0

    # string detect
    m_uniBuffer.SetFont( m_vecFont[pItem.m_dwFontIndex] )
    m_uniBuffer.SetText( pItem.m_wstrText.c_str() )

    nTextSize = m_uniBuffer.GetTextSize()
    nCY = m_vecFont[pItem.m_dwFontIndex].GetHeight()

    nTempCY = nCY
    nTempCX = 0

    if pItem.m_bAttachPrevLine:
        nTempCY = 0

        if pPrevItem:
            nTempCX = pPrevItem.m_nPosX + pPrevItem.m_nCX

    pInsertBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    for i in range(0, nTextSize - 1):
        wCurentChar = m_uniBuffer[i]
        wNextChar = m_uniBuffer[i+1]

        if wCurentChar == L'\\' and wNextChar == L'n':
            m_uniBuffer.CPtoX( i , False, nPos )
            nCX = nPos - nPointerPos

            nAllocSize = i - nPointer
            memset( pInsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
            memcpy( pInsertBuffer, m_uniBuffer.GetBuffer() + nPointer, len( WCHAR ) * nAllocSize )

            if bFirstLineFeed:
                pItem.m_wstrText = pInsertBuffer
                pItem.SetSize( nCX, nCY )
                bFirstLineFeed = False
                CalcMaxWidthHeight( nCX + pItem.m_nPosX + nTempCX, nTempCY, pItem.m_nPosY, bXY )
            else:
                nTempY = pItem.m_nPosY + ( nCY + m_nInterval ) * ( pItem.m_listChildItem.size() + 1 )
                pChildItem = NTL_NEW CMDStaticBox_Item( pInsertBuffer, "", pItem.m_nPosX, 0, nCX, nCY, pItem.m_dwFontIndex, pItem.m_colorText, pItem.m_colorEffect, pItem.m_nEffectMode, pItem.m_nEffectValue, pItem.m_dwStyle )
                pItem.AddItem( pChildItem )
                CalcMaxWidthHeight( nCX + pChildItem.m_nPosX, nCY, pChildItem.m_nPosY, bXY )

            nPointer = i + 2
            m_uniBuffer.CPtoX( i + 2, False, nPointerPos )
            i += 1

    if bFirstLineFeed:
        m_uniBuffer.CPtoX( nTextSize, False, nCX )
        nCX += 1
        pItem.SetSize( nCX, nCY )
        CalcMaxWidthHeight( nCX + pItem.m_nPosX + nTempCX, nTempCY, pItem.m_nPosY, bXY )
    else:
        m_uniBuffer.CPtoX( nTextSize , False, nPos )
        nCX = nPos - nPointerPos + 1

        nAllocSize = nTextSize - nPointer
        memset( pInsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
        memcpy( pInsertBuffer, m_uniBuffer.GetBuffer() + nPointer, len( WCHAR ) * nAllocSize )

        nTempY = pItem.m_nPosY + ( nCY + m_nInterval ) * ( pItem.m_listChildItem.size() + 1 )
        pChildItem = NTL_NEW CMDStaticBox_Item( pInsertBuffer, "", pItem.m_nPosX, nTempY, nCX, nCY, pItem.m_dwFontIndex, pItem.m_colorText, pItem.m_colorEffect, pItem.m_nEffectMode, pItem.m_nEffectValue, pItem.m_dwStyle )
        pItem.AddItem( pChildItem )
        CalcMaxWidthHeight( nCX + pChildItem.m_nPosX, nCY, pChildItem.m_nPosY, bXY )


def DrawItem(self, pItem, pPrevItem) -> "VOID":
    rtPrint: "CRectangle" = None
    rtBound: "CRectangle" = None

    if pPrevItem and pItem.m_bAttachPrevLine:
        m_nCursorX = pPrevItem.m_nPosX + pPrevItem.m_nCX
        m_nCursorY = pPrevItem.m_nPosY

    if ENABLE_COMPONENT_STYLE( pItem.m_dwStyle, COMP_TEXT_CENTER ):
        pItem.m_nPosX = ( m_nMaxWidth - pItem.m_nCX ) / 2
        if pItem.m_nPosX < 0:
            pItem.m_nPosX = 0
    elif ENABLE_COMPONENT_STYLE( pItem.m_dwStyle, COMP_TEXT_RIGHT ):
        pItem.m_nPosX = m_nMaxWidth - pItem.m_nCX
        if pItem.m_nPosX < 0:
            pItem.m_nPosX = 0
    else:
        pItem.m_nPosX += m_nCursorX

    pItem.m_nPosY = m_nCursorY

    if pItem.m_nCX > 1 and pItem.m_nCY > 0:
        rtPrint = m_vecFont[pItem.m_dwFontIndex].TextOutW( pItem.m_wstrText.c_str() )
        rtBound.SetRectWH( pItem.m_nPosX + MDSTATICBOX_TEXTURE_EFFECT_MARGIN, pItem.m_nPosY + MDSTATICBOX_TEXTURE_EFFECT_MARGIN, rtPrint.GetWidth(), rtPrint.GetHeight() )
        g_FontMgr.BitmapToTexture( m_TextSurface.m_pTexture, rtBound, pItem.m_colorText, pItem.m_nEffectMode, pItem.m_colorEffect, pItem.m_nEffectValue, m_nBkMode, m_colorBK )

    m_nCursorX = 0
    m_nCursorY += pItem.m_nCY + m_nInterval

def DrawXYItem(self, pItem, pPrevChildItem=None */) -> "VOID":
    rtPrint: "CRectangle" = None
    rtBound: "CRectangle" = None

    if pItem.m_nCX > 1 and pItem.m_nCY > 0:
        if ENABLE_COMPONENT_STYLE( pItem.m_dwStyle, COMP_TEXT_CENTER ):
            pItem.m_nPosX = ( m_nMaxWidth - pItem.m_nCX ) / 2
            if pItem.m_nPosX < 0:
                pItem.m_nPosX = 0
        elif ENABLE_COMPONENT_STYLE( pItem.m_dwStyle, COMP_TEXT_RIGHT ):
            pItem.m_nPosX = m_nMaxWidth - pItem.m_nCX
            if pItem.m_nPosX < 0:
                pItem.m_nPosX = 0

        if pPrevChildItem:
            pItem.m_nPosY = pPrevChildItem.m_nPosY + pPrevChildItem.m_nCY + m_nInterval

        rtPrint = m_vecFont[pItem.m_dwFontIndex].TextOutW( pItem.m_wstrText.c_str() )
        rtBound.SetRectWH( pItem.m_nPosX + MDSTATICBOX_TEXTURE_EFFECT_MARGIN, pItem.m_nPosY + MDSTATICBOX_TEXTURE_EFFECT_MARGIN, rtPrint.GetWidth(), rtPrint.GetHeight() )
        g_FontMgr.BitmapToTexture( m_TextSurface.m_pTexture, rtBound, pItem.m_colorText, pItem.m_nEffectMode, pItem.m_colorEffect, pItem.m_nEffectValue, m_nBkMode, m_colorBK )
    else:
        if pPrevChildItem:
            pItem.m_nPosY = pPrevChildItem.m_nPosY + pPrevChildItem.m_nCY + m_nInterval

def SetTextTexturePos(self, rect) -> "VOID":
    if not m_TextSurface.m_pTexture:
        return

    m_TextSurface.m_SnapShot.rtRect.left = rect.left + m_nMarginX - MDSTATICBOX_TEXTURE_EFFECT_MARGIN
    m_TextSurface.m_SnapShot.rtRect.right = m_TextSurface.m_SnapShot.rtRect.left + m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rect.top + m_nMarginY - MDSTATICBOX_TEXTURE_EFFECT_MARGIN
    m_TextSurface.m_SnapShot.rtRect.bottom = m_TextSurface.m_SnapShot.rtRect.top + m_TextSurface.m_pTexture.GetHeight()

def CreateTexture(self, arg1) -> "VOID":
    if m_nMaxWidth == 0 or m_nMaxHeight == 0:
        return

    nTextureWidth = g_TextureMgr.GetSortSize( m_nMaxWidth + 2 * MDSTATICBOX_TEXTURE_EFFECT_MARGIN )
    nTextureHeight = g_TextureMgr.GetSortSize( m_nMaxHeight + 2 * MDSTATICBOX_TEXTURE_EFFECT_MARGIN )

    rcScreen = m_pMDStaticBox.GetScreenRect()

    if m_nTextureWidth == nTextureWidth and m_nTextureHeight == nTextureHeight:
        SetTextTexturePos( rcScreen )
        return

    m_nTextureWidth = nTextureWidth
    m_nTextureHeight = nTextureHeight

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( nTextureWidth, nTextureHeight )
    if not m_TextSurface.m_pTexture:
        # forget the size so the next text update tries again
        m_nTextureWidth = 0
        m_nTextureHeight = 0
        return

    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = 255
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    SetTextTexturePos( rcScreen )

def RecalcPosition(self, arg1) -> "VOID":
    rect = m_pMDStaticBox.GetPosition()

    nWidth = m_nMaxWidth + 2 * m_nMarginX
    nHeight = m_nMaxHeight + 2 * m_nMarginY

    if nWidth < m_nMinCX:
        nWidth = m_nMinCX

    if nHeight < m_nMinCY:
        nHeight = m_nMinCY

    rect.right = rect.left + nWidth
    rect.bottom= rect.top + nHeight

    m_pMDStaticBox.SetPosition( rect )

def FindItem(self, strName, stdList) -> "list.iterator":
    list.iterator it

    for it in range(stdList.begin(), stdList.end()):
        if (*it).m_strName == strName:
            return it

    return it

def FindLastItem(self, stdList) -> "CMDStaticBox_Item":
    if stdList.empty():
        return None
    else:
        return stdList.back()

#///////////////////////////////////////////////////////////////////////////
# callback function

# setoption 관련 대폭 수정해야함. 기능 미비.
def OnSetOptions(self, options) -> "VOID":
    if options.Exists( "min_cx" ):
        m_nMinCX = options.GetValueAsInt( "min_cx" )
    if options.Exists( "min_cy" ):
        m_nMinCY = options.GetValueAsInt( "min_cy" )
    if options.Exists( "margin_x" ):
        m_nMarginX = options.GetValueAsInt( "margin_x" )
    if options.Exists( "margin_y" ):
        m_nMarginY = options.GetValueAsInt( "margin_y" )
    if options.Exists( "width" ):
        m_nMaxWidth = options.GetValueAsInt( "width" ) - 2 * m_nMarginX
    if options.Exists( "height" ):
        m_nMaxHeight = options.GetValueAsInt( "height" ) - 2 * m_nMarginY
    if options.Exists( "interval" ):
        m_nInterval = options.GetValueAsInt( "interval" )
    if options.Exists( "defaultfont_index" ):
        m_dwDefaultFont = options.GetValueAsInt( "defaultfont_index" )
    if options.Exists( "font_name" ):
        nCount = options.Count( "font_name" )
        for i in range(0, nCount):
            AddFont( options.GetValue( "font_name", i ).c_str(), options.GetValueAsInt( "font_height", i ), options.GetValueAsInt( "font_attribute", i ) )
    else:
        AddFont( DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )

    if options.Exists( "text" ):
        nCount = options.Count( "text" )
        for i in range(0, nCount):
            bAttach = options.GetValueAsBool( "text_attachprevline", i )
            bForceXY = options.GetValueAsBool( "text_forcexy", i )
            nFontIndex = options.GetValueAsInt( "font_index", i )
            dwStyle = 0
            style = options.GetValue( "text_style", i )
            if style == "left":
                dwStyle |= COMP_TEXT_LEFT
            if style == "center":
                dwStyle |= COMP_TEXT_CENTER
            if style == "right":
                dwStyle |= COMP_TEXT_RIGHT
            colorText = RGB( options.GetValueAsInt( "text_color_red", i ), options.GetValueAsInt( "text_color_green", i ), options.GetValueAsInt( "text_color_blue", i ) )

            if not bForceXY:
                m_pMDStaticBox.SetItem( options.GetValue( "text", i ).c_str(), options.GetValue( "text_name", i ).c_str(), nFontIndex, dwStyle, colorText, 0, bAttach )

            else:
                nX = options.GetValueAsInt( "text_x", i )
                nY = options.GetValueAsInt( "text_y", i )

                m_pMDStaticBox.SetItemXY( options.GetValue( "text", i ).c_str(), options.GetValue( "text_name", i ).c_str(), nFontIndex, nX, nY, dwStyle, colorText )

    if options.Exists("surface_file"):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pMDStaticBox.GetSurfaceManager()
        if pSurfaceManager:
            if options.Exists( "surface" ):
                nCount = options.Count( "surface" )
                for i in range(0, nCount):
                    AddSurface( pSurfaceManager.GetSurface( file,options.GetValue( "surface", i ) ) )

    DrawText()

def OnMove(self, nX, nY) -> "VOID":
    if m_pMDStaticBox == None:
        return

    rtScreen = m_pMDStaticBox.GetScreenRect()

    if m_TextSurface.m_pTexture:
        SetTextTexturePos( rtScreen )

    rtSnap: "CRectangle" = None

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_listSurface.begin(), m_listSurface.end()):
        pSurface = &(*the)
        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom= pSurface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

def OnPaint(self, arg1) -> "VOID":
    pClippingRect = None
    if m_pMDStaticBox.IsClipped():
        pClippingRect = m_pMDStaticBox.GetClippingRect()

    it: "list.iterator" = None

    for it in range(m_listSurface.begin(), m_listSurface.end()):
        g_GuiRenderer.RenderQueue( &(*it).m_SnapShot, (*it).m_pTexture, m_pMDStaticBox.GetRenderTop(), 0.0, pClippingRect )

    if m_TextSurface.m_pTexture:
        g_GuiRenderer.RenderQueue( m_TextSurface.m_SnapShot, m_TextSurface.m_pTexture, m_pMDStaticBox.GetRenderTop(), 0.0, pClippingRect )

def OnSetAlpha(self, ucAlpha) -> "VOID":
    m_TextSurface.m_SnapShot.uAlpha = ucAlpha

    pSurface: "CSurface" = None
    it: "list.iterator" = None

    for it in range(m_listSurface.begin(), m_listSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    m_TextSurface.m_SnapShot.uRed = ucRed
    m_TextSurface.m_SnapShot.uGreen = ucGreen
    m_TextSurface.m_SnapShot.uBlue = ucBlue

    pSurface: "CSurface" = None
    it: "list.iterator" = None

    for it in range(m_listSurface.begin(), m_listSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = ucRed
        pSurface.m_SnapShot.uGreen = ucGreen
        pSurface.m_SnapShot.uBlue = ucBlue



END_GUI
