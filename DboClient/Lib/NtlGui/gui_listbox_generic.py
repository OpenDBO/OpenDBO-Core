# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_listbox_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_listbox_generic.cpp` (1259 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_listbox_generic import *  # noqa: F403 (it is fine)
from gui_listbox import *  # noqa: F403 (it is fine)
from gui_listbox_item import *  # noqa: F403 (it is fine)
from gui_scrollbar import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

DEFAULT_MASK_COLOR_RED = 100
DEFAULT_MASK_COLOR_GREEN = 100
DEFAULT_MASK_COLOR_BLUE = 255
DEFAULT_MASK_COLOR_ALPHA = 100

#//////////////////////////////////////////////////////////////////////////
# Constructor & Destructor:

def __init__(self, pSelf, bDynamicScrollBar, nMaxVisibleItems=LISTBOX_DEFAULT_VISIBLEITEM */):
    super().__init__()  # was a C++ initializer list: m_pListBox(pSelf), m_nVisibleRowCount( nMaxVisibleItems ), m_bDynamicScrollBar( bDynamicScrollBar )
    m_pFont = None
    m_dwScrollStyle = 0
    m_dwWidthSortStyle = 0

    m_nMaxRowCount = 0

    m_nMarginX = 0
    m_nMarginY = 0

    m_nOffsetRow = 0

    m_strFont = DEFAULT_FONT
    m_nFontH = DEFAULT_FONT_SIZE
    m_nFontAttributes = DEFAULT_FONT_ATTR

    m_SelTextColor = DEFAULT_SELECTCOLOR
    m_TextColor = DEFAULT_TEXTCOLOR
    m_BkColor = DEFAULT_BKCOLOR
    m_nBkMode = DEFAULT_BKMODE
    m_EffectColor = DEFAULT_TEXTEFFECTCOLOR
    m_nEffectMode = DEFAULT_TEXTEFFECTMODE
    m_nEffectValue = 0

    SetSelectedMaskColor( DEFAULT_MASK_COLOR_RED, DEFAULT_MASK_COLOR_GREEN, DEFAULT_MASK_COLOR_BLUE, DEFAULT_MASK_COLOR_ALPHA )

    m_bMultiSelection = False

    m_nRowWidth = 0
    CalcRowHeight()

    m_SlotPaint = m_pListBox.SigPaint().Connect( self, CListBox_Generic.OnPaint )
    m_SlotSetOptions = m_pListBox.SigSetOptions().Connect( self, CListBox_Generic.OnSetOptions )
    m_SlotMouseDown = m_pListBox.SigMouseDown().Connect( self, CListBox_Generic.OnMouseDown )
    m_SlotMouseMove = m_pListBox.SigMouseMove().Connect( self, CListBox_Generic.OnMouseMove )
    m_SlotMouseLeave = m_pListBox.SigMouseLeave().Connect( self, CListBox_Generic.OnMouseLeave )
    m_SlotScrollChange = m_pListBox.m_pScrollBar.SigValueChanged().Connect( self, CListBox_Generic.OnScrollChange )
    m_SlotWheelMove = m_pListBox.SigMouseWheel().Connect( self, CListBox_Generic.OnWheelMove )
    m_SlotSliderMove = m_pListBox.m_pScrollBar.SigSliderMoved().Connect( self, CListBox_Generic.OnScrollChange )
    m_SlotMove = m_pListBox.SigMove().Connect( self, CListBox_Generic.OnMove )
    #m_SlotResize = m_pScrollBar->SigResize().Connect( this, &CListBox_Generic::OnResize );

    if m_bDynamicScrollBar:
        m_pListBox.m_pScrollBar.Show( False )
    else:
        m_pListBox.m_pScrollBar.Show( True )


def __del__(self):
    ClearAll()

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    if m_pFont:
        g_FontMgr.DeleteGuiFont( m_pFont )
        m_pFont = None

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetItemCount(self, arg1) -> "INT":
    return m_vecItems.size()

def GetAllItems(self, arg1) -> "list":
    return m_vecItems

def GetSelectedItems(self, arg1) -> "list":
    list retval
    list.iterator it

    for it in range(m_vecItems.begin(), m_vecItems.end()):
        if (*it).m_bSelected:
            retval.push_back( (*it) )

    return retval

