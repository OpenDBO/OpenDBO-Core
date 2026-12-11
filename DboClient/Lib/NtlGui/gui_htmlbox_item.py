# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmlbox_item.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmlbox_item.cpp` (1106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_htmlbox_item import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# Unicode

def SetPositionX(self, nPosX) -> "VOID":
    m_nPosX = nPosX

def SetPositionY(self, nPosY) -> "VOID":
    m_nPosY = nPosY

def SetPosition(self, nPosX, nPosY) -> "VOID":
    m_nPosX = nPosX
    m_nPosY = nPosY

def SetSize(self, nCX, nCY) -> "VOID":
    m_nCX = nCX
    m_nCY = nCY

def SetCurrLine(self, nCurrLine) -> "VOID":
    m_nCurrLine = nCurrLine


def GetAlign(self) -> "DWORD":
    return m_dwAlign

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# new line item

def __init__(self, pComponent):
    m_pParentComp = pComponent
    SetType(HTML_ITEM_NEWLINE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetFont(self, pFontName, nFontSize, nFontAttr) -> "VOID":
    m_wstrFontName = pFontName
    m_nFontSize = nFontSize
    m_nFontAttr = nFontAttr

def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
    if listItems.size() <= 0:
        chBuffer = [None] * 128  # was char[128]
        .WideCharToMultiByte( GetACP(), 0, m_wstrFontName.c_str(), -1, chBuffer, 128, None, None )
        pFont = g_FontMgr.CreateGuiFont( chBuffer, m_nFontSize, m_nFontAttr)
        size = pFont.GetTextWSize(L"PrevFont", 8)
        SetSize(size.x, size.y)

        if bFixedTopBottom:
            if rect.top + m_nCY > rtClipping.bottom:
                bLineOver = True

        rect.bottom = rect.top + m_nCY

        if pFont:
            g_FontMgr.DeleteGuiFont(pFont)
    else:
        SetSize(0, 0)

    bLineOver = True

    return None

def ItemLineBottomSorting(self, nBottom) -> "VOID":
    pass  # TODO(snake): port the rest of this



#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# string item

def __init__(self, pComponent):
    m_pFont = None
    m_pUniBuffer = None
    m_nSerachIdx = 0
    m_nTextLen = 0
    m_dwAlign = 0
    m_fFontRatio = 1.0
    m_pParentComp = pComponent

    SetType(HTML_ITEM_STRING)

def __del__(self):
    NTL_DELETE( m_pUniBuffer )

    if m_pFont:
        g_FontMgr.DeleteGuiFont(m_pFont)
        m_pFont = None

def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, TextColor, BgColor, dwAlign) -> "VOID":
    SetPosition(nPosX, nPosY)
    m_wstrFontName = pFontName
    m_nFontSize = nFontSize
    m_nFontAttr = nFontAttr
    m_TextColor = TextColor
    m_BgColor = BgColor
    m_dwAlign = dwAlign

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pFontName, -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , m_nFontSize, m_nFontAttr)
    m_pUniBuffer = NTL_NEW CUniBuffer(0)
    m_pUniBuffer.SetFont(m_pFont)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetText(pString)

    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)

def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, fFontRatio, TextColor, BgColor, dwAlign) -> "VOID":
    SetPosition(nPosX, nPosY)
    m_wstrFontName = pFontName
    m_nFontSize = nFontSize
    m_nFontAttr = nFontAttr
    m_fFontRatio = fFontRatio  # font ratio
    m_TextColor = TextColor
    m_BgColor = BgColor
    m_dwAlign = dwAlign

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pFontName, -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , (m_nFontSize*fFontRatio), m_nFontAttr)
    m_pUniBuffer = NTL_NEW CUniBuffer(0)
    m_pUniBuffer.SetFont(m_pFont)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetText(pString)

    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)


def GetText(self, arg1) -> "WCHAR":
    return m_pUniBuffer.GetBuffer()

