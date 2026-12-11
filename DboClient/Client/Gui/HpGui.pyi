# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HpGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/HpGui.h` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : HpGui.h
* Author : HyungSuk, Jang
* Copyright : (주)NTL
* Date : 2005. 9. 20
* Abstract : DBO HP/MP/CP gui.
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/

# #ifndef __HP_GUI_H__  (preprocessor? i barely know her)
__HP_GUI_H__ = True


from GUISoundDefine import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
##include "GaugeAnimation.h"

CBuffDispGui = object  # forward declaration (python: "what is a forward declaration")

class CHpGui(CNtlPLGui, RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    class TYPE_RPCHARGE(IntEnum):
        TYPE_NONE = auto()
        TYPE_INCREASE = auto()
        TYPE_DECREASE = auto()
        TYPE_DECREASE_END = auto()
    class TYPE_BATTLEATTR(IntEnum):
        TYPE_WEAPON = auto()
        TYPE_ARMOR = auto()
        TYPECOUNT = auto()
    class TYPE_AIR_COLOR(IntEnum):
        TYPE_DISABLE = auto()
        TYPE_BLUE = auto()
        TYPE_YELLOW = auto()
        TYPE_RED = auto()

    self.m_ppgbHp: "gui.CProgressBar" = None
    self.m_ppgbEp: "gui.CProgressBar" = None
    self.m_ppgbRp: "gui.CProgressBar" = None
    self.m_ppgbRpBall: "gui.CProgressBar" = None
    self.m_sttLevel: "gui.CStaticBox" = None
    self.m_sttHp: "gui.CStaticBox" = None
    self.m_sttMp: "gui.CStaticBox" = None
    self.m_ppnlRpBack: "gui.CPanel" = None
    self.m_ppnlRpBallBack: "gui.CPanel" = None
    self.m_pbtnAvatar: "gui.CButton" = None

    self.m_ppnlAggro: "gui.CPanel" = None
    self.m_psttTargetAggroPoint: "gui.CStaticBox" = None

    self.m_ppnlBattleCombating: "gui.CPanel" = None
    self.m_ppnlBattleCombatingToolTip: "gui.CPanel" = None

    self.m_ppnlAirPoint: "gui.CPanel" = None
    self.m_psttAirHeight: "gui.CStaticBox" = None
    self.m_psttAirPoint: "gui.CStaticBox" = None

    self.m_pPn_HpScouterBg: "gui.CPanel" = None
    self.m_pBtn_HpScouterOption: "gui.CButton" = None


    self.m_pbtnPost: "gui.CButton" = None

    self.m_psttNickName: "gui.CStaticBox" = None

    self.m_surCharacter: "CFilteredSurfaceGui" = None
    self.m_texCharacter: "gui.CTexture" = None

    # Gauge Animation Data
    #CGaugeAnimation		m_LPGaugeAnimation;
    #CGaugeAnimation		m_EPGagueAnimation;

    # Power // disable by daneos
    # gui::CPanel*		m_ppnlPowerText;
    # CNumberGui			m_numPower;

    # Emergency Effect
    self.m_feEmergency: "gui.CFlickerEffect" = None
    self.m_hSound: "SOUND_HANDLE" = None

    # MailSystem Effect
    self.m_feNewMail: "gui.CFlickerEffect" = None
    self.m_feMailFull: "gui.CFlickerEffect" = None

    # Battle combating effect
    self.m_feBattleCombat: "gui.CFlickerEffect" = None

    self.m_pnlBattleAttributeWeapon: "gui.CPanel" = None
    self.m_pnlBattleAttributeArmor: "gui.CPanel" = None

    # weight level icon (srfLimitBuff10..70), created in code since HP.frm has no slot for it
    self.m_pnlWeight: "gui.CPanel" = None
    self.m_byWeightLevel: "RwUInt8" = None

    self.m_sBattleAttr: "stINFOWND_BATTLEATTR" = None
    # RP Gauge
    self.m_fCurrentRPChargingTime: "RwReal" = None
    self.m_fRPChargingTime: "RwReal" = None
    self.m_fDestValue: "RwReal" = None
    self.m_fCurrentValue: "RwReal" = None
    self.m_nMaxValue: "RwInt32" = None

    self.m_eRPChargeType: "TYPE_RPCHARGE" = None

    # Buff
    self.m_pBuff: "CBuffDispGui" = None

    self.m_bIsWorldAirPossible: "bool" = None  # check if current world allows flying

    self.m_eAirColor: "TYPE_AIR_COLOR" = None
    self.m_surMidAir: "CSurfaceGui" = None
    #CSurfaceGui		m_surRoundAir;

    self.m_rRoundAir: "gui.CRadarEffect" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self, arg1) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def CalcBattleAttribute(self, arg1) -> "VOID": ...
    def SetBattleAttribute(self, byBattleAttribute) -> "VOID": ...
    def SetBattleAttribute2(self, byBattleAttribute) -> "VOID": ...
    def UpdateWeight(self, arg1) -> "VOID": ...
    def Update(self, fElapsed) -> None: ...
    def UpdateBeforeCamera(self, fElapsed) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def IsMouseOnAvatar(self, arg1) -> "RwBool": ...

    def GetRpGauge(self, arg1) -> "gui.CProgressBar":
        return m_ppgbRp

    # private:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> None: ...
    #! Implement
    def SetRPValue(self, nValue, nMaxValue) -> "VOID": ...
    def SetMaxRPBall(self, nMaxRPBall) -> "VOID": ...

    def SetAirGuiPosition(self) -> None: ...
    def UpdateAir(self) -> None: ...
    def CheckAir(self) -> None: ...
    def EnableAir(self, bFlag) -> None: ...
    def SetAP(self, nAP, nMaxAP) -> None: ...
    def CalculateAirHeight(self) -> None: ...

    def SetEffectRunable(self, flickerEffect, bRun) -> "VOID": ...

    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPaintLast: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_sloTracking: "gui.CSlot" = None
    self.m_slogPaintPost: "gui.CSlot" = None
    self.m_slotClickPost: "gui.CSlot" = None
    #	gui::CSlot	m_slotPowerPaint;
    #	gui::CSlot	m_slotPowerMove;
    self.m_slotAvatarFocused: "gui.CSlot" = None
    self.m_slotAvatarClick: "gui.CSlot" = None

    self.m_slotPaintRPBall: "gui.CSlot" = None
    self.m_slotMoveRPBall: "gui.CSlot" = None

    self.m_slotWeaponMouseEnter: "gui.CSlot" = None
    self.m_slotWeaponMouseLeave: "gui.CSlot" = None

    self.m_slotArmorMouseEnter: "gui.CSlot" = None
    self.m_slotArmorMouseLeave: "gui.CSlot" = None

    self.m_slotWeightMouseEnter: "gui.CSlot" = None
    self.m_slotWeightMouseLeave: "gui.CSlot" = None

    def OnPaint(self, arg1) -> "VOID": ...
    def OnPaintLast(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnResize(self, nX, nY) -> "VOID": ...
    def OnPaintPost(self) -> "VOID": ...
    def OnClickPost(self, pComponent) -> "VOID": ...
    #VOID	OnPowerPaint(VOID);
    #VOID	OnPowerMove( RwInt32 nOldX, RwInt32 nOldY );
    def OnAvatarFocused(self, pComponent, bFocused) -> "VOID": ...
    def OnAvatarClick(self, pComponent) -> "VOID": ...
    def OnClickScouter(self, pComponent) -> "VOID": ...

    def OnMouseBattleAttrAttackEnter(self, pComponent) -> "VOID": ...
    def OnMouseBattleAttrAttackLeave(self, pComponent) -> "VOID": ...
    def OnMouseBattleAttrDefenseEnter(self, pComponent) -> "VOID": ...
    def OnMouseBattleAttrDefenseLeave(self, pComponent) -> "VOID": ...

    def OnMouseWeightEnter(self, pComponent) -> "VOID": ...
    def OnMouseWeightLeave(self, pComponent) -> "VOID": ...


# #endif
