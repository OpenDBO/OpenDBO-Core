# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/NPCShop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/NPCShop.h` (196 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NPCShop.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		:
#
# Desc			: NPC 상점

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

from NtlItem import *  # noqa: F403 (it is fine)

# gui
from eventtimer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from SurfaceGui import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

sNPC_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CNPCShop(CNtlPLGui, RWS.CEventHandler):
    dFIRST_PAGE = 0
    dMAX_PAGE = 4 ///< 한 탭 당 등록 수 있는 최대 페이지
    dMAX_ITEM_PANEL = 6 ///< Shop의 아이템 패널 갯수

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    class eShopType(IntEnum):
        SHOP_TYPE_NORMAL = auto()
        SHOP_TYPE_TENKAICHI = auto()

    @dataclass  # was a struct
    class ItemPanel:
        self.slot: "CRegularSlotGui" = None  #/< slot
        self.pItemPanel: "gui.CPanel" = None  #/< Item panel
        self.srfNeedItem: "CSurfaceGui" = None  #/< Need Item
        self.pItemName: "gui.CStaticBox" = None  #/< 이름
        self.pPoint: "gui.CStaticBox" = None  #/< 필요한 포인트(가격, 천하제일 무도회 포인트 등...)

        self.pstbNeedItemCount: "gui.CStaticBox" = None
        self.srfNeedItemIcon: "CSurfaceGui" = None

        self.bNeedItem: "RwBool" = None

    @dataclass  # was a struct
    class ShopItem:
        self.hItem: "SERIAL_HANDLE" = None
        self.wstrItemName: "str" = None
        self.iCount: "RwInt32" = None
        self.uiPrice: "RwUInt32" = None
        self.uiPoint: "RwUInt32" = None
        self.pITEM_DATA: "sITEM_TBLDAT" = None
        self.pNeedITEM_DATA: "sITEM_TBLDAT" = None

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    def GetNPCSerial(self) -> "SERIAL_HANDLE": ...
    def GetShopType(self) -> "eShopType": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def ResetCartTexture(self, eType) -> "VOID": ...

    def OpenShop(self, hNPC, pNPC_TBLDAT) -> "VOID": ...  #/< NPC 상점을 연다
    def CloseShop(self) -> "VOID": ...  #/< NPC 상점을 닫는다.

    def ClearShop(self) -> "VOID": ...  #/< Shop의 정보를 초기화 한다.
    def ClearPanels(self) -> "VOID": ...  #/< 패널 내용 전부 초기화 한다.

    def UpdateTabContent(self, byIndex) -> "VOID": ...  #/< 탭에 맞는 내용을 갱신한다
    def SetPage(self, iPage) -> "RwBool": ...  #/< 현재 페이지 설정
    def SetPanel(self, iPage) -> "VOID": ...  #/< 현재 페이지에 맞는 아이템 리스트를 보여준다.
    def SetPageButton(self) -> "VOID": ...

    def SelectItem(self, iPanelIndex) -> "VOID": ...  #/< 아이템을 사기 위해 선택을 하였다.

    def SetZenny(self) -> "VOID": ...  #/< 자신의 소지금 정보를 업데이트 한다.
    def SetMudosaPoint(self) -> "VOID": ...
    def SetRepairAllTooltip(self) -> "VOID": ...  #/< 현재 전체 수리비용을 계산하여 정보를 표시한다

    def GetPageCount_of_CurTab(self) -> "RwUInt8": ...  #/< 현재 탭에 속한 페이지의 갯수를 반환한다

    def IsFirstPage(self) -> "RwBool": ...
    def IsLastPage(self) -> "RwBool": ...

    def PtinSlot(self, iX, iY) -> "RwInt8": ...
    def PtinSlot_of_SmallIcon_in_panel(self, iX, iY) -> "RwInt8": ...
    def FocusEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...
    def SelectEffect(self, bPush, iSlotIdx=-1) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...
    def OnPostPaint(self) -> "VOID": ...

    def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID": ...  #/< 탭 버튼을 눌렀다

    def ClickedPrePageButton(self, pComponent) -> "VOID": ...  #/< 이전 버튼을 눌렀다.
    def ClickedNextPageButton(self, pComponent) -> "VOID": ...  #/< 다음 버튼을 눌렀다.
    def ClickedCloseButton(self, pComponent) -> "VOID": ...  #/< 닫기 버튼을 눌렀다.
    def ClickedRepairButton(self, pComponent) -> "VOID": ...  #/< 수리 버튼을 눌렀다.
    def ClickedRepairAllButton(self, pComponent) -> "VOID": ...  #/< 전체 수리 버튼을 눌렀다.
    def ClickedIdentifyButton(self, pComponent) -> "VOID": ...  #/< 아이템 감정 버튼을 눌렀다.

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...


    # protected:  (we are all consenting adults here)
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotTab: "gui.CSlot" = None
    self.m_slotPrePageButton: "gui.CSlot" = None
    self.m_slotNextPageButton: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotRepairButton: "gui.CSlot" = None
    self.m_slotRepairAllButton: "gui.CSlot" = None
    self.m_slotIdentifyButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotPostPaint: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_byInfoWindowIndex: "RwInt8" = None
    self.m_iMouseDownSlot: "RwInt32" = None  #/< 마우스로 눌린 슬롯의 인덱스
    self.m_iSelectedSlot: "RwInt32" = None  #/< 셀렉트 이펙트 슬롯
    self.m_iClickEffectedSlot: "RwInt32" = None

    self.m_pTabButton: "gui.CTabButton" = None  #< 탭 버튼

    self.m_ItemPanel = [None] * dMAX_ITEM_PANEL  # was ItemPanel[dMAX_ITEM_PANEL]  #/< ItemPanel

    self.m_BackLineSurface: "CWindowby3" = None  #/< 백라인

    self.m_FocusEffect: "CSurfaceGui" = None  #/< 슬롯 포커스 이펙트
    self.m_SelectEffect: "CSurfaceGui" = None  #/< 슬롯 셀렉트 이펙트
    self.m_MoneyBackPanel: "CSurfaceGui" = None  #/< 소지금 배경
    self.m_PageBackPanel: "CSurfaceGui" = None  #/< 페이지 배경

    self.m_pExitButton: "gui.CButton" = None  #/< 창닫기 버튼
    self.m_pRepairButton: "gui.CButton" = None  #/< 수리 버튼
    self.m_pRepairAllButton: "gui.CButton" = None  #/< 전체 수리 버튼
    self.m_pIdentifyButton: "gui.CButton" = None  #/< 아이템 감정 버튼
    self.m_pPrePageButton: "gui.CButton" = None  #/< 이전 페이지 넘어가기 버튼
    self.m_pNextPageButton: "gui.CButton" = None  #/< 다음 페이지 넘어가기 버튼

    self.m_pShopTitle: "gui.CStaticBox" = None  #/< 상점 이름
    self.m_pLargeBuyExplan: "gui.CStaticBox" = None  #/< 대량 구매 설명
    self.m_pPocketMoneytitle: "gui.CStaticBox" = None  #/< 소지금 제목
    self.m_pPocketMoney: "gui.CStaticBox" = None  #/< 소지금
    self.m_pCurrentPage: "gui.CStaticBox" = None  #/< 현재 페이지 표시

    ShopItem m_aShopItem[NTL_MAX_MERCHANT_TAB_COUNT][NTL_MAX_MERCHANT_COUNT]  #/ 각 탭별로 팔 수 있는 아이템 정보

    self.m_eShopType: "eShopType" = None

    self.m_hNPCSerial: "SERIAL_HANDLE" = None  #/< NPC 번호

    self.m_iCurTab: "RwInt32" = None  #/< 현재 탭 인덱스
    self.m_iCurPage: "RwInt32" = None  #/< 현재 페이지

    self.m_bFocus: "RwBool" = None  #/< 포커스를 얻었다.