#
# \brief 아이템의 색상을 반전시킨다.
def SetInverseColor(self, bInverse) -> "BOOL":
    if bInverse == m_bInverseColor:
        return False

    m_bInverseColor = bInverse

    m_TextColor = ~m_TextColor

    return True

def ResetItemDisposition(self, arg1) -> "VOID":
    m_nSerachIdx = 0

def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
    bLineOver = False

    if bFixedTopBottom:
        if rect.top + m_nCY > rtClipping.bottom:
            bLineOver = True
            return self

    nCurrX = rect.left - rtClipping.left
    nCurrY = rect.top - rtClipping.top

    INT nXPos, nX2Pos, nPrevXPos = 0, nPrevIndex = m_nSerachIdx
    wchBuffer = [None] * 1024  # was WCHAR[1024]

    if nPrevIndex > 0:
        m_pUniBuffer.CPtoX(m_nSerachIdx, False, nPrevXPos)

    for i in range(m_nSerachIdx, m_nTextLen):
        m_pUniBuffer.CPtoX(i, False, nXPos)
        m_pUniBuffer.CPtoX(i+1, False, nX2Pos)
        if nCurrX + nX2Pos - nPrevXPos > rtClipping.GetWidth():
            nCopyNum = i - nPrevIndex
            if nCopyNum == 0:
                bLineOver = True
                return self
            else:
                memcpy(wchBuffer, m_pUniBuffer.GetBuffer() + nPrevIndex, len(WCHAR)*nCopyNum)
                wchBuffer[nCopyNum] = 0

                # string item 생성
                pStringItem = NTL_NEW CHtml_StringItem(m_pParentComp)
                pStringItem.SetCurrLine(0)
                pStringItem.SetText(wchBuffer, rtClipping.left + nCurrX, rtClipping.top + nCurrY, m_wstrFontName.c_str(), m_nFontSize, m_nFontAttr, m_fFontRatio, m_TextColor, m_BgColor, m_dwAlign)
                listItems.push_back(pStringItem)

                if rect.top + m_nCY > rect.bottom:
                    rect.bottom = rect.top + m_nCY

                m_nSerachIdx = i

                bLineOver = True
                return self

    nCopyNum = m_nTextLen - nPrevIndex
    memcpy(wchBuffer, m_pUniBuffer.GetBuffer() + nPrevIndex, len(WCHAR)*nCopyNum)
    wchBuffer[nCopyNum] = 0

    # string item 생성
    pStringItem = NTL_NEW CHtml_StringItem(m_pParentComp)
    pStringItem.SetCurrLine(0)
    pStringItem.SetText(wchBuffer, rtClipping.left + nCurrX, rtClipping.top + nCurrY, m_wstrFontName.c_str(), m_nFontSize, m_nFontAttr, m_fFontRatio, m_TextColor, m_BgColor, m_dwAlign)
    listItems.push_back(pStringItem)

    rect.left += nX2Pos - nPrevXPos

    if rect.top + m_nCY > rect.bottom:
        rect.bottom = rect.top + m_nCY

    return None

def ItemLineBottomSorting(self, nBottom) -> "VOID":
    SetPositionY(nBottom - m_nCY)

def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID":
    if m_pFont == None:
        return

    nPosX = nOffsetX + m_nPosX
    nPosY = nOffsetY + m_nPosY

    if nPosY + m_nCY < 0:
        return

    if nPosY >= rect.bottom:
        return

    rtSrc = m_pFont.TextOutW( m_pUniBuffer.GetBuffer() )
    CRectangle rtDest(nPosX, nPosY, nPosX+m_nCX, nPosY+m_nCY)

    if rtDest.top < 0:
        rtSrc.top = abs(rtDest.top)
        rtDest.top = 0

    if rtDest.bottom >= rect.bottom:
        rtSrc.bottom -= rtDest.bottom - rect.bottom
        rtDest.bottom = rect.bottom

    g_FontMgr.BitmapToTexture( pTexture, rtSrc, rtDest, m_TextColor )

