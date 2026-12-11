# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmlbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmlbox_item.h` (310 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_HTMLBOX_ITEM_H__  (preprocessor? i barely know her)
__GUI_HTMLBOX_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
##include "precomp_ntlflasher.h"
from gui_htmlbox import *  # noqa: F403 (it is fine)
from gui_flash import *  # noqa: F403 (it is fine)

START_GUI

HTML_ITEM_NONE = 0 ///<
HTML_ITEM_NEWLINE = 1 ///< [br]
HTML_ITEM_STRING = 2 ///< 일반 텍스트
HTML_ITEM_PICTURE = 3 ///< [img
HTML_ITEM_LINK = 4 ///< [link
HTML_ITEM_FLASH = 5 ///< [flash
HTML_ITEM_BACKPIC = 6 ///< [backpic

#
# \brief HTML의 ALIGN 속성(아이템별로 지정)
class AnonymousEnum1608(IntEnum):
    HTML_WRAP_ALIGN_NONE = 0x00
    HTML_WRAP_ALIGN_LEFT = 0x01
    HTML_WRAP_ALIGN_RIGHT = 0x02
    HTML_WRAP_ALIGN_CENTER = 0x04

#
# \brief LINK Tag의 Link 속성
class eLinkType(IntEnum):
    eHTML_LINK_FILE = 0  #/< File 이름으로 링크
    eHTML_LINK_INTERFACE = auto()  #/< Callback

    eHTML_LINK_COUNT = auto()
    eHTML_LINK_INVALID = eHTML_LINK_COUNT

#//////////////////////////////////////////////////////////////////////////////////////////////////
#/ Unicode

class CHtml_Item:
    # public:  (we are all consenting adults here)

    self.m_nPosX: "INT" = None  # 현재 위치.
    self.m_nPosY: "INT" = None  # 현재 위치.
    self.m_nCX: "INT" = None  # size
    self.m_nCY: "INT" = None  # size
    self.m_nCurrLine: "INT" = None  # 현재 line index
    self.m_byType: "BYTE" = None  # item type
    self.m_dwAlign: "DWORD" = None  # 정렬
    self.m_dwWrapAlign: "DWORD" = None  # picture item과 다른 item과의 연관관계
    self.m_pParentComp: "CComponent" = None  # 부모 Component 의 포인터(Html의 포인터)

    # protected:  (we are all consenting adults here)

    def __init__(self):
        m_nPosX = 0
        m_nPosY = 0
        m_nCX = 0
        m_nCY = 0
        m_nCurrLine = 0
        m_byType = HTML_ITEM_NONE
        m_dwWrapAlign = HTML_WRAP_ALIGN_NONE
        m_pParentComp = None

    # public:  (we are all consenting adults here)

    def __del__(self):
        pass

    def SetType(self, byType) -> "VOID":
        m_byType = byType
    def GetType(self, arg1) -> "BYTE":
        return m_byType

    def SetPositionX(self, nPosX) -> "VOID": ...
    def SetPositionY(self, nPosY) -> "VOID": ...
    def SetPosition(self, nPosX, nPosY) -> "VOID": ...
    def GetPosition(self, nPosX, nPosY) -> "VOID":
        nPosX = m_nPosX, nPosY = m_nPosY

    def SetSize(self, nCX, nCY) -> "VOID": ...
    def GetSize(self, nCX, nCY) -> "VOID":
        nCX = m_nCX, nCY = m_nCY

    def GetRect(self) -> "CRectangle":
        return CRectangle(m_nPosX, m_nPosY, m_nPosX+m_nCX, m_nPosY+m_nCY)

    def GetWidth(self) -> "INT":
        return m_nCX
    def GetHeight(self) -> "INT":
        return m_nCY

    def SetCurrLine(self, nCurrLine) -> "VOID": ...
    def GetCurrLine(self, arg1) -> "INT":
        return m_nCurrLine

    def GetAlign(self, arg1) -> "DWORD": ...

    def SetWrapAlign(self, dwWrapAlign) -> "VOID":
        m_dwWrapAlign = dwWrapAlign
    def GetWrapAlign(self, arg1) -> "DWORD":
        return m_dwWrapAlign

    def Update(self, fElapsed) -> "VOID":
        pass
    def ResetItemDisposition(self, arg1) -> "VOID":
        pass

    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item":
        return None

    def ItemLineBottomSorting(self, nBottom) -> "VOID":
        pass

    def OnBackPaint(self, rt) -> "VOID":
        pass
    def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID":
        pass
    def OnPaint(self, rt) -> "VOID":
        pass

class CHtml_NewLineItem(CHtml_Item):
    # private:  (we are all consenting adults here)

    self.m_wstrFontName: "str" = None  # font name
    self.m_nFontSize: "INT" = None  # font size
    self.m_nFontAttr: "INT" = None  # font attribute

    # public:  (we are all consenting adults here)

    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetFont(self, pFontName, nFontSize, nFontAttr) -> "VOID": ...
    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item": ...
    def ItemLineBottomSorting(self, nBottom) -> "VOID": ...

