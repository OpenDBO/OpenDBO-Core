# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommercialExtendGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommercialExtendGui.h` (298 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from surfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
#
# \ingroup Client
# \brief 상용화관련 기간 연장 처리,  기간연장확인3(제니, 넷피, 캐쉬) + 구매확인(캐쉬)
# 크기 변동 dialog 캐쉬일때 size가 default, 제니, 넷피서 size가 줄어듬
#
# CCommercialExtendGui는 기본적으로 기간 연장 처리용 Gui지만
#
# 제일 먼저 기간제 아이템의 최초 구매 이벤트를 처리하는 가장 중요한  entry point
#
#
# \date 2009-08-14
# \author woosung_test

sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

class CCommercialExtendMode:
    # public:  (we are all consenting adults here)
    class GUI_SIZE_MODE(IntEnum):
        SIZE_DEFAULT = auto()
        SIZE_DETAIL_DESC_DELETED = auto()
    class GUI_ARRANGE_MODE(IntEnum):
        DEFAULT_BUTTONS = auto()
        CASH_EXTEND_BUTTONS = auto()

    class CAttributeControlSet:
        # public:  (we are all consenting adults here)
        self.eSizeMode: "GUI_SIZE_MODE" = None
        self.eArrangeMode: "GUI_ARRANGE_MODE" = None
        self.iDefaultWndHeight: "int" = None
        self.iDefaultDescript1Top: "int" = None
        self.iDefaultCancelButtLeft: "int" = None
        #/ 외부 link
        self.pDialog: "gui.CDialog" = None  # dialog 크기 변경
        self.pStatic_stbTitle: "gui.CStaticBox" = None  # title변경 가능
        self.pStatic_stbConsumeGoldTitle: "gui.CStaticBox" = None
        self.pStatic_stbMyGoldTitle: "gui.CStaticBox" = None
        self.pStatic_stbRemainTime: "gui.CStaticBox" = None
        self.pStatic_stbAddableTime: "gui.CStaticBox" = None
        self.pStatic_stbConsumeGold: "gui.CStaticBox" = None
        self.pSurConsumeGoldIcon: "CSurfaceGui" = None  # 텍스처 바뀔 수 있음
        self.pStatic_stbMyGold: "gui.CStaticBox" = None
        self.pSurMyGoldIcon: "CSurfaceGui" = None  # 텍스처 바뀔 수 있음
        self.pPanel_pnlPanel2: "gui.CPanel" = None
        self.pInput_opbDescriptDetail: "gui.COutputBox" = None
        self.pStatic_stbDescript1: "gui.CStaticBox" = None  # 변화 가
        self.pStatic_stbDescript2: "gui.CStaticBox" = None  # 변화 가
        self.pButt_btnConfirm: "gui.CButton" = None  # 숨겨질수 있음
        self.pButt_btnBuyDuration: "gui.CButton" = None  # 숨겨짐
        self.pButt_btnRefillCash: "gui.CButton" = None  # 숨겨짐
        self.pButt_btnCancel: "gui.CButton" = None  # 위치 변경
    # protected:  (we are all consenting adults here)
    self.m_AttributeControlSet: "CAttributeControlSet" = None
    self.m_pTargetNtlSobItem: "CNtlSobItem" = None  # 연장위한 Target item

    self.m_uiConsumeGold: "RwUInt32" = None
    self.m_uiMyGold: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Init(self) -> None: ...
    @abstractmethod
    def ConFirm(self) -> "RwBool": ...
    @abstractmethod
    def Cancel(self) -> None: ...

    def CreateDefaultSetting(self, pAttributeControlSet) -> None: ...
    def SetCurrItemInfo(self, pITEM_TBLDAT) -> None: ...

    def InitShowComponent(self) -> None: ...

class CCommercialExtendZennyMode(CCommercialExtendMode):
    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ConFirm(self) -> "RwBool": ...
    def Cancel(self) -> None: ...

    def CreateDefaultSetting(self, pAttributeControlSet) -> None: ...
    def SetCurrItemInfo(self, pITEM_TBLDAT) -> None: ...

class CCommercialExtendNetphyMode(CCommercialExtendMode):
    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ConFirm(self) -> "RwBool": ...
    def Cancel(self) -> None: ...

    def CreateDefaultSetting(self, pAttributeControlSet) -> None: ...
    def SetCurrItemInfo(self, pITEM_TBLDAT) -> None: ...

class CCommercialExtendCashMode(CCommercialExtendMode):
    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ConFirm(self) -> "RwBool": ...
    def Cancel(self) -> None: ...

    def Buy(self) -> None: ...
    def Refill(self) -> None: ...

    def CreateDefaultSetting(self, pAttributeControlSet) -> None: ...
    def SetCurrItemInfo(self, pITEM_TBLDAT) -> None: ...

