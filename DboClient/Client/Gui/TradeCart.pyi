# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TradeCart.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TradeCart.h` (225 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TradeCart.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		:
#
# Desc			: Trade 시 이용할 쇼핑 카트
# BuySlot의 Serial은 아이템테이블 것을 쓰고
# SellSlot의 Serial은 Sob의 것을 쓴다

# pragma once: Python only imports a module once, so this is now a feature

from SlotGui import *  # noqa: F403 (it is fine)
from gui_slot import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from NtlPacketUG import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

sSHOP_BUY_CART = object  # forward declaration (python: "what is a forward declaration")
sSHOP_SELL_CART = object  # forward declaration (python: "what is a forward declaration")
SDboEventShop = object  # forward declaration (python: "what is a forward declaration")

class CTradeCart(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    class eTradeCartDefinedValue(IntEnum):
        MAX_SLOT = 12  #/< Buy, Sell을 위해 제공되는 각각의 최대 슬롯 갯수

    class AnonymousEnum3009(IntEnum):
        BUY_SLOT = auto()
        SELL_SLOT = auto()

        SLOTKIND_NUM = auto()

    class eTradeCartTextureType(IntEnum):
        TRADECART_TEXTURE_NORMAL = auto()
        TRADECART_TEXTURE_TENKAICHI = auto()

    @dataclass  # was a struct
    class MouseDownSlot:
        self.iSlotKind: "RwInt32" = None
        self.iSlotIndex: "RwInt32" = None

        def __init__(self):
            iSlotKind = -1
            iSlotIndex = -1

    @dataclass  # was a struct
    class BuySlotInfo:
        self.NPCShopBuyInfo: "sSHOP_BUY_CART" = None  #/< 서버로 넘기기 위한 정보
        self.slot: "CRegularSlotGui" = None
        self.TakeItem: "sITEM_DATA" = None  #/< 유저간 거래시 받을 아이템
        self.hGiveHandle: "SERIAL_HANDLE" = None  #/< 유저간 거래시 받을 아이템의 핸들(서버상에 존재, 현재 자신이 가지고 있지는 않다.)

        def __init__(self):
            super().__init__()  # was a C++ initializer list: hGiveHandle(INVALID_SERIAL_ID)
            memset((void*)&TakeItem, 0, len(TakeItem) )
            TakeItem.itemNo = INVALID_SERIAL_ID

    @dataclass  # was a struct
    class SellSlotInfo:
        self.NPCShopSellInfo: "sSHOP_SELL_CART" = None  #/< 서버로 넘기기 위한 정보
        self.slot: "CRegularSlotGui" = None

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OpenCart(self, eType, uiSerial) -> "VOID": ...  #/< 카트 UI를 연다
    def CloseCart(self, eType) -> "VOID": ...  #/< 카트를 닫는다.

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def GetTargetSerial(self) -> "RwUInt32": ...

    #/< 자신이 사고 팔 아이템을 더하거나 뺀다.
    #/< iSlotKind : BUY_SLOT, SELL_SLOT
    #/< iSlotY : Trade Slot Index
    #/< iCount : 갯수
    def AddItem(self, iSlotKind, iSlotY, iCount, itemTblidx) -> "VOID": ...
    def SubItem(self, iSlotKind, iSlotY, iCount, itemTblidx) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, pMsg) -> "VOID": ...

    def ResetCartTexture(self, eType) -> "VOID": ...

    def Clear(self) -> "VOID": ...  #/< 트레이드 카트의 정보를 지운다.
    def ClearSlot(self, iSlotKind, iSlot) -> "VOID": ...  #/< 해당 슬롯의 내용을 지운다.

    def AddItemCount(self, iSlotKind, iSlot, iCount, itemSerial) -> "VOID": ...  #/< 슬롯의 아이템 갯수를 더하거나 뺀다.
    def UpdateCount(self, bySlotKind, bySlot, byCount) -> "VOID": ...

    def CalcTotalBuyPrice(self) -> "VOID": ...  #/< 총 구입액 계산
    def CalcTotalSellPrice(self) -> "VOID": ...  #/< 총 판매액 계산

    #/< NPCShop 또는 인벤에서 아이템을 올리는 방법에 따라 분류
    def RegBuyItemByDrag(self, iSlot) -> "VOID": ...
    def RegSellItemByDrag(self, iSlot) -> "VOID": ...

    def RegBuyItemByEvent(self, iSlot, TradeInfo) -> "VOID": ...
    def RegSellItemByEvent(self, iSlot, TradeInfo) -> "VOID": ...

    # 유저 트레이드에서 아이템을 등록할 때
    def RegTakeItemByPacket(self, iSlot, hTakeHandle, pITEM_DATA, byCount) -> "VOID": ...
    def RegGiveItemByPacket(self, iSlot, uiSerial, byCount) -> "VOID": ...

    def FindEmptySlot(self, iSlotType) -> "RwInt32": ...  #/< Slot 종류별 비어있는 가장 빠른 순서의 슬롯의 찾는다.
    def FindSlot(self, bySlotType, uiSerial) -> "RwUInt8": ...
    def PtinSlot(self, iSlotKind, iX, iY) -> "RwInt32": ...

    def CheckInfoWindow(self) -> "VOID": ...  #/< 상황에 따라 인포윈도우를 닫는다

    def FocusEffect(self, bPush, iSlotKind=0, iSlotIdx=-1) -> "VOID": ...  #/< 슬롯 포커스 이펙트

    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...

    def ClickedCloseButton(self, pComponent) -> "VOID": ...

    def ClickedZennyButton(self, pComponent) -> "VOID": ...

    def ClickedBuyButton(self, pComponent) -> "VOID": ...  #/< 선택한 물품들을 산다.
    def ClickedSellButton(self, pComponent) -> "VOID": ...  #/< 선택한 물품들을 판다.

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
    self.m_slotPostPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotRightLockButton: "gui.CSlot" = None
    self.m_slotRightUnlockButton: "gui.CSlot" = None
    self.m_slotBtnZenny: "gui.CSlot" = None
    self.m_slotClickedBuy: "gui.CSlot" = None
    self.m_slotClickedSell: "gui.CSlot" = None
    gui.CSlot m_slotUpButton[SLOTKIND_NUM][MAX_SLOT]
    gui.CSlot m_slotDownButton[SLOTKIND_NUM][MAX_SLOT]

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_MouseDownSlot: "MouseDownSlot" = None  #/< 마우스로 눌린 슬롯

    self.m_pMoneyIconTexture: "gui.CTexture" = None

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pZennyButton: "gui.CButton" = None  #/< 제니 버튼(유저 트레이드용 오른쪽 제니 버튼)
    self.m_pBuyButton: "gui.CButton" = None  #/< 구입 버튼
    self.m_pSellButton: "gui.CButton" = None  #/< 판매 버튼

    gui.CButton* m_pUpButton[SLOTKIND_NUM][MAX_SLOT]  #/< 아이템 갯수 더하기 버튼
    gui.CButton* m_pDownButton[SLOTKIND_NUM][MAX_SLOT]  #/< 아이템 갯수 빼기 버튼

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그의 이름 스태틱
    self.m_pTotalBuyMoney: "gui.CStaticBox" = None  #/< 총 구입 금액
    self.m_pTotalSellMoney: "gui.CStaticBox" = None  #/< 총 판매 금액

    self.m_FocusEffect: "CSurfaceGui" = None  #/< 슬롯 포커스 이펙트
    self.m_BuyBar: "CSurfaceGui" = None  #/< 사기 서페이스
    self.m_SellBar: "CSurfaceGui" = None  #/< 팔기 서페이스
    self.m_GiveBar: "CSurfaceGui" = None  #/< 받기 서페이스
    self.m_TakeBar: "CSurfaceGui" = None  #/< 주기 서페이스
    self.m_srfZennySlotDestination: "CSurfaceGui" = None  #/< 제니 슬롯 Destination 이미지

    self.m_LeftLockSurface: "CWindowby3" = None  #/< 왼쪽 잠김 서페이스
    self.m_RightLockSurface: "CWindowby3" = None  #/< 오른쪽 잠김 서페이스

    self.m_bFocus: "RwBool" = None  #/< 포커스를 얻었다.
    self.m_bLeftLock: "bool" = None  #/< 왼쪽 물품 등록 잠김
    self.m_bRightLock: "bool" = None  #/< 오른쪽 물품 등록 잠김
    self.m_bZennySlotDestination: "RwBool" = None

    self.m_eTextureType: "eTradeCartTextureType" = None  #/< 카트 텍스처 타입
    self.m_uiSubjectSerial: "RwUInt32" = None  #/< TradeCart를 대상 Serial
    self.m_eDialogType: "eDialogType" = None  #/< 어떤 거래를 위한 카트인가
    self.m_iCurTabIndex: "RwInt32" = None  #/< 현재의 탭 인덱스

    self.m_BuySlotInfo = [None] * MAX_SLOT  # was BuySlotInfo[MAX_SLOT]  #/< 왼쪽 슬롯 정보
    self.m_SellSlotInfo = [None] * MAX_SLOT  # was SellSlotInfo[MAX_SLOT]  #/< 오른쪽 슬롯 정보

    self.m_uiTotalSellPrice: "RwUInt32" = None  #/< 총 판매 금액

    self.m_byOthersEmptySlot: "RwUInt8" = None  #/< 유저간 거래시 상대방의 거래 가능한 빈 슬롯수
    self.m_uiUserTradePacketCount: "RwUInt32" = None  #/< 유저간 거래시 업데이트 된 상대방의 패킷의 갯수
