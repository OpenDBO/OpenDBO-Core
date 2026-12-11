# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NetPyShopCartGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NetPyShopCartGui.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NetPyShopCartGui.h
# Author		: Cho Haesung
# Copyright		: (주)NTL
# Date			: 2009. 6. 25
# Abstract		:
#
# Desc			: Commercial 기능 중 NetPyShop의 Cart GUI 및 기능을 정의하는 Class

# #ifndef __NETPYSHOP_CART_GUI_H__  (preprocessor? i barely know her)
__NETPYSHOP_CART_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

# Core
from ceventhandler import *  # noqa: F403 (it is fine)

# Shared
from NtlPacketUG import *  # noqa: F403 (it is fine)

# Gui
from eventtimer import *  # noqa: F403 (it is fine)
from gui_slot import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Dbo
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

sSHOP_BUY_CART = object  # forward declaration (python: "what is a forward declaration")
SDboEventNetPyShopEvent = object  # forward declaration (python: "what is a forward declaration")

dNETPYSHOP_CART_INVALID_INDEX = (-1)

class CNetPyShopCartGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    class eNetPyShopCartDefinedValue(IntEnum):
        MAX_SLOT = 12  #/< Buy, Sell을 위해 제공되는 각각의 최대 슬롯 갯수

    @dataclass  # was a struct
    class MouseDownSlot:
        self.iSlotKind: "RwInt32" = None
        self.iSlotIndex: "RwInt32" = None

        def __init__(self):
            iSlotKind = dNETPYSHOP_CART_INVALID_INDEX
            iSlotIndex = dNETPYSHOP_CART_INVALID_INDEX

    class AnonymousEnum8390(IntEnum):
        BUY_SLOT = auto()

        SLOTKIND_NUM = auto()

    @dataclass  # was a struct
    class BuySlotInfo:
        self.NPCShopBuyInfo: "sSHOP_BUY_CART" = None  #/< 서버로 넘기기 위한 정보
        self.slot: "CRegularSlotGui" = None

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OpenCart(self) -> "VOID": ...  #/< 카트 UI를 연다
    def CloseCart(self) -> "VOID": ...  #/< 카트를 닫는다.

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    #/< 자신이 사고 팔 아이템을 더하거나 뺀다.
    #/< iSlotKind : BUY_SLOT
    #/< iSlotY : Trade Slot Index
    #/< iCount : 갯수
    def AddItem(self, iSlotKind, iSlotY, iCount) -> "VOID": ...
    def SubItem(self, iSlotKind, iSlotY, iCount) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, pMsg) -> "VOID": ...

    def Clear(self) -> "VOID": ...  #/< 트레이드 카트의 정보를 지운다.
    def ClearSlot(self, iSlotKind, iSlot) -> "VOID": ...  #/< 해당 슬롯의 내용을 지운다.

    def AddItemCount(self, iSlotKind, iSlot, iCount) -> "VOID": ...  #/< 슬롯의 아이템 갯수를 더하거나 뺀다.
    def UpdateCount(self, bySlotKind, bySlot, byCount) -> "VOID": ...

    def CalcTotalBuyPrice(self) -> "VOID": ...  #/< 총 구입액 계산

    #/< NPCShop 또는 인벤에서 아이템을 올리는 방법에 따라 분류
    def RegBuyItemByDrag(self, iSlot) -> "VOID": ...
    def RegBuyItemByEvent(self, iSlot, TradeInfo) -> "VOID": ...

    def FindEmptySlot(self, iSlotType) -> "RwInt32": ...  #/< Slot 종류별 비어있는 가장 빠른 순서의 슬롯의 찾는다.
    def FindSlot(self, bySlotType, uiSerial) -> "RwInt32": ...
    def PtinSlot(self, iSlotKind, iX, iY) -> "RwInt32": ...

    def CheckInfoWindow(self) -> "VOID": ...  #/< 상황에 따라 인포윈도우를 닫는다

    def FocusEffect(self, bPush, iSlotKind=0, iSlotIdx=-1) -> "VOID": ...  #/< 슬롯 포커스 이펙트

    def OnPaint(self) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> "VOID": ...
    def ClickedBuyButton(self, pComponent) -> "VOID": ...  #/< 선택한 물품들을 산다.

    def ClickUpButton(self, pComponent) -> "VOID": ...  #/< 아이템 갯수 더하기 버튼을 눌렀다
    def ClickDownButton(self, pComponent) -> "VOID": ...  #/< 아이템 갯수 빼기 버튼을 눌렀다

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouse: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotBtnZenny: "gui.CSlot" = None
    self.m_slotClickedBuy: "gui.CSlot" = None
    gui.CSlot m_slotUpButton[SLOTKIND_NUM][MAX_SLOT]
    gui.CSlot m_slotDownButton[SLOTKIND_NUM][MAX_SLOT]

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_MouseDownSlot: "MouseDownSlot" = None  #/< 마우스로 눌린 슬롯

    self.m_pMoneyIconTexture: "gui.CTexture" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pBuyButton: "gui.CButton" = None  #/< 구입 버튼

    gui.CButton* m_pUpButton[SLOTKIND_NUM][MAX_SLOT]  #/< 아이템 갯수 더하기 버튼
    gui.CButton* m_pDownButton[SLOTKIND_NUM][MAX_SLOT]  #/< 아이템 갯수 빼기 버튼

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그의 이름 스태틱
    self.m_pTotalBuyMoney: "gui.CStaticBox" = None  #/< 총 구입 금액
    self.m_pTotalSellMoney: "gui.CStaticBox" = None  #/< 총 판매 금액

    self.m_FocusEffect: "CSurfaceGui" = None  #/< 슬롯 포커스 이펙트
    self.m_BuyBar: "CSurfaceGui" = None  #/< 사기 서페이스

    self.m_bFocus: "RwBool" = None  #/< 포커스를 얻었다.

    self.m_iCurTabIndex: "RwInt32" = None  #/< 현재의 탭 인덱스

    self.m_BuySlotInfo = [None] * MAX_SLOT  # was BuySlotInfo[MAX_SLOT]  #/< 왼쪽 슬롯 정보

    self.m_uiTotalBuyPrice: "RwUInt32" = None  #/< 총 구입 금액


# #endif
