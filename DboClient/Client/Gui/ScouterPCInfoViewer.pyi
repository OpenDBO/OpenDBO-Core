# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ScouterPCInfoViewer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ScouterPCInfoViewer.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScouterMenuGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 10. 30
# Abstract		:
#
# Desc			: ScouterMenuGui

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlItem import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from SlotGui import *  # noqa: F403 (it is fine)

class CScouterPCInfoViewerGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class PCEquipItem:
        self.SlotItem: "CRegularSlotGui" = None
        self.ItemProfile: "sITEM_PROFILE" = None

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def ShowPCInfo(self, hTarger, byCount, pItemProfile) -> "VOID": ...  #/< 상대의 장비를 보여준다
    def CheckInfoWindow(self) -> "VOID": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnAbsoluteClick(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None

    self.m_pCloseButton: "gui.CButton" = None

    self.m_srfWeaponBack: "CSurfaceGui" = None
    self.m_srfDefneceBack: "CSurfaceGui" = None
    self.m_srfAccessaryBack: "CSurfaceGui" = None
    self.m_srfSpecialBack: "CSurfaceGui" = None
    self.m_srfCostumeBack: "CSurfaceGui" = None

    self.m_srfLine: "CSurfaceGui" = None
    self.m_srfLine2: "CSurfaceGui" = None
    self.m_srfLine3: "CSurfaceGui" = None
    self.m_srfLine4: "CSurfaceGui" = None
    self.m_srfLine5: "CSurfaceGui" = None

    self.m_pStaticTitle: "gui.CStaticBox" = None
    self.m_pStaticWeapon: "gui.CStaticBox" = None
    self.m_pStaticDefence: "gui.CStaticBox" = None
    self.m_pStaticAccesary: "gui.CStaticBox" = None
    self.m_pStaticSpecial: "gui.CStaticBox" = None
    self.m_pstbCostume: "gui.CStaticBox" = None

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_fElapsed: "RwReal" = None
    self.m_Item = [None] * EQUIP_SLOT_TYPE_COUNT  # was PCEquipItem[EQUIP_SLOT_TYPE_COUNT]  #/< 아이템 정보