class CHtml_StringItem(CHtml_Item):
    # public:  (we are all consenting adults here)
    self.m_nSerachIdx: "INT" = None
    self.m_nTextLen: "INT" = None
    self.m_pUniBuffer: "CUniBuffer" = None
    self.m_wstrFontName: "str" = None  # font name
    self.m_nFontSize: "INT" = None
    self.m_nFontAttr: "INT" = None
    self.m_fFontRatio: "float" = None  # font Ratio
    self.m_TextColor: "COLORREF" = None
    self.m_BgColor: "COLORREF" = None
    self.m_pFont: "CGuiFont" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, TextColor, BgColor, dwAlign) -> "VOID": ...
    def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, fFontRatio, TextColor, BgColor, dwAlign) -> "VOID": ...
    def GetText(self, arg1) -> "WCHAR": ...

    def ResetItemDisposition(self, arg1) -> "VOID": ...
    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item": ...
    def ItemLineBottomSorting(self, nBottom) -> "VOID": ...
    def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID": ...

    # 스트링에 들어있는 UniBuffer의 글자 크기 하나하나를 리스트에 담는다.
    def GetItemRect(self, list) -> "VOID": ...

    def SetFontRatio(self, fRatio) -> "VOID": ...

class CHtml_LinkItem(CHtml_Item):
    self.m_nSerachIdx: "INT" = None
    self.m_nTextLen: "INT" = None
    self.m_pUniBuffer: "CUniBuffer" = None
    self.m_wstrFontName: "str" = None  # font name
    self.m_nFontSize: "INT" = None
    self.m_nFontAttr: "INT" = None
    self.m_fFontRatio: "float" = None  # font Ratio
    self.m_TextColor: "COLORREF" = None
    self.m_TextOriginColor: "COLORREF" = None
    self.m_BgColor: "COLORREF" = None
    self.m_pFont: "CGuiFont" = None
    self.m_bInverseColor: "BOOL" = None

    # Link
    self.m_wstrFileName: "str" = None
    self.m_nLinkIndex: "INT" = None
    self.m_nLinkType: "INT" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, TextColor, BgColor, dwAlign) -> "VOID": ...
    def SetText(self, pString, nPosX, nPosY, pFontName, nFontSize, nFontAttr, fFontRatio, TextColor, BgColor, dwAlign) -> "VOID": ...
    def GetText(self, arg1) -> "WCHAR": ...

    def SetInverseColor(self, bInverse) -> "BOOL": ...

    # Hyper Link
    def SetLink(self, nLinkType, nLinkIndex) -> "VOID": ...
    def SetLink(self, nLinkType, wstrFileName) -> "VOID": ...
    def SetLink(self, nLinkType, nLinkIndex, wstrFileName) -> "VOID": ...
    def GetLinkType(self) -> "INT": ...
    def GetLinkIndex(self) -> "INT": ...
    def GetLinkFilename(self) -> "str": ...

    def ResetItemDisposition(self, arg1) -> "VOID": ...
    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item": ...
    def ItemLineBottomSorting(self, nBottom) -> "VOID": ...
    def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID": ...

    # 스트링에 들어있는 UniBuffer의 글자 크기 하나하나를 리스트에 담는다.
    def GetItemRect(self, list) -> "VOID": ...

    def SetFontRatio(self, fRatio) -> "VOID": ...

class CHtml_PictureItem(CHtml_Item):
    # private:  (we are all consenting adults here)

    self.m_SnapShot: "PlaneSnapShot" = None
    self.m_pTexture: "CTexture" = None

    self.m_strPic: "str" = None
    self.m_nRenderPosX: "INT" = None
    self.m_nRenderPosY: "INT" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetPositionX(self, nPosX) -> "VOID": ...
    def SetPositionY(self, nPosY) -> "VOID": ...
    def SetPosition(self, nPosX, nPosY) -> "VOID": ...

    def SetPicture(self, pPic, nWidth, nHeight, nWrapAlign) -> "VOID": ...
    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item": ...
    def ItemLineBottomSorting(self, nBottom) -> "VOID": ...
    def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID": ...
    def OnPaint(self, rt) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...

#class CNtlFlasher;

class CHtml_FlashItem(CHtml_Item):
    # private:  (we are all consenting adults here)
    self.m_pFlash: "CFlash" = None
    self.m_strFlash: "str" = None
    self.m_nRenderPosX: "INT" = None
    self.m_nRenderPosY: "INT" = None
    self.m_bAutoRewind: "BOOL" = None
    self.m_nResizeType: "INT" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetPositionX(self, nPosX) -> "VOID": ...
    def SetPositionY(self, nPosY) -> "VOID": ...
    def SetPosition(self, nPosX, nPosY) -> "VOID": ...
    def SetPosition(self) -> "VOID": ...
    def Update(self, fElapsed) -> "VOID": ...

    def SetFlash(self, pFlash, nWidth, nHeight, nWrapAlign, nResizeType, bAutoRewind, bRender=False) -> "VOID": ...
    def ItemDisposition(self, rect, rtClipping, listItems, nLineIntervalY, bFixedTopBottom, bLineOver) -> "CHtml_Item": ...
    def ItemLineBottomSorting(self, nBottom) -> "VOID": ...
    def OnPrePaint(self, nOffsetX, nOffsetY, rect, pTexture) -> "VOID": ...
    def OnPaint(self, rt) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...


class CHtml_BackPicItem(CHtml_Item):
    # private:  (we are all consenting adults here)

    self.m_SnapShot: "PlaneSnapShot" = None
    self.m_pTexture: "CTexture" = None

    self.m_strPic: "str" = None
    self.m_nRenderPosX: "INT" = None
    self.m_nRenderPosY: "INT" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pComponent): ...
    def __del__(self): ...

    def SetPicture(self, pPic, nWidth, nHeight) -> "VOID": ...
    def OnBackPaint(self, rt) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...

END_GUI

# #endif
