# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_font.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_font.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_FONT_H__  (preprocessor? i barely know her)
__GUI_FONT_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)

START_GUI

EZ_ATTR_BOLD = 1
EZ_ATTR_ITALIC = 2
EZ_ATTR_UNDERLINE = 4
EZ_ATTR_STRIKEOUT = 8

TEXT_UNDERLINE_SIZE = 1

class CGuiFont:
    # private:  (we are all consenting adults here)

    def AddRef(self, arg1) -> "VOID": ...
    def ReleaseRef(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, hDC, pFontName, strKey, nWidth, nHeight, nAttribute, bLogRes) -> "bool": ...
    def Unload(self, hDC) -> "VOID": ...

    def Getkey(self, arg1) -> "str": ...
    def GetFontName(self, arg1) -> "str": ...

    def GetWidth(self, arg1) -> "int": ...
    def GetHeight(self, arg1) -> "int": ...
    def GetInternal(self, arg1) -> "int": ...

    def GetTextSize(self, pString, nLen) -> "CPos": ...
    def GetTextWSize(self, pString, nLen) -> "CPos": ...
    def GetBlankTextSize(self, arg1) -> "CPos": ...

    def TextOut(self, pString, nX=0, nY=0) -> "CRectangle": ...
    def TextOutW(self, pString, nX=0, nY=0) -> "CRectangle": ...
    def TextOutW(self, nLen, pString, nX=0, nY=0) -> "CRectangle": ...

    def IsValid(self, arg1) -> "bool": ...

    def GetHdc(self, arg1) -> "HDC": ...
    def GetHFont(self, arg1) -> "HFONT": ...


    # private:  (we are all consenting adults here)

    self.m_strKey: "str" = None  # for reconstruction
    self.m_strFontName: "str" = None
    self.m_hDC: "HDC" = None
    self.m_hFont: "HFONT" = None
    self.m_nPtHeight: "int" = None  # points
    self.m_nPtWidth: "int" = None  # points
    self.m_nAttributes: "int" = None  # attributes
    self.m_bLogRes: "bool" = None
    self.m_dwWidth: "int" = None  # width
    self.m_dwHeight: "int" = None  # height
    self.m_dwInternal: "int" = None  # internal leading

    self.m_nRefCount: "int" = None

END_GUI

# #endif