def GetItemRect(self, list) -> "VOID":
    # UniBuffer에 들어있는 각각의 아이템들을 꺼내온다.
    # UniBuffer의 글자의 인덱스는 1부터 시작한다.
    nUniSize = m_pUniBuffer.GetTextSize()
    for i in range(1, nUniSize + 1):
        rect: "CRectangle" = None
        rect.top = m_nPosY
        rect.right = m_pUniBuffer.GetItemSize( i )
        rect.bottom = m_nCY
        list.push_back( rect )

def SetFontRatio(self, fRatio) -> "VOID":
    m_fFontRatio = fRatio

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, m_wstrFontName.c_str(), -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , (m_nFontSize * fRatio) , m_nFontAttr)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetFont(m_pFont)


    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# Link Item
def __init__(self, pComponent):
    m_pFont = None
    m_pUniBuffer = None
    m_nSerachIdx = 0
    m_nTextLen = 0
    m_dwAlign = 0
    m_fFontRatio = 1.0
    m_wstrFileName.clear()
    m_nLinkIndex = 0xFFFFFFFF
    m_nLinkType = eHTML_LINK_FILE
    m_bInverseColor = False
    m_pParentComp = pComponent

    SetType(HTML_ITEM_LINK)

def __del__(self):
    NTL_DELETE( m_pUniBuffer )

    if m_pFont:
        g_FontMgr.DeleteGuiFont(m_pFont)
        m_pFont = None

def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, TextColor, BgColor, dwAlign) -> "VOID":
    SetPosition(nPosX, nPosY)
    m_wstrFontName = pFontName
    m_nFontSize = nFontSize
    m_nFontAttr = nFontAttr
    m_TextColor = TextColor
    m_BgColor = BgColor
    m_dwAlign = dwAlign

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pFontName, -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , m_nFontSize, m_nFontAttr)
    m_pUniBuffer = NTL_NEW CUniBuffer(0)
    m_pUniBuffer.SetFont(m_pFont)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetText(pString)

    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)

def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, fFontRatio, TextColor, BgColor, dwAlign) -> "VOID":
    SetPosition(nPosX, nPosY)
    m_wstrFontName = pFontName
    m_nFontSize = nFontSize
    m_nFontAttr = nFontAttr
    m_fFontRatio = fFontRatio  # font ratio
    m_TextColor = TextColor
    m_BgColor = BgColor
    m_dwAlign = dwAlign

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pFontName, -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , (m_nFontSize*fFontRatio), m_nFontAttr)
    m_pUniBuffer = NTL_NEW CUniBuffer(0)
    m_pUniBuffer.SetFont(m_pFont)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetText(pString)

    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)

def SetLink(self, nLinkType, nLinkIndex) -> "VOID":
    m_nLinkType = nLinkType
    m_nLinkIndex = nLinkIndex

def SetLink(self, nLinkType, wstrFileName) -> "VOID":
    m_nLinkType = nLinkType
    m_wstrFileName = wstrFileName

def SetLink(self, nLinkType, nLinkIndex, wstrFileName) -> "VOID":
    m_nLinkType = nLinkType
    m_nLinkIndex = nLinkIndex
    m_wstrFileName = wstrFileName

def GetLinkType(self) -> "INT":
    return m_nLinkType

def GetLinkIndex(self) -> "INT":
    return m_nLinkIndex

def GetLinkFilename(self) -> "str":
    return m_wstrFileName

def GetText(self, arg1) -> "WCHAR":
    return m_pUniBuffer.GetBuffer()

def ResetItemDisposition(self, arg1) -> "VOID":
    m_nSerachIdx = 0