def GetSelectedItemsText(self, arg1) -> "list":
    buf: "str" = None
    retval: "list" = None
    list.iterator it

    for it in range(m_vecItems.begin(), m_vecItems.end()):
        if (*it).m_bSelected:
            buf = (*it).m_pBuf.GetBuffer()
            retval.push_back( buf )

    return retval

def GetSelectedItemsIndex(self, arg1) -> "list":
    retval: "list" = None
    list.iterator it
    nIndex: "INT" = None

    while True:  # was: for(nIndex = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++it, ++nIndex)  TODO(snake): figure out what this loop does
        if (*it).m_bSelected:
            retval.push_back( nIndex )

    return retval

def GetSelectedItem(self, arg1) -> "CListBox_Item":
    retval = None
    list.iterator it

    for it in range(m_vecItems.begin(), m_vecItems.end()):
        if (*it).m_bSelected:
            retval = (*it)
            break

    return retval

def GetSelectedItemText(self, arg1) -> "str":
    retval: "str" = None
    list.iterator it

    for it in range(m_vecItems.begin(), m_vecItems.end()):
        if (*it).m_bSelected:
            retval = (*it).m_pBuf.GetBuffer()
            break

    return retval

def GetSelectedItemIndex(self, arg1) -> "INT":
    retval = -1
    list.iterator it
    nIndex: "INT" = None

    while True:  # was: for(nIndex = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++it, ++nIndex)  TODO(snake): figure out what this loop does
        if (*it).m_bSelected:
            retval = nIndex
            break

    return retval

def GetItem(self, nIndex) -> "CListBox_Item":
    retval = None

    if nIndex >= 0 and nIndex < GetItemCount():
        retval = m_vecItems[nIndex]

    return retval

def GetItemText(self, nIndex) -> "str":
    retval: "str" = None

    if nIndex >= 0 and nIndex < GetItemCount():
        retval = m_vecItems[nIndex].m_pBuf.GetBuffer()

    return retval

def IsSelected(self, nIndex) -> "bool":
    if nIndex >= 0 and nIndex < GetItemCount():
        return ( m_vecItems[nIndex].m_bSelected )

    return False

#///////////////////////////////////////////////////////////////////////////
# Operations:

def AddItem(self, szText, dwData) -> "INT":
    nLen = strlen( szText )
    pBuffer = NTL_NEW WCHAR[nLen+1]

    .MultiByteToWideChar( GetACP(), 0, szText, -1, pBuffer, nLen+1 )

    AddItem( pBuffer, dwData )

    NTL_ARRAY_DELETE( pBuffer )

    return m_vecItems.size() - 1

def AddItem(self, szText, dwData) -> "INT":
    strText = szText

    if strText.empty():
        return m_vecItems.size() - 1

    m_vecItems.push_back( NTL_NEW CListBox_Item( szText, m_pFont, dwData ) )

    ReviseItem()
    DrawItem()

    return m_vecItems.size() - 1

def InsertItem(self, szText, nIndex, dwData) -> "INT":
    nLen = strlen( szText )
    pBuffer = NTL_NEW WCHAR[nLen+1]

    .MultiByteToWideChar( GetACP(), 0, szText, -1, pBuffer, nLen+1 )

    InsertItem( pBuffer, nIndex, dwData )

    NTL_ARRAY_DELETE( pBuffer )

    return m_vecItems.size() - 1

def InsertItem(self, szText, nIndex, dwData) -> "INT":
    strText = szText

    if strText.empty():
        return m_vecItems.size() - 1

    if nIndex < 0 or nIndex >= m_vecItems.size():
        m_vecItems.push_back( NTL_NEW CListBox_Item( szText, m_pFont, dwData ) )
    else:
        list.iterator it
        i: "INT" = None
        while True:  # was: for(i = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++it, ++i)  TODO(snake): figure out what this loop does
            if i = nIndex:
                break
        m_vecItems.insert( it, NTL_NEW CListBox_Item( szText, m_pFont, dwData ) )

    ReviseItem()
    DrawItem()

    return m_vecItems.size() - 1

