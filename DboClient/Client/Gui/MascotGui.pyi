# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MascotGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MascotGui.h` (209 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: MascotGui.h
# Author		: Alejandro-HUB
# Copyright	: (C)NTL
# Date			: 2021. 5. 16
# Abstract		: DBO Mascot Summon/View Status gui.
#
# Desc         : Lists the registered mascots, previews the selected one and
# gives access to summoning, skills, fusion and sealing.
#

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)

# Client
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

dMAX_MASCOT_SKILL = DBO_MASCOT_MAX_SKILL_COUNT
dMAX_MASCOT_SLOT = 8
dMASCOT_SLOT_ROW = 4

# DST_MASCOTEX_MASCOTSEAL_CONFIRM_BOX asks both ways, this bit in uiParam marks unsealing (place << 8 | pos << 16)
MASCOT_SEAL_CLEAR_FLAG = RwUInt64(1) << 32

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCameraRenderTexture = object  # forward declaration (python: "what is a forward declaration")

#
# \brief Renders a mascot model into a texture for the gui, playing its idle animation
class CMascotPreview:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def SetModel(self, pModelKey) -> None: ...
    def SetDistance(self, fDistance) -> None: ...  #/< camera distance in model heights
    def Destroy(self) -> None: ...
    def GetModel(self) -> "str":
        return m_strModel

    #/ call once per frame before the camera renders, returns NULL until the model is loaded
    def Render(self) -> "RwTexture": ...

    # private:  (we are all consenting adults here)
    def SetupCamera(self) -> None: ...

    self.m_pCharacter: "CNtlPLCharacter" = None
    self.m_pCamera: "CNtlPLCameraRenderTexture" = None
    self.m_strModel: "str" = None
    self.m_bCameraReady: "RwBool" = None
    self.m_iMeasuredFrames: "RwInt32" = None  #/< frames rendered while the camera still frames the animated mesh
    self.m_bboxMesh: "RwBBox" = None  #/< mesh bounds over those frames
    self.m_bMeshValid: "RwBool" = None
    self.m_fDistance: "RwReal" = None

class CMascotGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def Update(self, fElapsed) -> "VOID": ...
    def UpdateBeforeCamera(self, fElapsed) -> "VOID": ...

    def GetSelectedMascot(self) -> "BYTE":
        return m_bySelectedIndex

    #/ the next click on a skill of the summoned mascot upgrades it with this item
    def StartSkillGradeUp(self, byItemPlace, byItemPos) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnScrollChanged(self, iOffset) -> "VOID": ...
    def OnMouseWheel(self, nFlag, sDelta, pos) -> "VOID": ...

    def OnMouseEnterMascot(self, pComponent) -> "VOID": ...
    def OnMouseLeaveMascot(self, pComponent) -> "VOID": ...
    def OnMouseDownMascot(self, key) -> "VOID": ...
    def OnMouseUpMascot(self, key) -> "VOID": ...
    def OnMouseEnterSkill(self, pComponent) -> "VOID": ...
    def OnMouseLeaveSkill(self, pComponent) -> "VOID": ...
    def OnMouseDownSkill(self, key) -> "VOID": ...
    def OnMouseUpSkill(self, key) -> "VOID": ...

    def OnCloseBtnClicked(self, pComponent) -> "VOID": ...
    def OnSummonBtnClicked(self, pComponent) -> "VOID": ...
    def OnSummonEndBtnClicked(self, pComponent) -> "VOID": ...
    def OnDeleteBtnClicked(self, pComponent) -> "VOID": ...
    def OnFusionBtnClicked(self, pComponent) -> "VOID": ...
    def OnSkillBtnClicked(self, pComponent) -> "VOID": ...

    def RefreshList(self, arg1) -> "VOID": ...
    def RefreshInfo(self, arg1) -> "VOID": ...
    def RefreshSkills(self, arg1) -> "VOID": ...
    def Select(self, byIndex) -> "VOID": ...

    def GetSelectedData(self, arg1) -> "sMASCOT_DATA_EX": ...
    def GetSlotData(self, iSlot) -> "sMASCOT_DATA_EX": ...
    def GetMaxLine(self, arg1) -> "RwInt32": ...
    def IsSkillSlotOpen(self, pData, iSkillSlot) -> "RwBool": ...

    def ShowMascotInfoWnd(self, iSlot) -> "VOID": ...
    def ShowSkillInfoWnd(self, iSkillSlot) -> "VOID": ...
    def HideInfoWnd(self, arg1) -> "VOID": ...

    def DropOnMascot(self, iSlot) -> "VOID": ...
    def ClickSkill(self, iSkillSlot, bRightButton) -> "VOID": ...

    def FindComponent(self, pComponent, apPanel, iCount) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    # components
    self.m_psttbTitle: "gui.CStaticBox" = None
    self.m_psttbInfo: "gui.CStaticBox" = None
    self.m_psttbSkillInfo: "gui.CStaticBox" = None
    self.m_psttbSummoned: "gui.CStaticBox" = None
    self.m_psttbName: "gui.CStaticBox" = None
    self.m_psttbGrade: "gui.CStaticBox" = None
    self.m_psttbVp: "gui.CStaticBox" = None
    self.m_psttbExp: "gui.CStaticBox" = None

    self.m_pbtnSummon: "gui.CButton" = None
    self.m_pbtnSummonEnd: "gui.CButton" = None
    self.m_pbtnDelete: "gui.CButton" = None
    self.m_pbtnFusion: "gui.CButton" = None
    self.m_pbtnClose: "gui.CButton" = None
    self.m_pbtnSkill = [None] * dMAX_MASCOT_SKILL  # was gui.CButton[dMAX_MASCOT_SKILL]

    self.m_ppgbVp: "gui.CProgressBar" = None
    self.m_ppgbExp: "gui.CProgressBar" = None

    self.m_pscbMascot: "gui.CScrollBar" = None

    self.m_ppnlMascot = [None] * dMAX_MASCOT_SLOT  # was gui.CPanel[dMAX_MASCOT_SLOT]
    self.m_ppnlSkill = [None] * dMAX_MASCOT_SKILL  # was gui.CPanel[dMAX_MASCOT_SKILL]

    self.m_pflaSummoned: "gui.CFlash" = None

    # signals
    self.m_slotClose: "gui.CSlot" = None
    self.m_slotSummon: "gui.CSlot" = None
    self.m_slotSummonEnd: "gui.CSlot" = None
    self.m_slotDelete: "gui.CSlot" = None
    self.m_slotFusion: "gui.CSlot" = None
    self.m_slotSkillBtn = [None] * dMAX_MASCOT_SKILL  # was gui.CSlot[dMAX_MASCOT_SKILL]
    self.m_slotScrollChanged: "gui.CSlot" = None
    self.m_slotScrollMoved: "gui.CSlot" = None
    self.m_slotWheel: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMascotEnter = [None] * dMAX_MASCOT_SLOT  # was gui.CSlot[dMAX_MASCOT_SLOT]
    self.m_slotMascotLeave = [None] * dMAX_MASCOT_SLOT  # was gui.CSlot[dMAX_MASCOT_SLOT]
    self.m_slotMascotDown = [None] * dMAX_MASCOT_SLOT  # was gui.CSlot[dMAX_MASCOT_SLOT]
    self.m_slotMascotUp = [None] * dMAX_MASCOT_SLOT  # was gui.CSlot[dMAX_MASCOT_SLOT]
    self.m_slotSkillEnter = [None] * dMAX_MASCOT_SKILL  # was gui.CSlot[dMAX_MASCOT_SKILL]
    self.m_slotSkillLeave = [None] * dMAX_MASCOT_SKILL  # was gui.CSlot[dMAX_MASCOT_SKILL]
    self.m_slotSkillDown = [None] * dMAX_MASCOT_SKILL  # was gui.CSlot[dMAX_MASCOT_SKILL]
    self.m_slotSkillUp = [None] * dMAX_MASCOT_SKILL  # was gui.CSlot[dMAX_MASCOT_SKILL]

    # slots and effects
    self.m_MascotSlot = [None] * dMAX_MASCOT_SLOT  # was CRegularSlotGui[dMAX_MASCOT_SLOT]
    self.m_abySlotIndex = [None] * dMAX_MASCOT_SLOT  # was BYTE[dMAX_MASCOT_SLOT]  #/< mascot byIndex shown in each slot
    self.m_SkillSlot = [None] * dMAX_MASCOT_SKILL  # was CRegularSlotGui[dMAX_MASCOT_SKILL]
    self.m_surSkillLock = [None] * dMAX_MASCOT_SKILL  # was CSurfaceGui[dMAX_MASCOT_SKILL]
    self.m_SkillCoolTime = [None] * dMAX_MASCOT_SKILL  # was gui.CRadarEffect[dMAX_MASCOT_SKILL]

    self.m_surFocus: "CSurfaceGui" = None
    self.m_surSelect: "CSurfaceGui" = None

    # model preview
    self.m_Preview: "CMascotPreview" = None
    self.m_texPreview: "gui.CTexture" = None
    self.m_surPreview: "CSurfaceGui" = None
    self.m_fPreviewWait: "RwReal" = None  #/< time the preview has rendered while hidden, its textures may still be streaming

    # state
    self.m_iCurLine: "RwInt32" = None
    self.m_bySelectedIndex: "BYTE" = None
    self.m_iFocusSlot: "RwInt32" = None
    self.m_iMouseDownMascot: "RwInt32" = None
    self.m_iMouseDownSkill: "RwInt32" = None
    self.m_iFocusSkill: "RwInt32" = None
    self.m_iInfoWndSlot: "RwInt32" = None  #/< slot whose tooltip is shown, skill slots are offset by dMAX_MASCOT_SLOT

    self.m_byGradeUpItemPlace: "BYTE" = None
    self.m_byGradeUpItemPos: "BYTE" = None