def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
    bLineOver = False

    if bFixedTopBottom:
        if rect.top + m_nCY > rtClipping.bottom:
            bLineOver = True
            return self

    nCurrX = rect.left - rtClipping.left
    nCurrY = rect.top - rtClipping.top

    INT nXPos, nX2Pos, nPrevXPos = 0, nPrevIndex = m_nSerachIdx
    wchBuffer = [None] * 1024  # was WCHAR[1024]

    if nPrevIndex > 0:
        m_pUniBuffer.CPtoX(m_nSerachIdx, False, nPrevXPos)

    for i in range(m_nSerachIdx, m_nTextLen):
        m_pUniBuffer.CPtoX(i, False, nXPos)
        m_pUniBuffer.CPtoX(i+1, False, nX2Pos)
        if nCurrX + nX2Pos - nPrevXPos > rtClipping.GetWidth():
            nCopyNum = i - nPrevIndex
            if nCopyNum == 0:
                bLineOver = True
                return self
            else:
                memcpy(wchBuffer, m_pUniBuffer.GetBuffer() + nPrevIndex, len(WCHAR)*nCopyNum)
                wchBuffer[nCopyNum] = 0

                # string item 생성
                pLinkItem = NTL_NEW CHtml_LinkItem(m_pParentComp)
                pLinkItem.SetCurrLine(0)
                pLinkItem.SetText(wchBuffer, rtClipping.left + nCurrX, rtClipping.top + nCurrY, m_wstrFontName.c_str(), m_nFontSize, m_nFontAttr, m_fFontRatio, m_TextColor, m_BgColor, m_dwAlign)
                # pLinkItem->SetLink( m_nLinkType, m_wstrFileName, m_
                pLinkItem.SetLink( m_nLinkType, m_nLinkIndex, m_wstrFileName )
                listItems.push_back(pLinkItem)

                if rect.top + m_nCY > rect.bottom:
                    rect.bottom = rect.top + m_nCY

                m_nSerachIdx = i

                bLineOver = True
                return self

    nCopyNum = m_nTextLen - nPrevIndex
    memcpy(wchBuffer, m_pUniBuffer.GetBuffer() + nPrevIndex, len(WCHAR)*nCopyNum)
    wchBuffer[nCopyNum] = 0

    # string item 생성
    pLinkItem = NTL_NEW CHtml_LinkItem(m_pParentComp)
    pLinkItem.SetCurrLine(0)
    pLinkItem.SetText(wchBuffer, rtClipping.left + nCurrX, rtClipping.top + nCurrY, m_wstrFontName.c_str(), m_nFontSize, m_nFontAttr, m_fFontRatio, m_TextColor, m_BgColor, m_dwAlign)
    pLinkItem.SetLink(m_nLinkType, m_nLinkIndex, m_wstrFileName )
    listItems.push_back(pLinkItem)

    rect.left += nX2Pos - nPrevXPos

    if rect.top + m_nCY > rect.bottom:
        rect.bottom = rect.top + m_nCY

    return None

def ItemLineBottomSorting(self, nBottom) -> "VOID":
    SetPositionY(nBottom - m_nCY)

def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID":
    if m_pFont == None:
        return

    nPosX = nOffsetX + m_nPosX
    nPosY = nOffsetY + m_nPosY

    if nPosY + m_nCY < 0:
        return

    if nPosY >= rect.bottom:
        return

    rtSrc = m_pFont.TextOutW( m_pUniBuffer.GetBuffer() )
    CRectangle rtDest(nPosX, nPosY, nPosX+m_nCX, nPosY+m_nCY)

    if rtDest.top < 0:
        rtSrc.top = abs(rtDest.top)
        rtDest.top = 0

    if rtDest.bottom >= rect.bottom:
        rtSrc.bottom -= rtDest.bottom - rect.bottom
        rtDest.bottom = rect.bottom

    g_FontMgr.BitmapToTexture( pTexture, rtSrc, rtDest, m_TextColor )