def ChangeItem(self, szText, nIndex, dwData) -> "VOID":
    nLen = strlen( szText )
    pBuffer = NTL_NEW WCHAR[nLen+1]

    .MultiByteToWideChar( GetACP(), 0, szText, -1, pBuffer, nLen+1 )

    ChangeItem( pBuffer, nIndex, dwData )

def ChangeItem(self, szText, nIndex, dwData) -> "VOID":
    if nIndex < 0 or nIndex >= GetItemCount():
        return

    m_vecItems[nIndex].m_pBuf.SetText( szText )
    m_vecItems[nIndex].m_dwData = dwData

    ReviseItem()
    DrawItem()

def RemoveItem(self, nIndex) -> "VOID":
    if nIndex < 0 or nIndex >= GetItemCount():
        return

    list.iterator it
    i = 0

    while True:  # was: for(it = m_vecItems.begin(); it != m_vecItems.end(); ++it, ++i)  TODO(snake): figure out what this loop does
        if i == nIndex:
            pItem = *it

            m_vecItems.erase(it)

            del pItem

            break

    if GetItemCount() - m_nOffsetRow < m_nVisibleRowCount:
        m_nOffsetRow = 0

    ReviseItem()
    DrawItem()

def RemoveSelectedItems(self, arg1) -> "VOID":
    vecIndexes = GetSelectedItemsIndex()
    itIndex: "list.iterator" = None
    list.iterator it
    i: "INT" = None

    while True:  # was: for(i = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++i, ++it)  TODO(snake): figure out what this loop does
        for itIndex in range(vecIndexes.begin(), vecIndexes.end()):
            if i == (*itIndex):
                NTL_DELETE( *it )
                m_vecItems.erase( it )
                vecIndexes.erase( itIndex )
                break

    if GetItemCount() - m_nOffsetRow < m_nVisibleRowCount:
        m_nOffsetRow = 0

    ReviseItem()
    DrawItem()

def SelectItem(self, nIndex, bSelect) -> "VOID":
    if nIndex < 0 or nIndex >= GetItemCount():
        return

    if not m_bMultiSelection:
        SelectAll( False )

    m_vecItems[nIndex].m_bSelected = bSelect

    if IsVisibleIndex( nIndex ):
        ReviseItem()
        DrawItem()
    else:
        # 현재 안보이는 인덱스를 선택했을 경우, 그 인덱스를 첫 인덱스로 하고 출력.
        if bSelect:
            SetTopItem( nIndex )

def SelectAll(self, bSelect) -> "VOID":
    if bSelect and not m_bMultiSelection:
        return

    list.iterator it
    i: "INT" = None

    while True:  # was: for(i = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++it, ++i)  TODO(snake): figure out what this loop does
        (*it).m_bSelected = bSelect


def InvertSelection(self, arg1) -> "VOID":
    if not m_bMultiSelection:
        return

    list.iterator it
    i: "INT" = None

    while True:  # was: for(i = 0, it = m_vecItems.begin() ; it != m_vecItems.end() ; ++it, ++i)  TODO(snake): figure out what this loop does
        (*it).m_bSelected = not ( (*it).m_bSelected )


def IsVisibleIndex(self, nIndex) -> "BOOL":
    if nIndex >= m_nOffsetRow and nIndex < m_nOffsetRow + m_nVisibleRowCount:
        return True

    return False

def SetMultiSelection(self, bEnable) -> "VOID":
    m_bMultiSelection = bEnable

def SetItemHeight(self, nHeight) -> "VOID":
    nMargin = 2 * m_nMarginY

    m_nRowHeight = nHeight

    m_nVisibleRowCount = ( m_pListBox.GetHeight() - nMargin ) / m_nRowHeight

def SetMaxVisibleItems(self, nCount) -> "VOID":
    m_nVisibleRowCount = nCount

    CalcRowHeight()

def SetTopItem(self, nIndex) -> "VOID":
    maximum_offset = GetItemCount() - m_nVisibleRowCount

    if nIndex < 0:
        nIndex = 0

    if maximum_offset < 0:
        maximum_offset = 0

    if nIndex >= maximum_offset:
        m_nOffsetRow = maximum_offset
    else:
        m_nOffsetRow = nIndex

    ReviseItem()
    DrawItem()

