# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_outputbox_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_outputbox_generic.cpp` (1019 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_outputbox_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#
# \brief Construction
# \param pSelf				(COutputBox*) 인터페이스로 사용될 COutputBox의 객체
# \param nMaxLine			(INT) 현재의 컴포넌트가 저장하는 최대 줄 수
# \param nMarginX			(INT) 컴포넌트내에서 시작 X 좌표
# \param nMarginY			(INT) 컴포넌트내에서 시작 Y 좌표
# \param bDynamicScrollBar	(bool) 스크롤바가 동적으로 작동하는지 여부
# \param bScrollBarLeft		(bool) 스크롤바의 좌/우 여부
# \param dwStyle			(DWORD)
def __init__(self, pSelf, nMaxLine, nMarginX, nMarginY, bDynamicScrollBar, bScrollBarLeft, dwStyle):
    super().__init__()  # was a C++ initializer list: m_pOutputBox( pSelf ), m_nMaxLine( nMaxLine ), m_nMarginX( nMarginX ), m_nMarginY( nMarginY ),
    m_bDynamicScrollBar( bDynamicScrollBar ), m_bScrollbarLeftLine( bScrollBarLeft ), m_dwStyle( dwStyle )
    m_pFont = None
    m_nScrollLine = 0
    m_nRowLimit = 0
    m_nFontH = DEFAULT_FONT_SIZE
    m_strFont = DEFAULT_FONT
    m_dwTextColor = DEFAULT_TEXTCOLOR
    m_dwBkColor = DEFAULT_BKCOLOR
    m_nBkMode = DEFAULT_BKMODE
    m_dwTextEffectColor = DEFAULT_TEXTEFFECTCOLOR
    m_nTextEffectMode = DEFAULT_TEXTEFFECTMODE
    m_nTextEffectValue = 0
    m_nInterval = 0
    m_nDrawItemNum = 0
    m_itDrawItem = m_listDrawItem.begin()
    m_bNeedDrawItem = False
    m_nScrollBarWidth = OUTPUTBOX_SCROLLBAR_SIZE  # Scrollbar Width
    m_nScrollBarMarginTop = 0  # Scrollbar MarginTop
    m_nScrollBarMarginBottom = 0  # Scrollbar MarginBottom
    m_nDrawOffset = 0

    pScrollBar = m_pOutputBox.m_pSBVer

    m_SlotSetOptions = m_pOutputBox.SigSetOptions().Connect( self, COutputBox_Generic.OnSetOptions )
    m_SlotScrollChange = pScrollBar.SigValueChanged().Connect( self, COutputBox_Generic.OnScrollChange )
    m_SlotScrollMove = pScrollBar.SigSliderMoved().Connect( self, COutputBox_Generic.OnScrollChange )
    m_SlotMove = m_pOutputBox.SigMove().Connect( self, COutputBox_Generic.OnMove )
    m_SlotPaint = m_pOutputBox.SigPaint().Connect( self, COutputBox_Generic.OnPaint )
    m_SlotResize = m_pOutputBox.SigResize().Connect( self, COutputBox_Generic.OnResize )

#
# \brief Destruction
def __del__(self):
    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    if m_pFont:
        g_FontMgr.DeleteGuiFont( m_pFont )
        m_pFont = None

    list.iterator it
    for it in range(m_listDrawItem.begin(), m_listDrawItem.end()):
        NTL_DELETE( *it )
    m_listDrawItem.clear()
    m_itDrawItem = m_listDrawItem.begin()
    m_nDrawItemNum = 0

    for it in range(m_listCrudeItem.begin(), m_listCrudeItem.end()):
        NTL_DELETE( *it )
    m_listCrudeItem.clear()

    for it in range(m_listOriginalItem.begin(), m_listOriginalItem.end()):
        NTL_DELETE( *it )
    m_listOriginalItem.clear()

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

    m_nScrollLine = 0

