# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_mdstaticbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_mdstaticbox_item.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_MDSTATICBOX_ITEM_H__  (preprocessor? i barely know her)
__GUI_MDSTATICBOX_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

class CMDStaticBox_Item:
    # public:  (we are all consenting adults here)
    #! Variables
    self.m_wstrText: "str" = None  # Item의 Text, 실제 Data
    self.m_strName: "str" = None  # Item의 ID

    self.m_nPosX: "INT" = None
    self.m_nPosY: "INT" = None  # Item의 Left, Top
    self.m_nCX: "INT" = None
    self.m_nCY: "INT" = None  # Item의 Width, Height

    self.m_colorText: "COLORREF" = None
    self.m_dwStyle: "DWORD" = None

    self.m_colorEffect: "COLORREF" = None
    self.m_nEffectMode: "INT" = None
    self.m_nEffectValue: "INT" = None

    self.m_bAttachPrevLine: "BOOL" = None  # 상위 라인 끝에서 시작.

    self.m_dwFontIndex: "DWORD" = None  # Item의 폰트 인덱스.

    list m_listChildItem  # 자식 Item

    #! Constructor & Destructor
    def __init__(self):
        m_wstrText = L""
        m_nPosX = m_nPosY = m_nCX = m_nCY = 0
        m_colorText = DEFAULT_TEXTCOLOR
        m_dwStyle = COMP_TEXT_LEFT
        m_bAttachPrevLine = False
        m_dwFontIndex = 0
        m_colorEffect = DEFAULT_TEXTEFFECTCOLOR
        m_nEffectMode = DEFAULT_TEXTEFFECTMODE
        m_nEffectValue = 0

    def __init__(self, pString, pName, nX, nY, nCX, nCY, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle, bAttachPrevLine=False):
        m_wstrText = pString
        m_strName = pName

        m_nPosX = nX
        m_nPosY = nY
        m_nCX = nCX
        m_nCY = nCY

        m_colorText = colorText
        m_colorEffect = colorEffect
        m_nEffectMode = nEffectMode
        m_nEffectValue = nEffectValue
        m_dwStyle = dwStyle
        m_bAttachPrevLine = bAttachPrevLine
        m_dwFontIndex = dwFontIndex

    def __del__(self):
        ClearSubItem()

    #! Operation:
    def SetPos(self, nX, nY) -> "VOID":
        m_nPosX = nX
        m_nPosY = nY

    def SetSize(self, nCX, nCY) -> "VOID":
        m_nCX = nCX
        m_nCY = nCY

    def SetValue(self, pString, dwFontIndex, colorText, colorEffect, nEffectMode, nEffectValue, dwStyle, bAttachPrevLine=False) -> "VOID":
        m_wstrText = pString

        m_colorText = colorText
        m_colorEffect = colorEffect
        m_nEffectMode = nEffectMode
        m_nEffectValue = nEffectValue
        m_dwStyle = dwStyle
        m_bAttachPrevLine = bAttachPrevLine
        m_dwFontIndex = dwFontIndex

    def AddItem(self, pItem) -> "VOID":
        m_listChildItem.push_back( pItem )

    def ClearSubItem(self, arg1) -> "VOID":
        list.iterator it

        for it in range(m_listChildItem.begin(), m_listChildItem.end()):
            NTL_DELETE( *it )

        m_listChildItem.clear()


END_GUI

# #endif