def SetSelectedMaskColor(self, uRed, uGreen, uBlue, uAlpha) -> "VOID":
    m_MaskSurface.m_SnapShot.uRed = uRed
    m_MaskSurface.m_SnapShot.uGreen = uGreen
    m_MaskSurface.m_SnapShot.uBlue = uBlue
    m_MaskSurface.m_SnapShot.uAlpha = uAlpha

def SetSelectedTextColor(self, color) -> "VOID":
    m_SelTextColor = color

def SetTextColor(self, color) -> "VOID":
    m_TextColor = color

def SetBkColor(self, color) -> "VOID":
    m_BkColor = color

def SetBkMode(self, nBkMode) -> "VOID":
    m_nBkMode = nBkMode

def Sort(self, bAscending) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # 占싱깍옙占쏙옙.

def ClearAll(self, arg1) -> "VOID":
    ClearItems()
    ClearDrawItems()
    ClearSelectionMasks()

    m_nOffsetRow = 0

    ReviseItem()
    DrawItem()

def ClearSelection(self, arg1) -> "VOID":
    SelectAll( False )
    ClearSelectionMasks()

def CreateFont(self, pFaceName, nHeight, nAttributes=0 */) -> "VOID":
    if m_pFont:
        g_FontMgr.DeleteGuiFont(m_pFont)
        m_pFont = None

    m_pFont = g_FontMgr.CreateGuiFont( pFaceName, nHeight, nAttributes )
    if m_pFont == None:
        return

    rcScreen = m_pListBox.GetScreenRect()

    if rcScreen.GetWidth() == 0 or rcScreen.GetHeight() == 0:
        return

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    # surface setting
    m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( rcScreen.GetWidth() + m_nEffectValue, rcScreen.GetHeight() + m_nEffectValue )
    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = 255
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    m_TextSurface.m_SnapShot.rtRect.left = rcScreen.left
    m_TextSurface.m_SnapShot.rtRect.right = rcScreen.left+m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rcScreen.top
    m_TextSurface.m_SnapShot.rtRect.bottom = rcScreen.top+m_TextSurface.m_pTexture.GetHeight()

def CreateFont(self, arg1) -> "VOID":
    CreateFont( m_strFont.data(), m_nFontH, m_nFontAttributes )

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = m_pListBox.GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

    m_listSurface.push_back( surface )

def AddMaskSurface(self, surface) -> "VOID":
    m_MaskSurface = surface

#///////////////////////////////////////////////////////////////////////////
# Implementation:

# Select items to be output (add, delete, etc.), select, add Ellipsis
def ReviseItem(self) -> "VOID":
    ClearDrawItems()

    if GetItemCount() == 0:
        return

    UpdateScrollbar()
    CalcRowWidth()

    list.iterator it = m_vecItems.begin()
    i: "INT" = None

    for i in range(0, m_nOffsetRow):
        it += 1

    while True:  # was: for(i = 0; i < m_nVisibleRowCount ; i++, it++)  TODO(snake): figure out what this loop does
        if it == m_vecItems.end():
            break

        InsertBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
        bEllipsis = False

        pItem = (*it)

        nTextLength = pItem.m_pBuf.GetTextSize()
        INT nPos, j

        for j in range(1, nTextLength + 1):
            pItem.m_pBuf.CPtoX( j, False, nPos )

            if nPos > m_nRowWidth:
                bEllipsis = True
                break

        if bEllipsis:
            CUniBuffer pEllipsisBuffer( 0 )
            pEllipsisBuffer.SetSizeCalcEnable()
            pEllipsisBuffer.SetFont( m_pFont )
            pEllipsisBuffer.SetText( STATICBOX_SYMBOL_STRING_ELLIPSIS )
            pEllipsis = pEllipsisBuffer.GetBuffer()

            nEllipsisWidth = 0
            pEllipsisBuffer.CPtoX( pEllipsisBuffer.GetTextSize(), False, nEllipsisWidth )

            if m_nRowWidth - nPos >= nEllipsisWidth:
                nTextLength = j
            else:
                nPrevChar = j
                nPrevCharPosX = 0

                while nPrevChar >= 0:
                    nPrevChar -= 1
                    pItem.m_pBuf.CPtoX( nPrevChar, False, nPrevCharPosX )

                    if m_nRowWidth - nPrevCharPosX > nEllipsisWidth:
                        break

                nTextLength = nPrevChar

            if nTextLength <= 0:
                memset( InsertBuffer, 0, len( WCHAR ) * wcslen( pEllipsis ) + 1 )
                memcpy( InsertBuffer, pEllipsis, len( WCHAR ) * wcslen( pEllipsis ) )
            else:
                memset( InsertBuffer, 0, len( WCHAR ) * ( nTextLength + 1 ) )
                memcpy( InsertBuffer, pItem.m_pBuf.GetBuffer(), len( WCHAR ) * nTextLength )
                wcscat( InsertBuffer, pEllipsis )

        else:
            nTextLength = j
            ZeroMemory(InsertBuffer, len(InsertBuffer))
            memcpy( InsertBuffer, pItem.m_pBuf.GetBuffer(), len( WCHAR ) * ( j - 1 ) )


        m_listDrawItems.push_back(CListBox_Item(InsertBuffer, m_pFont, pItem.m_dwData, pItem.m_bSelected))

