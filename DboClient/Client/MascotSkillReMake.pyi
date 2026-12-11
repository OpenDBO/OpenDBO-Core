# -*- coding: utf-8 -*-
"""
DboClient/Client/MascotSkillReMake.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/MascotSkillReMake.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MASCOT_SKILL_REMAKE_GUI_H__  (preprocessor? i barely know her)
__MASCOT_SKILL_REMAKE_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Client
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

#
# \brief Learns a random skill in an empty slot of the summoned mascot, or re-rolls
# a learned one with a skill change item.
class CMascotSkillReMake(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eREMAKE_SLOT(IntEnum):
        REMAKE_SLOT_OLD = auto()
        REMAKE_SLOT_ITEM = auto()
        REMAKE_SLOT_NEW = auto()

        REMAKE_SLOT_COUNT = auto()

    def __init__(self, pName): ...
    def __del__(self): ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    #/ opens on bySkillSlot of the mascot, keeping an item already placed
    def OpenSlot(self, byMascotIndex, bySkillSlot) -> "VOID": ...

    #/ opens with a skill change item used from the inventory, or places it if already open
    def OpenWithItem(self, hItem) -> "VOID": ...

    def GetSkillSlot(self) -> "BYTE":
        return m_bySkillSlot

    #/ a learned or re-rolled skill is shown once the gauges finish filling
    def IsRevealPending(self, byMascotIndex, bySkillSlot) -> "RwBool": ...

    def Update(self, fElapsed) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> "VOID": ...
    def ClickedRemakeButton(self, pComponent) -> "VOID": ...

    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    def SetItem(self, hItem) -> "VOID": ...
    def ClearItem(self, arg1) -> "VOID": ...
    def Refresh(self, arg1) -> "VOID": ...
    def IsCreateMode(self, arg1) -> "RwBool": ...

    def StartFill(self, arg1) -> "VOID": ...
    def StopFill(self, arg1) -> "VOID": ...
    def RevealResult(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_Stb_Title: "gui.CStaticBox" = None
    self.m_Stb_OldSkillName: "gui.CStaticBox" = None
    self.m_Stb_NewSkillName: "gui.CStaticBox" = None
    self.m_Stb_TypeOld: "gui.CStaticBox" = None
    self.m_Stb_TypeItem: "gui.CStaticBox" = None
    self.m_Stb_TypeNew: "gui.CStaticBox" = None
    self.m_Stb_TypeBefore: "gui.CStaticBox" = None
    self.m_Stb_TypeAfter: "gui.CStaticBox" = None
    self.m_Btn_Close: "gui.CButton" = None
    self.m_Btn_MascotSkillRemake: "gui.CButton" = None
    self.m_Pgb_LeftGague: "gui.CProgressBar" = None
    self.m_Pgb_RightGague: "gui.CProgressBar" = None
    self.m_HtmlBox_Explan: "gui.CHtmlBox" = None
    self.m_pPanel = [None] * REMAKE_SLOT_COUNT  # was gui.CPanel[REMAKE_SLOT_COUNT]

    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotRemakeButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotEnter = [None] * REMAKE_SLOT_COUNT  # was gui.CSlot[REMAKE_SLOT_COUNT]
    self.m_slotLeave = [None] * REMAKE_SLOT_COUNT  # was gui.CSlot[REMAKE_SLOT_COUNT]
    self.m_slotUp = [None] * REMAKE_SLOT_COUNT  # was gui.CSlot[REMAKE_SLOT_COUNT]

    self.m_Slot = [None] * REMAKE_SLOT_COUNT  # was CRegularSlotGui[REMAKE_SLOT_COUNT]
    self.m_surFocus: "CSurfaceGui" = None

    self.m_byMascotIndex: "BYTE" = None
    self.m_bySkillSlot: "BYTE" = None
    self.m_oldSkillTblidx: "TBLIDX" = None  #/< skill the slot had when it was opened, shown on the left
    self.m_newSkillTblidx: "TBLIDX" = None  #/< result of the last learn or re-roll, shown on the right
    self.m_hItem: "SERIAL_HANDLE" = None
    self.m_iFocusSlot: "RwInt32" = None

    self.m_bFilling: "RwBool" = None  #/< gauges are filling after a request
    self.m_fFillTime: "RwReal" = None
    self.m_bResultArrived: "RwBool" = None

# #endif