#
# \brief 가지고 있는 아이템들을 모두 초기화한다.
def Clear(self, arg1) -> "VOID":
    list.iterator it
    for it in range(m_listDrawItem.begin(), m_listDrawItem.end()):
        pOutputBox = (*it)
        NTL_DELETE( pOutputBox )
    m_listDrawItem.clear()

    if m_pFont:
        for i in range(0, m_nMaxLine):
            pItem = NTL_NEW COutputBox_Item(m_pFont)
            m_listDrawItem.push_back( pItem )

    m_itDrawItem = m_listDrawItem.begin()
    m_nDrawItemNum = 0

    for it in range(m_listCrudeItem.begin(), m_listCrudeItem.end()):
        pOutputBox = (*it)
        NTL_DELETE( pOutputBox )
    m_listCrudeItem.clear()

    for it in range(m_listOriginalItem.begin(), m_listOriginalItem.end()):
        pOutputBox = (*it)
        NTL_DELETE( pOutputBox )
    m_listOriginalItem.clear()

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

    m_nScrollLine = 0

#
# \brief 현재의 컴포넌트에서 사용할 폰트를 생성한다.
# \param pFaceName		(CHAR*) 폰트의 이름
# \param nHeight		(INT) 폰트의 크기
# \param nAttributes	(INT) 폰트의 속성
def CreateFont(self, pFaceName, nHeight, nAttributes=0*/) -> "VOID":
    rect = m_pOutputBox.GetScreenRect()
    if rect.GetWidth() == 0 or rect.GetHeight() == 0:
        return

    if m_pFont:
        g_FontMgr.DeleteGuiFont( m_pFont )
        m_pFont = None

    if m_TextSurface.m_pTexture:
        g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
        m_TextSurface.m_pTexture = None

    m_pFont = g_FontMgr.CreateGuiFont( pFaceName, nHeight, 0 )
    if m_pFont == None:
        return

    list.iterator it = m_listDrawItem.begin()
    while it != m_listDrawItem.end():
        NTL_DELETE( *it )
        m_listDrawItem.erase( it )
        it = m_listDrawItem.begin()

    for i in range(0, m_nMaxLine):
        pItem = NTL_NEW COutputBox_Item(m_pFont)
        m_listDrawItem.push_back( pItem )
    m_itDrawItem = m_listDrawItem.begin()
    m_nDrawItemNum = 0

    VisibleLineCount()

    # 7 is Magical number to print period.
    m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( rect.GetWidth() + 7 + m_nTextEffectValue, rect.GetHeight() + m_nTextEffectValue )
    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = 255
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    m_TextSurface.m_SnapShot.rtRect.left = rect.left
    m_TextSurface.m_SnapShot.rtRect.right = rect.left+m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rect.top
    m_TextSurface.m_SnapShot.rtRect.bottom = rect.top+m_TextSurface.m_pTexture.GetHeight()

#
# \brief 현재의 컴포넌트에서 사용할 폰트를 생성한다. ( DEFAULT )
def CreateFont(self, arg1) -> "VOID":
    CreateFont( m_strFont.data(), m_nFontH, m_nFontAttribute )

