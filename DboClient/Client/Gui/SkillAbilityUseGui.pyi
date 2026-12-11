# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillAbilityUseGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillAbilityUseGui.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: SkillAbilityUseGui.h
# Author		: Cho HaeSung
# Copyright		: (주)NTL
# Date			: 2008. 11. 17
# Abstract		: DBO Skill Ability Use
#
# Desc          :
#

# #ifndef __SKILL_ABILITY_USE_GUI_H__  (preprocessor? i barely know her)
__SKILL_ABILITY_USE_GUI_H__ = True

dSKILL_ABILITY_ELAPSED_TIME = 2.0
dSKILL_ABILITY_WIDTH_OFFSET = 70
dSKILL_ABILITY_ICON_WIDTH = 64
dSKILL_ABILITY_ICON_HEIGHT = 64

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)

CSkillAbilityUseGui = object  # forward declaration (python: "what is a forward declaration")

class CSkillAbilityUseIcon:
    # public:  (we are all consenting adults here)
    # Icon Pos
    class eICONPOS(IntEnum):
        ICONPOS_1 = auto()
        ICONPOS_2 = auto()
        ICONPOS_3 = auto()
        ICONPOS_4 = auto()
        ICONPOS_5 = auto()
        ICONPOS_6 = auto()

        ICONPOS_NUMS = auto()
        INVALID_ICONPOS = 0xFF

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pGui, pComponent, byAbilityType) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def InitIcon(self) -> "VOID": ...
    def SetIconPos(self, byIndex) -> "VOID": ...
    def SetIconNumber(self) -> None: ...

    def Update(self, fElapsed) -> "VOID": ...

    def GotoStartFrame(self) -> "VOID": ...
    def GotoEndFrame(self) -> "VOID": ...
    def GotoAutoFrame(self) -> "VOID": ...
    def GotoDisableFrame(self) -> "VOID": ...

    def OnFSCallBack(self, pChar1, pChar2) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnMouseDown(self, key) -> None: ...

    def PlayMovie(self, bPlay) -> "VOID": ...
    def Show(self, bShow) -> "VOID": ...

    def Select(self, bSelect) -> "VOID": ...

    def Enable(self, bEnable) -> "VOID": ...
    def IsEnable(self) -> "RwBool": ...

    def GetIconIndex(self) -> "RwUInt8": ...
    def IsVisible(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_pFlaUseIcon: "gui.CFlash" = None
    self.m_pStbNumber: "gui.CStaticBox" = None
    self.m_slotFSCallBack: "gui.CSlot" = None
    self.m_slotMovieEnd: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None

    self.m_byAbilityType: "RwUInt8" = None
    self.m_byIconIndex: "RwUInt8" = None

    self.m_bSelected: "RwBool" = None
    self.m_bEnable: "RwBool" = None

    self.m_pSkillAbilityUseGui: "CSkillAbilityUseGui" = None

class CSkillAbilityUseGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...
    def HandleEvents(self, msg) -> "VOID": ...

    def SetAbility(self, byIconIndex, byAbilityType, pSkillTbl, bEnable=True) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def ShowAllIcon(self, bShow) -> None: ...
    def SetActive(self, bActive) -> "VOID": ...

    def InitIcon(self) -> "VOID": ...
    def AddShowIcon(self, byAddIconNum) -> "VOID": ...

    def SelectedSkillAbility(self, byAbilityType) -> "VOID": ...

    def SetAdjustGui(self) -> "VOID": ...

    def OnKeyDown(self, pComponent, pDevice, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_UseIcon = [None] * DBO_RP_BONUS_TYPE_COUNT  # was CSkillAbilityUseIcon[DBO_RP_BONUS_TYPE_COUNT]
    self.m_pSkillIcon: "CNtlSobSkillIcon" = None
    self.m_slotKeyDown: "gui.CSlot" = None

    self.m_fElapsedTime: "RwReal" = None
    self.m_byShowIconNum: "RwUInt8" = None

    self.m_bActive: "RwBool" = None
    self.m_bSelected: "RwBool" = None
    self.m_bInput: "RwBool" = None


# #endif//__SKILL_ABILITY_USE_GUI_H__
