# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_staticbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_staticbox.h` (157 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CStaticBox
# Desc: Text를 표현한다.
#
# Created by jhssugi@ntl-inc.com
# 2006.02.13 Peessi@hitel.net
#			  - Text에 따라 사이즈가 동적으로 변함.
#			  - '/n' 으로 계행이 가능해짐.
#
# To Be Desired:
#	1. 동적변환시 Texture를 사이즈에 맞추어 늘려찍고 있음. 공통화작업 필요.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_STATICBOX_H__  (preprocessor? i barely know her)
__GUI_STATICBOX_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CStaticBox_Generic = object  # forward declaration (python: "what is a forward declaration")

#: OutputBox component
class CStaticBox(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)

    #: OutputBox Constructor
    def __init__(self, pParent, pSurfaceManager, dwStyle=0, bDynamic=False): ...

    #: OutputBox Constructor
    def __init__(self, rtRect, pParent, pSurfaceManager, dwStyle=0, bDynamic=False): ...

    #: OutputBox Destructor
    def __del__(self): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Returns the surface used.
    def GetSurface(self, arg1) -> "list": ...

    #: Returns Current String
    def GetText(self, arg1) -> "str": ...

    #: Gets Fit Size To String
    def GetFitWidthToString(self, arg1) -> "INT": ...

    #: Gets Fit Size to String ( Height )
    def GetFitHeightToString(self, arg1) -> "INT": ...

    #: Get String Line Count
    def GetLineCount(self, arg1) -> "INT": ...

    #! Operations:
    # public:  (we are all consenting adults here)

    def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID": ...

    def SetText(self, text) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...

    def SetText(self, number) -> "VOID": ...
    def SetText(self, number) -> "VOID": ...

    def AddText(self, text) -> "VOID": ...
    def AddText(self, text) -> "VOID": ...

    def AddText(self, number) -> "VOID": ...
    def AddText(self, number) -> "VOID": ...

    #: Sets the line edit contents to a plain text containing formated string.
    def Format(self, format, *args) -> "VOID": ...
    def AddFormat(self, format, *args) -> "VOID": ...

    def Format(self, text, *args) -> "VOID": ...
    def AddFormat(self, text, *args) -> "VOID": ...

    #: Sets string color
    def SetTextColor(self, color, bRedraw=False) -> "VOID": ...

    #: Sets string color
    def SetTextColor(self, color, bkcolor, nBkMode, bRedraw=False) -> "VOID": ...

    #: Sets Effect mode
    def SetEffectMode(self, nMode, bRedraw=False) -> "VOID": ...

    #: Sets Effect color
    def SetEffectColor(self, color, bRedraw=False) -> "VOID": ...

    #: Sets Effect value
    def SetEffectValue(self, nValue, bRedraw=False) -> "VOID": ...

    #: Sets BackGround Color
    def SetBkColor(self, bkcolor, bRedraw=False) -> "VOID": ...

    #: Sets BackGround Mode
    def SetBkMode(self, nBkMode, bRedraw=False) -> "VOID": ...

    #: Set string alpha
    def SetTextAlpha(self, ucAlpha, bRedraw=False) -> "VOID": ...

    #: Set Alpha By Ratio
    def SetTextAlphaByRatio(self, ucAlpha, bRedraw=False) -> "VOID": ...

    #: Sets Text Align
    def SetTextStyle(self, dwStyle, bRedraw=False) -> "VOID": ...

    #: Sets Margin
    def SetMargin(self, nMarginX, nMarginY, bRedraw=False) -> "VOID": ...

    #: Sets LineSpace
    def SetLineSpace(self, nLineSpace, bRedraw=False) -> "VOID": ...

    #: Sets Dynamic Attribute
    def SetDynamicMaxSize(self, nCX, nCY) -> "VOID": ...
    def SetDynamicMinSize(self, nCX, nCY) -> "VOID": ...

    #: Redraw
    def Redraw(self, arg1) -> "VOID": ...

    #: Syntactic sugar for set_text("").
    def Clear(self) -> "VOID": ...

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    #! Signals:

    # private:  (we are all consenting adults here)
    #! Callbacks:
    def OnPaint(self, arg1) -> "VOID": ...
    def ResizeSurface(self, arg1) -> "VOID": ...
    def OnSetOptions(self, options) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pImpl: "CStaticBox_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc:
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return


END_GUI

# #endif
