# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmlbox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmlbox.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CHtmlBox
# Desc: html 문서를 읽어 들여, html 문법에 맞게 표현을 한다.
#
#
# 2006.10.12 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_HTMLBOX_H__  (preprocessor? i barely know her)
__GUI_HTMLBOX_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

#////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Unicode

CHtmlBox_Generic = object  # forward declaration (python: "what is a forward declaration")

class CHtmlBox(CComponent):
    # public:  (we are all consenting adults here)
    #! Construction & Destruction:
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtRect, pParent, pSurfaceManager, nScrollBarWidth=DEFAULT_SLIDER_WIDTH): ...
    def __del__(self, arg1): ...

    def SetHtmlFromFile(self, pFileName) -> "VOID": ...
    def SetHtmlFromFile(self, pFileName) -> "VOID": ...

    def SetHtmlFromMemory(self, pMemory, nSize) -> "VOID": ...  # MultiByte
    def SetHtmlFromMemory(self, pMemory, nSize) -> "VOID": ...  # Unicode

    def Clear(self, arg1) -> "VOID": ...

    #: Set text ratio
    def SetFontRatio(self, fRatio) -> "BOOL": ...

    #: Sets text align
    def SetStyle(self, dwStyle) -> "VOID": ...

    #: Sets text line space
    def SetLineSpace(self, nSpace) -> "VOID": ...

    #: Sets text background color
    def SetTextBackgroundColor(self, color) -> "VOID": ...

    #: Sets the surface.
    def AddSurface(self, Surface) -> "VOID": ...

    def AddScrollSurface(self, surDecreaseUp, surDecreaseDown, surDecreaseFocus, surDecreaseDisable, surIncreaseUp, surIncreaseDown, surIncreaseFocud, surIncreaseDisable, surSlider, surLayout) -> "VOID": ...

    def GetScrollBar(self, arg1) -> "CScrollBar": ...

    # Interval Text 인터페이스
    # public:  (we are all consenting adults here)
    def SetIntervalTextEnable(self, fIntervalTime) -> "VOID": ...  # 모드 : 출력 간격 시간
    def SetIntervalTextDisable(self) -> "VOID": ...  # 모드 해제

    def Update(self, fElapsedTime) -> "VOID": ...  # Update

    def GetIntervalPageNums(self, arg1) -> "INT": ...  # 페이지 갯수
    def GetCurrentPage(self, arg1) -> "INT": ...  # 현재 페이지 번호 0~

    def SetNextPage(self, arg1) -> "BOOL": ...  # 다음 페이지
    def SetPrevPage(self, arg1) -> "BOOL": ...  # 이전 페이지
    def SetSkipPage(self, arg1) -> "BOOL": ...  # 현재 페이지 Skip

    def SetPlayPage(self, nPage) -> "BOOL": ...  # nPage 플레이

    def SetPause(self, bPause=True) -> "VOID": ...  # 일시 멈춤
    def SetImmediate(self, bImmediate=True) -> "VOID": ...  # 즉각 출력

    def SetPresentNum(self, nNum) -> "VOID": ...  # 출력되는 글자의 갯수(한번에)
    def GetPresentNum(self) -> "INT": ...

    #! signals
    def SigPageDone(self) -> "CSignal_v1<int>": ...  # 페이지가 완료되었을 때 발생

    # private:  (we are all consenting adults here)
    #! Implementation
    def CalcScrollBarRect(self, prtScrollBar, nScrollBarWidth) -> "VOID": ...

    #! Callback
    def OnSetOption(self, options) -> "VOID": ...
    def OnResize(self, nCx, nCy) -> "VOID": ...

    self.m_slotSetOptions: "CSlot" = None
    self.m_SlotResize: "CSlot" = None

    #! Variables
    self.m_pScrollBar: "CScrollBar" = None

    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return
    self.m_pImpl: "CHtmlBox_Generic" = None
    # friend class CHtmlBox_Generic  (python has no friends)

END_GUI

# #endif
