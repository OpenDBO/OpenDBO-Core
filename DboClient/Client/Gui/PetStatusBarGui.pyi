# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetStatusBarGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PetStatusBarGui.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: PetStatusBarGui.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2007. 8. 16
# Abstract		: DBO Pet HP/MP gui.
#
# Desc         : Summon Pet의 StatusBar GUI를 표시하는 클래스
#

# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

#sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

CBuffDispGui = object  # forward declaration (python: "what is a forward declaration")

class CPetStatusBarGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> None: ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def UpdateBeforeCamera(self, fElapsed) -> None: ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, pMsg) -> None: ...

    def GetInstance(self) -> "CPetStatusBarGui": ...
    def DeleteInstance(self) -> None: ...

    def SetPetID(self, uiSerialId) -> None: ...  #/< 소환한 Pet의 ID를 설정한다.
    def GetPetID(self) -> "RwUInt32": ...

    # protected:  (we are all consenting adults here)
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnPaintLast(self, arg1) -> "VOID": ...
    # VOID    OnPaintPower(VOID);
    # VOID    OnMovePower( RwInt32 nOldX, RwInt32 nOldY );
    def OnClickInfoBtn(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureMouseUp(self, key) -> "VOID": ...

    def UpdatePetInfo(self) -> None: ...  #/< Pet의 정보를 UI에 업데이트한다.
    #void	UpdatePetPowerValue();					///< Pet의 전투력을 UI에 업데이트한다.
    def ToggleInfo(self) -> None: ...  #/< 상세 정보창을 토글한다

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CPetStatusBarGui" = None  #/< 싱글톤 객체

    self.m_ppgbHp: "gui.CProgressBar" = None
    self.m_ppgbEp: "gui.CProgressBar" = None
    self.m_sttHp: "gui.CStaticBox" = None
    self.m_sttMp: "gui.CStaticBox" = None
    self.m_pbtnPetInfo: "gui.CButton" = None
    self.m_psttNickName: "gui.CStaticBox" = None

    # disable by daneos
    # gui::CPanel*		m_ppnlPowerText;
    # CNumberGui			m_numPower;

    self.m_pPnlInfoBack: "gui.CPanel" = None
    self.m_pSttInfoLPLabel: "gui.CStaticBox" = None
    self.m_pSttInfoEPLabel: "gui.CStaticBox" = None
    self.m_pSttInfoHRLabel: "gui.CStaticBox" = None
    self.m_pSttInfoDRLabel: "gui.CStaticBox" = None
    self.m_pSttInfoPOLabel: "gui.CStaticBox" = None
    self.m_pSttInfoPDLabel: "gui.CStaticBox" = None
    self.m_pSttInfoEDLabel: "gui.CStaticBox" = None
    self.m_pSttInfoLP: "gui.CStaticBox" = None
    self.m_pSttInfoEP: "gui.CStaticBox" = None
    self.m_pSttInfoHR: "gui.CStaticBox" = None  # 공격 성공율
    self.m_pSttInfoDR: "gui.CStaticBox" = None  # 회피율
    self.m_pSttInfoPO: "gui.CStaticBox" = None  # 공격력
    self.m_pSttInfoPD: "gui.CStaticBox" = None  # 타격 방어력
    self.m_pSttInfoED: "gui.CStaticBox" = None  # 기공 방어력

    #CFilteredSurfaceGui m_surCharacter;
    self.m_texCharacter: "gui.CTexture" = None
    self.m_surCharacter: "CSurfaceGui" = None  #/< Pet Illust -by Kell

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPaintLast: "gui.CSlot" = None
    self.m_slotInfoBtnClick: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureMouseUp: "gui.CSlot" = None
    # gui::CSlot          m_slotPowerPaint;
    # gui::CSlot          m_slotPowerMove;

    # Emergency Effect
    self.m_feEmergency: "gui.CFlickerEffect" = None

    # RP Gauge
    self.m_fDestValue: "RwReal" = None
    self.m_fCurrentValue: "RwReal" = None
    self.m_nMaxValue: "RwInt32" = None

    # Buff
    self.m_pBuff: "CBuffDispGui" = None

    self.m_bDelete: "RwBool" = None
    self.m_uiPetID: "RwUInt32" = None
    self.m_bShowInfo: "bool" = None  #/< 정보 윈도우의 표시 여부
