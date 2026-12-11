# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillAbilitySetGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillAbilitySetGui.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: SkillAbilitySetGui.h
# Author		: Cho HaeSung
# Copyright		: (주)NTL
# Date			: 2008. 11. 13
# Abstract		: DBO Skill Ability Setting
#
# Desc          :
#

# #ifndef __SKILL_ABILITY_SET_GUI_H_  (preprocessor? i barely know her)
__SKILL_ABILITY_SET_GUI_H_ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# shared
from NtlSkill import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)

class CSkillAbilitySetGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    # 아이콘 위치
    class eICONPOS(IntEnum):
        ICONPOS_FIRST_LEFT = auto()
        ICONPOS_FIRST_CENTER = auto()
        ICONPOS_FIRST_RIGHT = auto()
        ICONPOS_SECOND_LEFT = auto()
        ICONPOS_SECOND_CENTER = auto()
        ICONPOS_SECOND_RIGHT = auto()

        ICONPOS_NUMS = auto()
        INVALID_ICON = 0xFF

    # 툴팁에 사용될 정보
    @dataclass  # was a struct
    class SAbilityInfo:
        self.nX: "RwInt32" = None
        self.nY: "RwInt32" = None
        self.byAbilityType: "RwUInt8" = None
        self.fValue: "RwReal" = None
        self.byEffectType: "RwUInt8" = None

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def SetPosPopup(self, nX, nY) -> "VOID": ...
    def SetAbility(self, eIconPos, byAbilityType, fValue, pSkillTbl, bEnable=True) -> "VOID": ...
    def SetMoveToolTipPos(self) -> "VOID": ...
    def SetToolTip(self, nX, nY, byAbilityType, fValue, byEffectType) -> "VOID": ...
    def ShowAllAbility(self, bShow) -> "VOID": ...
    def SelectedAbility(self, byAbilityType, bAutoMode) -> "VOID": ...

    def OnClickedBtnClose(self, pComponent) -> "VOID": ...
    def OnClickedBtnSetting(self, pComponent) -> "VOID": ...
    def OnClickedBtnAccept(self, pComponent) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None

    # Skill Ability Button
    self.m_paBtn = [None] * DBO_RP_BONUS_TYPE_COUNT  # was gui.CButton[DBO_RP_BONUS_TYPE_COUNT]
    self.m_aSlotClickedBtn = [None] * DBO_RP_BONUS_TYPE_COUNT  # was gui.CSlot[DBO_RP_BONUS_TYPE_COUNT]
    self.m_aSlotMouseMove = [None] * DBO_RP_BONUS_TYPE_COUNT  # was gui.CSlot[DBO_RP_BONUS_TYPE_COUNT]

    self.m_abyAbilityIconPos = [None] * DBO_RP_BONUS_TYPE_COUNT  # was RwUInt8[DBO_RP_BONUS_TYPE_COUNT]
    self.m_aIconPosX = [None] * ICONPOS_NUMS  # was RwInt32[ICONPOS_NUMS]
    self.m_aIconPosY = [None] * ICONPOS_NUMS  # was RwInt32[ICONPOS_NUMS]

    # Tooltip Rectangle
    self.m_rtIconPos = [None] * ICONPOS_NUMS  # was CRectangle[ICONPOS_NUMS]
    self.m_asTooltipType = [None] * ICONPOS_NUMS  # was SAbilityInfo[ICONPOS_NUMS]

    self.m_pPanFocus: "gui.CPanel" = None

    self.m_pStbManual: "gui.CStaticBox" = None
    self.m_pStbDisable: "gui.CStaticBox" = None

    self.m_pBtnManual: "gui.CButton" = None
    self.m_pBtnDisable: "gui.CButton" = None
    self.m_slotClickedBtnManual: "gui.CSlot" = None
    self.m_slotClickedBtnDisable: "gui.CSlot" = None
    self.m_slotMouseMoveBtnManual: "gui.CSlot" = None
    self.m_slotMouseMoveBtnDisable: "gui.CSlot" = None

    self.m_pBtnAccept: "gui.CButton" = None
    self.m_pBtnCancel: "gui.CButton" = None

    self.m_slotClickedBtnAccept: "gui.CSlot" = None
    self.m_slotClickedBtnCancel: "gui.CSlot" = None

    self.m_slotLeaveMouseDialog: "gui.CSlot" = None


    self.m_slotMouseMove: "gui.CSlot" = None

    self.m_bySlotIdx: "RwUInt8" = None

    self.m_bySelAbilityType: "RwUInt8" = None
    self.m_bSelAutoMode: "RwBool" = None



# #endif//__SKILL_ABILITY_SET_GUI_H_
