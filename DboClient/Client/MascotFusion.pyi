# -*- coding: utf-8 -*-
"""
DboClient/Client/MascotFusion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/MascotFusion.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __MASCOT_FUSION_GUI_H__  (preprocessor? i barely know her)
__MASCOT_FUSION_GUI_H__ = True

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
from DboLogic import *  # noqa: F403 (it is fine)

#
# \brief Fuses two mascots: the middle one ranks up, the left one is sacrificed. An optional fusion
# item on the right makes the rank up certain. The evolved mascot appears in the middle once
# both gauges have filled.
class CMascotFusion(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eFUSION_SLOT(IntEnum):
        FUSION_SLOT_OFFERING = auto()  # left, the mascot that is sacrificed
        FUSION_SLOT_MAIN = auto()  # middle, the mascot that ranks up, shows the evolved one once fused
        FUSION_SLOT_ITEM = auto()  # right, the optional fusion item

        FUSION_SLOT_COUNT = auto()

    def __init__(self, pName): ...
    def __del__(self): ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetMainMascot(self, byIndex) -> "VOID": ...
    def SetOfferingMascot(self, byIndex) -> "VOID": ...
    def GetMainMascot(self) -> "BYTE":
        return m_byMainIndex
    def SetItem(self, hItem) -> "VOID": ...

    def IsFusing(self) -> "RwBool":
        return m_bFilling
    #/ the server answer, the mascot list is updated once the animation has finished
    def SetFusionResult(self, sResult) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> "VOID": ...
    def ClickedFusionButton(self, pComponent) -> "VOID": ...

    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    def DropItem(self, arg1) -> "VOID": ...
    def ClearItem(self, arg1) -> "VOID": ...
    def Refresh(self, arg1) -> "VOID": ...
    def StartFill(self, arg1) -> "VOID": ...
    def StopFill(self, arg1) -> "VOID": ...
    def RevealResult(self, arg1) -> "VOID": ...
    def ShowResultMessages(self, bSuccess) -> "VOID": ...
    def SetFused(self, bFused) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_Stb_Title: "gui.CStaticBox" = None
    self.m_HtmlBox_Explan: "gui.CHtmlBox" = None
    self.m_Btn_MascotFusion: "gui.CButton" = None
    self.m_Btn_Close: "gui.CButton" = None
    self.m_Pgb_LGague: "gui.CProgressBar" = None
    self.m_Pgb_RGague: "gui.CProgressBar" = None
    self.m_pPanel = [None] * FUSION_SLOT_COUNT  # was gui.CPanel[FUSION_SLOT_COUNT]
    self.m_pCircle: "gui.CPanel" = None

    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotFusionButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotEnter = [None] * FUSION_SLOT_COUNT  # was gui.CSlot[FUSION_SLOT_COUNT]
    self.m_slotLeave = [None] * FUSION_SLOT_COUNT  # was gui.CSlot[FUSION_SLOT_COUNT]
    self.m_slotUp = [None] * FUSION_SLOT_COUNT  # was gui.CSlot[FUSION_SLOT_COUNT]

    self.m_Slot = [None] * FUSION_SLOT_COUNT  # was CRegularSlotGui[FUSION_SLOT_COUNT]
    self.m_surFocus: "CSurfaceGui" = None

    self.m_byMainIndex: "BYTE" = None
    self.m_byOfferingIndex: "BYTE" = None
    self.m_hItem: "SERIAL_HANDLE" = None
    self.m_iFocusSlot: "RwInt32" = None
    self.m_bFused: "RwBool" = None  #/< gauges and circle stay lit after a successful fusion

    self.m_bFilling: "RwBool" = None
    self.m_fFillTime: "RwReal" = None
    self.m_bRequestPending: "RwBool" = None
    self.m_bResultArrived: "RwBool" = None
    self.m_bResultSuccess: "RwBool" = None
    self.m_sResult: "SMascotFusionResult" = None

# #endif
