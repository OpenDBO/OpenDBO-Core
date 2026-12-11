# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/WareHouseGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/WareHouseGui.h` (196 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CWarehouseGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 11. 20
# Abstract		:
#
# Desc			: CWarehouseGui
# 한 캐릭터가 가지는 16칸의 일반창고 3개
# 한 계정의 모든 캐릭터가 공유하는 16칸의 공유창고를 구현
# 제니는 공유창고에만 저장되는 것으로써 한 계정의 모든 캐릭터
# 가 공유한다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlItem import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from SlotGui import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#	CWarehouseGui
#////////////////////////////////////////////////////////////////////////

class CWarehouseGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def RegisterWarehouseIndex(self, byIndex) -> "VOID": ...
    def ShowDisableSlot(self, bShow, bySlot) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def Init(self) -> "VOID": ...

    def UpdateItems(self) -> "VOID": ...

    def PtinSlot(self, iX, iY) -> "RwInt8": ...  #/< 마우스가 영역으로 들어온 슬롯을 찾는다.
    def FocusEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...
    def SelectEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> "VOID": ...
    def ClickedPopupMenuButton(self, pComponent) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotPopupMenuButton: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_iMouseDownSlot: "RwInt32" = None  #/< 마우스로 눌린 슬롯의 인덱스
    self.m_iSelectedSlot: "RwInt32" = None  #/< 셀렉트 이펙트 슬롯
    self.m_iClickEffectedSlot: "RwInt32" = None  #/< 현재 클릭 이펙트가 생긴 슬롯

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그의 이름 스태틱

    self.m_FocusEffect: "CSurfaceGui" = None  #/< 슬롯 포커스 이펙트
    self.m_SelectEffect: "CSurfaceGui" = None  #/< 슬롯 셀렉트 이펙트

    self.m_byWarehouseIndex: "RwUInt8" = None  #/< 몇 번째 창고인지

    self.m_bFocus: "RwBool" = None  #/< 포커스를 얻었다.

    self.m_Slot = [None] * NTL_MAX_BANK_ITEM_SLOT  # was CRegularSlotGui[NTL_MAX_BANK_ITEM_SLOT]  #/< 아이템 슬롯


#////////////////////////////////////////////////////////////////////////
#	CWarehouseCommon
#////////////////////////////////////////////////////////////////////////

class CWarehouseCommonGui(CWarehouseGui):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SetNPCHandle(self, hHandle) -> "VOID": ...
    def GetNPCHandle(self) -> "SERIAL_HANDLE": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def ClickedZennyButton(self, pComponent) -> "VOID": ...

    def OnPostPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotZennyButton: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None

    self.m_pZennyButton: "gui.CButton" = None
    self.m_pZenny: "gui.CStaticBox" = None
    self.m_pMoneyIconTexture: "gui.CTexture" = None

    self.m_srfZennySlotDestination: "CSurfaceGui" = None  #/< 제니 슬롯 Destination 이미지

    self.m_bZennySlotDestination: "RwBool" = None
    self.m_uiZenny: "RwUInt32" = None
    self.m_hNPCSerial: "SERIAL_HANDLE" = None  #/< 창고지기 NPC Serial


#////////////////////////////////////////////////////////////////////////
#	CWarehouseBar
#////////////////////////////////////////////////////////////////////////

class CWarehouseBarGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def RegisterWarehouse(self, byIndex, pWarehouseGui) -> "VOID": ...
    def GetNPCSerial(self) -> "SERIAL_HANDLE": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def CloseWarehouse(self) -> "VOID": ...

    def Clicked_1_Button(self, pComponent) -> "VOID": ...
    def Clicked_2_Button(self, pComponent) -> "VOID": ...
    def Clicked_3_Button(self, pComponent) -> "VOID": ...
    def Clicked_Common_Button(self, pComponent) -> "VOID": ...
    def ClickedAllButton(self, pComponent) -> "VOID": ...
    def ClickedCloseButton(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotWarehouseBtn = [None] * NTL_MAX_BANKSLOT_COUNT  # was gui.CSlot[NTL_MAX_BANKSLOT_COUNT]
    self.m_slot_All_Button: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pWarehouseBtn = [None] * NTL_MAX_BANKSLOT_COUNT  # was gui.CButton[NTL_MAX_BANKSLOT_COUNT]  #/< 창고 버튼
    self.m_p_All_Button: "gui.CButton" = None  #/< 모든 창고 버튼
    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼

    self.m_hNPCSerial: "SERIAL_HANDLE" = None  #/< 창고지기 NPC Serial

    self.m_pWareHouseGui = [None] * NTL_MAX_BANKSLOT_COUNT  # was CWarehouseGui[NTL_MAX_BANKSLOT_COUNT]
