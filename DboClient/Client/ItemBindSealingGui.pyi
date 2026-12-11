# -*- coding: utf-8 -*-
"""
DboClient/Client/ItemBindSealingGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/ItemBindSealingGui.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

from SlotGui import *  # noqa: F403 (it is fine)

class CItemBindSealingGui(CNtlPLGui, RWS.CEventHandler):

    # protected:  (we are all consenting adults here)

    # MAIN
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pBtnSeal: "gui.CButton" = None

    self.m_pFlash: "gui.CFlash" = None
    self.m_pSlotSealSuccessEffectEnd: "gui.CSlot" = None

    self.m_stbItemTitleText: "gui.CStaticBox" = None
    self.m_stbItemDescText: "gui.CStaticBox" = None
    self.m_stbCardTitleText: "gui.CStaticBox" = None
    self.m_stbCardDescText: "gui.CStaticBox" = None
    self.m_stbMatchNotice: "gui.CStaticBox" = None
    self.m_stbNeedCoinText: "gui.CStaticBox" = None
    self.m_stbCardCoinText: "gui.CStaticBox" = None

    self.m_pnlItemSlot: "gui.CPanel" = None
    self.m_pnlCardSlot: "gui.CPanel" = None
    self.m_pnlItemSealedSlot: "gui.CPanel" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnSeal: "gui.CSlot" = None

    self.m_srfItemUpgradeItemEffect: "gui.CSurface" = None
    self.m_srfItemUpgradeStoneEffect: "gui.CSurface" = None
    self.m_srfItemUpgradeMouseMove: "gui.CSurface" = None

    self.m_AttachItemSlot: "CRegularSlotGui" = None
    self.m_AttachSealItemSlot: "CRegularSlotGui" = None
    self.m_SealedItemSlot: "CRegularSlotGui" = None

    self.m_slotMovePnlAttachItem: "gui.CSlot" = None
    self.m_slotPaintPnlAttachItem: "gui.CSlot" = None
    self.m_slotMouseDownPnlAttachItem: "gui.CSlot" = None
    self.m_slotMouseUpPnlAttachItem: "gui.CSlot" = None
    self.m_slotMouseEnterPnlAttachItem: "gui.CSlot" = None
    self.m_slotMouseLeavePnlAttachItem: "gui.CSlot" = None


    self.m_slotMovePnlAttachSealCoinItem: "gui.CSlot" = None
    self.m_slotPaintPnlAttachSealCoinItem: "gui.CSlot" = None
    self.m_slotMouseDownPnlAttachSealCoinItem: "gui.CSlot" = None
    self.m_slotMouseUpPnlAttachSealCoinItem: "gui.CSlot" = None
    self.m_slotMouseEnterPnlAttachSealCoinItem: "gui.CSlot" = None
    self.m_slotMouseLeavePnlAttachSealCoinItem: "gui.CSlot" = None


    self.m_slotMovePnlSealedItem: "gui.CSlot" = None
    self.m_slotPaintPnlSealedItem: "gui.CSlot" = None
    self.m_slotMouseUpPnlSealedItem: "gui.CSlot" = None
    self.m_slotMouseEnterPnlSealedItem: "gui.CSlot" = None
    self.m_slotMouseLeavePnlSealedItem: "gui.CSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, msg) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnSeal(self, pComponent) -> None: ...

    def OnPaintPnlAttachItem(self) -> None: ...
    def OnMovePnlAttachItem(self, iOldX, iOldY) -> None: ...
    def OnMouseDownPnlAttachItem(self, key) -> None: ...
    def OnMouseUpPnlAttachItem(self, key) -> None: ...
    def OnMouseEnterPnlAttachItem(self, pComponent) -> None: ...
    def OnMouseLeavePnlAttachItem(self, pComponent) -> None: ...


    def OnPaintPnlAttachSealCoinItem(self) -> None: ...
    def OnMovePnlAttachSealCoinItem(self, iOldX, iOldY) -> None: ...
    def OnMouseDownPnlAttachSealCoinItem(self, key) -> None: ...
    def OnMouseUpPnlAttachSealCoinItem(self, key) -> None: ...
    def OnMouseEnterPnlAttachSealCoinItem(self, pComponent) -> None: ...
    def OnMouseLeavePnlAttachSealCoinItem(self, pComponent) -> None: ...


    def OnPaintPnlSealedItem(self) -> None: ...
    def OnMovePnlSealedItem(self, iOldX, iOldY) -> None: ...
    def OnMouseUpPnlSealedItem(self, key) -> None: ...
    def OnMouseEnterPnlSealedItem(self, pComponent) -> None: ...
    def OnMouseLeavePnlSealedItem(self, pComponent) -> None: ...

    # tw: sealing a mascot, opened by right clicking a mascot seal kit
    def OpenMascotSeal(self, hSealKit) -> None: ...
    def SetSealMascot(self, byMascotIndex) -> None: ...  # picked in the mascot window
    def IsMascotMode(self) -> "RwBool":
        return m_bMascotMode

    # private:  (we are all consenting adults here)

    def SetItem(self, hItem, uiPlace=0, uiPos=0) -> None: ...
    def SetSealItem(self, hItem, uiPlace=0, uiPos=0, uiStackCount=0) -> None: ...
    def SetSealedItem(self, hItem) -> None: ...

    def UnsetItems(self) -> None: ...

    def UpdateSealCoinsAfterSealing(self) -> None: ...

    def CheckReady(self) -> None: ...

    def ShowItemInfoWindow(self, bIsShow) -> None: ...
    def ShowSealItemInfoWindow(self, bIsShow) -> None: ...
    def ShowSealedItemInfoWindow(self, bIsShow) -> None: ...

    def SetCoinCount(self, byVal) -> None: ...
    def SetNeedCoinCount(self, byVal) -> None: ...

    def OnSealSuccessEffectEnd(self, pComponent) -> None: ...

    def SetMode(self, bMascotMode) -> None: ...
    def SetMascotSealKit(self, hItem) -> None: ...
    def ClearSealMascot(self) -> None: ...
    def RefreshMascotSealKit(self) -> None: ...
    def OnClickedBtnSealMascot(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_bIsSealReady: "bool" = None
    self.m_byRequiredCoin: "BYTE" = None
    self.m_byHasCoin: "BYTE" = None

    self.m_sItem: "sITEM_POSITION_DATA" = None
    self.m_sSealCoinItem: "sITEM_POSITION_DATA" = None

    self.m_bMascotMode: "RwBool" = None
    self.m_byMascotIndex: "BYTE" = None