def GetItemRect(self, list) -> "VOID":
    # UniBuffer에 들어있는 각각의 아이템들을 꺼내온다.
    # UniBuffer의 글자의 인덱스는 1부터 시작한다.
    nUniSize = m_pUniBuffer.GetTextSize()
    for i in range(1, nUniSize + 1):
        rect: "CRectangle" = None
        rect.top = m_nPosY
        rect.right = m_pUniBuffer.GetItemSize( i )
        rect.bottom = m_nCY
        list.push_back( rect )

def SetFontRatio(self, fRatio) -> "VOID":
    m_fFontRatio = fRatio

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, m_wstrFontName.c_str(), -1, chBuffer, 128, None, None )
    m_pFont = g_FontMgr.CreateGuiFont( chBuffer , (m_nFontSize * fRatio) , m_nFontAttr)
    m_pUniBuffer.SetSizeCalcEnable()  # 각 글자의 넓이를 계산하도록 한다.
    m_pUniBuffer.SetFont(m_pFont)


    m_nTextLen = m_pUniBuffer.GetTextSize()
    size = m_pFont.GetTextWSize(m_pUniBuffer.GetBuffer(), m_nTextLen)
    SetSize(size.x, size.y)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# picture item

def __init__(self, pComponent):
    m_pTexture = None
    m_nRenderPosX = 0
    m_nRenderPosY = 0
    m_dwAlign = 0

    m_SnapShot.rtRect.left = 0
    m_SnapShot.rtRect.right = 0
    m_SnapShot.rtRect.top = 0
    m_SnapShot.rtRect.bottom = 0

    m_pParentComp = pComponent

    SetType(HTML_ITEM_PICTURE)

def __del__(self):
    if m_pTexture:
        g_TextureMgr.DeleteTexture( m_pTexture )
        m_pTexture = None

def SetPositionX(self, nPosX) -> "VOID":
    CHtml_Item.SetPositionX(nPosX)

    m_SnapShot.rtRect.left = nPosX
    m_SnapShot.rtRect.right = nPosX + m_nCX

def SetPositionY(self, nPosY) -> "VOID":
    CHtml_Item.SetPositionY(nPosY)

    m_SnapShot.rtRect.top = nPosY
    m_SnapShot.rtRect.bottom = nPosY + m_nCY

def SetPosition(self, nPosX, nPosY) -> "VOID":
    CHtml_Item.SetPosition(nPosX, nPosY)

    m_SnapShot.rtRect.left = nPosX
    m_SnapShot.rtRect.right = nPosX + m_nCX
    m_SnapShot.rtRect.top = nPosY
    m_SnapShot.rtRect.bottom = nPosY + m_nCY

def ItemLineBottomSorting(self, nBottom) -> "VOID":
    SetPositionY(nBottom - m_nCY)

def SetPicture(self, pPic, nWidth, nHeight, nWrapAlign) -> "VOID":
    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pPic, -1, chBuffer, 128, None, None )

    m_strPic = pPic
    m_pTexture = g_TextureMgr.CreateTexture( chBuffer )
    m_SnapShot.uRed = 255
    m_SnapShot.uGreen = 255
    m_SnapShot.uBlue = 255
    m_SnapShot.uAlpha = 255
    m_SnapShot.UVs[0] = 0
    m_SnapShot.UVs[1] = 0
    m_SnapShot.UVs[2] = 1
    m_SnapShot.UVs[3] = 1

    # nWidth나 nHeight값이 0이나 0보다 낮은 숫자라면 이미지 원본의 크기대로 출력한다.
    nRealWidth = nWidth
    nRealHeight = nHeight

    if nRealWidth <= 0:
        if m_pTexture:
            nRealWidth = m_pTexture.GetWidth()
        else:
            nRealWidth = 100

    if nRealHeight <= 0:
        if m_pTexture:
            nRealHeight = m_pTexture.GetHeight()
        else:
            nRealHeight = 100

    SetSize(nRealWidth, nRealHeight)
    SetWrapAlign(nWrapAlign)

    m_SnapShot.rtRect.left = m_nPosX
    m_SnapShot.rtRect.right = m_nPosX + nWidth
    m_SnapShot.rtRect.top = m_nPosY
    m_SnapShot.rtRect.bottom = m_nPosY + nHeight

