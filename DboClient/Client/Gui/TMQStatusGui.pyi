# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQStatusGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TMQStatusGui.h` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TMQStatusGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 10. 29
# Abstract		:
#
# Desc			: TMQ 진행 상태창

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

CLittleQuestContainer = object  # forward declaration (python: "what is a forward declaration")

class CTMQStatusGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sTimeBonus:
        self.fElapsed: "RwReal" = None
        self.bShow: "RwBool" = None
        self.srfTimeBonus: "CSurfaceGui" = None
        self.TimeBonusNum: "CNumberGui" = None

    def __init__(self, pName): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestroyInstance(self) -> "VOID": ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetTMQPoint(self, iPoint) -> "VOID": ...
    def ShowBonusTime(self, fBonusTime) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...

    def OnClicked_MinimizeButton(self, pComponent) -> "VOID": ...
    def OnClicked_SenarioButton(self, pComponent) -> "VOID": ...
    def OnClicked_InfoButton(self, pComponent) -> "VOID": ...
    def OnClicked_NextButton(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CTMQStatusGui" = None

    self.m_slotMinimizeButton: "gui.CSlot" = None
    self.m_slotSenarioButton: "gui.CSlot" = None
    self.m_slotStageButton: "gui.CSlot" = None
    self.m_slotNextButton: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그의 이름 스태틱
    self.m_pInfo: "gui.CStaticBox" = None  #/< '정보'
    self.m_pPoint: "gui.CStaticBox" = None  #/< '포인트'
    self.m_pCurPoint: "gui.CStaticBox" = None  #/< 현재 포인트
    self.m_pQuest: "gui.CStaticBox" = None  #/< '퀘스트'
    self.m_pQuestTitle: "gui.CStaticBox" = None  #/< 퀘스트 제목
    self.m_pQuestAim_1: "gui.CStaticBox" = None  #/< 퀘스트 목표 1
    self.m_pQuestAim_2: "gui.CStaticBox" = None  #/< 퀘스트 목표 2
    self.m_pQuestAim_3: "gui.CStaticBox" = None  #/< 퀘스트 목표 3
    self.m_pQuestAim_4: "gui.CStaticBox" = None  #/< 퀘스트 목표 4

    self.m_pMinimizeButton: "gui.CButton" = None  #/< 최소화 버튼
    self.m_pStageButton: "gui.CButton" = None  #/< 스테이지 정보
    self.m_pSenarioButton: "gui.CButton" = None  #/< 시나리오 버튼
    self.m_pNextButton: "gui.CButton" = None  #/< 다음 퀘스트 버튼

    self.m_SenarioButtonFlicker: "gui.CFlickerEffect" = None
    self.m_StageButtonFlicker: "gui.CFlickerEffect" = None

    self.m_srfGaugeBack: "CSurfaceGui" = None  #/< TMQ 포인트 백서페이스
    self.m_srfTMQContourLine_1: "CSurfaceGui" = None  #/< 구분선
    self.m_srfTMQContourLine_2: "CSurfaceGui" = None  #/< 구분선
    self.m_srfTMQContourLine_3: "CSurfaceGui" = None  #/< 구분선
    self.m_srfCouponSlot: "CSurfaceGui" = None  #/< 쿠폰 슬롯

    self.m_pTMQGauge: "gui.CProgressBar" = None  #/< TMQ 게이지

    self.m_pTMQQuestContainer: "CLittleQuestContainer" = None
    self.m_CouponSlot: "CRegularSlotGui" = None  #/< 쿠폰 슬롯