# 하이라이트, 텍스트 출력관련.
def DrawItem(self, arg1) -> "VOID":
    ClearSelectionMasks()

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

    if m_vecItems.empty():
        return

    list.iterator it
    idx: "INT" = None

    while True:  # was: for(idx = 0, it = m_listDrawItems.begin() ; it != m_listDrawItems.end() ; ++it, ++idx)  TODO(snake): figure out what this loop does
        pItem = (*it)

        bkcolor: "COLORREF" = None
        if m_nBkMode == BK_OPAQUE:
            bkcolor = m_BkColor
        else:
            bkcolor = 0

        textColor = m_TextColor

        nPosX = GetStartX( pItem.m_pBuf)
        nPosY = GetStartY( idx )

        if nPosY >= 0:
            CRectangle rtBound, rect

            if pItem.m_bSelected:
                pRect = NTL_NEW CRectangle
                pRect.left = m_nMarginX
                pRect.right = pRect.left + m_nRowWidth
                pRect.top = m_nMarginY + ( m_nRowHeight * idx )
                pRect.bottom = pRect.top + m_nRowHeight
                m_listMaskRect.push_back( pRect )

                rect = m_pFont.TextOutW( pItem.m_pBuf.GetBuffer() )
            elif idx == m_nHighlightRow:
                rect = m_pFont.TextOutW(pItem.m_pBuf.GetBuffer())

                textColor = m_SelTextColor
            else:
                rect = m_pFont.TextOutW( pItem.m_pBuf.GetBuffer() )

            rtBound.SetRect( nPosX, nPosY, nPosX + rect.GetWidth(), nPosY + rect.GetHeight() )
            g_FontMgr.BitmapToTexture( m_TextSurface.m_pTexture, rtBound, textColor, m_nEffectMode, m_EffectColor, m_nEffectValue, m_nBkMode, m_BkColor )

def GetStartX(self, pBuffer) -> "INT":
    nXPos: "INT" = None
    nMarginX = m_nMarginX * 2
    rect = m_pListBox.GetClientRect()
    pBuffer.CPtoX( pBuffer.GetTextSize(), False, nXPos )

    nDelta = 0
    if m_pListBox.m_pScrollBar.IsVisible():
        nDelta = m_pListBox.m_pScrollBar.GetWidth()

    if ENABLE_COMPONENT_STYLE( m_dwWidthSortStyle, COMP_TEXT_LEFT):
        return m_nMarginX + m_nTextMarginX
    elif ENABLE_COMPONENT_STYLE( m_dwWidthSortStyle, COMP_TEXT_CENTER ):
        nValue = ( rect.GetWidth() - nDelta - nMarginX - nXPos ) / 2 + m_nMarginX
        if nValue > 0:
            return nValue
        else:
            return 0
    elif ENABLE_COMPONENT_STYLE( m_dwWidthSortStyle, COMP_TEXT_RIGHT ):
        nValue = ( rect.GetWidth() - nDelta - nXPos ) - m_nMarginX
        if nValue:
            return nValue
        else:
            return 0
    else:
        return m_nMarginX

