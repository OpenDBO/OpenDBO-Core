# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_staticbox_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_staticbox_generic.cpp` (953 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_staticbox_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#///////////////////////////////////////////////////////////////////////////
# Construction:

def __init__(self, pSelf, dwStyle, bDynamic):
    super().__init__()  # was a C++ initializer list: m_pStaticBox( pSelf ),m_dwStyle( dwStyle ), m_bDynamic( bDynamic )
    m_nFontH = DEFAULT_FONT_SIZE
    m_strFont = DEFAULT_FONT
    m_nFontAttribute = DEFAULT_FONT_ATTR

    m_pFont = None

    m_Color = DEFAULT_TEXTCOLOR
    m_BkColor = DEFAULT_BKCOLOR
    m_nBkMode = DEFAULT_BKMODE
    m_effectColor = DEFAULT_TEXTEFFECTCOLOR
    m_nEffectValue = 0

    m_nMaxCX = m_pStaticBox.GetScreenRect().GetWidth()
    m_nMaxCY = m_pStaticBox.GetScreenRect().GetHeight()
    m_nMinCX = 0
    m_nMinCY = 0
    m_nTextureWidth = 0
    m_nTextureHeight= 0
    m_nMarginX = 0
    m_nMarginY = 0
    m_nLineSpace = 5

    m_ucAlpha = DEFAULT_ALPHA
    m_ucTexturePosOffset = 0
    m_ucTextureSizeOffset = 0

    m_pBuffer = NTL_NEW CUniBuffer(0)
    m_pBuffer.SetSizeCalcEnable()

    m_SlotSetOptions = m_pStaticBox.SigSetOptions().Connect( self, CStaticBox_Generic.OnSetOptions )
    m_SlotMove = m_pStaticBox.SigMove().Connect( self, CStaticBox_Generic.OnMove )
    m_SlotResize = m_pStaticBox.SigResize().Connect( self, CStaticBox_Generic.OnResize )
    m_SlotSetAlpha = m_pStaticBox.SigSetAlpha().Connect( self, CStaticBox_Generic.OnSetAlpha )
    m_SlotSetColor = m_pStaticBox.SigSetColor().Connect( self, CStaticBox_Generic.OnSetColor )

    SetEffectMode( DEFAULT_TEXTEFFECTMODE )
    SetEffectValue( 0 )


def __del__(self, arg1):
    Clear()

    NTL_DELETE( m_pBuffer )

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    if m_pFont:
        g_FontMgr.DeleteGuiFont( m_pFont )
        m_pFont = None


def ItemClear(self, arg1) -> "VOID":
    list.iterator it
    for it in range(m_listItem.begin(), m_listItem.end()):
        NTL_DELETE( *it )

    m_listItem.clear()

def Clear(self, arg1) -> "VOID":
    ItemClear()

    if m_pBuffer:
        m_pBuffer.Clear()

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

def CreateFont(self, pFaceName, nHeight, nAttributes=0*/) -> "VOID":
    if m_pFont:
        g_FontMgr.DeleteGuiFont(m_pFont)
        m_pFont = None

    m_pFont = g_FontMgr.CreateGuiFont(pFaceName, nHeight, nAttributes)
    if m_pFont == None:
        return

    rcScreen = m_pStaticBox.GetScreenRect()
    SetTextSurface( rcScreen )

    m_pBuffer.SetFont( m_pFont )

def SetTextSurface(self, rcScreen) -> "VOID":
    if rcScreen.GetWidth() == 0 or rcScreen.GetHeight() == 0:
        return

    # Magical number to print period.
    AUTO_PERIOD_SIZE = 7

    INT nWidth, nHeight

    if m_bDynamic:
        nWidth = m_nMaxCX - 2 * m_nMarginX + AUTO_PERIOD_SIZE + m_ucTextureSizeOffset
        nHeight = m_nMaxCY - 2 * m_nMarginY + m_ucTextureSizeOffset
    else:
        nWidth = rcScreen.GetWidth() - 2 * m_nMarginX + AUTO_PERIOD_SIZE + m_ucTextureSizeOffset
        nHeight = rcScreen.GetHeight() - 2 * m_nMarginY + m_ucTextureSizeOffset

    if nWidth < 0:
        nWidth = 1

    if nHeight < 0:
        nHeight = 1

    nTextureWidth = g_TextureMgr.GetSortSize( nWidth )
    nTextureHeight = g_TextureMgr.GetSortSize( nHeight )

    if m_nTextureWidth == nTextureWidth and m_nTextureHeight == nTextureHeight:
        SetTextTexturePos( rcScreen )
        return

    m_nTextureWidth = nTextureWidth
    m_nTextureHeight = nTextureHeight

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    # surface setting
    m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( nWidth, nHeight )
    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = m_ucAlpha
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    SetTextTexturePos( rcScreen )

