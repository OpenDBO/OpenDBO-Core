# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_combobox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_combobox_generic.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMBOBOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_COMBOBOX_GENERIC_H__ = True

START_GUI

class CComboBox_Generic:
    # public:  (we are all consenting adults here)
    #! Construction & Destruction:
    def __init__(self, pSelf): ...
    def __del__(self, arg1): ...

    #! Operation:
    def AddSurface(self, surface) -> "VOID": ...
    def ToggleList(self, arg1) -> "VOID": ...

    #! Signals:
    self.m_SigSelected: "CSignal_v1<INT>" = None
    CSignal_v2<BOOL,CComponent*> m_SigListToggled

    # private:  (we are all consenting adults here)

    #! CallBack:
    def OnAbsoluteClick(self, key) -> "VOID": ...
    def OnClick(self, key) -> "VOID": ...
    def OnItemSelect(self, nIndex) -> "VOID": ...

    def OnSetOption(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnResize(self, nOldCX, nOldCY) -> "VOID": ...

    self.m_SlotAbsoluteClick: "CSlot" = None
    self.m_SlotStaticClick: "CSlot" = None
    self.m_SlotButtonClick: "CSlot" = None
    self.m_SlotItemSelect: "CSlot" = None

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotResize: "CSlot" = None

    #! Variables:
    # public:  (we are all consenting adults here)
    self.m_listSurface: "list" = None
    # private:  (we are all consenting adults here)
    self.m_pComboBox: "CComboBox" = None

END_GUI

# #endif//__GUI_COMBOBOX_GENERIC_H__
