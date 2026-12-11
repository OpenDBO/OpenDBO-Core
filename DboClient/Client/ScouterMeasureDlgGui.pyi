# -*- coding: utf-8 -*-
"""
DboClient/Client/ScouterMeasureDlgGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/ScouterMeasureDlgGui.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScouterGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 9. 13
# Last Update	: 2007. 8. 28
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from NumberGui import *  # noqa: F403 (it is fine)

CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CScouterMeasureDlgGui(CNtlPLGui, RWS.CEventHandler):

    # public:  (we are all consenting adults here)

    class eNumberColor(IntEnum):
        NUMBERCOLOR_RED = auto()
        NUMBERCOLOR_YELLOW = auto()
        NUMBERCOLOR_WHITE = auto()

        NUM_COLOR = auto()

    @dataclass  # was a struct
    class sTarget:
        self.hTarget: "SERIAL_HANDLE" = None
        self.pSobTarget: "CNtlSob" = None
        self.dwDisplayFlag: "DWORD" = None
        self.fTimer: "RwReal" = None

        def __init__(self):
            super().__init__()  # was a C++ initializer list: hTarget(INVALID_SERIAL_ID)
            def pSobTarget(self, arg1) -> ",":
                def dwDisplayFlag(self) -> ",":
                    def fTimer(self, f) -> ",":
                        pass  # TODO(snake): port the rest of this

    @dataclass  # was a struct
    class sPowerData(sTarget):

        self.bShowScouterBack: "RwBool" = None

        self.uiOffencePower: "RwUInt32" = None  #/< 목표 전투력
        self.uiMoreMeasureCount: "RwUInt32" = None  #/< 전투력을 갱신한 횟수

        self.fTimeRecievePower: "RwReal" = None  #/< 전투력을 서버로부터 받은 시간
        self.fTimeAdjustPower: "RwReal" = None  #/< 전투력 보간 시간
        self.fTimeDisplayPower: "RwReal" = None  #/< 전투력 수치를 보여주는 시간

        self.iAdjustCount: "RwInt32" = None  #/< 전투력 보간 횟수

        self.bAskPower: "bool" = None  #/< Requested attack power level

        def __init__(self):
            super().__init__()  # was a C++ initializer list: bShowScouterBack(true)
            def uiOffencePower(self) -> ",":
                def uiMoreMeasureCount(self) -> ",":
                    def fTimeRecievePower(self, f) -> ",":
                        def fTimeAdjustPower(self, f) -> ",":
                            def fTimeDisplayPower(self, f) -> ",":
                                def iAdjustCount(self) -> ",":
                                    def bAskPower(self, false) -> ",":
                                        pass  # TODO(snake): port the rest of this


    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...
    def Clear(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def StartMeasure(self) -> "VOID": ...  #/< 스카우터 측정을 시작한다

    # 전투력 측정 관련
    def MeasurePower_Init(self) -> "RwBool": ...
    def MeasurePower_Destroy(self) -> "VOID": ...
    def MeasurePower_Display(self, uiPower, nPhysOffence, nPhysDefence, nEnergyOffence, nEnergyDefence, nHitRate, nDodge) -> "VOID": ...
    def MeasurePower_AskPowertoServer(self) -> "VOID": ...

    # 히든 오브젝트 찾기 관련

    def EndDisplayImmediately(self) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)


    self.m_pFlaMeasureBg: "gui.CFlash" = None
    self.m_pFlashDirect: "gui.CFlash" = None
    self.m_pPn_AttackRate: "gui.CPanel" = None
    self.m_pPn_DodgeRate: "gui.CPanel" = None

    self.m_pdlgPhysicalEnergy: "gui.CDialog" = None

    self.m_pPn_OffenceBg: "gui.CPanel" = None
    self.m_pPn_DefenceBg: "gui.CPanel" = None
    self.m_pPn_AttackEnergyName: "gui.CPanel" = None

    self.m_pPn_EnergyOffece: "gui.CPanel" = None
    self.m_pPgb_PhysicalOffence: "gui.CProgressBar" = None

    self.m_pPn_EnergyDefence: "gui.CPanel" = None
    self.m_pPgb_PhysicalDefence: "gui.CProgressBar" = None

    self.m_pStb_PhysicalOffence: "gui.CStaticBox" = None
    self.m_pStb_EnergyOffece: "gui.CStaticBox" = None
    self.m_pStb_PhysicalDefence: "gui.CStaticBox" = None
    self.m_pStb_EnergyDefence: "gui.CStaticBox" = None

    self.m_Number = [None] * NUM_COLOR  # was CNumberGui[NUM_COLOR]
    self.m_NumberDistance: "CNumberGui" = None

    self.m_numberHitRate: "CNumberGui" = None
    self.m_numberDodge: "CNumberGui" = None

    self.m_srfDistanceMark: "CSurfaceGui" = None
    self.m_srfDistanceUnit: "CSurfaceGui" = None

    #

    self.m_slotPaint: "gui.CSlot" = None

    #

    self.m_bShowCombatInfo: "bool" = None

    self.m_scouterData: "sPowerData" = None

    self.m_bOutofOrder: "bool" = None
