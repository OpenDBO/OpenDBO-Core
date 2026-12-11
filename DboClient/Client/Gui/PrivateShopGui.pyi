# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PrivateShopGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PrivateShopGui.h` (313 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PrivateShopGui.h
# Author		: Jinsung, Kim -> Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2007. 7. 4 -> 2007. 12. 19
# Abstract		: DBO 개인상점
#
# Desc         :

# #ifndef __PRIVATE_SHOP_GUI_H__  (preprocessor? i barely know her)
__PRIVATE_SHOP_GUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

# 개인상점 아이템의 위치
dPRIVATESHOP_UI_ITEM_TOP = 42
dPRIVATESHOP_UI_ITEM_LEFT = 20
dPRIVATESHOP_UI_ITEM_GAP = 55

dPRIVATESHOP_UI_BGLINE_LEFT = 9
dPRIVATESHOP_UI_BGLINE_TOP = 30
dPRIVATESHOP_UI_SHOP_BGLINE_WIDTH = 303
dPRIVATESHOP_UI_SHOP_BGLINE_HEIGHT = 347
dPRIVATESHOP_UI_NOTE_BGLINE_WIDTH = 303
dPRIVATESHOP_UI_NOTE_BGLINE_HEIGHT = 375
dPRIVATESHOP_UI_BUY_AWAY_LEFT = 30
dPRIVATESHOP_UI_SELL_AWAY_LEFT = 115

dPRIVATESHOP_UI_ITEM_HEIGHT = DBOGUI_ICON_SIZE
dPRIVATESHOP_UI_ITEM_WIDTH = DBOGUI_ICON_SIZE

dPRIVATESHOP_UI_CALC_OFFSET = 104