def ItemDisposition(self, rect, rtFixedClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
    bLineOver = False

    if listItems.size() > 0:
        if m_nCX > rect.GetWidth():
            bLineOver = True
            return self

    if m_dwWrapAlign & HTML_WRAP_ALIGN_RIGHT:
        pPicItem = NTL_NEW CHtml_PictureItem(m_pParentComp)
        pPicItem.SetCurrLine(0)
        pPicItem.SetPosition(rect.right - m_nCX, rect.top)
        pPicItem.SetPicture(m_strPic.c_str(), m_nCX, m_nCY, m_dwWrapAlign)
        listItems.push_back(pPicItem)

        rect.right = rect.right - m_nCX
    elif m_dwWrapAlign & HTML_WRAP_ALIGN_CENTER:
        pPicItem = NTL_NEW CHtml_PictureItem(m_pParentComp)
        pPicItem.SetCurrLine(0)
        pPicItem.SetPosition((rect.GetWidth()/2) - (m_nCX/2), rect.top)
        pPicItem.SetPicture(m_strPic.c_str(), m_nCX, m_nCY, m_dwWrapAlign)
        listItems.push_back(pPicItem)

        rect.left += (rect.GetWidth()/2) + (m_nCX/2)
    else:
        pPicItem = NTL_NEW CHtml_PictureItem(m_pParentComp)
        pPicItem.SetCurrLine(0)
        pPicItem.SetPosition(rect.left, rect.top)
        pPicItem.SetPicture(m_strPic.c_str(), m_nCX, m_nCY, m_dwWrapAlign)
        listItems.push_back(pPicItem)

        rect.left += m_nCX

    if rect.top + m_nCY > rect.bottom:
        rect.bottom = rect.top + m_nCY

    return None

def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID":
    m_nRenderPosX = nOffsetX + m_nPosX
    m_nRenderPosY = nOffsetY + m_nPosY

def OnPaint(self, rt) -> None:
    if m_nRenderPosY + m_nCY < 0:
        return

    m_SnapShot.rtRect.left = rt.left + m_nRenderPosX
    m_SnapShot.rtRect.right = rt.left + m_nRenderPosX + m_nCX
    if m_nRenderPosY < 0:
        m_SnapShot.rtRect.top = rt.top
    else:
        m_SnapShot.rtRect.top = rt.top + m_nRenderPosY

    nDeltaY = m_nRenderPosY + m_nCY - rt.GetHeight()
    if nDeltaY > 0:
        m_SnapShot.rtRect.bottom = rt.bottom
    else:
        m_SnapShot.rtRect.bottom = rt.top + m_nRenderPosY + m_nCY

    sSnapShot: "PlaneSnapShot" = None
    sSnapShot = m_SnapShot

    if m_nRenderPosY < 0:
        sSnapShot.UVs[1] = abs(m_nRenderPosY)/m_nCY
    if nDeltaY > 0:
        sSnapShot.UVs[3] = 1.0 - abs(nDeltaY)/m_nCY

    g_GuiRenderer.RenderQueue(sSnapShot, m_pTexture)

def OnSetAlpha(self, ucAlpha) -> "VOID":
    m_SnapShot.uAlpha = ucAlpha

#/////////////////////////////////////////////////////////////////////////////////////////////
# Flash Item
def __init__(self, pComponent):
    m_nRenderPosX = 0
    m_nRenderPosY = 0
    m_dwAlign = 0
    m_bAutoRewind = 0
    m_nResizeType = 0
    m_pParentComp = pComponent
    m_pFlash = NTL_NEW CFlash(CRectangle(0,0,0,0), pComponent, None, None, False, False , True)

    SetType(HTML_ITEM_FLASH)

def __del__(self):

    if m_pFlash:
        m_pFlash.Unload()

        NTL_DELETE( m_pFlash )

def SetPositionX(self, nPosX) -> "VOID":
    CHtml_Item.SetPositionX(nPosX)

def SetPositionY(self, nPosY) -> "VOID":
    CHtml_Item.SetPositionY(nPosY)

def SetPosition(self, nPosX, nPosY) -> "VOID":
    CHtml_Item.SetPosition(nPosX, nPosY)

def SetPosition(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> "VOID":
    m_pFlash.Update( fElapsed )

def ItemLineBottomSorting(self, nBottom) -> "VOID":
    SetPositionY(nBottom - m_nCY)

def SetFlash(self, pFlash, nWidth, nHeight, nWrapAlign, nResizeType, bAutoRewind, bRender=False */) -> "VOID":
    m_strFlash = pFlash
    SetSize(nWidth, nHeight)
    SetWrapAlign(nWrapAlign)
    m_bAutoRewind = bAutoRewind
    m_nResizeType = nResizeType

    # bRender가 FALSE로 들어오면 가장 처음 자료를 관리하기 위하여 플래쉬의 정보만 담고 있고 실제로 Load하지는 않는다.
    if not m_pFlash or not bRender:
        return

    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pFlash, -1, chBuffer, 128, None, None )

    m_pFlash.Load( chBuffer, True )
    m_pFlash.PlayMovie( True )

    nRealWidth = nWidth
    nRealHeight = nHeight

    if nRealWidth <= 0:
        if m_pFlash:
            nRealWidth = m_pFlash.GetWidth()
            nWidth = nRealWidth
        else:
            nRealWidth = nWidth

    if nRealHeight <= 0:
        if m_pFlash:
            nRealHeight = m_pFlash.GetHeight()
            nHeight = nRealHeight
        else:
            nRealHeight = nHeight

    SetSize(nRealWidth, nRealHeight)
    m_pFlash.SetSize(nRealWidth, nRealHeight)
    m_pFlash.SetResizeType( (CFlash.eRESIZETYPE)nResizeType )
    m_pFlash.AutoRewind( bAutoRewind )

def ItemDisposition(self, rect, rtFixedClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
    bLineOver = False

    if listItems.size() > 0:
        if m_nCX > rect.GetWidth():
            bLineOver = True
            return self

    if m_dwWrapAlign & HTML_WRAP_ALIGN_RIGHT:
        pFlashItem = NTL_NEW CHtml_FlashItem(m_pParentComp)
        pFlashItem.SetCurrLine(0)
        pFlashItem.SetFlash(m_strFlash.c_str(), m_nCX, m_nCY, m_dwWrapAlign, m_nResizeType, m_bAutoRewind, True)
        pFlashItem.SetPosition(rect.right - m_nCX, rect.top)
        listItems.push_back(pFlashItem)

        rect.right = rect.right - m_nCX
    elif m_dwWrapAlign & HTML_WRAP_ALIGN_CENTER:
        pFlashItem = NTL_NEW CHtml_FlashItem(m_pParentComp)
        pFlashItem.SetCurrLine(0)
        pFlashItem.SetFlash(m_strFlash.c_str(), m_nCX, m_nCY, m_dwWrapAlign, m_nResizeType, m_bAutoRewind, True)
        pFlashItem.SetPosition((rect.GetWidth()/2) - (m_nCX/2), rect.top)
        listItems.push_back(pFlashItem)

        rect.left += (rect.GetWidth()/2) + (m_nCX/2)
    else:
        pFlashItem = NTL_NEW CHtml_FlashItem(m_pParentComp)
        pFlashItem.SetCurrLine(0)
        pFlashItem.SetFlash(m_strFlash.c_str(), m_nCX, m_nCY, m_dwWrapAlign, m_nResizeType, m_bAutoRewind, True)
        pFlashItem.SetPosition(rect.left, rect.top)
        listItems.push_back(pFlashItem)

        rect.left += m_nCX

    if rect.top + m_nCY > rect.bottom:
        rect.bottom = rect.top + m_nCY

    return None

def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID":
    m_nRenderPosX = nOffsetX + m_nPosX
    m_nRenderPosY = nOffsetY + m_nPosY

    m_pFlash.SetPosition( m_nRenderPosX, m_nRenderPosY )

def OnPaint(self, rt) -> None:
    pass  # TODO(snake): port the rest of this

def OnSetAlpha(self, ucAlpha) -> "VOID":
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////////////////////////////////
# backpic item

def __init__(self, pComponent):
    m_pTexture = None
    m_nRenderPosX = 0
    m_nRenderPosY = 0
    m_dwAlign = 0

    m_SnapShot.rtRect.left = 0
    m_SnapShot.rtRect.right = 0
    m_SnapShot.rtRect.top = 0
    m_SnapShot.rtRect.bottom = 0

    m_pParentComp = pComponent

    SetType(HTML_ITEM_BACKPIC)

def __del__(self):
    if m_pTexture:
        g_TextureMgr.DeleteTexture( m_pTexture )
        m_pTexture = None

def SetPicture(self, pPic, nWidth, nHeight) -> "VOID":
    chBuffer = [None] * 128  # was char[128]
    .WideCharToMultiByte( GetACP(), 0, pPic, -1, chBuffer, 128, None, None )

    m_strPic = pPic
    m_pTexture = g_TextureMgr.CreateTexture( chBuffer )
    m_SnapShot.uRed = 255
    m_SnapShot.uGreen = 255
    m_SnapShot.uBlue = 255
    m_SnapShot.uAlpha = 255
    m_SnapShot.UVs[0] = 0
    m_SnapShot.UVs[1] = 0
    m_SnapShot.UVs[2] = 1
    m_SnapShot.UVs[3] = 1

    # nWidth나 nHeight값이 0이나 0보다 낮은 숫자라면 이미지 원본의 크기대로 출력한다.
    nRealWidth = nWidth
    nRealHeight = nHeight

    if nRealWidth <= 0:
        if m_pTexture:
            nRealWidth = m_pTexture.GetWidth()
        else:
            nRealWidth = 100

    if nRealHeight <= 0:
        if m_pTexture:
            nRealHeight = m_pTexture.GetHeight()
        else:
            nRealHeight = 100

    SetSize(nRealWidth, nRealHeight)
    # SetWrapAlign(nWrapAlign);

    m_SnapShot.rtRect.left = m_nPosX
    m_SnapShot.rtRect.right = m_nPosX + nWidth
    m_SnapShot.rtRect.top = m_nPosY
    m_SnapShot.rtRect.bottom = m_nPosY + nHeight

def OnBackPaint(self, rt) -> None:
    if m_nRenderPosY + m_nCY < 0:
        return

    m_SnapShot.rtRect.left = rt.left + m_nRenderPosX
    m_SnapShot.rtRect.right = rt.left + m_nRenderPosX + m_nCX
    if m_nRenderPosY < 0:
        m_SnapShot.rtRect.top = rt.top
    else:
        m_SnapShot.rtRect.top = rt.top + m_nRenderPosY

    nDeltaY = m_nRenderPosY + m_nCY - rt.GetHeight()
    if nDeltaY > 0:
        m_SnapShot.rtRect.bottom = rt.bottom
    else:
        m_SnapShot.rtRect.bottom = rt.top + m_nRenderPosY + m_nCY

    sSnapShot: "PlaneSnapShot" = None
    sSnapShot = m_SnapShot

    if m_nRenderPosY < 0:
        sSnapShot.UVs[1] = abs(m_nRenderPosY)/m_nCY
    if nDeltaY > 0:
        sSnapShot.UVs[3] = 1.0 - abs(nDeltaY)/m_nCY

    g_GuiRenderer.RenderQueue(sSnapShot, m_pTexture)

def OnSetAlpha(self, ucAlpha) -> "VOID":
    m_SnapShot.uAlpha = ucAlpha

END_GUI
