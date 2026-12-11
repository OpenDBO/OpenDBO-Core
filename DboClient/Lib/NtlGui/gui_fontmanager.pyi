# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_fontmanager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_fontmanager.h` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CFontmanager
# Desc: Text를 표현한다.
#
# Created by jhssugi@ntl-inc.com
# 2007.01.26 Peessi@hitel.net
#
# To Be Desired:
#	1. 폰트를 보안을 위하여 파일로 읽지말고 메모리로 읽는 것으로.
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_FONTMANAGER_H__  (preprocessor? i barely know her)
__GUI_FONTMANAGER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)

g_FontTime: "LARGE_INTEGER" = None

START_GUI

GUI_FONT_OUTLINE_MAXVALUE = 4

CGuiFont = object  # forward declaration (python: "what is a forward declaration")
CTexture = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class _stGUIFONTINFO:
    self.strFilename: "str" = None
    self.strFontname: "str" = None

class CFontManager:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Initialize(self, pFilename) -> "bool": ...
    def Terminate(self, arg1) -> "VOID": ...

    def CreateGuiFont(self, pFontName, nHeight, nAttribute) -> "CGuiFont": ...
    def DeleteGuiFont(self, pFont) -> "VOID": ...

    def BitmapToTexture(self, pTexture, rect, textcolor, nEffectMode=TE_NONE, effectcolor=0, nEffectValue=0, bUseBgColor=False, bgcolor=0) -> "VOID": ...
    def BitmapToTexture(self, pTexture, rtSrc, rtDest, textcolor, nEffectMode=TE_NONE, effectcolor=0, nEffectValue=0, bUseBgColor=False, bgcolor=0) -> "VOID": ...

    def SetBitmapDCWidth(self, nDCWidth) -> "VOID": ...
    def SetBitmapDCHeight(self, nDCHeight) -> "VOID": ...
    def GetBitmapDCWidth(self, arg1) -> "int": ...
    def GetBitmapDCHeight(self, arg1) -> "int": ...

    # private:  (we are all consenting adults here)
    def CreateBitmapDC(self, arg1) -> "VOID": ...
    def ReleaseBitmapDC(self, arg1) -> "VOID": ...

    def GetKey(self, pFontName, nWidth, nHeight, nAttribute) -> "str": ...
    def Find(self, strKey) -> "CGuiFont": ...

    def RegisterFont(self, strFontFilename, strFontname, strDefinename) -> "BOOL": ...
    def UnRegisterFont(self, strDefinename, bDelIter=True) -> "VOID": ...
    def GetFontInfo(self, strDefinename) -> "stGUIFONTINFO": ...

    def ParseFontData(self, pFilename) -> "BOOL": ...

    # Image Processing
    def GetOutlineAlpha(self, nEffectValue, nX, nY, byAlpha) -> "BYTE": ...

    def SetBlendedPixel(self, pDest, byAlpha, dwColor) -> "VOID": ...
    def SetBlendedPixel(self, pDest, byAlpha, byRed, byGreen, byBlue) -> "VOID": ...
    def SetPixel(self, pDest, byAlpha, dwColor) -> "VOID": ...
    def SetPixel(self, pDest, byAlpha, byRed, byGreen, byBlue) -> "VOID": ...
    def GetRevisedAlpha(self, pBitmap, nEffectMode) -> "BYTE": ...

    # private:  (we are all consenting adults here)

    self.m_hDC: "HDC" = None
    self.m_hbmBitmap: "HBITMAP" = None
    self.m_hbmOldBitmap: "HBITMAP" = None
    self.m_pBitmapBits: "DWORD" = None
    self.m_nDCWidth: "int" = None
    self.m_nDCHeight: "int" = None
    self.m_nDCShift: "int" = None

    dict m_mapFont  # 폰트키
    self.m_mapFontResource: "dict" = None  # 정의된폰트이름. 폰트실제이름.

    self.m_pOutlineMatrix = [None] * GUI_FONT_OUTLINE_MAXVALUE  # was FLOAT[GUI_FONT_OUTLINE_MAXVALUE]
    self.m_nOutlineMatrixIndex = [None] * GUI_FONT_OUTLINE_MAXVALUE  # was INT[GUI_FONT_OUTLINE_MAXVALUE]

g_FontMgr: "CFontManager" = None

def GetGuiFontManager(arg0) -> "CFontManager": ...

END_GUI

# #endif
