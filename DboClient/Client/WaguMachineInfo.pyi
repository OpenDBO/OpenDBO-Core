# -*- coding: utf-8 -*-
"""
DboClient/Client/WaguMachineInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/WaguMachineInfo.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class CWaguMachineInfoGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    #! Operation
    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...


    # protected:  (we are all consenting adults here)

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnClickCloseBtn(self, pComponent) -> None: ...
    def OnMouseEnterWaguItem(self, pComponent) -> None: ...
    def OnMouseLeaveWaguItem(self, pComponent) -> None: ...

    def ShowItemInfoWindow(self, isShow, i) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_MachineIndex: "TBLIDX" = None
    self.m_CurSlotItemTblidx = [None] * 10  # was TBLIDX[10]

    self.m_slogClose: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint = [None] * 3  # was gui.CSlot[3]
    self.slotMouseEnterItem = [None] * 3  # was gui.CSlot[3]
    self.slotMouseLeaveItem = [None] * 3  # was gui.CSlot[3]

    self.m_btnClose: "gui.CButton" = None
    self.m_pnlTitleMark: "gui.CPanel" = None
    self.m_stbTextTitle: "gui.CStaticBox" = None
    self.m_stbMachineTitle: "gui.CStaticBox" = None
    self.m_stbProductList = [None] * 10  # was gui.CStaticBox[10]
    self.m_stbTextWinnerList: "gui.CStaticBox" = None
    self.m_stbWinnerName = [None] * 3  # was gui.CStaticBox[3]
    self.m_stbWinnerTry = [None] * 3  # was gui.CStaticBox[3]
    self.m_stbWinnerTime = [None] * 3  # was gui.CStaticBox[3]
    self.m_pnlSlotItem = [None] * 3  # was gui.CPanel[3]
    self.ItemSlot = [None] * 3  # was CRegularSlotGui[3]
