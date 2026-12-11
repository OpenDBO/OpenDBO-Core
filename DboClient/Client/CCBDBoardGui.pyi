# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDBoardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/CCBDBoardGui.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

class CCCBDBoardGui(CNtlPLGui, RWS.CEventHandler):

    # private:  (we are all consenting adults here)

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_psttTitle: "gui.CStaticBox" = None

    self.m_pstbCCBDSetup: "gui.CStaticBox" = None

    self.m_phbxExplain: "gui.CHtmlBox" = None

    self.m_surNeedItem: "CSurfaceGui" = None
    self.m_ppnlAttachItem: "gui.CPanel" = None
    self.m_slotMouseEnterItem: "gui.CSlot" = None
    self.m_slotMouseLeaveItem: "gui.CSlot" = None
    self.m_slotMouseDownAttachItem: "gui.CSlot" = None
    self.m_slotMouseUpAttachItem: "gui.CSlot" = None

    self.m_ppnlBar: "gui.CPanel" = None

    self.m_pstbBarText: "gui.CStaticBox" = None

    self.m_pbtnPartyMatching: "gui.CButton" = None
    self.m_slotClickedBtnPartyMatching: "gui.CSlot" = None

    self.m_pbtnEnter: "gui.CButton" = None
    self.m_slotClickedBtnEnter: "gui.CSlot" = None

    self.m_pbtnCancel: "gui.CButton" = None
    self.m_slotClickedBtnCancel: "gui.CSlot" = None


    self.m_EffectFocus: "CSurfaceGui" = None

    self.m_ItemSlot: "CRegularSlotGui" = None

    # private:  (we are all consenting adults here)

    self.m_hNPCSerialID: "HOBJECT" = None
    self.m_bItemSlotFocus: "bool" = None
    self.m_sItem: "sITEM_POSITION_DATA" = None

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

    def OnClickedBtnPartyMatching(self, pComponent) -> None: ...
    def OnClickedBtnEnter(self, pComponent) -> None: ...
    def OnClickedBtnCancel(self, pComponent) -> None: ...

    def OnMouseEnterItem(self, pComponent) -> None: ...
    def OnMouseLeaveItem(self, pComponent) -> None: ...
    def OnMouseDownAttachItem(self, key) -> None: ...
    def OnMouseUpAttachItem(self, key) -> None: ...

    # private:  (we are all consenting adults here)

    def SetBarText(self, nLevel) -> None: ...
    def SetItem(self, hItem, byPlace, byPos) -> None: ...

    # private:  (we are all consenting adults here)

    def ShowItemInfoWindow(self, bIsShow) -> None: ...
