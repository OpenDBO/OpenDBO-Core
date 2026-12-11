# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_mdstaticbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_mdstaticbox.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CMDStaticBox
# Desc: 하나의 텍스쳐 이미지로 찍고 싶은 곳에
#       다양한 형태의 폰트, 색으로 텍스트를 찍을 수 있다.
#
#
# 2006.04.12 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_MDSTATICBOX_H__  (preprocessor? i barely know her)
__GUI_MDSTATICBOX_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CMDStaticBox_Generic = object  # forward declaration (python: "what is a forward declaration")

class CMDStaticBox(CComponent):
    # public:  (we are all consenting adults here)
    #! Construction & Destruction:
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtRect, pParent, pSurfaceManager): ...
    def __del__(self, arg1): ...

    #! Operations:
    def SetDefaultTextStyle(self, dwStyle) -> "VOID": ...
    def SetDefaultTextColor(self, color) -> "VOID": ...
    def SetDefaultEffectColor(self, color) -> "VOID": ...
    def SetDefaultEffectMode(self, nMode) -> "VOID": ...
    def SetDefaultEffectValue(self, nValue) -> "VOID": ...
    def SetDefaultFont(self, dwFontIndex) -> "VOID": ...

    def SetBkColor(self, color, bRedraw=True) -> "VOID": ...
    def SetBkMode(self, nMode, bRedraw=True) -> "VOID": ...

    def SetMinSize(self, nCX, nCY) -> "VOID": ...  # 최소사이즈
    def SetMarginX(self, nMarginX) -> "VOID": ...  # 가로여백
    def SetMarginY(self, nMarginY) -> "VOID": ...  # 새로여백
    def SetInterval(self, nInterval) -> "VOID": ...  # 줄간

    def SetBlankLine(self, nCY=-1) -> "VOID": ...  # Default일 경우 Default높이 값으로.

    def AddFont(self, pFontName, nHeight, nAttributes=0) -> "INT": ...

    # Cursor의 위치에 따라 순차적으로 아래행으로 찍는다.
    def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, nX=0, bAttachPrevLine=False) -> "VOID": ...
    def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX=0, bAttachPrevLine=False) -> "VOID": ...

    def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, nX=0, bAttachPrevLine=False) -> "VOID": ...
    def SetItem(self, szText, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX=0, bAttachPrevLine=False) -> "VOID": ...

    def SetItem(self, nNumber, szName, dwFontIndex, dwStyle, colorText, nX=0, bAttachPrevLine=False) -> "VOID": ...
    def SetItem(self, nNumber, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX=0, bAttachPrevLine=False) -> "VOID": ...

    def Format(self, szName, dwFontIndex, dwStyle, colorText, nX, bAttachPrevLine, format, *args) -> "VOID": ...
    def Format(self, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX, bAttachPrevLine, format, *args) -> "VOID": ...

    def Format(self, szName, dwFontIndex, dwStyle, colorText, nX, bAttachPrevLine, format, *args) -> "VOID": ...
    def Format(self, szName, dwFontIndex, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, nX, bAttachPrevLine, format, *args) -> "VOID": ...

    # X,Y좌표를 지정하여 찍는 함수.
    def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText) -> "VOID": ...
    def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue) -> "VOID": ...

    def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText) -> "VOID": ...
    def SetItemXY(self, szText, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue) -> "VOID": ...

    def SetItemXY(self, nNumber, szName, dwFontIndex, nX, nY, dwStyle, colorText) -> "VOID": ...
    def SetItemXY(self, nNumber, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue) -> "VOID": ...

    def FormatXY(self, szName, dwFontIndex, nX, nY, dwStyle, colorText, format, *args) -> "VOID": ...
    def FormatXY(self, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, format, *args) -> "VOID": ...

    def FormatXY(self, szName, dwFontIndex, nX, nY, dwStyle, colorText, format, *args) -> "VOID": ...
    def FormatXY(self, szName, dwFontIndex, nX, nY, dwStyle, colorText, colorEffect, nEffectMode, nEffectValue, format, *args) -> "VOID": ...

    def DeleteItem(self, szName) -> "VOID": ...

    def Clear(self, arg1) -> "VOID": ...

    def DrawItem(self, arg1) -> "VOID": ...  # Trigger

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pImpl: "CMDStaticBox_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return

    # friend class CMDStaticBox_Generic  (python has no friends)

END_GUI

# #endif
