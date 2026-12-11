# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MascotRemoteSellGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MascotRemoteSellGui.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: MascotRemoteSellGui.h
# Abstract		: Sell cart opened by the mascot remote shop skill
#
# Desc         : Inventory items dropped on the cart are sold in one request,
# the server allows a single sale per skill use.

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Shared
from NtlItem import *  # noqa: F403 (it is fine)

# Client
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

class CMascotRemoteSellGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    #/ adds an inventory item to the cart, the whole stack
    def AddItem(self, hItem) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def OnClickedClose(self, pComponent) -> "VOID": ...
    def OnClickedSell(self, pComponent) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    def PtInSlot(self, iX, iY) -> "RwInt32": ...
    def RemoveItem(self, iSlot) -> "VOID": ...
    def ClearAll(self, arg1) -> "VOID": ...
    def RefreshTotal(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pExitButton: "gui.CButton" = None
    self.m_pSellButton: "gui.CButton" = None
    self.m_pTotalSellMoney: "gui.CStaticBox" = None

    self.m_slotExit: "gui.CSlot" = None
    self.m_slotSell: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_Slot = [None] * NTL_MAX_SELL_SHOPPING_CART  # was CRegularSlotGui[NTL_MAX_SELL_SHOPPING_CART]
    self.m_ahItem = [None] * NTL_MAX_SELL_SHOPPING_CART  # was SERIAL_HANDLE[NTL_MAX_SELL_SHOPPING_CART]
    self.m_SellBar: "CSurfaceGui" = None
    self.m_surFocus: "CSurfaceGui" = None
    self.m_iFocusSlot: "RwInt32" = None