def GetStartY(self, nIndex) -> "INT":
    nFontHeight = m_pFont.GetHeight()
    nSpace = ( m_nRowHeight - nFontHeight ) / 2

    if ENABLE_COMPONENT_STYLE( m_dwWidthSortStyle, COMP_TEXT_UP):
        return ( nIndex * m_nRowHeight ) + m_nMarginY
    elif ENABLE_COMPONENT_STYLE(m_dwWidthSortStyle,COMP_TEXT_DOWN):
        nValue = ( nIndex * m_nRowHeight ) + m_nMarginY + m_nRowHeight - nFontHeight

        if nValue > 0:
            return nValue
        else:
            return 0
    else:
        return ( nIndex * m_nRowHeight ) + m_nMarginY + nSpace

def CalcRowWidth(self, arg1) -> "VOID":
    rtListbox = m_pListBox.GetClientRect()

    m_nRowWidth = rtListbox.GetWidth() - 2 * m_nMarginX

    if m_pListBox.m_pScrollBar.IsVisible():
        rtScroll = m_pListBox.m_pScrollBar.GetClientRect()
        m_nRowWidth -= rtScroll.GetWidth()

def CalcRowHeight(self, arg1) -> "VOID":
    m_nRowHeight = ( m_pListBox.GetClientRect().GetHeight() - 2 * m_nMarginY ) / m_nVisibleRowCount

def MousePosToIndex(self, nYPos) -> "INT":
    nCount = GetItemCount()
    if nCount <= 0:
        return -1

    if nYPos < m_nMarginY or nYPos > m_pListBox.GetHeight() - m_nMarginY:
        return -1

    nIndex = ( ( nYPos - m_nMarginY + m_nOffsetRow * m_nRowHeight ) / m_nRowHeight )

    if nIndex >= nCount:
        return -1

    return nIndex

def UpdateScrollbar(self, arg1) -> "VOID":
    nItemCount = GetItemCount()

    if nItemCount > m_nVisibleRowCount:
        if m_bDynamicScrollBar and not m_pListBox.m_pScrollBar.IsVisible():
            m_pListBox.m_pScrollBar.Show( True )

        m_pListBox.m_pScrollBar.SetRange( 0, nItemCount - m_nVisibleRowCount )
        m_pListBox.m_pScrollBar.SetValue( m_nOffsetRow, False )
    else:
        if m_bDynamicScrollBar and m_pListBox.m_pScrollBar.IsVisible():
            m_pListBox.m_pScrollBar.Show( False )

        m_pListBox.m_pScrollBar.SetValue( 0, False )

def ClearItems(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_vecItems.begin(), m_vecItems.end()):
        NTL_DELETE( *it )

    m_vecItems.clear()

def ClearSelectionMasks(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_listMaskRect.begin(), m_listMaskRect.end()):
        NTL_DELETE( *it )

    m_listMaskRect.clear()

def ClearDrawItems(self, arg1) -> "VOID":
    list.iterator it

    for it in range(m_listDrawItems.begin(), m_listDrawItems.end()):
        NTL_DELETE(*it)

    m_listDrawItems.clear()

#///////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnPaint(self, arg1) -> "VOID":
    the: "list.iterator" = None
    for the in range(m_listSurface.begin(), m_listSurface.end()):
        g_GuiRenderer.RenderQueue( &(*the).m_SnapShot, (*the).m_pTexture, m_pListBox.GetRenderTop() )

    list.iterator it
    pRect: "CRectangle" = None
    rtScreen = m_pListBox.GetScreenRect()

    for it in range(m_listMaskRect.begin(), m_listMaskRect.end()):
        pRect = (*it)
        m_MaskSurface.m_SnapShot.rtRect.left = rtScreen.left + pRect.left
        m_MaskSurface.m_SnapShot.rtRect.top = rtScreen.top + pRect.top
        m_MaskSurface.m_SnapShot.rtRect.right = rtScreen.left + pRect.right
        m_MaskSurface.m_SnapShot.rtRect.bottom = rtScreen. top + pRect.bottom
        g_GuiRenderer.RenderQueue( m_MaskSurface.m_SnapShot, m_MaskSurface.m_pTexture, m_pListBox.GetRenderTop() )

    g_GuiRenderer.RenderQueue(m_TextSurface.m_SnapShot, m_TextSurface.m_pTexture, m_pListBox.GetRenderTop())

