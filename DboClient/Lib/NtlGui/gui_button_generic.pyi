# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_button_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_button_generic.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_BUTTON_GENERIC_H__  (preprocessor? i barely know her)
__GUI_BUTTON_GENERIC_H__ = True

from gui_button import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)


START_GUI

class CButton_Generic:
    # public:  (we are all consenting adults here)

    def __init__(self, pSelf, bToggleMode): ...
    def __del__(self): ...

    self.m_pButton: "CButton" = None

    def OnSetOptions(self, options) -> "VOID": ...
    def OnKeyDown(self, arg1, arg2, CKey) -> "VOID": ...
    def OnKeyUp(self, arg1, arg2, CKey) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMouseDown(self, CKey) -> "VOID": ...
    def OnMouseUp(self, CKey) -> "VOID": ...
    def OnMouseMove(self, nKey, nX, nY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnSetColor(self, byRed, byGreen, byBlue) -> "VOID": ...
    def OnSetAlpha(self, ucAlpha) -> "VOID": ...

    self.m_stlSurfaceUp: "list" = None
    self.m_stlSurfaceDown: "list" = None
    self.m_stlSurfaceFocus: "list" = None
    self.m_stlSurfaceDisabled: "list" = None
    self.m_pRenderSurface: "list" = None
    self.m_surMask: "CSurface" = None

    self.m_bToggled: "bool" = None
    self.m_bToggleMode: "bool" = None
    self.m_bMouseEnter: "BOOL" = None
    self.m_bClickEnable: "BOOL" = None  # Component 자체의 Enable이 아닌 button만의 Enable 모든 메세지는 허용하나 단지 클릭만 되지 않는다.
    self.m_bEnableMouseCapture: "BOOL" = None  # MouseDown시 MouseCapture를 할지 여부.

    self.m_colorTextUpColor: "COLORREF" = None  # 각 텍스트 색.
    self.m_colorTextDownColor: "COLORREF" = None
    self.m_colorTextFocusColor: "COLORREF" = None
    self.m_colorTextDisableColor: "COLORREF" = None
    self.m_ucTextUpAlpha: "BYTE" = None  # 각 텍스트 알파.
    self.m_ucTextDownAlpha: "BYTE" = None
    self.m_ucTextFocusAlpha: "BYTE" = None
    self.m_ucTextDisableAlpha: "BYTE" = None

    self.m_nTextDownCoordDiffX: "INT" = None  # 버튼다운시 텍스트 변화.
    self.m_nTextDownCoordDiffY: "INT" = None

    self.m_nTextCoordX: "INT" = None  # 버튼 내 Text위치
    self.m_nTextCoordY: "INT" = None

    self.m_strFocusSound: "str" = None
    self.m_strClickSound: "str" = None
    self.m_strDisableSound: "str" = None

    CSignal_v2<CComponent*,bool> m_SigToggled
    CSignal_v1<CComponent*> m_SigClicked
    CSignal_v1<CComponent*> m_SigPressed
    CSignal_v1<CComponent*> m_SigReleased
    CSignal_v2<CComponent*,bool> m_SigFocused

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotKeyDown: "CSlot" = None
    self.m_SlotKeyUp: "CSlot" = None
    self.m_SlotMouseLeave: "CSlot" = None
    self.m_SlotMouseDown: "CSlot" = None
    self.m_SlotMouseUp: "CSlot" = None
    self.m_SlotMouseMove: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_slotSetAlpha: "CSlot" = None
    self.m_slotSetColor: "CSlot" = None

    # public:  (we are all consenting adults here)

    self.m_pMaskImage: "RwImage" = None

    # mask 그림에서 유효하지 않은 영역이가?
    def PtInMask(self, nX, nY) -> "bool": ...
    def PtInValidRegion(self, nX, nY) -> "BOOL": ...
    def CreateMaskImage(self, pFileName) -> "VOID": ...
    def SetRenderSurface(self, arg1) -> "VOID": ...
    def SetMouseEnter(self, bMouseEnter) -> "VOID": ...

END_GUI

# #endif
