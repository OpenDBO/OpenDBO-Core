# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DwcRewardGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DwcRewardGui.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DwcRewardGui.h
# Abstract		: Dragon World Challenge mission result
#
# Desc			: port of the tw CDwcReward (DWC_Reward.frm, dialog 0x49)
# shows the card of the cleared mission, the title it gave and the
# reward items, the items come out one by one after the card dropped

# #ifndef __DWC_REWARD_GUI_H__  (preprocessor? i barely know her)
__DWC_REWARD_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SlotGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

# tw: 4 basic and 4 repeat reward slots
dDWC_REWARD_SLOT_COUNT = 8

class CDwcRewardGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def SetReward(self, dwcMissionTblidx, bIsBasicReward, byRewardGrade) -> "VOID": ...
    def ClearReward(self, arg1) -> "VOID": ...
    def LoadFlash(self, pFlash, pcFileName) -> "VOID": ...
    def LocateComponent(self, arg1) -> "VOID": ...
    def RevealNextSlot(self, arg1) -> "VOID": ...

    def OnClickConfirm(self, pComponent) -> "VOID": ...
    def OnPaintSlot(self, arg1) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...

    self.m_slotClickConfirm: "gui.CSlot" = None
    self.m_slotPaintSlot: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotCardEnd: "gui.CSlot" = None
    self.m_slotCapsuleEnd: "gui.CSlot" = None

    self.m_pflaResultBg: "gui.CFlash" = None
    self.m_pflaResult: "gui.CFlash" = None
    self.m_pflaCard: "gui.CFlash" = None
    self.m_pflaCapsule: "gui.CFlash" = None
    self.m_ppnlCard: "gui.CPanel" = None
    self.m_ppnlCardGrade: "gui.CPanel" = None
    self.m_pstbMission: "gui.CStaticBox" = None
    self.m_pstbCharTitle: "gui.CStaticBox" = None
    self.m_pbtnConfirm: "gui.CButton" = None

    self.m_pCardTexture: "gui.CTexture" = None

    self.m_aSlot = [None] * dDWC_REWARD_SLOT_COUNT  # was CRegularSlotGui[dDWC_REWARD_SLOT_COUNT]
    self.m_asrfSlotBack = [None] * dDWC_REWARD_SLOT_COUNT  # was CSurfaceGui[dDWC_REWARD_SLOT_COUNT]
    self.m_iRevealCount: "RwInt32" = None  #/< tw: the slots below it are shown
    self.m_iFocusSlot: "RwInt32" = None

# #endif//__DWC_REWARD_GUI_H__
