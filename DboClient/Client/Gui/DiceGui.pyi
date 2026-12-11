# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DiceGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DiceGui.h` (172 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DiceGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 5. 26
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SlotGui import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)

sITEM_PROFILE = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sWaitDiceDisappear:
    self.fElapsedDisappear: "RwReal" = None  #/< 주사위가 사라지기까지의 시간
    self.bWaitDisappear: "RwBool" = None  #/< 주사위가 사라지기를 기다리는지 여부

    def __init__(self):
        super().__init__()  # was a C++ initializer list: fElapsedDisappear(0.f), bWaitDisappear(false)

class CDiceGui(CNtlPLGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName, byWorkID):
        super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
        ,m_byWorkID(byWorkID)
    ,m_byResultNum(0)
    ,m_bGenerateResultEvent(False)
    ,m_byFunctionFlag(dDICE_FUNCTION_NONE)

    def __del__(self):
        pass

    @abstractmethod
    def Create(self, byFunctionFlag) -> "RwBool": ...
    @abstractmethod
    def Destroy(self) -> "VOID": ...

    @abstractmethod
    def ReadyDice(self) -> "RwBool": ...

    def GetWorkID(self) -> "RwUInt8":
        return m_byWorkID

    def SetResultNum(self, byNum) -> "VOID":
        m_byResultNum = byNum
    @abstractmethod
    def Switch(self, bOpen) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass

    # protected:  (we are all consenting adults here)
    self.m_byWorkID: "RwUInt8" = None
    self.m_byResultNum: "RwUInt8" = None
    self.m_bGenerateResultEvent: "RwBool" = None
    self.m_byFunctionFlag: "RwUInt8" = None


class CActionDiceGui(CDiceGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName, byWorkID):
        super().__init__()  # was a C++ initializer list: CDiceGui(pName, byWorkID)
        def __del__(self): ...

    def Create(self, byFunctionFlag) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def Switch(self, bOpen) -> "VOID": ...

    def ReadyDice(self) -> "RwBool": ...
    def SetResultNum(self, byNum) -> "VOID": ...

    def SetExplain(self, pwcText) -> "VOID": ...
    def SetExplain2(self, pwcText) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, pName):
        pass

    def CheckInfoWindow(self) -> "VOID": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnFSCallback(self, pcString, pcString2) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotFSCallback: "gui.CSlot" = None
    self.m_slotMovieEnd: "gui.CSlot" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pflashDice: "gui.CFlash" = None  #/< 주사위 플래쉬

    self.m_pActionDiceExplain: "gui.CStaticBox" = None  #/< 액션 주사위 설명
    self.m_pActionDiceExplain2: "gui.CStaticBox" = None  #/< 액션 주사위 설명2
    self.m_pResultNum: "gui.CStaticBox" = None  #/< 주사위를 굴린 숫자


class CItemDiceGui(CDiceGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName, byWorkID): ...
    def __del__(self): ...

    def Create(self, byFunctionFlag) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def Switch(self, bOpen) -> "VOID": ...

    def ReadyDice(self) -> "RwBool": ...
    def SetResultNum(self, byNum) -> "VOID": ...

    def SetExplain(self, pwcText) -> "VOID": ...

    def SetItemData(self, pItemData) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, pName):
        pass

    def CheckInfoWindow(self) -> "VOID": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnMovieEnd(self, pComponent) -> "VOID": ...
    def OnFSCallback(self, pcString, pcString2) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotFSCallback: "gui.CSlot" = None
    self.m_slotMovieEnd: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pflashDice: "gui.CFlash" = None  #/< 주사위 플래쉬

    self.m_pAutoDiceExplain: "gui.CStaticBox" = None  #/< 자동 주사위 설명
    self.m_pResultNum: "gui.CStaticBox" = None  #/< 주사위를 굴린 숫자

    self.m_pTimeGauge: "gui.CProgressBar" = None  #/< 주사위 굴리기 시간 제한

    self.m_srfItemSlot: "CSurfaceGui" = None  #/< 아이템 슬롯 배경
    self.m_srfTimeGaugeBack: "CSurfaceGui" = None  #/< 주사위 굴리기 시간 제한 배경

    self.m_slot: "CRegularSlotGui" = None  #/< 아이템 슬롯

    self.m_fElapsed: "RwReal" = None  #/< 주사위를 굴려야 할 제한 시간

    self.m_WaitDiceDisappear: "sWaitDiceDisappear" = None  #/< 주사위가 사라질 때까지 필요로 하는 정보

    self.m_pItemProfile: "sITEM_PROFILE" = None
