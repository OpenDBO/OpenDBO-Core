# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_balloon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_balloon.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CBalloon
# Desc: 풍선 도움말.
#
# 2006.02.20 Peessi@hitel.net
#
# To Be Desired:
#	1. 글자수 초과하면 ...로 생략
#//////////////////////////////////////////////////////////////////////////////
# #ifndef __GUI_BALLOON_H__  (preprocessor? i barely know her)
__GUI_BALLOON_H__ = True

START_GUI

CBalloon_Generic = object  # forward declaration (python: "what is a forward declaration")

class CBalloon(CComponent):
    #! Construction & Destruction:
    # public:  (we are all consenting adults here)
    # Balloon Constructor
    def __init__(self, pParent, pSurfaceManager, bLeft=True, dwStyle=COMP_TEXT_VERTICAL_CENTER): ...

    def __init__(self, rtPos, pParent, pSurfaceManager, bLeft=True, dwStyle=COMP_TEXT_VERTICAL_CENTER): ...

    # Balloon Destructor
    def __del__(self, arg1): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #! Operations:
    # public:  (we are all consenting adults here)
    # 시작점. 풍선꼬리의 Left or Right Bottom
    def SetOrigin(self, nScreenX, nScreenY, bLeft=False) -> "VOID": ...  # 다음 Text입력까지 옮겨지지 않는다.
    def SetOriginNow(self, nScreenX, nScreenY, bLeft=False) -> "VOID": ...  # 바로 옮겨진다.
    def SetMargin(self, nMarginX, nMarginY) -> "VOID": ...

    # Balloon의 텍스쳐 버텍스 칼라설정.
    def SetBalloonColor(self, ucRed, ucGreen, ucBlue) -> "VOID": ...

    # Static Box관련 Interface
    def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...
    def SetText(self, number) -> "VOID": ...
    def AddText(self, text) -> "VOID": ...
    def AddText(self, text) -> "VOID": ...
    def AddText(self, number) -> "VOID": ...
    def Format(self, format, *args) -> "VOID": ...
    def AddFormat(self, format, *args) -> "VOID": ...
    def SetTextColor(self, color) -> "VOID": ...
    def SetEffectMode(self, nMode) -> "VOID": ...
    def SetEffectColor(self, color) -> "VOID": ...
    def SEtEffectValue(self, nValue) -> "VOID": ...
    def SetBkMode(self, nBkMode) -> "VOID": ...
    def SetBkColor(self, color) -> "VOID": ...
    def SetTextStyle(self, dwStyle) -> "VOID": ...
    def SetLineSpace(self, nLineSpace) -> "VOID": ...
    def SetMaxSize(self, nCX, nCY) -> "VOID": ...
    def SetMinSize(self, nCX, nCY) -> "VOID": ...

    def Clear(self) -> "VOID": ...

    # Outline 관련 Interface
    def AddSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL, surTail) -> "VOID": ...

    def SetLeftCX(self, nCX) -> "VOID": ...
    def SetRightCX(self, nCX) -> "VOID": ...
    def SetTopCY(self, nCY) -> "VOID": ...
    def SetBottomCY(self, nCY) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Callbacks:
    def OnSetOption(self, options) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pStaticBox: "CStaticBox" = None
    self.m_pImpl: "CBalloon_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc:
    def __init__(self, NULL, arg2):  # dissallow copy construction.
        return
    # friend class CBalloon_Generic  (python has no friends)

END_GUI

# #endif//__GUI_BALLOON_H__