def GetFitWidthToString(self, arg1) -> "INT":
    nCurCX = 0
    INT nXPos, nNextXPos, nPrevXPos = 0
    nTextSize = m_pBuffer.GetTextSize()

    for i in range(0, nTextSize):
        m_pBuffer.CPtoX(i, False, nXPos)
        m_pBuffer.CPtoX(i+1, False, nNextXPos)

        # Check LineFeed
        if i < nTextSize - 1:
            wCurentChar = (*m_pBuffer)[i]
            wNextChar = (*m_pBuffer)[i+1]

            if wCurentChar == L'\\' and wNextChar == L'n':
                m_pBuffer.CPtoX( i + 2, False, nPrevXPos )
                i += 1
                continue

        if nCurCX < nNextXPos - nPrevXPos:
            nCurCX = nNextXPos - nPrevXPos

    return ( nCurCX + 2 * m_nMarginX )

def GetFitHeightToString(self, arg1) -> "INT":
    nLine = 1
    nCurCX = 0
    nCurCY = 0
    INT nXPos, nNextXPos, nPrevXPos = 0
    nTextSize = m_pBuffer.GetTextSize()

    nMaxCX = m_nMaxCX - 2 * m_nMarginX
    nMaxCY = m_nMaxCY - 2 * m_nMarginY
    nMinCX = m_nMinCX - 2 * m_nMarginX
    nMinCY = m_nMinCY - 2 * m_nMarginY

    for i in range(0, nTextSize):
        m_pBuffer.CPtoX( i, False, nXPos )
        m_pBuffer.CPtoX( i + 1, False, nNextXPos )

        # Check LineFeed
        if i < nTextSize - 1:
            wCurentChar = (*m_pBuffer)[i]
            wNextChar = (*m_pBuffer)[i+1]

            if wCurentChar == L'\\' and wNextChar == L'n':
                m_pBuffer.CPtoX( i + 2, False, nPrevXPos )
                nLine += 1
                i += 1
                continue

        if nNextXPos - nPrevXPos > nMaxCX:
            nPrevXPos = nXPos
            nLine += 1
            continue

        if nCurCX < nNextXPos - nPrevXPos:
            nCurCX = nNextXPos - nPrevXPos

    # Line으로 높이 구하기.
    nFontHeight = m_pFont.GetHeight()
    nFontInternal = m_pFont.GetInternal()

    nCurCY = nFontHeight * nLine + nFontInternal + ( nLine - 1 ) * m_nLineSpace

    return nCurCY

def Redraw(self, arg1) -> "VOID":
    ItemClear()

    if m_bDynamic:
        AdjustRectToString()

    StringDetect()

    DrawItem()

def CreateFont(self, arg1) -> "VOID":
    CreateFont( m_strFont.data(), m_nFontH, m_nFontAttribute )

def SetText(self, text) -> "VOID":
    nLen = strlen( text )
    pBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    .MultiByteToWideChar(GetACP(), 0, text, -1, pBuffer, nLen+1)

    SetText(pBuffer)

def SetText(self, text) -> "VOID":
    ItemClear()

    if m_pBuffer:
        m_pBuffer.Clear()

    if text == None or m_pStaticBox == None or m_pFont == None:
        return

    m_pBuffer.SetText( text )

    if m_bDynamic:
        AdjustRectToString()

    StringDetect()

    DrawItem()

