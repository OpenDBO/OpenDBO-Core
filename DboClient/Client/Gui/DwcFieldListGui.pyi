# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcFieldListGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcFieldListGui.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcFieldListGui.h
# Abstract		: Dragon World Challenge entry list of the dwc npc
#
# Desc			: port of the tw CDwcFieldListGui (DWC_FieldList.frm, dialog 0x97)
# one button per dwc the server lists, the meter shows how busy it is

# #ifndef __DWC_FIELDLIST_GUI_H__  (preprocessor? i barely know her)
__DWC_FIELDLIST_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# shared
from NtlDWC import *  # noqa: F403 (it is fine)

dDWC_FIELDLIST_METER_COUNT = 5

class CDwcFieldListGui(CNtlPLGui, RWS.CEventHandler):
    @dataclass  # was a struct
    class sFIELD_ITEM:
        self.dwcTblidx: "TBLIDX" = None
        self.pButton: "gui.CButton" = None
        self.apHalfMeter = [None] * dDWC_FIELDLIST_METER_COUNT  # was gui.CPanel[dDWC_FIELDLIST_METER_COUNT]  #/< tw: srfFieldStateLevel1
        self.apFullMeter = [None] * dDWC_FIELDLIST_METER_COUNT  # was gui.CPanel[dDWC_FIELDLIST_METER_COUNT]  #/< tw: srfFieldStateLevel2
        self.slotClicked: "gui.CSlot" = None
        self.uiLastClickTime: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetFieldList(self, byWorldCount, pInfo) -> "VOID": ...
    def ClearFieldList(self, arg1) -> "VOID": ...
    def SetMeter(self, pItem, wUseCount) -> "VOID": ...
    def PositionAlign(self, arg1) -> "VOID": ...

    def OnClickItem(self, pComponent) -> "VOID": ...
    def OnClickExit(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, iValue) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...

    self.m_slotClickExit: "gui.CSlot" = None
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotMouseWheel: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None
    self.m_ppnlFieldList: "gui.CPanel" = None
    self.m_pscbScroll: "gui.CScrollBar" = None
    self.m_pbtnExit: "gui.CButton" = None

    list m_vecItem

    self.m_hNPCSerial: "RwUInt32" = None
    self.m_byRemainCount: "RwUInt8" = None
    self.m_iListTop: "RwInt32" = None  #/< y of pnlFieldList without the scroll

# #endif//__DWC_FIELDLIST_GUI_H__