def OnSetOptions(self, options) -> "VOID":
    if options.Exists( "surface_file" ):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pListBox.GetSurfaceManager()
        if pSurfaceManager:
            nCount = options.Count( "surface" )
            for i in range(0, nCount):
                AddSurface( pSurfaceManager.GetSurface( file, options.GetValue( "surface", i ) ) )

            if options.Exists( "masksurface" ):
                AddMaskSurface( pSurfaceManager.GetSurface( file, options.GetValue( "masksurface" ) ) )

    if options.Exists("text_style"):
        nCount = options.Count( "text_style" )
        for i in range(0, nCount):
            style = options.GetValue( "text_style", i )

            if style == "left":
                m_dwWidthSortStyle |= COMP_TEXT_LEFT
            elif style == "center":
                m_dwWidthSortStyle |= COMP_TEXT_CENTER
            elif style == "right":
                m_dwWidthSortStyle |= COMP_TEXT_RIGHT
            elif style == "up":
                m_dwWidthSortStyle |= COMP_TEXT_UP
            elif style == "down":
                m_dwWidthSortStyle |= COMP_TEXT_DOWN
            elif style == "verticalcenter":
                m_dwWidthSortStyle |= COMP_TEXT_VERTICAL_CENTER

    if options.Exists("text_margin_x"):
        m_nTextMarginX = options.GetValueAsInt("text_margin_x")

    if options.Exists( "margin_x" ):
        m_nMarginX = options.GetValueAsInt( "margin_x" )

    if options.Exists( "margin_y" ):
        m_nMarginY = options.GetValueAsInt( "margin_y" )

    if options.Exists("scrollbar_margin_x"):
        m_nScrollbarMarginX = options.GetValueAsInt("scrollbar_margin_x")

    if options.Exists("font_name"):
        m_strFont = options.GetValue("font_name")

    if options.Exists("font_attribute"):
        nCount = options.Count("font_attribute")
        for i in range(0, nCount):
            m_nFontAttributes |= options.GetValueAsInt("font_attribute",i)

    if options.Exists("font_height"):
        m_nFontH = options.GetValueAsInt("font_height" )

    CreateFont()

    byRed = DEFAULT_MASK_COLOR_RED
    byGreen = DEFAULT_MASK_COLOR_GREEN
    byBlue = DEFAULT_MASK_COLOR_BLUE
    byAlpha = DEFAULT_MASK_COLOR_ALPHA

    if options.Exists("mask_color_red"):
        byRed = options.GetValueAsInt("mask_color_red")
    if options.Exists("mask_color_green"):
        byGreen = options.GetValueAsInt("mask_color_green")
    if options.Exists("mask_color_blue"):
        byBlue = options.GetValueAsInt("mask_color_blue")
    if options.Exists("mask_alpha"):
        byAlpha = options.GetValueAsInt("mask_alpha")

    SetSelectedMaskColor( byRed, byGreen, byBlue, byAlpha )

    byRed = DEFAULT_TEXTCOLOR_RED
    byGreen = DEFAULT_TEXTCOLOR_GREEN
    byBlue = DEFAULT_TEXTCOLOR_BLUE

    if options.Exists("text_color_red"):
        byRed = options.GetValueAsInt("text_color_red")
    if options.Exists("text_color_green"):
        byGreen = options.GetValueAsInt("text_color_green")
    if options.Exists("text_color_blue"):
        byBlue = options.GetValueAsInt("text_color_blue")

    m_TextColor = RGB( byRed, byGreen, byBlue )

    byRed = DEFAULT_TEXTCOLOR_RED
    byGreen = DEFAULT_TEXTCOLOR_GREEN
    byBlue = DEFAULT_TEXTCOLOR_BLUE

    if options.Exists("text_selcolor_red"):
        byRed = options.GetValueAsInt("text_selcolor_red")
    if options.Exists("text_selcolor_green"):
        byGreen = options.GetValueAsInt("text_selcolor_green")
    if options.Exists("text_selcolor_blue"):
        byBlue = options.GetValueAsInt("text_selcolor_blue")

    m_SelTextColor = RGB(byRed,byGreen,byBlue)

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
            m_nEffectMode = TE_SHADOW
            m_nEffectValue = DEFAULT_SHADOW_EFFECT_VALUE
        elif effectmode == "outline":
            m_nEffectMode = TE_OUTLINE
            m_nEffectValue = DEFAULT_OUTLINE_EFFECT_VALUE
    if options.Exists( "text_effect_value" ):
        m_nEffectValue = options.GetValueAsInt( "text_effect_value" )

    m_EffectColor = RGB( byRed,byGreen,byBlue )

    if options.Exists( "visiblecount" ):
        m_nVisibleRowCount = options.GetValueAsInt( "visiblecount" )
    else:
        m_nVisibleRowCount = LISTBOX_DEFAULT_VISIBLEITEM

    if options.Exists( "scrollbar_dynamicshow" ):
        m_bDynamicScrollBar = options.GetValueAsBool( "scrollbar_dynamicshow" )

        if m_bDynamicScrollBar:
            m_pListBox.m_pScrollBar.Show( False )
        else:
            m_pListBox.m_pScrollBar.Show( True )

    CalcRowHeight()

