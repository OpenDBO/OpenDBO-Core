# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SkillHtbRpUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SkillHtbRpUse.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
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

# #ifndef __SKILL_HTB_RP_USE_H__  (preprocessor? i barely know her)
__SKILL_HTB_RP_USE_H__ = True

dSKILL_HTB_RP_USE_TIME = 3.0

dSKILL_HTB_RP_HEIGHT = 100

dSKILL_HTB_RP_WIDTH_OFFSET = 50 ///< 각 아이콘간의 간격
dSKILL_HTB_RP_ICON_WIDTH = 64 ///< ICON 넓이
dSKILL_HTB_RP_ICON_HEIGHT = 64 ///< ICON 높이
dSKILL_HTB_RP_ICON_NUMS = 7 ///< ICON 갯수
dSKILL_HTB_RP_FLASH_BALL = "HTB_ball.swf"
dSKILL_HTB_RP_FLASH_NONE = "HTB_cancel.swf"

dSKILL_HTP_RP_TIME_OFFSET_Y = 75 ///< PROGRESS BAR의 위치
dSKILL_HTB_RP_PGB_OFFSET_X = 23
dSKILL_HTB_RP_PGB_OFFSET_Y = 7

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)

CSkillHtbRpUse = object  # forward declaration (python: "what is a forward declaration")

#
# \brief Rpball select icon
class CSkillHtbRpUseIcon:
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self, pGui, pFlashName, byIndex) -> "VOID": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def Show(self, bShow) -> "VOID": ...
    def IsShow(self) -> "RwBool": ...

    def SetPosition(self, nPosX, nPosY) -> "VOID": ...

    def GotoStartFrame(self) -> "VOID": ...
    def GotoEndFrame(self) -> "VOID": ...
    def GotoAutoFrame(self) -> "VOID": ...
    def GotoDisableFrame(self) -> "VOID": ...

    def OnFSCallBack(self, pChar1, pChar2) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...

    def PlayMovie(self, bPlay) -> "VOID": ...
    def SetText(self, pChar) -> "VOID": ...
    def ClearText(self) -> "VOID": ...

    def Select(self, bSelect) -> "VOID": ...
    def Enable(self, bEnable) -> "VOID": ...
    def IsEnable(self) -> "RwBool": ...

    def GetIndex(self) -> "RwUInt8": ...

    # protected:  (we are all consenting adults here)
    self.m_pGui: "CSkillHtbRpUse" = None
    self.m_pFlaRpBall: "gui.CFlash" = None
    self.m_pStbRpBall: "gui.CStaticBox" = None

    self.m_slotFSCallback: "gui.CSlot" = None
    self.m_slotMovieEnd: "gui.CSlot" = None

    self.m_byIndex: "RwUInt8" = None

    self.m_bShow: "RwBool" = None
    self.m_bSelected: "RwBool" = None
    self.m_bEnable: "RwBool" = None

#
# \brief Rpball select for HTB Skill
class CSkillHtbRpUse(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #/ Construction & Destruction
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # Update
    def Update(self, fElapsed) -> "VOID": ...

    # SwitchDialog & HandleEvents
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> "VOID": ...

    # Signal callback
    def OnKeyDown(self, pComponent, pDevice, key) -> "VOID": ...

    # Implements
    def SelectedHtpRpUse(self, byIndex) -> "VOID": ...
    def InitAllIcon(self) -> "VOID": ...
    def ShowAllIcon(self, bShow) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_aRpuseIcon = [None] * dSKILL_HTB_RP_ICON_NUMS  # was CSkillHtbRpUseIcon[dSKILL_HTB_RP_ICON_NUMS]  #/< rp ball(icon) flash component
    self.m_RpUseIconNone: "CSkillHtbRpUseIcon" = None  #/< rp ball(none) flash component

    self.m_pPnlGaugeBack: "gui.CPanel" = None
    self.m_pPgbGaugeTime: "gui.CProgressBar" = None

    self.m_slotKeyDown: "gui.CSlot" = None

    self.m_fPlayTime: "RwReal" = None  #/< play time

    self.m_bActive: "RwBool" = None  #/< is active gui?
    self.m_bSelect: "RwBool" = None  #/< is select rp ball?
    self.m_bInput: "RwBool" = None

    self.m_uiCurRpStock: "RwUInt32" = None  #/< Active 일 때만 유효한 Rp


# #endif//__SKILL_HTB_RP_USE_H__