class CCommercialExtendCashBuyMode(CCommercialExtendMode):
    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ConFirm(self) -> "RwBool": ...
    def Cancel(self) -> None: ...

    def CreateDefaultSetting(self, pAttributeControlSet) -> None: ...
    def SetCurrItemInfo(self, pITEM_TBLDAT) -> None: ...

class CCommercialExtendGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enumuration
    class GUI_EXTEND_MODE(IntEnum):
        ZENNY_EXTEND = auto()
        NETPY_EXTEND = auto()
        CASH_EXTEND = auto()
        CASH_BUY = auto()
        NUM_EXTEND_MODE = auto()

    # protected:  (we are all consenting adults here)

    self.m_eCurrExtendGuiMode: "GUI_EXTEND_MODE" = None  #/ 이 gui는 4개의 mode로 동작하게 되어있다
    self.m_pArrayCommercialExtendMode = [None] * NUM_EXTEND_MODE  # was CCommercialExtendMode[NUM_EXTEND_MODE]

    self.m_uiDurItemIdx: "RwUInt32" = None  #/ 거래할 기간제 아이템

    self.m_pTargetNtlSobItem: "CNtlSobItem" = None  #/ 기간연장할 아이템
    self.m_pCurrITEM_TBLDA: "sITEM_TBLDAT" = None  #/ 기간연장을 위한 item의 정보 ref


    class CDataSendBuyDurItemNPC:
        # public:  (we are all consenting adults here)
        self.m_uiNPCSerial: "RwUInt32" = None  #/ NPC Shop		/// ZENNY_EXTEND
        self.m_ShopBuyCart: "sSHOP_BUY_CART" = None  #/ ZENNY_EXTEND
    class CDataSendBuyDurItemNetpy:
        # public:  (we are all consenting adults here)
        self.m_uiMerchantTblidx: "RwUInt32" = None  #/ NETPY Shop		/// NETPY_EXTEND
        self.m_byMerchanSlotPos: "BYTE" = None  #/ NETPY_EXTEND
    class CDataSendMoveDurItemFromYardrat:
        # public:  (we are all consenting adults here)
        self.m_uiProductId: "RwUInt64" = None  #/ Yardrat 창고용		/// CASH_EXTEND, CASH_BUY

    class CDataSendMascot:
        # public:  (we are all consenting adults here)
        self.m_Index: "BYTE" = None

    class CDataSendWaguExcute:
        # public:  (we are all consenting adults here)
        self.m_Count: "BYTE" = None
        self.m_Index: "TBLIDX" = None

    # typedef union
    if True:  # scoped block (python does not have those, so here is an if)
        DataSendBuyDurItemNPC: "CDataSendBuyDurItemNPC" = None
        DataSendBuyDurItemNetpy: "CDataSendBuyDurItemNetpy" = None
        DataSendMoveDurItemFromYardrat: "CDataSendMoveDurItemFromYardrat" = None
        DataSendMascot: "CDataSendMascot" = None
        DataSendWaguExcute: "CDataSendWaguExcute" = None

    self.m_NetSendData: "UNI_NET_SEND" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Init(self, arg1) -> "VOID": ...
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def UpdateSurfacePos(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def OpenDialog(self, eMode, pITEM_TBLDAT, uiItemIdx) -> "VOID": ...
    def OpenDialog(self) -> "VOID": ...

    def StartBuyDurItemProcessNPC(self, uiItemIdx, uiNPCSerial, ShopBuyCart) -> "VOID": ...  #/ NPC,
    def StartBuyDurItemProcessNetpy(self, uiItemIdx, uiMerchantTblidx, byMerchanSlotPos) -> "VOID": ...  #/ Netpy Shop
    def StartBuyDurItemProcessCommonForItem(self, uiItemIdx) -> "sITEM_TBLDAT": ...
    def StartMoveDurItemProcessCash(self, uiItemIdx, uiProductId) -> "VOID": ...  #/ Yardrat
    # Net
    def NetSendBuyDurItemNPC(self) -> "VOID": ...  #/ NPC Shop
    def NetSendBuyDurItemNetpy(self) -> "VOID": ...  #/ Netpy Shop
    def NetSendMoveDurItemFromYardrat(self) -> "VOID": ...  #/ Yardrat

    # Mascot
    def SummonMascot(self, index) -> "VOID": ...
    def UnSummonMascot(self, index) -> "VOID": ...
    def DeleteMascot(self, index) -> "VOID": ...

    # Mascot - Net
    def NetSendMascotSummon(self) -> "VOID": ...
    def NetSendMascotUnSummon(self) -> "VOID": ...
    def NetSendMascotDelete(self) -> "VOID": ...

    # HLS Slot Machine
    def WaguExcute(self, Type, Count, Index, NeedCoin) -> "VOID": ...
    def WaguExcuteRes(self) -> "VOID": ...
    def NetSendWaguMachinesExcute(self, Count, Index) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...
    def HandleEventsSubMsgBox(self, msg) -> "VOID": ...

    #! Access
    def SetDurationItem(self, uiItemIdx) -> "VOID": ...
    def SetExtendTargetItem(self, pNtlSobItem) -> "VOID": ...
    def SetCurrItemTbl(self, uiItemIdx) -> "VOID": ...
    def SetCurrItemTbl(self, pITEM_TBLDAT) -> "VOID": ...  #/ 모든 item 관련 정보 setting
    #/ setting전에 GUI_EXTEND_MODE가 결정되어 있어야 함
    # protected:  (we are all consenting adults here)
    #! Implementation
    def ChangeExtendMode(self, eMode) -> "VOID": ...
    def SetIcon(self, pcIconName) -> "RwBool": ...

    def OnMouseEnter_pnlItemButt(self, pComponent) -> "VOID": ...
    def OnMouseLeave_pnlItemButt(self, pComponent) -> "VOID": ...
    def OnClicked_btnConfirm(self, pComponent) -> "VOID": ...
    def OnClicked_btnCancel(self, pComponent) -> "VOID": ...
    def OnClicked_btnBuyDuration(self, pComponent) -> "VOID": ...
    def OnClicked_btnRefillCash(self, pComponent) -> "VOID": ...
    def OnClicked_btnClose(self, pComponent) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    # Gui Components
    self.m_pStatic_stbTitle: "gui.CStaticBox" = None  # title변경 가능
    self.m_pPanel_pnlItemButt: "gui.CPanel" = None
    #gui::CPanel*				m_pPanel_pnlPanel1;
    self.m_pStatic_stbRemainTimeTitle: "gui.CStaticBox" = None
    self.m_pStatic_stbAddableTimeTitle: "gui.CStaticBox" = None
    self.m_pStatic_stbConsumeGoldTitle: "gui.CStaticBox" = None
    self.m_pStatic_stbMyGoldTitle: "gui.CStaticBox" = None
    self.m_pStatic_stbRemainTime: "gui.CStaticBox" = None
    self.m_pStatic_stbAddableTime: "gui.CStaticBox" = None
    self.m_pStatic_stbConsumeGold: "gui.CStaticBox" = None
    self.m_pPanel_pnlPanelConsumeGoldIcon: "gui.CPanel" = None
    self.m_pStatic_stbMyGold: "gui.CStaticBox" = None
    self.m_pPanel_pnlPanelMyGoldIcon: "gui.CPanel" = None

    self.m_pPanel_pnlPanel2: "gui.CPanel" = None  # 숨겨질수 있음
    self.m_pInput_opbDescriptDetail: "gui.COutputBox" = None

    self.m_pPanel_pnlPanelName: "gui.CPanel" = None
    self.m_pStatic_stbItemName: "gui.CStaticBox" = None
    self.m_pStatic_stbDescript1: "gui.CStaticBox" = None  # 변화 가
    self.m_pStatic_stbDescript2: "gui.CStaticBox" = None  # 변화 가
    self.m_pButt_btnConfirm: "gui.CButton" = None  # 숨겨질수 있음
    self.m_pButt_btnCancel: "gui.CButton" = None  # 위치변경
    self.m_pButt_btnBuyDuration: "gui.CButton" = None  # 숨겨짐
    self.m_pButt_btnRefillCash: "gui.CButton" = None  # 숨겨짐
    self.m_pButt_btnClose: "gui.CButton" = None

    # Variable
    self.m_surItemIconSlot: "CSurfaceGui" = None
    self.m_surEnterSlot: "CSurfaceGui" = None
    self.m_surConsumeGoldIcon: "CSurfaceGui" = None  # 텍스처 바뀔 수 있음
    self.m_surMyGoldIcon: "CSurfaceGui" = None  # 텍스처 바뀔 수 있음

    self.m_DialogSurface: "CWindowby3" = None  #/< 크기 변경 가능한 dialog이미지

    # Gui Signals
    self.m_slotGotFocus_pnlItemButt: "gui.CSlot" = None
    self.m_slotLostFocus_pnlItemButt: "gui.CSlot" = None
    self.m_slotClicked_btnConfirm: "gui.CSlot" = None
    self.m_slotClicked_btnCancel: "gui.CSlot" = None
    self.m_slotClicked_btnBuyDuration: "gui.CSlot" = None
    self.m_slotClicked_btnRefillCash: "gui.CSlot" = None
    self.m_slotClicked_btnClose: "gui.CSlot" = None

    self.m_slotPaint_dlgMain: "gui.CSlot" = None
    self.m_slotMove_dlgMain: "gui.CSlot" = None
