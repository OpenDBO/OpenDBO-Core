# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TargetHpGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TargetHpGui.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: TargetHpGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 12
# Abstract		: DBO Target hp gui.
# ****************************************************************************
# Desc         :
#
# ***************************************************************************

# #ifndef __TARGETHP_GUI_H__  (preprocessor? i barely know her)
__TARGETHP_GUI_H__ = True


from HpGui import *  # noqa: F403 (it is fine)


CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CBuffDispGui = object  # forward declaration (python: "what is a forward declaration")

class CTargetHpGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class TYPE_BATTLEATTR(IntEnum):
        TYPE_WEAPON = auto()
        TYPE_ARMOR = auto()
        TYPECOUNT = auto()
        TYPE_MOB = auto()

    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def HandleEvents(self, pMsg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    # Implementation
    def TargetUpdateProc(self, arg1) -> "RwBool": ...

    def SetRaceIcon(self, byRace) -> "VOID": ...
    def SetTargetRaceIcon(self, byRace) -> "VOID": ...
    def SetMobNpcTypeIcon(self, byType) -> "VOID": ...
    def SetTargetMobNpcTypeIcon(self, byType) -> "VOID": ...
    def SetMobGrade(self, byMobGrade) -> "VOID": ...
    def SetNPCJobIcon(self, byNPCJob) -> "VOID": ...
    def SetObjectIcon(self, uiObjectFunction) -> "VOID": ...

    def OnMove(self, nX, nY) -> "VOID": ...
    def OnClickMenuBtn(self, pComponent) -> "VOID": ...
    def OnClickShareTargetBtn(self, pComponent) -> "VOID": ...
    # VOID	OnPowerPaint(VOID);
    # VOID	OnPowerMove( RwInt32 nOldX, RwInt32 nOldY );

    def OnMouseUpTargetsTarget(self, key) -> "VOID": ...
    def OnMouseEnterTargetsTarget(self, pComponent) -> "VOID": ...
    def OnMouseLeaveTargetsTarget(self, pComponent) -> "VOID": ...

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotClickMenuBtn: "gui.CSlot" = None
    self.m_slotClickShareTargetBtn: "gui.CSlot" = None
    # gui::CSlot		m_slotPowerPaint;
    # gui::CSlot			m_slotPowerMove;
    self.m_slotMouseUpTargetsTarget: "gui.CSlot" = None
    self.m_slotMouseEnterTargetsTarget: "gui.CSlot" = None
    self.m_slotMouseLeaveTargetsTarget: "gui.CSlot" = None

    self.m_psttNickName: "gui.CStaticBox" = None
    self.m_psttJobName: "gui.CStaticBox" = None
    self.m_ppnlHp: "gui.CPanel" = None
    self.m_ppgbHp: "gui.CProgressBar" = None
    self.m_sttHp: "gui.CStaticBox" = None
    self.m_ppnlEp: "gui.CPanel" = None
    self.m_ppgbEp: "gui.CProgressBar" = None
    self.m_sttEp: "gui.CStaticBox" = None
    self.m_pbtnMenu: "gui.CButton" = None
    self.m_pbtnShareTarget: "gui.CButton" = None

    self.m_ppnlRaceIcon: "gui.CPanel" = None
    self.m_ppnlMobGrade: "gui.CPanel" = None

    self.m_ppnlNpcJob: "gui.CPanel" = None

    self.m_ppnlSelfattack: "gui.CPanel" = None
    self.m_ppnlfirstattack: "gui.CPanel" = None
    self.m_pstSelfattack: "gui.CStaticBox" = None
    self.m_pstfirstattack: "gui.CStaticBox" = None

    self.m_ppnlPlayerLevel: "gui.CPanel" = None
    self.m_pstPlayerLevel: "gui.CStaticBox" = None

    self.m_pTargetSobObj: "CNtlSob" = None
    self.m_pTargetsTargetSobObj: "CNtlSob" = None

    self.m_psttTargetName: "gui.CStaticBox" = None
    self.m_ppnlTargetIcon: "gui.CPanel" = None
    self.m_pbtTargetIcon: "gui.CPanel" = None
    self.m_ppnlTargetLpEdBarBack: "gui.CPanel" = None
    self.m_ppgbTargetAggroLpGauge: "gui.CProgressBar" = None
    self.m_ppgbTargetAggroEpGauge: "gui.CProgressBar" = None

    # Buff
    self.m_pBuff: "CBuffDispGui" = None

    # protected:  (we are all consenting adults here)

    def SetScrambleOwner(self, bySealOwnerTeam) -> "VOID": ...

# #endif