def AddText(self, text) -> "VOID":
    nLen = strlen( text )
    pBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    .MultiByteToWideChar(GetACP(), 0, text, -1, pBuffer, nLen+1)

    AddText(pBuffer)

def AddText(self, text) -> "VOID":
    ItemClear()

    if text == None or m_pStaticBox == None or m_pFont == None:
        return

    if m_pBuffer:
        # peessi : If the unibuffer-related CPToXSize is modified, return it to its original state.
        nTextSize = m_pBuffer.GetTextSize()
        m_pBuffer.InsertString(nTextSize, text)

        #// peessi : Delete this part
        # WCHAR pBuffer[GUI_TEXT_BUFFER_SIZE];
        # swprintf_s( pBuffer, GUI_TEXT_BUFFER_SIZE, L"%s%s", m_pBuffer->GetBuffer(), text );
        # m_pBuffer->SetText( pBuffer );
        #//

        if m_bDynamic:
            AdjustRectToString()

        StringDetect()

        DrawItem()

def SetMargin(self, nMarginX, nMarginY) -> "VOID":
    rcScreen = m_pStaticBox.GetScreenRect()

    m_nMarginX = nMarginX
    m_nMarginY = nMarginY

    SetTextTexturePos( rcScreen )

def SetEffectMode(self, nEffectMode, bSurfaceChange=True */) -> "VOID":
    m_nEffectMode = nEffectMode
    SetEffectValue( m_nEffectValue, bSurfaceChange )

def SetEffectValue(self, nEffectValue, bSurfaceChange=True */) -> "VOID":
    match m_nEffectMode:
        case TE_NONE:
            m_ucTextureSizeOffset = 0
            m_ucTexturePosOffset = 0
            break
        case TE_SHADOW:
            m_ucTexturePosOffset = 0
            m_ucTextureSizeOffset = nEffectValue
            break
        case TE_OUTLINE:
            match nEffectValue:
                case 0:
                    m_ucTexturePosOffset = 1
                    m_ucTextureSizeOffset = 2
                    break
                case 1:
                    m_ucTexturePosOffset = 2
                    m_ucTextureSizeOffset = 4
                    break
                case 2:
                    m_ucTexturePosOffset = 3
                    m_ucTextureSizeOffset = 6
                    break
                case _:
                    m_ucTexturePosOffset = 4
                    m_ucTextureSizeOffset = 8
                    break

    if bSurfaceChange:
        SetTextSurface( m_pStaticBox.GetScreenRect() )

    m_nEffectValue = nEffectValue


# Function called only in Dynamic.
def AdjustRectToString(self, arg1) -> "VOID":
    nLine = 1
    nCurCX = 0
    nCurCY = 0
    INT nXPos, nNextXPos, nPrevXPos = 0
    nTextSize = m_pBuffer.GetTextSize()

    nMaxCX = m_nMaxCX - 2 * m_nMarginX
    nMaxCY = m_nMaxCY - 2 * m_nMarginY
    nMinCX = m_nMinCX - 2 * m_nMarginX
    nMinCY = m_nMinCY - 2 * m_nMarginY

    for i in range(0, nTextSize):
        m_pBuffer.CPtoX( i, False, nXPos )
        m_pBuffer.CPtoX( i + 1, False, nNextXPos )

        # Check LineFeed
        if i < nTextSize - 1:
            wCurentChar = (*m_pBuffer)[i]
            wNextChar = (*m_pBuffer)[i+1]

            if wCurentChar == L'\\' and wNextChar == L'n':
                m_pBuffer.CPtoX( i + 2, False, nPrevXPos )
                nLine += 1
                i += 1
                continue

        if nNextXPos - nPrevXPos > nMaxCX:
            nPrevXPos = nXPos
            nLine += 1
            continue

        if nCurCX < nNextXPos - nPrevXPos:
            nCurCX = nNextXPos - nPrevXPos

    # Line으로 높이 구하기.
    nFontHeight = m_pFont.GetHeight()
    nFontInternal = m_pFont.GetInternal()

    nCurCY = nFontHeight * nLine + nFontInternal + ( nLine - 1 ) * m_nLineSpace

    if nCurCY > nMaxCY:
        nCurCY = nMaxCY

    if nCurCX < nMinCX:
        nCurCX = nMinCX

    if nCurCY < nMinCY:
        nCurCY = nMinCY

    m_pStaticBox.SetSize( nCurCX + 2 * m_nMarginX, nCurCY + 2 * m_nMarginY )

