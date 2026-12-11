# -*- coding: utf-8 -*-
"""
DboClient/Client/HLShopGiftGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/HLShopGiftGui.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

class CHLShopGiftGui(CNtlPLGui, RWS.CEventHandler):

    # private:  (we are all consenting adults here)

    self.m_srfBackground: "CWindowby3" = None

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMouseEnterItem: "gui.CSlot" = None
    self.m_slotMouseLeaveItem: "gui.CSlot" = None

    self.m_pstbTitle: "gui.CStaticBox" = None

    self.m_pdlgEachBuy: "gui.CDialog" = None
    self.m_ppnlBlackSlot: "gui.CPanel" = None
    self.m_surBackSlot: "CSurfaceGui" = None
    self.m_pstbItemName: "gui.CStaticBox" = None
    self.m_pstbItemInfo: "gui.CStaticBox" = None

    self.m_ppnlGiftInfoBack: "gui.CPanel" = None
    self.m_pstbSelectPlayer: "gui.CStaticBox" = None
    self.m_pstbCharacter: "gui.CStaticBox" = None

    self.m_ppnlCashInfoBack: "gui.CPanel" = None
    self.m_pstbRequireCashTitle: "gui.CStaticBox" = None
    self.m_ppnlRequireCashBack: "gui.CPanel" = None
    self.m_ppnlCashMark0: "gui.CPanel" = None
    self.m_pstbRequireCash: "gui.CStaticBox" = None
    self.m_pstbHaveCashTitle: "gui.CStaticBox" = None
    self.m_ppnlHaveCashBack: "gui.CPanel" = None
    self.m_ppnlCashMark1: "gui.CPanel" = None
    self.m_pstbHaveCash: "gui.CStaticBox" = None
    self.m_phtmlGuide: "gui.CHtmlBox" = None

    self.m_pbtnBuy: "gui.CButton" = None
    self.m_slotClickedBtnBuy: "gui.CSlot" = None

    self.m_pbtnRecharge: "gui.CButton" = None
    self.m_slotClickedBtnRecharge: "gui.CSlot" = None

    self.m_pbtnClose: "gui.CButton" = None
    self.m_slotClickedBtnClose: "gui.CSlot" = None

    self.m_pcbbHLSFriendList: "gui.CComboBox" = None
    self.m_slotSelectedOption: "gui.CSlot" = None

    self.m_pIpbTargetName: "gui.CInputBox" = None

    self.m_ItemSlot: "CRegularSlotGui" = None

    # private:  (we are all consenting adults here)

    self.m_hlsItemTblidx: "TBLIDX" = None
    self.m_bFriendSelected: "bool" = None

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

    def OnPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...

    def OnClickedBtnBuy(self, pComponent) -> None: ...
    def OnClickedBtnRecharge(self, pComponent) -> None: ...
    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnMouseEnterItem(self, pComponent) -> None: ...
    def OnMouseLeaveItem(self, pComponent) -> None: ...
    def OnSelectedFriend(self, nSelectIndex) -> None: ...

    # private:  (we are all consenting adults here)

    def ShowItemInfoWindow(self, bIsShow) -> None: ...
