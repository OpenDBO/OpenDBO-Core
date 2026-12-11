# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_tooltip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_tooltip.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui::CToolTip
# Desc: ToolTip. CDynamicOutline, CStaticBox로 이루어져 있음.
#
#
# 2006.03.6 Peessi@hitel.net
#
# To Be Desired:
#	1. Popup 위치 변경. Component외부 영역으로 설정되어야 함.
#  2. Render Top 관련 설정. Renderer의 코드부터 수정해야함.
#  3. GUIManager에서 화면크기를 가져오도록.
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_TOOLTIP_H__  (preprocessor? i barely know her)
__GUI_TOOLTIP_H__ = True

START_GUI

CToolTip_Generic = object  # forward declaration (python: "what is a forward declaration")

class CToolTip(CComponent):
    # public:  (we are all consenting adults here)
    #! Constructors:
    def __init__(self, pParent, pSurfaceManager, dwStyle=0): ...
    def __init__(self, rtPos, pParent, pSurfaceManager, dwStyle=0): ...

    #! Destructor:
    def __del__(self, arg1): ...

    # public:  (we are all consenting adults here)
    #! Attributes:
    def IsOwnerComponent(self, pComp) -> "BOOL": ...

    #! Operations:

    # Override
    def Show(self, bShow=True */) -> "VOID": ...  # Tooltip은 일반 Component와 로직이 다르다.

    # ToolTip Interface
    def SetMargin(self, nMarginX, nMarginY) -> "VOID": ...  # ToolTip LT에서 StaticBoxLT 까지의 거리
    def SetMouseMargin(self, nMouseMarginX, nMouseMarginY) -> "VOID": ...  # 마우스포인터에서 ToolTip LT까지의 거리

    # Static Box Interface
    def CreateFontStd(self, pFaceName, nHeight, nAttributes) -> "VOID": ...
    def SetTextStyle(self, dwStyle) -> "VOID": ...
    def SetTextColor(self, color) -> "VOID": ...
    def SetBkColor(self, color) -> "VOID": ...
    def SetBkMode(self, nBkMode) -> "VOID": ...
    def SetEffectMode(self, nMode) -> "VOID": ...
    def SetEffectColor(self, color) -> "VOID": ...
    def SetEffectValue(self, nValue) -> "VOID": ...
    def SetMaxSize(self, nCX, nCY) -> "VOID": ...
    def SetMinSize(self, nCX, nCY) -> "VOID": ...

    # DynamicOutline Interface
    def AddSurfaces(self, surCenter, surLTC, surRTC, surLBC, surRBC, surLL, surTL, surRL, surBL) -> "VOID": ...
    def SetTextPosition(self, arg1) -> "VOID": ...  # Dynamic Outline Surface가 다 입력된 후에 실행.

    def ShowToolTip(self, text, pOwner, dwAlign=0) -> "VOID": ...
    def ShowToolTip(self, text, pOwner, dwAlign=0) -> "VOID": ...
    def HideToolTip(self, pOwner) -> "VOID": ...

    def UpdateMousePt(self, arg1) -> "VOID": ...

    def CheckOwnerCompHide(self, arg1) -> "VOID": ...

    #! Signals:

    # private:  (we are all consenting adults here)
    #! Callbacks:
    def OnSetOption(self, options) -> "VOID": ...

    self.m_SlotSetOptions: "CSlot" = None

    # protected:  (we are all consenting adults here)
    #! Variables:
    self.m_pStaticBox: "CStaticBox" = None

    self.m_pImpl: "CToolTip_Generic" = None

    #!etc:
    def __init__(self, copy): ...  # prevent construction by copy construction
    # friend class CToolTip_Generic  (python has no friends)

END_GUI

# #endif//__GUI_TOOLTIP_H__
