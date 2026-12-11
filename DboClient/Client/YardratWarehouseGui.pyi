# -*- coding: utf-8 -*-
"""
DboClient/Client/YardratWarehouseGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/YardratWarehouseGui.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

from NtlHlsItem import *  # noqa: F403 (it is fine)


class CYardratWarehouseGui(CNtlPLGui, RWS.CEventHandler):
    dYARDRAT_WAREHOUS_SLOTS_PER_PAGE = 52
    dHLS_WAREHOUSE_TAB_COUNT = 3

    @dataclass  # was a struct
    class sHLS_ITEM:
        self.sBrief: "sCASHITEM_BRIEF" = None
        self.itemTblidx: "TBLIDX" = None

    class eTAB_TYPE(IntEnum):
        eTAB_CONSUMABLE = auto()
        eTAB_CRAFT = auto()
        eTAB_EQUIPMENT = auto()

    # private:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None

    self.m_pstbCurrentPage: "gui.CStaticBox" = None
    self.m_pstbPageSlash: "gui.CStaticBox" = None
    self.m_pstbMaxPage: "gui.CStaticBox" = None

    self.m_pbtnExit: "gui.CButton" = None
    self.m_slotClickedBtnExit: "gui.CSlot" = None

    self.m_pTabButton: "gui.CTabButton" = None
    self.m_slotTab: "gui.CSlot" = None

    self.m_pbtnPrev: "gui.CButton" = None
    self.m_slotClickedBtnPrev: "gui.CSlot" = None

    self.m_pbtnNext: "gui.CButton" = None
    self.m_slotClickedBtnNext: "gui.CSlot" = None

    self.m_FocusEffect: "CSurfaceGui" = None
    self.m_bFocus: "bool" = None

    # private:  (we are all consenting adults here)

    self.m_slot = [None] * dYARDRAT_WAREHOUS_SLOTS_PER_PAGE  # was CRegularSlotGui[dYARDRAT_WAREHOUS_SLOTS_PER_PAGE]

    dict m_mapItems[dHLS_WAREHOUSE_TAB_COUNT]  # map because we can store "unlimited" items in each tab
    dict m_mapVisibleItems

    self.m_nCurTab: "int" = None
    self.m_nCurPage: "int" = None
    self.m_nMaxPage: "int" = None
    self.m_iMouseDownSlot: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    #! Operation
    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def HandleEvents(self, msg) -> None: ...

    # private:  (we are all consenting adults here)

    def LoadItems(self, byCount, aInfo) -> None: ...

    def AddItem(self, pBrief) -> None: ...
    def DelItem(self, qwProductId) -> None: ...

    def FocusEffect(self, bPush, iSlotIdx=-1) -> None: ...
    def PtinSlot(self, iX, iY) -> "int": ...

    def SetPage(self, nPage) -> None: ...
    def UpdateTabContent(self, nIndex) -> None: ...

    def RecreateSlots(self) -> None: ...

    def ShowItemInfoWindow(self, bIsShow, nSlot, pInfo) -> None: ...

    def GetItem(self, qwProductId) -> "sHLS_ITEM": ...
    def GetProductId(self, nSlot) -> "QWORD": ...

    def GetTabType(self, byItemType) -> "int": ...

    # private:  (we are all consenting adults here)

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...
    def OnMouseDown(self, key) -> None: ...
    def OnMouseUp(self, key) -> None: ...

    def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> None: ...


    def OnClickedBtnExit(self, pComponent) -> None: ...
    def OnClickedBtnPrev(self, pComponent) -> None: ...
    def OnClickedBtnNext(self, pComponent) -> None: ...