# peessi : The characters used are not adapted to different language versions.
def StringDetect(self, arg1) -> "VOID":
    if m_pStaticBox == None or m_pFont == None:
        return

    # The size of the space in the Component.
    nWidth = GetTextRegionWidth()
    nHeight = GetTextRegionHeight()

    nTextSize = m_pBuffer.GetTextSize()
    INT nXPos, nNextXPos = 0, nPrevXPos = 0, nStartX = 0, nAllocSize
    i = 0

    # Height Check 1
    # If you narrow it after checking height, return immediately.
    # by daneos - disable this so text is shown even if its bigger than the text-box
    # if (nHeight < CalcCurrentHeight(1))
    # {
    # DBO_WARNING_MESSAGE("nHeight < CalcCurrentHeight(1)");
    # return;
    # }

    InsertBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    for i in range(0, nTextSize):
        bLineFeed = False
        m_pBuffer.CPtoX(i, False, nXPos)
        m_pBuffer.CPtoX(i+1, False, nNextXPos)
        wCurentChar = STATICBOX_NULL_STRING
        wNextChar = STATICBOX_NULL_STRING

        # Check LineFeed
        if i < nTextSize - 1:
            wCurentChar = (*m_pBuffer)[i]
            wNextChar = (*m_pBuffer)[i+1]

            if wCurentChar == L'\\' and wNextChar == L'n':
                bLineFeed = True

        # Width, LineFeed Check
        if nNextXPos - nPrevXPos > nWidth or bLineFeed:
            # Height Check 2
            # If height does not exist after check height of next block, modify current string and return after input.
            nNextLineCount = m_listItem.size() + 2
            if nHeight < CalcCurrentHeight( nNextLineCount ):
                CUniBuffer pEllipsisBuffer( 0 )
                pEllipsisBuffer.SetFont( m_pFont )
                pEllipsisBuffer.SetText( STATICBOX_SYMBOL_STRING_ELLIPSIS )
                pEllipsis = pEllipsisBuffer.GetBuffer()

                nEllipsisWidth = 0
                pEllipsisBuffer.CPtoX( pEllipsisBuffer.GetTextSize(), False, nEllipsisWidth )

                if nWidth - ( nXPos - nPrevXPos ) >= nEllipsisWidth:
                    nAllocSize = i - nStartX
                else:
                    nPrevChar = i
                    nPrevCharPosX = 0

                    while nPrevChar >= 0:
                        nPrevChar -= 1
                        m_pBuffer.CPtoX( nPrevChar, False, nPrevCharPosX )

                        if nWidth - ( nPrevCharPosX - nPrevXPos ) > nEllipsisWidth:
                            break

                    nAllocSize = nPrevChar - nStartX

                if nAllocSize <= 0:
                    memset( InsertBuffer, 0, len( WCHAR ) * wcslen( pEllipsis ) + 1 )
                    memcpy( InsertBuffer, pEllipsis, len( WCHAR ) * wcslen( pEllipsis ) )
                else:
                    memset( InsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
                    memcpy( InsertBuffer, m_pBuffer.GetBuffer() + nStartX, len( WCHAR ) * nAllocSize )
                    wcscat( InsertBuffer, pEllipsis )

                pItem = NTL_NEW CStaticBox_Item( InsertBuffer, m_pFont )
                m_listItem.push_back( pItem )
                return

            # . Check
            # If the first character after the command is. I change it to carry out next.
            if not bLineFeed:
                if wCurentChar == STATICBOX_SYMBOL_CHARACTER_PERIOD:
                    i += 1

            nAllocSize = i - nStartX
            memset( InsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
            memcpy( InsertBuffer, m_pBuffer.GetBuffer() + nStartX, len( WCHAR ) * nAllocSize )
            pItem = NTL_NEW CStaticBox_Item( InsertBuffer, m_pFont )
            m_listItem.push_back( pItem )

            if bLineFeed:
                nNextPos = i + 2  # The position where the text is skipped.
                nStartX = nNextPos
                if nNextPos < nTextSize:
                    m_pBuffer.CPtoX( nNextPos, False, nPrevXPos )
                i += 1  # Reduce unnecessary loops.
            else:
                nStartX = i
                nPrevXPos = nXPos

    if nStartX < i:
        nAllocSize = i - nStartX
        memset( InsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
        memcpy( InsertBuffer, m_pBuffer.GetBuffer() + nStartX, len( WCHAR ) * nAllocSize )
        pItem = NTL_NEW CStaticBox_Item( InsertBuffer, m_pFont )
        m_listItem.push_back( pItem )


def GetStartPosX(self, pBuffer) -> "INT":
    if ENABLE_COMPONENT_STYLE( m_dwStyle, COMP_TEXT_LEFT ):
        return m_ucTexturePosOffset
    elif ENABLE_COMPONENT_STYLE( m_dwStyle, COMP_TEXT_CENTER ):
        nWidth = m_pStaticBox.GetScreenRect().GetWidth() - 2 * m_nMarginX
        nXPos: "INT" = None
        pBuffer.CPtoX( pBuffer.GetTextSize(), False, nXPos )

        if nWidth >= nXPos:
            return ( nWidth - nXPos ) / 2 + m_ucTexturePosOffset
    elif ENABLE_COMPONENT_STYLE( m_dwStyle, COMP_TEXT_RIGHT ):
        nWidth = m_pStaticBox.GetScreenRect().GetWidth() - 2 * m_nMarginX
        nXPos: "INT" = None
        pBuffer.CPtoX( pBuffer.GetTextSize(), False, nXPos )

        if nWidth >= nXPos:
            return ( nWidth - nXPos ) + m_ucTexturePosOffset

    return m_ucTexturePosOffset

def GetStartPosY(self, nTotLine, nCurrLine) -> "INT":
    if nTotLine == 0:
        return -1

    if nCurrLine >= nTotLine:
        return -1

    nFontHeight = m_pFont.GetHeight()
    nFontInternal = m_pFont.GetInternal()

    nStartY = 0
    nHeight = GetTextRegionHeight()

    nCurrentYPos = nFontHeight * nCurrLine + m_nLineSpace * nCurrLine
    nTotalTextHeight = CalcCurrentHeight( nTotLine )

    if ENABLE_COMPONENT_STYLE( m_dwStyle, COMP_TEXT_UP ):
        nStartY = nFontInternal

        if nStartY + nCurrentYPos > nHeight - nFontHeight:
            return -1
    elif ENABLE_COMPONENT_STYLE( m_dwStyle, COMP_TEXT_DOWN ):
        nStartY = ( nHeight - nTotalTextHeight )

        if nStartY < 0:
            nStartY = nFontInternal

            if nStartY + nCurrentYPos > nHeight - nFontHeight:
                return -1
    else:
        nStartY = ( nHeight - nTotalTextHeight ) / 2

        if nStartY < 0:
            nStartY = nFontInternal

            if nStartY + nCurrentYPos > nHeight - nFontHeight:
                #	DBO_WARNING_MESSAGE("CStaticBox_Generic::GetStartPosY = FontSize StaticBoxSize Over"); // this says if font bigger than text box
                return 0
                #return -1;

    return ( nStartY + nCurrentYPos ) + m_ucTexturePosOffset

def DrawItem(self, arg1) -> "VOID":
    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()
    else:
        return

    if m_listItem.size() == 0:
        #	DBO_WARNING_MESSAGE("m_listItem.size() == 0");
        return

    nItemSize = m_listItem.size()
    nIdx = 0

    list.iterator it
    for it in range(m_listItem.begin(), m_listItem.end()):
        pItem = (*it)

        rect = m_pFont.TextOutW( pItem.m_pBuffer.GetBuffer() )
        nPosX = GetStartPosX( pItem.m_pBuffer )
        nPosY = GetStartPosY( nItemSize, nIdx )

        if nPosY >= 0 and nPosX >= 0:
            rtBound: "CRectangle" = None
            rtBound.SetRect( nPosX, nPosY, nPosX+rect.GetWidth(), nPosY+rect.GetHeight() )
            g_FontMgr.BitmapToTexture( m_TextSurface.m_pTexture, rtBound, m_Color, m_nEffectMode, m_effectColor, m_nEffectValue, m_nBkMode, m_BkColor )

        nIdx += 1

def Render(self, arg1) -> "VOID":
    pClippingRect = None
    if m_pStaticBox.IsClipped():
        pClippingRect = m_pStaticBox.GetClippingRect()

    g_GuiRenderer.RenderQueue( m_TextSurface.m_SnapShot, m_TextSurface.m_pTexture, m_pStaticBox.GetRenderTop(), 0.0, pClippingRect )

def CalcCurrentHeight(self, nTotalLine) -> "INT":
    if nTotalLine <= 0:
        return 0

    nFontHeight = m_pFont.GetHeight()
    nFontInternal = m_pFont.GetInternal()

    return nFontHeight * nTotalLine + m_nLineSpace * ( nTotalLine - 1 ) + nFontInternal

def GetTextRegionWidth(self, arg1) -> "INT":
    return m_pStaticBox.GetScreenRect().GetWidth() - 2 * m_nMarginX

def GetTextRegionHeight(self, arg1) -> "INT":
    return m_pStaticBox.GetScreenRect().GetHeight() - 2 * m_nMarginY

def SetTextTexturePos(self, rect) -> "VOID":
    m_TextSurface.m_SnapShot.rtRect.left = rect.left + m_nMarginX - m_ucTexturePosOffset
    m_TextSurface.m_SnapShot.rtRect.right = m_TextSurface.m_SnapShot.rtRect.left + m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rect.top + m_nMarginY - m_ucTexturePosOffset
    m_TextSurface.m_SnapShot.rtRect.bottom = m_TextSurface.m_SnapShot.rtRect.top + m_TextSurface.m_pTexture.GetHeight()

#///////////////////////////////////////////////////////////////////////////
# callback function

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("text_style"):
        nCount = options.Count( "text_style" )
        for i in range(0, nCount):
            style = options.GetValue( "text_style", i )

            if style == "left":
                m_dwStyle |= COMP_TEXT_LEFT
            if style == "center":
                m_dwStyle |= COMP_TEXT_CENTER
            if style == "right":
                m_dwStyle |= COMP_TEXT_RIGHT
            if style == "up":
                m_dwStyle |= COMP_TEXT_UP
            if style == "down":
                m_dwStyle |= COMP_TEXT_DOWN
            if style == "verticalcenter":
                m_dwStyle |= COMP_TEXT_VERTICAL_CENTER

    if options.Exists( "linespace" ):
        m_nLineSpace = options.GetValueAsInt( "linespace" )

    if options.Exists( "margin_x" ):
        m_nMarginX = options.GetValueAsInt( "margin_x" )

    if options.Exists( "margin_y" ):
        m_nMarginY = options.GetValueAsInt( "margin_y" )


    byRed = DEFAULT_TEXTCOLOR_RED
    byGreen = DEFAULT_TEXTCOLOR_GREEN
    byBlue = DEFAULT_TEXTCOLOR_BLUE

    if options.Exists("text_color_red"):
        byRed = options.GetValueAsInt("text_color_red")
    if options.Exists("text_color_green"):
        byGreen = options.GetValueAsInt("text_color_green")
    if options.Exists("text_color_blue"):
        byBlue = options.GetValueAsInt("text_color_blue")

    m_Color= RGB(byRed,byGreen,byBlue)

    byRed = DEFAULT_BKCOLOR_RED
    byGreen = DEFAULT_BKCOLOR_GREEN
    byBlue = DEFAULT_BKCOLOR_BLUE

    if options.Exists("text_bkcolor_red"):
        byRed = options.GetValueAsInt("text_bkcolor_red")
    if options.Exists("text_bkcolor_green"):
        byGreen = options.GetValueAsInt("text_bkcolor_green")
    if options.Exists("text_bkcolor_blue"):
        byBlue = options.GetValueAsInt("text_bkcolor_blue")

    m_BkColor = RGB(byRed,byGreen,byBlue)

    if options.Exists( "text_bk_mode" ):
        m_nBkMode = options.GetValueAsBool( "text_bk_mode" )

    byRed = DEFAULT_TEXTEFFECTCOLOR_RED
    byGreen = DEFAULT_TEXTEFFECTCOLOR_GREEN
    byBlue = DEFAULT_TEXTEFFECTCOLOR_BLUE

    if options.Exists( "text_effectcolor_red" ):
        byRed = options.GetValueAsInt( "text_effectcolor_red" )
    if options.Exists( "text_effectcolor_green" ):
        byGreen = options.GetValueAsInt( "text_effectcolor_green" )
    if options.Exists( "text_effectcolor_blue" ):
        byBlue = options.GetValueAsInt( "text_effectcolor_blue" )

    if options.Exists( "text_effect_mode" ):
        effectmode = options.GetValue( "text_effect_mode" )
        if effectmode == "shadow":
            SetEffectMode( TE_SHADOW, False )
            SetEffectValue( DEFAULT_SHADOW_EFFECT_VALUE, False )
        elif effectmode == "outline":
            SetEffectMode( TE_OUTLINE, False )
            SetEffectValue( DEFAULT_SHADOW_EFFECT_VALUE, False )
    if options.Exists( "text_effect_value" ):
        SetEffectValue( options.GetValueAsInt( "text_effect_value" ), False )

    m_effectColor = RGB( byRed,byGreen,byBlue )

    if options.Exists( "dynamic" ):
        m_bDynamic = options.GetValueAsBool( "dynamic" )

        # Default Value;
        m_nMaxCX = m_pStaticBox.GetScreenRect().GetWidth()
        m_nMaxCY = m_pStaticBox.GetScreenRect().GetHeight()

        if options.Exists( "max_cx" ):
            m_nMaxCX = options.GetValueAsInt( "max_cx" )
        if options.Exists( "max_cy" ):
            m_nMaxCY = options.GetValueAsInt( "max_cy" )
        if options.Exists( "min_cx" ):
            m_nMinCX = options.GetValueAsInt( "min_cx" )
        if options.Exists( "min_cy" ):
            m_nMinCY = options.GetValueAsInt( "min_cy" )

    if options.Exists("font_name"):
        m_strFont = options.GetValue("font_name")

    if options.Exists("font_height"):
        m_nFontH = options.GetValueAsInt("font_height" )

    if options.Exists("font_attribute"):
        nCount = options.Count("font_attribute")
        for i in range(0, nCount):
            m_nFontAttribute |= options.GetValueAsInt("font_attribute",i)

    CreateFont()

def OnMove(self, nOldX, nOldY) -> "VOID":
    if m_pStaticBox == None:
        return
    if m_TextSurface.m_pTexture == None:
        return
    if m_pFont == None:
        return

    rect = m_pStaticBox.GetScreenRect()
    SetTextTexturePos( rect )

def OnResize(self, nOldCX, nOldCY) -> "VOID":
    # Dynamic 의 경우는 Resize에서 TextSurface를 조정하지 않는다.
    if m_bDynamic:
        return
    if m_pStaticBox == None:
        return
    if m_TextSurface.m_pTexture == None:
        return
    if m_pFont == None:
        return

    SetTextSurface( m_pStaticBox.GetScreenRect() )

    Redraw()

def OnSetAlpha(self, ucAlpha) -> "VOID":
    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)

        pSurface.m_SnapShot.uAlpha = ucAlpha

    m_TextSurface.m_SnapShot.uAlpha = ucAlpha

    m_ucAlpha = ucAlpha

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)

        pSurface.m_SnapShot.uRed = ucRed
        pSurface.m_SnapShot.uGreen = ucGreen
        pSurface.m_SnapShot.uBlue = ucBlue

    m_TextSurface.m_SnapShot.uRed = ucRed
    m_TextSurface.m_SnapShot.uGreen = ucGreen
    m_TextSurface.m_SnapShot.uBlue = ucBlue
END_GUI