def OnMouseDown(self, key) -> "VOID":
    if key.m_nID != UD_LEFT_BUTTON:
        return

    nIndex = MousePosToIndex( key.m_fY )

    if nIndex < 0:
        return

    bChanged = False
    if not IsSelected( nIndex ):
        bChanged = True

    if m_bMultiSelection:
        SelectItem( nIndex, not m_vecItems[nIndex].m_bSelected )
    else:
        SelectItem( nIndex, True )

    m_SigSelected( nIndex )

    if bChanged:
        m_SigSelectionChanged()

def OnMouseMove(self, nkey, xPos, yPos) -> "VOID":
    nIndex = MousePosToIndex( yPos )
    nVisibleIndex = nIndex - m_nOffsetRow

    if nIndex < 0:
        if not m_pListBox.GetToolTip().empty():
            m_pListBox.DeleteToolTip()

        return

    if nVisibleIndex == m_nHighlightRow:
        return

    m_nHighlightRow = nVisibleIndex
    m_SigHighlighted( nIndex )

    pItem = m_vecItems[nIndex]
    nTextLength = pItem.m_pBuf.GetTextSize()
    nTextWidth: "INT" = None
    pItem.m_pBuf.CPtoX( nTextLength, False, nTextWidth )
    if nTextWidth > m_nRowWidth:
        m_pListBox.SetToolTip( str( pItem.m_pBuf.GetBuffer() ) )
        m_pListBox.ShowToolTip( True )
    else:
        m_pListBox.DeleteToolTip()

    DrawItem()

def OnMouseLeave(self, pComponent) -> "VOID":
    m_nHighlightRow = -1

    DrawItem()

def OnScrollChange(self, nNewOffset) -> "VOID":
    SetTopItem( nNewOffset )

def OnWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    nValue = m_pListBox.m_pScrollBar.GetValue()
    nMaxValue = m_pListBox.m_pScrollBar.GetMaxValue()
    nDelta = nValue - sDelta / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    m_pListBox.m_pScrollBar.SetValue( nDelta )

def OnMove(self, nOldX, nOldY) -> "VOID":
    CRectangle rtScreen,rtSnap
    pSurface: "CSurface" = None
    the: "list.iterator" = None

    rtScreen = m_pListBox.GetScreenRect()

    for the in range(m_listSurface.begin(), m_listSurface.end()):
        pSurface = &(*the)

        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    if not m_pListBox or not m_TextSurface.m_pTexture or not m_pFont:
        return

    m_TextSurface.m_SnapShot.rtRect.left = rtScreen.left
    m_TextSurface.m_SnapShot.rtRect.right = rtScreen.left+m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rtScreen.top
    m_TextSurface.m_SnapShot.rtRect.bottom = rtScreen.top+m_TextSurface.m_pTexture.GetHeight()

def OnResize(self, nOldWidth, nOldHeight) -> "VOID":
    DrawItem()

    rect = m_pListBox.GetScreenRect()
    it: "list.iterator" = None

    # ListBox의 배경은 늘어난다.
    for it in range(m_listSurface.begin(), m_listSurface.end()):
        (*it).m_SnapShot.rtRect.left = rect.left
        (*it).m_SnapShot.rtRect.top = rect.top
        (*it).m_SnapShot.rtRect.right = rect.right
        (*it).m_SnapShot.rtRect.bottom = rect.bottom

END_GUI