#
# \brief 컴포넌트에서 문자열을 추가한다.
# \param text			(const CHAR*)	문자열
# \param dwTextColor	(DWORD) 문자의 색깔
# \param nEffectMode	(INT) 문자의 효과
# \param dwEffectColor	(DWORD) 효과의 색깔
# \param nEffectValue	(INT) 효과의 수치
def AddText(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID":
    nLen = strlen( text )
    pBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    .MultiByteToWideChar( GetACP(), 0, text, -1, pBuffer, nLen + 1 )

    AddText( pBuffer, dwTextColor, nEffectMode, dwEffectColor, nEffectValue )

def AddText(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID":
    AddOriginalItem( text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue )

#
# \brief 컴포넌트에 출력할 Surface를 지정한다.
# \param surface	(CSurface) 출력할 서페이스
def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = m_pOutputBox.GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

    m_stlSurface.push_back( surface )

#
# \brief 현재 보여지는 스트링의 한 줄 이전을 보여준다.
def PrevLine(self, arg1) -> "VOID":
    if m_nDrawItemNum > m_nRowLimit:
        if m_nScrollLine -= 1 < 0:
            m_nScrollLine = 0

        # ScrollBar 조절.
        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar = m_pOutputBox.GetVerticalScrollBar()
            pScrollBar.SetValue( m_nScrollLine )

        m_bNeedDrawItem = True

#
# \brief 현재 보여지는 스트링의 다음 줄을 보여준다.
def NextLine(self, arg1) -> "VOID":
    if m_nDrawItemNum > m_nRowLimit:
        if m_nScrollLine += 1 > m_nDrawItemNum - m_nRowLimit:
            m_nScrollLine = m_nDrawItemNum - m_nRowLimit

        # ScrollBar 조절.
        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar = m_pOutputBox.GetVerticalScrollBar()
            pScrollBar.SetValue( m_nScrollLine )

        m_bNeedDrawItem = True

#
# \brief 컴포넌트가 가지고 있는 가장 첫 줄로 간다.
def FirstLine(self, arg1) -> "VOID":
    if m_nDrawItemNum > m_nRowLimit:
        m_nScrollLine = 0

        # ScrollBar 조절.
        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar = m_pOutputBox.GetVerticalScrollBar()
            pScrollBar.SetValue( m_nScrollLine )

        m_bNeedDrawItem = True

#
# \brief 컴포넌트가 출력하고 있는 가장 마지막 줄로 간다.
def LastLine(self, arg1) -> "VOID":
    if m_listDrawItem.size() > m_nRowLimit:
        m_nScrollLine = m_nDrawItemNum - m_nRowLimit

        # ScrollBar 조절.
        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar = m_pOutputBox.GetVerticalScrollBar()
            pScrollBar.SetValue( m_nScrollLine )

        m_bNeedDrawItem = True

def SetLine(self, nLine) -> None:
    if m_nDrawItemNum > nLine:
        m_nScrollLine = nLine

        # ScrollBar 조절.
        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar = m_pOutputBox.GetVerticalScrollBar()
            pScrollBar.SetValue(m_nScrollLine, False)

        m_bNeedDrawItem = True

def SetScrollBarLeft(self, bScrollBarLeft) -> "VOID":
    m_bScrollbarLeftLine = bScrollBarLeft

    VisibleLineCount()

    if m_pOutputBox == None:
        return

    rect = m_pOutputBox.GetScreenRect()
    m_pOutputBox.ResizeScrollBar()

    nWidth = rect.GetWidth() - 2 * m_nMarginX + 7
    nHeight = rect.GetHeight() - 2 * m_nMarginY

    if nWidth < 0:
        nWidth = 1

    if nHeight < 0:
        nHeight = 1

    if m_TextSurface.m_pTexture:
        if m_TextSurface.m_pTexture.GetWidth() < rect.GetWidth() or m_TextSurface.m_pTexture.GetHeight() < rect.GetHeight() or m_TextSurface.m_pTexture.GetWidth()/2 > rect.GetWidth() or m_TextSurface.m_pTexture.GetHeight()/2 > rect.GetHeight():
            g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
            m_TextSurface.m_pTexture = None

    if m_TextSurface.m_pTexture == None:
        m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( rect.GetWidth(), rect.GetHeight() )

        # 새로운 텍스쳐개 생성되었다면 다시 그려줘야 할 필요가 있다.
        m_bNeedDrawItem = True

    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = 255
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    m_TextSurface.m_SnapShot.rtRect.left = rect.left/* + m_nMarginX*/
    m_TextSurface.m_SnapShot.rtRect.right = rect.left + m_TextSurface.m_pTexture.GetWidth()/* + m_nMarginX*/
    m_TextSurface.m_SnapShot.rtRect.top = rect.top/* + m_nMarginY*/
    m_TextSurface.m_SnapShot.rtRect.bottom = rect.top + m_TextSurface.m_pTexture.GetHeight()/* + m_nMarginY*/

    list.iterator itDraw = m_listDrawItem.begin()
    while True:  # was: for(; itDraw != m_listDrawItem.end(); ++itDraw)  TODO(snake): figure out what this loop does
        (*itDraw).Clear()

    m_nDrawItemNum = 0
    m_itDrawItem = m_listDrawItem.begin()

    pScrollBar = m_pOutputBox.GetVerticalScrollBar()
    m_nScrollLine = 0
    pScrollBar.SetValue( 0 )

    # Crude Item에 이미 아이템들이 들어가 있다면 resize가 StringDetect() 가
    # 일어나기 전에 2번 이상 출력되었다는 것.
    if m_listCrudeItem.empty():
        list.iterator it = m_listOriginalItem.begin()
        while True:  # was: for(; it != m_listOriginalItem.end(); ++it)  TODO(snake): figure out what this loop does
            AddCrudeItem( (*it) )

#///////////////////////////////////////////////////////////////////////////
# Implementation

#
# \brief 가지고 있는 원래의 문자열을 가지고 현재의 컴포넌트 사이즈에 맞춰서 줄 바꿈 가공을 하고 렌더링될 자료구조에 넣어준다.
def StringDetect(self, arg1) -> "VOID":
    if m_pOutputBox == None or m_pFont == None:
        return

    pScrollBar = m_pOutputBox.GetVerticalScrollBar()
    rect = m_pOutputBox.GetClientRect()
    rtScroll = pScrollBar.GetClientRect()

    if not m_listCrudeItem.empty():
        list.iterator it = m_listCrudeItem.begin()
        while it != m_listCrudeItem.end():
            AddDrawItem( (*it) )

            pItem = (*it)

            NTL_DELETE( pItem )

            m_listCrudeItem.erase( it )
            it = m_listCrudeItem.begin()


    # Need DrawItem은 Scroll의 변화로 인한 Texture를 다시 그려야 하기 때문에 Scrollbar를 조정하지 않는다.
    if m_bNeedDrawItem:
        return

    #if( m_nDrawItemNum > m_nRowLimit )
    #{
    #	gui::CScrollBar *pScrollBar = m_pOutputBox->GetVerticalScrollBar();
    #	m_nScrollLine = m_nDrawItemNum - m_nRowLimit;

    #	if( m_dwStyle & COMP_VER_SCROLL )
    #	{
    #		pScrollBar->SetRange( 0, m_nScrollLine );
    #		pScrollBar->SetValue( m_nScrollLine, FALSE );
    #		if( m_bDynamicScrollBar )
    #			pScrollBar->Show( true );
    #	}
    #}
    #else
    #{
    #	if( ( m_dwStyle & COMP_VER_SCROLL ) )
    #	{
    #		if( m_bDynamicScrollBar )
    #			pScrollBar->Show( false );
    #		else
    #		{
    #			pScrollBar->SetRange( 0, 0 );
    #			pScrollBar->SetValue( 0, FALSE );
    #		}
    #	}
    #}

#
# \brief 원래의 문자열을 저장한다.
def AddOriginalItem(self, text, dwTextColor, nEffectMode, dwEffectColor, nEffectValue) -> "VOID":
    pItem = NTL_NEW COutputBox_Item( text, dwTextColor, dwEffectColor, nEffectMode, nEffectValue, m_pFont, True )
    if m_listOriginalItem.size() >= m_nMaxLine:
        list.iterator it = m_listOriginalItem.begin()

        NTL_DELETE( *it )

        m_listOriginalItem.erase( it )
        it = m_listOriginalItem.begin()

    m_listOriginalItem.push_back( pItem )
    AddCrudeItem( pItem )

#
# \brief 줄바꿈 전의 그려질 문자열을 추가한다.
def AddCrudeItem(self, pItem) -> "VOID":
    pCrudeItem = NTL_NEW COutputBox_Item( (*pItem) )
    m_listCrudeItem.push_back( pCrudeItem )

#
# \brief 그려질 문자열을 추가한다.
def AddDrawItem(self, pItem) -> "VOID":
    if m_pOutputBox == None or m_pFont == None or pItem == None:
        return

    pScrollBar = m_pOutputBox.GetVerticalScrollBar()
    rect = m_pOutputBox.GetClientRect()
    rtScroll = pScrollBar.GetClientRect()

    nLimitW = rect.GetWidth() - m_nMarginX
    if not m_bScrollbarLeftLine:
        nLimitW -= rtScroll.GetWidth()

    nTextSize = pItem.m_pBuffer.GetTextSize()
    nXPos = 0, nNextXPos = 0, nPrevXPos = 0, nStartX = 0, nAllocSize = 0
    i = 0

    InsertBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]

    for i in range(0, nTextSize):
        bLineFeed = False

        nXPos = pItem.m_pBuffer.GetItemSizeByFirst( i )
        nNextXPos = pItem.m_pBuffer.GetItemSizeByFirst( i+1 )

        wCurrentChar = STATICBOX_NULL_STRING
        wNextChar = STATICBOX_NULL_STRING

        # 현재 글자가 '\\' 이고 다음 글자가 'n' 일 경우 현재 문자를 개행 문자로 처리한다. ( bLineFeed = TRUE )
        if i < nTextSize - 1:
            wCurrentChar = (*pItem.m_pBuffer)[i]
            wNextChar = (*pItem.m_pBuffer)[i+1]

            if wCurrentChar == L'\\' and wNextChar == L'n':
                bLineFeed = True

        # 다음 X 위치와 이전 X 위치가 제한 LimitW 를 넘어가거나 bLineFeed(줄넘김) flag가 true 일 경우 Queue에 아이템을
        # 넣는다.
        if nNextXPos - nPrevXPos > nLimitW or bLineFeed:
            # if( (INT)m_listDrawItem.size() >= m_nMaxLine )
            # PopItem();
            if m_itDrawItem == m_listDrawItem.end():
                PopItem()

            if not bLineFeed:
                if wCurrentChar == STATICBOX_SYMBOL_CHARACTER_PERIOD:
                    i += 1

            nAllocSize = i - nStartX
            memset( InsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
            memcpy( InsertBuffer, pItem.m_pBuffer.GetBuffer() + nStartX, len( WCHAR ) * nAllocSize )

            (*m_itDrawItem).SetOutputBox_Item( InsertBuffer, pItem.m_pBuffer.GetSizeBuffer() + nStartX, pItem.m_pBuffer.GetCPtoXSizeBuffer() + nStartX, pItem.m_textcolor, pItem.m_effectcolor, pItem.m_nEffectMode, pItem.m_nEffectValue, m_pFont )
            m_itDrawItem += 1

            if m_nDrawItemNum < m_nMaxLine:
                m_nDrawItemNum += 1

            # 줄넘길 일 경우
            if bLineFeed:
                nNextPos = i + 2  # 개행 글자를 건너뛴 위치만큼 다음 위치를 잡아주고
                nStartX = nNextPos
                if nNextPos < nTextSize:
                    nPrevXPos = pItem.m_pBuffer.GetItemSizeByFirst( nNextPos )
                i += 1  # 필요없는 루프를 줄임.
            else:
                nStartX = i
                nPrevXPos = nXPos

    if nStartX < i:
        if m_itDrawItem == m_listDrawItem.end():
            PopItem()

        nAllocSize = i - nStartX
        memset( InsertBuffer, 0, len( WCHAR ) * ( nAllocSize + 1 ) )
        memcpy( InsertBuffer, pItem.m_pBuffer.GetBuffer() + nStartX, len( WCHAR ) * nAllocSize )
        # COutputBox_Item* pDrawItem = NTL_NEW COutputBox_Item( InsertBuffer, pItem->m_textcolor,
        # pItem->m_effectcolor, pItem->m_nEffectMode, pItem->m_nEffectValue, m_pFont );
        # m_listDrawItem.push_back( pDrawItem );

        (*m_itDrawItem).SetOutputBox_Item( InsertBuffer, pItem.m_pBuffer.GetSizeBuffer() + nStartX, pItem.m_pBuffer.GetCPtoXSizeBuffer() + nStartX, pItem.m_textcolor, pItem.m_effectcolor, pItem.m_nEffectMode, pItem.m_nEffectValue, m_pFont )
        m_itDrawItem += 1

        if m_nDrawItemNum < m_nMaxLine:
            m_nDrawItemNum += 1

    if m_nDrawItemNum > m_nRowLimit:
        pScrollBar = m_pOutputBox.GetVerticalScrollBar()
        m_nScrollLine = m_nDrawItemNum - m_nRowLimit

        if m_dwStyle & COMP_VER_SCROLL:
            pScrollBar.SetRange( 0, m_nScrollLine )
            pScrollBar.SetValue( m_nScrollLine, False )
            if m_bDynamicScrollBar:
                pScrollBar.Show( True )
    else:
        if ( m_dwStyle & COMP_VER_SCROLL ):
            if m_bDynamicScrollBar:
                pScrollBar.Show( False )
            else:
                pScrollBar.SetRange( 0, 0 )
                pScrollBar.SetValue( 0, False )

#
# \brief 현재의 컴포넌트 사이즈에서 보여질 수 있는 아이템의 갯수를 센다.
def VisibleLineCount(self, arg1) -> "VOID":
    if m_pFont == None or m_pOutputBox == None:
        return

    nTextHeight = m_pFont.GetHeight()
    rect = m_pOutputBox.GetScreenRect()

    m_nRowLimit = 0
    nCurr = m_nMarginY * 2
    while 1:
        if nCurr + nTextHeight > rect.GetHeight():
            break
        m_nRowLimit += 1
        nCurr += ( m_nInterval + nTextHeight )

def PopItem(self, arg1) -> "VOID":
    list.iterator it
    it = m_listDrawItem.begin()
    if it != m_listDrawItem.end():
        m_listDrawItem.push_back( (*it) )
        m_listDrawItem.erase( it )
        m_itDrawItem = m_listDrawItem.end()
        m_itDrawItem -= 1
        return

def DrawItem(self, arg1) -> "VOID":
    if m_listDrawItem.size() == 0:
        return

    if m_TextSurface.m_pTexture:
        m_TextSurface.m_pTexture.FillClear()

    i = 0
    nStartX = m_nMarginX
    nStartY = m_nMarginY
    nTextHeight = m_pFont.GetHeight()

    list.iterator it = m_listDrawItem.begin()
    for i in range(0, m_nScrollLine):
        it += 1

    for i in range(0, m_nRowLimit):
        if it == m_listDrawItem.end():
            break

        pItem = (*it)

        rect = m_pFont.TextOutW( pItem.m_pBuffer.GetBuffer() )

        rtBound: "CRectangle" = None
        rtBound.SetRect( nStartX, nStartY, nStartX + rect.GetWidth(), nStartY + rect.GetHeight() )
        g_FontMgr.BitmapToTexture( m_TextSurface.m_pTexture, rtBound, pItem.m_textcolor, pItem.m_nEffectMode, pItem.m_effectcolor, m_nTextEffectValue, m_nBkMode, m_dwBkColor )

        nStartY += ( nTextHeight + m_nInterval )
        it += 1

#///////////////////////////////////////////////////////////////////////////
# callback function

def OnSetOptions(self, options) -> "VOID":
    if options.Exists( "maxline" ):
        m_nMaxLine = options.GetValueAsInt( "maxline" )
        m_pOutputBox.SetMaxLine( m_nMaxLine )

    if options.Exists( "margin_x" ):
        m_nMarginX = options.GetValueAsInt( "margin_x" )
    if options.Exists( "margin_y" ):
        m_nMarginY = options.GetValueAsInt( "margin_y" )
    if options.Exists( "interval" ):
        m_nInterval = options.GetValueAsInt( "interval" )
    if options.Exists( "vertical_scroll" ):
        if options.GetValueAsBool( "vertical_scroll" ):
            m_dwStyle |= COMP_VER_SCROLL
    if options.Exists( "scrollbar_leftline" ):
        m_bScrollbarLeftLine = options.GetValueAsBool( "scrollbar_leftline" )
    if options.Exists( "scrollbar_dynamicshow" ):
        m_bDynamicScrollBar = options.GetValueAsBool( "scrollbar_dynamicshow" )


    if options.Exists( "font_name" ):
        m_strFont = options.GetValue( "font_name" )

    if options.Exists( "font_height" ):
        m_nFontH = options.GetValueAsInt( "font_height" )

    if options.Exists( "font_attribute" ):
        nCount = options.Count( "font_attribute" )
        for i in range(0, nCount):
            m_nFontAttribute |= options.GetValueAsInt( "font_attribute",i )

    # font create
    CreateFont()

    # text attribute
    byRed = DEFAULT_TEXTCOLOR_RED
    byGreen = DEFAULT_TEXTCOLOR_GREEN
    byBlue = DEFAULT_TEXTCOLOR_BLUE

    if options.Exists( "text_color_red" ):
        byRed = options.GetValueAsInt( "text_color_red" )
    if options.Exists( "text_color_green" ):
        byGreen = options.GetValueAsInt( "text_color_green" )
    if options.Exists( "text_color_blue" ):
        byBlue = options.GetValueAsInt( "text_color_blue" )

    m_dwTextColor = RGB( byRed,byGreen,byBlue )

    byRed = DEFAULT_BKCOLOR_RED
    byGreen = DEFAULT_BKCOLOR_GREEN
    byBlue = DEFAULT_BKCOLOR_BLUE

    if options.Exists( "text_bkcolor_red" ):
        byRed = options.GetValueAsInt( "text_bkcolor_red" )
    if options.Exists( "text_bkcolor_green" ):
        byGreen = options.GetValueAsInt( "text_bkcolor_green" )
    if options.Exists( "text_bkcolor_blue" ):
        byBlue = options.GetValueAsInt( "text_bkcolor_blue" )

    m_dwBkColor = RGB( byRed,byGreen,byBlue )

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
            m_nTextEffectMode = TE_SHADOW
            m_nTextEffectValue = DEFAULT_SHADOW_EFFECT_VALUE
        elif effectmode == "outline":
            m_nTextEffectMode = TE_OUTLINE
            m_nTextEffectValue = DEFAULT_OUTLINE_EFFECT_VALUE
    if options.Exists( "text_effect_value" ):
        m_nTextEffectValue = options.GetValueAsInt( "text_effect_value" )

    m_dwTextEffectColor = RGB( byRed,byGreen,byBlue )

    # text
    if options.Exists( "text" ):
        nTextCount = options.Count( "text" )
        for i in range(0, nTextCount):
            AddText( options.GetValue( "text", i ).c_str(), m_dwTextColor, m_nTextEffectMode, m_dwTextEffectColor, m_nTextEffectValue )

    # surface
    if options.Exists( "surface_file" ):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pOutputBox.GetSurfaceManager()

        if pSurfaceManager:
            if options.Exists( "surface" ):
                nCount = options.Count( "surface" )
                for i in range(0, nCount):
                    AddSurface( pSurfaceManager.GetSurface( file,options.GetValue( "surface",i ) ) )

    Clear()

def OnScrollChange(self, nValue) -> "VOID":
    pScrollBar = m_pOutputBox.GetVerticalScrollBar()

    nMax = pScrollBar.GetMaxValue()
    nSize = m_nDrawItemNum
    nScrollLine = m_nDrawItemNum-m_nRowLimit-( nMax-nValue )
    if nScrollLine == m_nScrollLine:
        return

    m_nScrollLine = nScrollLine

    m_bNeedDrawItem = True

def OnMove(self, nOldX, nOldY) -> "VOID":
    if m_pOutputBox == None:
        return

    CRectangle rtScreen,rtSnap

    pSurface: "CSurface" = None
    the: "list.iterator" = None

    for the in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*the)
        rtScreen = m_pOutputBox.GetScreenRect()
        rtSnap = pSurface.m_Original.rtRect

        pSurface.m_SnapShot.rtRect.left = rtScreen.left+rtSnap.left
        pSurface.m_SnapShot.rtRect.top = rtScreen.top+rtSnap.top
        pSurface.m_SnapShot.rtRect.right = pSurface.m_SnapShot.rtRect.left+rtSnap.GetWidth()
        pSurface.m_SnapShot.rtRect.bottom = pSurface.m_SnapShot.rtRect.top+rtSnap.GetHeight()

    if m_TextSurface.m_pTexture == None:
        return
    if m_pFont == None:
        return

    rect = m_pOutputBox.GetScreenRect()

    m_TextSurface.m_SnapShot.rtRect.left = rect.left
    m_TextSurface.m_SnapShot.rtRect.right = rect.left+m_TextSurface.m_pTexture.GetWidth()
    m_TextSurface.m_SnapShot.rtRect.top = rect.top
    m_TextSurface.m_SnapShot.rtRect.bottom = rect.top+m_TextSurface.m_pTexture.GetHeight()

def OnPaint(self, arg1) -> "VOID":
    # Item Update
    if not m_listCrudeItem.empty() or m_bNeedDrawItem:
        StringDetect()

        DrawItem()

        m_bNeedDrawItem = False

    the: "list.iterator" = None

    for the in range(m_stlSurface.begin(), m_stlSurface.end()):
        g_GuiRenderer.RenderQueue( &(*the).m_SnapShot, (*the).m_pTexture )

    g_GuiRenderer.RenderQueue( m_TextSurface.m_SnapShot, m_TextSurface.m_pTexture )

def OnResize(self, nOldX, nOldY) -> "VOID":
    VisibleLineCount()

    if m_pOutputBox == None:
        return

    rect = m_pOutputBox.GetScreenRect()
    m_pOutputBox.ResizeScrollBar()

    nWidth = rect.GetWidth() - 2 * m_nMarginX + 7
    nHeight = rect.GetHeight() - 2 * m_nMarginY

    if nWidth < 0:
        nWidth = 1

    if nHeight < 0:
        nHeight = 1

    if m_TextSurface.m_pTexture:
        if m_TextSurface.m_pTexture.GetWidth() < rect.GetWidth() or m_TextSurface.m_pTexture.GetHeight() < rect.GetHeight() or m_TextSurface.m_pTexture.GetWidth()/2 > rect.GetWidth() or m_TextSurface.m_pTexture.GetHeight()/2 > rect.GetHeight():
            g_TextureMgr.DeleteTexture( m_TextSurface.m_pTexture )
            m_TextSurface.m_pTexture = None

    if m_TextSurface.m_pTexture == None:
        m_TextSurface.m_pTexture = g_TextureMgr.CreateTexture( rect.GetWidth(), rect.GetHeight() )

        # 새로운 텍스쳐개 생성되었다면 다시 그려줘야 할 필요가 있다.
        m_bNeedDrawItem = True

    m_TextSurface.m_SnapShot.uRed = 255
    m_TextSurface.m_SnapShot.uGreen = 255
    m_TextSurface.m_SnapShot.uBlue = 255
    m_TextSurface.m_SnapShot.uAlpha = 255
    m_TextSurface.m_SnapShot.UVs[0] = 0
    m_TextSurface.m_SnapShot.UVs[1] = 0
    m_TextSurface.m_SnapShot.UVs[2] = 1
    m_TextSurface.m_SnapShot.UVs[3] = 1

    m_TextSurface.m_SnapShot.rtRect.left = rect.left/* + m_nMarginX*/
    m_TextSurface.m_SnapShot.rtRect.right = rect.left + m_TextSurface.m_pTexture.GetWidth()/* + m_nMarginX*/
    m_TextSurface.m_SnapShot.rtRect.top = rect.top/* + m_nMarginY*/
    m_TextSurface.m_SnapShot.rtRect.bottom = rect.top + m_TextSurface.m_pTexture.GetHeight()/* + m_nMarginY*/

    list.iterator itDraw = m_listDrawItem.begin()
    while True:  # was: for(; itDraw != m_listDrawItem.end(); ++itDraw)  TODO(snake): figure out what this loop does
        (*itDraw).Clear()

    m_nDrawItemNum = 0
    m_itDrawItem = m_listDrawItem.begin()

    pScrollBar = m_pOutputBox.GetVerticalScrollBar()
    m_nScrollLine = 0
    pScrollBar.SetValue( 0 )

    # Crude Item에 이미 아이템들이 들어가 있다면 resize가 StringDetect() 가
    # 일어나기 전에 2번 이상 출력되었다는 것.
    if m_listCrudeItem.empty():
        list.iterator it = m_listOriginalItem.begin()
        while True:  # was: for(; it != m_listOriginalItem.end(); ++it)  TODO(snake): figure out what this loop does
            AddCrudeItem( (*it) )
END_GUI