CPrivateShopItemGui = object  # forward declaration (python: "what is a forward declaration")
CPrivateShopGui = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief 개인상점 아이템 슬롯
class CPrivateShopItemGui:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self, rectArea, pEffectSelect, pEffectFocus, pParent, pPrivateShopGui) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # Callback
    def OnPaint(self) -> None: ...
    def OnBgPaint(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnMouseDown(self, key) -> None: ...
    def OnMouseUp(self, key) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...
    def OnMouseMove(self, nFlags, nX, nY) -> None: ...
    def OnClickedBtnPrice(self, pComponent) -> None: ...

    # Interface
    def Clear(self) -> None: ...
    def Show(self, bShow=True) -> None:
        m_pShopItem.Show(bShow)

    def GetPos(self) -> "RwUInt8":
        return m_uiPos
    def SetPos(self, uiPos) -> None:
        m_uiPos = uiPos

    def GetIcon(self) -> "CRegularSlotGui":
        return m_pShopItemIcon
    def SetIcon(self, uiPos, uiSerial, uiCount, uiPrice, uiItemState, eSerialType) -> None: ...

    def GetSerial(self) -> "SERIAL_HANDLE":
        return m_pShopItemIcon.GetSerial()
    def GetCount(self) -> "RwUInt32":
        return m_pShopItemIcon.GetCount()
    def GetPrice(self) -> "RwUInt32":
        return m_pShopItemIcon.GetPrice()
    def GetItemTable(self) -> "sITEM_TBLDAT":
        return m_pShopItemIcon.GetItemTable()

    def SetItemState(self, uiItemState) -> None:
        m_uiItemState = uiItemState
    def GetItemState(self) -> "RwUInt8":
        return m_uiItemState

    def GetShopItemRect(self) -> "CRectangle": ...
    def EnablePrice(self, bEnable=True) -> None:
        m_pShopItemPrice.ClickEnable(bEnable)


    # protected:  (we are all consenting adults here)
    # Components
    self.m_pShopItem: "gui.CDialog" = None  #/< Item의 Dialog
    self.m_pShopItemBg: "gui.CPanel" = None  #/< Item Slot의 배경
    self.m_pShopItemName: "gui.CStaticBox" = None  #/< Item 이름
    self.m_pShopItemPrice: "gui.CButton" = None  #/< Item 가격
    self.m_pShopItemIcon: "CRegularSlotGui" = None  #/< Item Icon의 Slot

    # Signals
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotBgPaint: "gui.CSlot" = None
    self.m_slotMouseDown: "gui.CSlot" = None
    self.m_slotMouseUp: "gui.CSlot" = None
    self.m_slotMouseMove: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotClickedBtnPrice: "gui.CSlot" = None

    # Effects
    self.m_EffectPick: "CSurfaceGui" = None  #/< 픽된 상태의 그림
    self.m_pEffectSelect: "CSurfaceGui" = None  #/< 선택된 상태의 그림
    self.m_pEffectFocus: "CSurfaceGui" = None  #/< 포커스 상태의 그림

    self.m_pPrivateShopGui: "CPrivateShopGui" = None  #/< 이 슬롯을 가지는 부모의 Class
    self.m_bClick: "RwBool" = None  #/< 클릭되었나?

    self.m_uiItemState: "RwUInt8" = None  #/< 아이템 상태
    self.m_rectItem: "CRectangle" = None
    self.m_uiPos: "RwUInt8" = None

#
# \ingroup client
# \brief 개인상점 GUI
class CPrivateShopGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    #/< 개인상점 UI의 Tab Type
    class eTAB_TYPE(IntEnum):
        TAB_SHOP = auto()  #/< 상점
        TAB_NOTE = auto()  #/< 공지
        TAB_NUM = auto()  #/< TAB의 갯수

    #/< 개인상점 UI의 Item Slot
    class eITEM_SLOT(IntEnum):
        SLOT_NUM = 6  #/< 슬롯 갯수

    #/< 개인상점 UI의 Type
    class ePrivateShopType(IntEnum):
        PRIVATESHOP_BUY = auto()  #/< 손님
        PRIVATESHOP_SELL = auto()  #/< 주인
        PRIVATESHOP_NONE = auto()

    # 생성자 & 소멸자
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def CreateTabShop(self, pParent) -> "RwBool": ...
    def CreateTabNote(self, pParent) -> "RwBool": ...
    def Destroy(self) -> None: ...

    # SwitchDialog & HandleEvents
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...  #/< 이벤트
    def HandleMsgboxResult(self, pData) -> None: ...  #/< 메시지 박스 결과

    def HandleCalcPopupResult(self, pData) -> None: ...  #/< 계산기의 입력 결과
    def HandleSobPrivateShopCommunity(self, pData) -> None: ...  #/< 상점의 상태가 변경되었을 경우
    def HandleRegPrivateShopItem(self, pData) -> None: ...  #/< 개인상점 Item Reg
    def HandleSobInfoUpdate(self, pData) -> None: ...  #/< Sob 객채의 정보 Update
    def HandlePickedUpHide(self, pData) -> None: ...  #/< 개인상점 아이템이 픽업 되어서 Hide 되었을 때

    # HandleEvents : 개인상점 관련
    def HandlePrivateShopState(self, pData) -> None: ...  #/< 개인상점 State
    def HandlePrivateShopStateVisitor(self, pData) -> None: ...  #/< 방문자가 들어왔을 때
    def HandlePrivateShopItem(self, pData) -> None: ...  #/< 개인상점 Item
    def HandlePrivateShopItemDataInfo(self, pData) -> None: ...  #/< 개인상점 Item Update
    def HandlePrivateShopItemSelect(self, pData) -> None: ...  #/< 개인상점 Item Select
    def HandlePrivateShopSelectNfy(self, pData) -> None: ...
    def HandlePrivateShopItemBuying(self, pData) -> None: ...  #/< 개인상점 Item Buying
    def HandlePrivateShopItemState(self, pData) -> None: ...  #/< 개인상점 Item State
    def HandlePrivateShopNameTag(self, pData) -> None: ...  #/< 개인상점 NameTag Update

    # Event
    def OnPaintEffect(self) -> None: ...
    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnTabChanged(self, nIndex, nOldIndex) -> None: ...
    def OnTabShopMouseLeave(self, pComponent) -> None: ...
    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    def OnGotFocus(self) -> None: ...
    def OnLostFocus(self) -> None: ...

    def OnClickedBtnNext(self, pComponent) -> None: ...
    def OnClickedBtnPrev(self, pComponent) -> None: ...
    def OnClickedBtnMail(self, pComponent) -> None: ...
    def OnClickedBtnAway(self, pComponent) -> None: ...
    def OnPaintBtnAway(self) -> None: ...
    def OnMovedBtnAway(self, iOldX, iOldY) -> None: ...
    def OnKeyUp(self, pComponenet, pDevice, key) -> None: ...
    def OnNoticeCharChanged(self, iLength) -> None: ...
    def OnClickedBtnSale(self, pComponent) -> None: ...

    # ShopItemGui Event
    def OnShopItemEnter(self, pShopItem) -> None: ...
    def OnShopItemLeave(self, pShopItem) -> None: ...
    def OnShopItemClicked(self, pShopItem, Key) -> None: ...
    def OnShopItemPriceClicked(self, pShopItem, pComponent) -> None: ...

    # Gui Setting
    def SetSale(self, bSale) -> None: ...  # 판매개시
    def SetAway(self, bAway) -> None: ...  # 자리비움
    def SetNotice(self, pText) -> None: ...
    def SetPage(self, iPage, bCheckMax=True) -> None: ...

    def SetUserInterface(self, eType, pShopData, bIsSale) -> None: ...
    def SetShopItemSelect(self, pShopItem) -> None: ...
    def SetShopItemFocus(self, pShopItem) -> None: ...

    # Get
    def GetShopState(self) -> "RwUInt8":
        return m_ShopData.sSummaryPrivateShopData.byShopState

    def Clear(self) -> None: ...
    def ClearShopItem(self) -> None: ...

    def UpdateShopItem(self) -> None: ...
    def UpdateShopItemData(self) -> None: ...

    def SetShopItemData(self, uiPrivateShopPos, pShopItemData, bEvent=True) -> None: ...
    def ShowInfoWindow(self, bIsShow, pShopItem=None) -> None: ...

    def CalcNoticeMaxNum(self) -> None: ...
    def CheckSoldOut(self) -> None: ...

    # protected:  (we are all consenting adults here)
    # Gui Common Components
    self.m_pTitle: "gui.CStaticBox" = None
    self.m_pCloseButton: "gui.CButton" = None
    self.m_pTabButton: "gui.CTabButton" = None
    self.m_apDialogTab = [None] * TAB_NUM  # was gui.CDialog[TAB_NUM]

    # Gui Common Signals
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotTabChanged: "gui.CSlot" = None
    self.m_slotCloseButtonClicked: "gui.CSlot" = None
    self.m_slotTabShopMouseLeave: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    # TAB_SHOP ( 상점 ) Components
    self.m_pNextButton: "gui.CButton" = None
    self.m_pPrevButton: "gui.CButton" = None
    self.m_pSaleButton: "gui.CButton" = None
    self.m_pZenny: "gui.CStaticBox" = None
    self.m_pZennyTitle: "gui.CStaticBox" = None
    self.m_pCurrentPage: "gui.CStaticBox" = None
    self.m_pSoldOut: "gui.CPanel" = None
    self.m_pStbSoldOut: "gui.CStaticBox" = None

    self.m_slotNextClicked: "gui.CSlot" = None
    self.m_slotPrevClicked: "gui.CSlot" = None
    self.m_slotSaleClicked: "gui.CSlot" = None
    self.m_slotEffectPaint: "gui.CSlot" = None

    # TAB_SHOP ( 상점 ) Signals
    self.m_aShopItem = [None] * SLOT_NUM  # was CPrivateShopItemGui[SLOT_NUM]  #/< 개인상점 아이템
    self.m_EffectSelect: "CSurfaceGui" = None  #/< 선택된 상태의 그림
    self.m_EffectFocus: "CSurfaceGui" = None  #/< 포커스 상태의 그림

    # TAB_SHOP ( 상점 ) State & Effect
    self.m_eShopType: "ePrivateShopType" = None  #/< 상점의 상태
    self.m_aShopItemData = [None] * NTL_MAX_PRIVATESHOP_INVENTORY  # was sPRIVATESHOP_ITEM_DATA[NTL_MAX_PRIVATESHOP_INVENTORY]
    self.m_ShopData: "sPRIVATESHOP_SHOP_DATA" = None

    self.m_pItemSelect: "CPrivateShopItemGui" = None  #/< 선택된 아이템
    self.m_pItemFocus: "CPrivateShopItemGui" = None  #/< 포커스 된 아이템

    self.m_uiItemCount: "RwUInt32" = None  #/< 아이템 갯수
    self.m_uiPageMax: "RwUInt32" = None  #/< 최대 페이지
    self.m_uiPageCur: "RwUInt32" = None  #/< 현재 페이지
    self.m_bAway: "bool" = None  #/< 자리비움
    self.m_bSale: "bool" = None  #/< 판매중

    # TAB_NOTE ( 공지 ) Components
    self.m_pShopNameTitle: "gui.CStaticBox" = None
    self.m_pShopNameInput: "gui.CInputBox" = None
    self.m_pShopNoticeTitle: "gui.CStaticBox" = None
    self.m_pShopNoticeInput: "gui.CInputBox" = None
    self.m_pShopNoticeDialog: "gui.CDialog" = None
    self.m_pAwayButton: "gui.CButton" = None
    self.m_pMailButton: "gui.CButton" = None
    self.m_pNoticeMaxNum: "gui.CStaticBox" = None

    # TAB_NOTE ( 공지 ) Signals
    self.m_slotNameGotFocus: "gui.CSlot" = None
    self.m_slotNameLostFocus: "gui.CSlot" = None
    self.m_slotNoticeGotFocus: "gui.CSlot" = None
    self.m_slotNoticeLostFocus: "gui.CSlot" = None
    self.m_slotMailClicked: "gui.CSlot" = None
    self.m_slotAwayClicked: "gui.CSlot" = None
    self.m_slotAwayPaint: "gui.CSlot" = None
    self.m_slotAwayMove: "gui.CSlot" = None
    self.m_slotNameKeyUp: "gui.CSlot" = None
    self.m_slotNoticeKeyUp: "gui.CSlot" = None
    self.m_slotNoticeCharChanged: "gui.CSlot" = None

    self.m_surAwayCheck: "CSurfaceGui" = None
    self.m_surAwayUnCheck: "CSurfaceGui" = None


# #endif//__PRIVATE_SHOP_GUI_H__
