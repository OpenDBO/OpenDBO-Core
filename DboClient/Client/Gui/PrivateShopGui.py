# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PrivateShopGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/PrivateShopGui.cpp` (1713 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPrivateShop import *  # noqa: F403 (it is fine)

# table
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

from DumpCommand import *  # noqa: F403 (it is fine)

# PrivateShop
from PrivateShopGui import *  # noqa: F403 (it is fine)

# etc

#//////////////////////////////////////////////////////////////////////////////////////////////
# CPrivateShopItem
#//////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief 생성자
def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPrivateShopGui(NULL)
    ,m_pShopItem(None)
,m_pShopItemBg(None)
,m_pShopItemName(None)
,m_pShopItemPrice(None)
,m_pShopItemIcon(None)
,m_pEffectSelect(None)
,m_pEffectFocus(None)
,m_bClick(False)
,m_uiItemState(sPRIVATESHOP_ITEM_DATA.PRIVATESHOP_GENERAL)
,m_uiPos(PRIVATESHOP_ITEMPOS_INVALID)

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Create
# \param rectArea			현재 슬롯의 영역
# \param pEffectSelect		선택하였을 경우의 Effect Surface
# \param pEffectFocus		포커스 되었을 경우의 Effect Surface
# \param pEffectBusiness	흥정 중의 Effect Surface
# \param pParent			부모 Component
# \param pPrivateShopGui	슬롯을 가지고 있는 Gui
def Create(self, rectArea, pEffectSelect, pEffectFocus, pParent, pPrivateShopGui) -> "RwBool":
    NTL_FUNCTION("CPrivateShopItemGui::Create")

    # 아이템 슬롯의 기본이 되는 뒷 배경
    rect = rectArea
    m_pShopItem = NTL_NEW gui.CDialog(rect, pParent, GetNtlGuiManager().GetSurfaceManager())

    # 아이템 뒷 배경의 그림 ( gui::CPanet )
    rect.SetRectWH(0, 0, 283, 48)
    m_pShopItemBg = NTL_NEW gui.CPanel(rect, m_pShopItem, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfBackGroundShopItem"))
    m_pShopItemBg.Enable(False)

    # 아이템 이름
    rect.SetRectWH(48, 2, 200, 16)
    m_pShopItemName = NTL_NEW gui.CStaticBox(rect, m_pShopItem, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pShopItemName.Enable(False)

    # 가격
    rect.SetRectWH(176, 22, 103, 20)
    m_pShopItemPrice = NTL_NEW gui.CButton(rect, L"0",m_pShopItem, GetNtlGuiManager().GetSurfaceManager())

    m_pShopItemPrice.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfBackGroundMoney" ))
    m_pShopItemPrice.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfBackGroundMoney"))
    m_pShopItemPrice.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfMoneyHighlight"))
    m_pShopItemPrice.AddSurfaceDisabled(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfMoneyDisable"))
    m_pShopItemPrice.GetTextComponent().SetSize( 87, 20 )
    m_pShopItemPrice.SetTextStyle(COMP_TEXT_RIGHT)
    m_pShopItemPrice.SetTextDownCoordDiff(0, 0)
    m_pShopItemPrice.ClickEnable(False)

    m_pShopItemIcon = NTL_NEW CRegularSlotGui
    m_pShopItemIcon.Create(m_pShopItem, DIALOG_PRIVATESHOP, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
    m_pShopItemIcon.SetPosition_fromParent(7, 6)

    # Pick 되었을 때의 Surface를 세팅
    m_EffectPick.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfShopItemPick"))
    m_EffectPick.SetPositionfromParent(7, 6)

    # Slot
    m_slotMove = m_pShopItem.SigMove().Connect(self, CPrivateShopItemGui.OnMove)
    m_slotPaint = m_pShopItem.SigPaint().Connect(self, CPrivateShopItemGui.OnPaint)
    m_slotBgPaint = m_pShopItemBg.SigPaint().Connect(self, CPrivateShopItemGui.OnBgPaint)
    m_slotMouseDown = m_pShopItem.SigMouseDown().Connect(self, CPrivateShopItemGui.OnMouseDown)
    m_slotMouseUp = m_pShopItem.SigMouseUp().Connect(self, CPrivateShopItemGui.OnMouseUp)
    m_slotMouseMove = m_pShopItem.SigMouseMove().Connect(self, CPrivateShopItemGui.OnMouseMove)
    m_slotMouseLeave = m_pShopItem.SigMouseLeave().Connect(self, CPrivateShopItemGui.OnMouseLeave)
    m_slotClickedBtnPrice = m_pShopItemPrice.SigClicked().Connect(self, CPrivateShopItemGui.OnClickedBtnPrice)

    # OwnerClass Setting
    m_pEffectSelect = pEffectSelect
    m_pEffectFocus = pEffectFocus
    m_pPrivateShopGui = pPrivateShopGui

    OnMove( rectArea.left, rectArea.top )

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CPrivateShopItemGui::Destroy")

    if m_pShopItemIcon:
        m_pShopItemIcon.Destroy()
        NTL_DELETE( m_pShopItemIcon )

    NTL_DELETE( m_pShopItemBg )
    NTL_DELETE( m_pShopItemName )
    NTL_DELETE( m_pShopItemPrice )
    NTL_DELETE( m_pShopItem )

    NTL_RETURNVOID()

#
# \brief clear
# 현재 슬롯의 아이템 정보를 모두 초기화한다.
def Clear(self) -> None:
    m_pShopItem.Show(True)
    m_pShopItemIcon.Clear()
    m_pShopItemName.Clear()
    m_pShopItemPrice.ClearText()
    m_pShopItemPrice.ClickEnable(False)
    m_uiItemState = sPRIVATESHOP_ITEM_DATA.PRIVATESHOP_GENERAL
    m_uiPos = PRIVATESHOP_ITEMPOS_INVALID

def OnPaint(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnBgPaint(self) -> None:
    m_pShopItemIcon.Paint()

    match m_uiItemState:
        case sPRIVATESHOP_ITEM_DATA::
            PRIVATESHOP_GENERAL:
                pass  # TODO(snake): port the rest of this
        break
        case sPRIVATESHOP_ITEM_DATA::
            PRIVATESHOP_VISITOR_SELECT_ITEM:
                pass  # TODO(snake): port the rest of this
        m_EffectPick.Render()
        break
        case sPRIVATESHOP_ITEM_DATA::
            PRIVATESHOP_VISITOR_UNSELECT_ITEM:
                pass  # TODO(snake): port the rest of this
        break
        case sPRIVATESHOP_ITEM_DATA::
            PRIVATESHOP_INVALID:
                pass  # TODO(snake): port the rest of this
        break

def OnMove(self, iOldX, iOldY) -> None:
    rect = m_pShopItem.GetScreenRect()
    m_pShopItemIcon.SetParentPosition(rect.left, rect.top)
    m_EffectPick.SetPositionbyParent(rect.left, rect.top)

def OnMouseDown(self, key) -> None:
    if m_pShopItemIcon.PtInRect(key.m_fX, key.m_fY):
        m_bClick = True
        m_pShopItemIcon.ClickEffect(True)
        m_pShopItem.CaptureMouse()

def OnMouseUp(self, key) -> None:
    if m_bClick:
        if m_pShopItemIcon.PtInRect(key.m_fX, key.m_fY):
            m_bClick = False

            if m_pPrivateShopGui.IsShow():
                m_pPrivateShopGui.OnShopItemClicked(self, key)
        m_pShopItemIcon.ClickEffect(False)
        m_pShopItem.ReleaseMouse()

def OnClickedBtnPrice(self, pComponent) -> None:
    m_pPrivateShopGui.OnShopItemPriceClicked(self, pComponent)

def OnMouseLeave(self, pComponent) -> None:
    m_pPrivateShopGui.OnShopItemLeave(self)

def OnMouseMove(self, nFlags, nX, nY) -> None:
    if m_pShopItemIcon.PtInRect(nX, nY):
        m_pPrivateShopGui.OnShopItemEnter(self)
    else:
        m_pPrivateShopGui.OnShopItemLeave(self)

def SetIcon(self, uiPos, uiSerial, uiCount, uiPrice, uiItemState, eSerialType) -> None:
    SetPos(uiPos)
    if uiSerial != INVALID_SERIAL_ID:
        if m_pShopItemIcon.GetSerialType() != eSerialType:
            m_pShopItemIcon.Clear()
            m_pShopItemIcon.SetSerialType(eSerialType)

        m_pShopItemIcon.SetIcon(uiSerial, uiCount)
        m_pShopItemIcon.SetPrice(uiPrice)

        if m_pShopItemIcon.GetSerialType() == REGULAR_SLOT_ITEM_NOT_IDENTIFICATION:
            m_pShopItemName.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_ITEM_NOT_IDENTIFICATION"))
        else:
            strBuf = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText( m_pShopItemIcon.GetItemTable().Name )
            m_pShopItemName.SetText( strBuf.c_str() )

        m_pShopItemPrice.SetText(Logic_FormatZeni(uiPrice))

        m_uiItemState = uiItemState
    else:
        m_pShopItemIcon.Clear()
        m_pShopItemName.Clear()
        m_pShopItemPrice.ClearText()

        m_uiItemState = sPRIVATESHOP_ITEM_DATA.PRIVATESHOP_GENERAL

def GetShopItemRect(self) -> "CRectangle":
    m_rectItem = m_pShopItem.GetScreenRect()
    m_rectItem.left = m_rectItem.left + 7
    m_rectItem.top = m_rectItem.top + 6
    m_rectItem.right = m_rectItem.left + 32
    m_rectItem.bottom = m_rectItem.top + 32

    return m_rectItem

#//////////////////////////////////////////////////////////////////////////////////////////////
# CPrivateShopGui
#//////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief 생성자
def __init__(self, pName):
    ,m_pTitle(None)
,m_pCloseButton(None)
,m_pTabButton(None)
,m_pZennyTitle(None)
,m_pZenny(None)
,m_pCurrentPage(None)
,m_pItemSelect(None)
,m_pItemFocus(None)
,m_pShopNameTitle(None)
,m_pShopNameInput(None)
,m_pShopNoticeTitle(None)
,m_pShopNoticeInput(None)
,m_pShopNoticeDialog(None)
,m_pMailButton(None)
,m_eShopType(PRIVATESHOP_NONE)
,m_uiPageMax(0)
,m_uiPageCur(0)
,m_pAwayButton(None)
,m_pNoticeMaxNum(None)
,m_uiItemCount(0)
,m_pSoldOut(None)
,m_pStbSoldOut(None)
,m_bSale(False)
,m_bAway(False)

#
# \brief 소멸자
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Create
# 공통된 다이얼로그 컴포넌트를 생성하고 하위 Tab 컴포넌트 역시 생성한다.
def Create(self) -> "RwBool":
    NTL_FUNCTION("CPrivateShopGui::Create")

    if not CNtlPLGui.Create("", "gui\\PrivateShop.srf", "gui\\PrivateShop.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pCloseButton = (gui.CButton*)GetComponent("btnClose")
    m_pTabButton = (gui.CTabButton*)GetComponent("tabButton")
    m_apDialogTab[TAB_SHOP] = (gui.CDialog*)GetComponent("dlgShop")
    m_apDialogTab[TAB_NOTE] = (gui.CDialog*)GetComponent("dlgNote")

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    # Signal
    m_slotMove = m_pThis.SigMove().Connect(self, CPrivateShopGui.OnMove)
    m_slotTabChanged = m_pTabButton.SigSelectChanged().Connect(self, CPrivateShopGui.OnTabChanged)
    m_slotCloseButtonClicked = m_pCloseButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnClose)
    m_slotTabShopMouseLeave = m_apDialogTab[TAB_SHOP].SigMouseLeave().Connect(self, CPrivateShopGui.OnTabShopMouseLeave)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CPrivateShopGui.OnCaptureMouseDown)

    # Add Tabs
    for i in range(0, TAB_NUM):
        m_pTabButton.AddTab(str())

    # SetPosition Title
    m_pTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)

    # TAB_SHOP : Create Component
    CreateTabShop(m_apDialogTab[TAB_SHOP])

    # TAB_NOTE : Create Component
    CreateTabNote(m_apDialogTab[TAB_NOTE])

    # 링크
    LinkMsg(g_EventPrivateShopState, 0)
    LinkMsg(g_EventPrivateShopStateVisitor, 0)
    LinkMsg(g_EventPrivateShopItem, 0)
    LinkMsg(g_EventPrivateShopItemDataInfo, 0)
    LinkMsg(g_EventCalcPopupResult, 0)
    LinkMsg(g_EventSobPrivateShopCommunity, 0)
    LinkMsg(g_EventPrivateShopItemSelect, 0)
    LinkMsg(g_EventPrivateShopSelectNfy, 0)
    LinkMsg(g_EventPrivateShopItemBuying, 0)
    LinkMsg(g_EventPrivateShopItemState, 0)
    LinkMsg(g_EventPrivateShopNameTag, 0)

    LinkMsg(g_EventRegPrivateShopItem, 0)
    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventMsgBoxResult, 0)
    LinkMsg(g_EventPickedUpHide, 0)

    Clear()
    Show(False)

    OnMove( m_pThis.GetScreenRect().left, m_pThis.GetScreenRect().top )
    NTL_RETURN(True)

#
# \brief TAB_SHOP의 UI를 생성한다.
# \param pParent	부모 Dialog
def CreateTabShop(self, pParent) -> "RwBool":
    # Components
    m_pNextButton = (gui.CButton*)GetComponent("btnNext")
    m_pPrevButton = (gui.CButton*)GetComponent("btnPrev")
    m_pSaleButton = (gui.CButton*)GetComponent("btnSale")
    m_pZenny = (gui.CStaticBox*)GetComponent("stbPocketMoney")
    m_pZennyTitle = (gui.CStaticBox*)GetComponent("stbPocketMoneyTitle")
    m_pCurrentPage = (gui.CStaticBox*)GetComponent("stbCurrentPage")
    m_pSoldOut = (gui.CPanel*)GetComponent("pnlSoldOut")
    m_pStbSoldOut = (gui.CStaticBox*)GetComponent("stbSoldOut")

    # Signals
    m_slotNextClicked = m_pNextButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnNext)
    m_slotPrevClicked = m_pPrevButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnPrev)
    m_slotEffectPaint = m_pSaleButton.SigPaint().Connect(self, CPrivateShopGui.OnPaintEffect)
    m_slotSaleClicked = m_pSaleButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnSale)

    # 이펙트
    m_EffectFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_EffectSelect.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))

    # Item Slot을 생성
    for i in range(0, SLOT_NUM):
        rect: "CRectangle" = None
        rect.SetRectWH(dPRIVATESHOP_UI_ITEM_LEFT, dPRIVATESHOP_UI_ITEM_TOP + (dPRIVATESHOP_UI_ITEM_GAP*i), 283, 48)

        # 아이템 Slot 생성
        m_aShopItem[i].Create(rect, m_EffectSelect, m_EffectFocus, pParent, self)

    # Setting
    m_pZennyTitle.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_ZENNY"))
    m_pStbSoldOut.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_EMPTY_SLOT"))
    m_pSaleButton.Raise()  # 아이템 슬롯 보다 Sale 버튼을 상위로 올린다.
    m_pSoldOut.Raise()
    m_pStbSoldOut.Raise()

    return True

#
# \brief TAB_NOTE의 UI를 생성
# \param pParent	부모 다이얼로그
def CreateTabNote(self, pParent) -> "RwBool":
    # Components
    m_pShopNameTitle = (gui.CStaticBox*)GetComponent("stbShopNameTitle")
    m_pShopNameInput = (gui.CInputBox*)GetComponent("ipbShopName")
    m_pShopNoticeTitle = (gui.CStaticBox*)GetComponent("stbShopNoticeTitle")
    m_pShopNoticeInput = (gui.CInputBox*)GetComponent("ipbShopNotice")
    m_pShopNoticeDialog = (gui.CDialog*)GetComponent("dlgShopNotice")
    m_pAwayButton = (gui.CButton*)GetComponent("btnAway")
    m_pMailButton = (gui.CButton*)GetComponent("btnMail")
    m_pNoticeMaxNum = (gui.CStaticBox*)GetComponent("stbMaxNumText")

    # 슬롯
    m_slotNameGotFocus = m_pShopNameInput.SigGotFocus().Connect(self, CPrivateShopGui.OnGotFocus)
    m_slotNameLostFocus = m_pShopNameInput.SigLostFocus().Connect(self, CPrivateShopGui.OnLostFocus)
    m_slotNoticeGotFocus = m_pShopNoticeInput.SigGotFocus().Connect(self, CPrivateShopGui.OnGotFocus)
    m_slotNoticeLostFocus = m_pShopNoticeInput.SigLostFocus().Connect(self, CPrivateShopGui.OnLostFocus)
    m_slotMailClicked = m_pMailButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnMail)
    m_slotAwayClicked = m_pAwayButton.SigClicked().Connect(self, CPrivateShopGui.OnClickedBtnAway)
    m_slotAwayPaint = m_pAwayButton.SigPaint().Connect(self, CPrivateShopGui.OnPaintBtnAway)
    m_slotAwayMove = m_pAwayButton.SigMove().Connect(self, CPrivateShopGui.OnMovedBtnAway)
    m_slotNameKeyUp = m_pShopNameInput.SigKeyUp().Connect(self, CPrivateShopGui.OnKeyUp)
    m_slotNoticeKeyUp = m_pShopNoticeInput.SigKeyUp().Connect(self, CPrivateShopGui.OnKeyUp)
    m_slotNoticeCharChanged = m_pShopNoticeInput.SigCharChanged().Connect(self, CPrivateShopGui.OnNoticeCharChanged)

    # Surface
    m_surAwayCheck.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfAwayCheck"))
    m_surAwayCheck.SetPositionfromParent(0, 0)
    m_surAwayUnCheck.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("PrivateShop.srf", "srfAwayUnCheck"))
    m_surAwayUnCheck.SetPositionfromParent(0, 0)

    # Setting
    m_pShopNameTitle.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_SHOPNAME"))
    m_pShopNoticeTitle.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_NOTICE"))
    m_pAwayButton.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_AWAY"))
    m_pShopNameInput.SetMaxLength(NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE)
    m_pShopNoticeInput.SetMultilineMode(True)
    m_pShopNoticeInput.SetMaxLength(NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE)

    return True

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CPrivateShopGui::Destroy")

    for i in range(0, SLOT_NUM):
        m_aShopItem[i].Destroy()

    UnLinkMsg(g_EventPrivateShopState)
    UnLinkMsg(g_EventPrivateShopStateVisitor)
    UnLinkMsg(g_EventPrivateShopItem)
    UnLinkMsg(g_EventPrivateShopItemDataInfo)
    UnLinkMsg(g_EventCalcPopupResult)
    UnLinkMsg(g_EventSobPrivateShopCommunity)
    UnLinkMsg(g_EventPrivateShopItemSelect)
    UnLinkMsg(g_EventPrivateShopSelectNfy)
    UnLinkMsg(g_EventPrivateShopItemBuying)
    UnLinkMsg(g_EventPrivateShopItemState)
    UnLinkMsg(g_EventPrivateShopNameTag)

    UnLinkMsg(g_EventRegPrivateShopItem)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventMsgBoxResult)
    UnLinkMsg(g_EventPickedUpHide)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \breif SwitchDialog
# \param bOpen 오픈 여부
# 게임 룰 컨셉에 물어보는 부분 때문에 Show(bOpen) 부분을 가장 아래로 변경하였다.
def SwitchDialog(self, bOpen) -> "RwInt32":
    # 만약 Dialog를 닫는다면 손님이나 주인이나 개인상점을 껐다는 것을 의미한다.
    if bOpen == False:
        if GetIconMoveManager().GetSrcPlace() == PLACE_PRIVATESHOP:
            GetIconMoveManager().IconMoveEnd()

        # 상점의 Type에 따라서 종료 하는 패킷 보내줌.
        match m_eShopType:
            case PRIVATESHOP_NONE:
                break
            case PRIVATESHOP_BUY:  # 손님
                GetDboGlobal().GetGamePacketGenerator().SendPrivateShopLeaveReq(m_ShopData.hOwner)
            break
            case PRIVATESHOP_SELL:  # 주인
                GetDboGlobal().GetGamePacketGenerator().SendPrivateShopExitReq()
            break

    Show(bOpen)

    return True

#
# \brief HandleEvents
# Todo
# 관련 된 이벤트들 끼리 분할해야함
def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CPrivateShopGui::HandleEvents")

    # Handle Events : Comment는 class 정의 부분에...

    if msg.Id == g_EventMsgBoxResult:
        HandleMsgboxResult( msg.pData )
    elif msg.Id == g_EventCalcPopupResult:
        HandleCalcPopupResult( msg.pData )
    elif msg.Id == g_EventSobPrivateShopCommunity:
        HandleSobPrivateShopCommunity( msg.pData )
    elif msg.Id == g_EventRegPrivateShopItem and not m_bSale:
        HandleRegPrivateShopItem( msg.pData )
    elif msg.Id == g_EventSobInfoUpdate:
        HandleSobInfoUpdate( msg.pData )
    elif msg.Id == g_EventPickedUpHide:
        HandlePickedUpHide( msg.pData )
    elif msg.Id == g_EventPrivateShopState:
        HandlePrivateShopState( msg.pData )
    elif msg.Id == g_EventPrivateShopStateVisitor:
        HandlePrivateShopStateVisitor( msg.pData )
    elif msg.Id == g_EventPrivateShopItem:
        HandlePrivateShopItem( msg.pData )
    elif msg.Id == g_EventPrivateShopItemDataInfo:
        HandlePrivateShopItemDataInfo( msg.pData )
    elif msg.Id == g_EventPrivateShopItemSelect:
        HandlePrivateShopItemSelect( msg.pData )
    elif msg.Id == g_EventPrivateShopSelectNfy:
        HandlePrivateShopSelectNfy( msg.pData )
    elif msg.Id == g_EventPrivateShopItemBuying:
        HandlePrivateShopItemBuying( msg.pData )
    elif msg.Id == g_EventPrivateShopItemState:
        HandlePrivateShopItemState( msg.pData )
    elif msg.Id == g_EventPrivateShopNameTag:
        HandlePrivateShopNameTag( msg.pData )

    NTL_RETURNVOID()

#
# \brief 개인상점에 관련된 MessageBox의 Result를 처리한다.
# \param pMsgBoxResult		메시지박스의 결과 구조체
def HandleMsgboxResult(self, pData) -> None:
    pMsgBoxResult = SDboEventMsgBoxResult(pData)

    # TO DO

    if pMsgBoxResult.strID == "DST_PRIVATESHOP_MSG_SALE_OPEN":
        if pMsgBoxResult.eResult == MBR_OK:
            GetDboGlobal().GetGamePacketGenerator().SendPrivateShopOpenReq(m_pShopNameInput.GetText(), m_pShopNoticeInput.GetText(), m_bAway)
    elif pMsgBoxResult.strID == "DST_PRIVATESHOP_MSG_SALE_CLOSE":
        if pMsgBoxResult.eResult == MBR_OK:
            GetDboGlobal().GetGamePacketGenerator().SendPrivateShopCloseReq()

#
# \brief 계산기로 숫자를 입력하였을 경우
def HandleCalcPopupResult(self, pData) -> None:
    pPopupResult = SDboEventCalcPopupResult(pData)
    if pPopupResult.nSrcPlace == PLACE_PRIVATESHOP:
        GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemUpdateReq(pPopupResult.uiSerial, pPopupResult.uiValue)

#
# \brief 아바타 주위의 개인상점이 업데이트 됐을 경우 상태를 알려준다.
def HandleSobPrivateShopCommunity(self, pData) -> None:
    pPrivateShopCommunity = SNtlEventSobPrivateShopCommunity(pData)

    match pPrivateShopCommunity.byShopState:
        case PRIVATESHOP_STATE_OPEN:  # 오픈
            if pPrivateShopCommunity.hSerialId != INVALID_SERIAL_ID:
                GetDboGlobal().GetGamePacketGenerator().SendPrivateShopEnterReq(pPrivateShopCommunity.hSerialId)
        break

        case _:
            break

#
# \brief 개인상점의 아이템을 등록하였을 경우
def HandleRegPrivateShopItem(self, pData) -> None:
    pRegPrivateShopItem = SDboEventRegPrivateShopItem(pData)
    pPrivateShop = GetNtlSLGlobal().GetSobAvatar().GetPrivateShop()

    if pRegPrivateShopItem.uiPlace == PLACE_BAG:
        uiPrivateShopPos = pPrivateShop.GetPrivateShopEmptyPos()
        uiInventoryPlace = Logic_ConvertBagIdxToContainerType(pRegPrivateShopItem.uiIndex)

        if uiPrivateShopPos != PRIVATESHOP_ITEMPOS_INVALID:
            GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemInsertReq(uiPrivateShopPos, uiInventoryPlace, pRegPrivateShopItem.uiPos)

#
# \brief 개인상점에서 필요한 SOB의 Infomation이 Update
def HandleSobInfoUpdate(self, pData) -> None:
    pSobInfoUpdate = SNtlEventSobInfoUpdate(pData)
    if pSobInfoUpdate.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
        if pSobInfoUpdate.uiUpdateType == EVENT_AIUT_ZENNY:
            m_pZenny.SetText(Logic_FormatZeni(Logic_GetZenny()))

#
# \brief 개인상점 아이템이 픽업 되어서 Hide 되었을 때
def HandlePickedUpHide(self, pData) -> None:
    if pData == PLACE_PRIVATESHOP:
        SetShopItemSelect(None)

#
# \brief 상점 상태의 변경
def HandlePrivateShopState(self, pData) -> None:
    pShopState = SNtlEventPrivateShopState( pData )
    pShopData = pShopState.pPrivateShopData

    # 아바타가 개인상점 상태가 아니라면 리턴
    if not pShopState.IsAvatarPrivateShop:
        NTL_RETURNVOID()

    # 상점 상태의 변경
    match pShopState.uiEventType:
        case PRIVATESHOP_EVENT_CREATE:  # 상점 시작
            # DATA LOADING중이라면 Break
            if pShopState.uiPrivateShopState == PRIVATESHOP_STATE_DATALOADING:
                break

            #GetNtlSLGlobal()->GetSobAvatar()->GetPrivateShop()->

            UpdateShopItemData()
            SetUserInterface(PRIVATESHOP_SELL, pShopData, False)
            if GetDialogManager().IsOpenDialog(DIALOG_PRIVATESHOP):
                GetDialogManager().CloseDialog(DIALOG_PRIVATESHOP)
            GetDialogManager().OpenDialog(DIALOG_PRIVATESHOP)

            # quests ask to open the own shop (not to sell anything)
            CNtlSLEventGenerator.TSDialogOpen(TS_DIALOG_OPEN_TYPE_PRIVATE_SHOP)
        break
        case PRIVATESHOP_EVENT_EXIT:  # 상점 끝
            Clear()
        GetDialogManager().CloseDialog(DIALOG_PRIVATESHOP)
        break
        case PRIVATESHOP_EVENT_OPEN:  # 판매 개시
            SetUserInterface(PRIVATESHOP_SELL, pShopData, True)
            CNtlSLEventGenerator.TSPrivateShop()
        break
        case PRIVATESHOP_EVENT_CLOSE:  # 판매 중지
            SetSale(False)
        break
    UpdateShopItem()

#
# \brief 손님이 방문 하였을 경우
def HandlePrivateShopStateVisitor(self, pData) -> None:
    pShopStateVisitor = SNtlEventPrivateShopStateVisitor(pData)
    pShopData = pShopStateVisitor.pPrivateShopData

    match pShopStateVisitor.uiEventType:
        case PRIVATESHOP_EVENT_ENTER:
            SetUserInterface(PRIVATESHOP_BUY, pShopData, True)

            if GetDialogManager().IsOpenDialog(DIALOG_PRIVATESHOP):
                GetDialogManager().CloseDialog(DIALOG_PRIVATESHOP)

                rect = GetPosition()
                pPLGui = GetDialogManager().GetDialog(DIALOG_PRIVATESHOP_CART)
                pPLGui.SetPosition(rect.left + rect.GetWidth() + NTL_LINKED_DIALOG_GAP, rect.top)
                Link(GetDialogManager().GetDialog(DIALOG_PRIVATESHOP_CART).GetDialog())
                GetDialogManager().OpenDialog(DIALOG_PRIVATESHOP)
        break
        case PRIVATESHOP_EVENT_LEAVE:
            Clear()
            GetDialogManager().CloseDialog(DIALOG_PRIVATESHOP)
            UnLink(GetDialogManager().GetDialog(DIALOG_PRIVATESHOP_CART).GetDialog())
        break

    UpdateShopItem()

#
# \brief 아이템이 업데이트 되었을 때
def HandlePrivateShopItem(self, pData) -> None:
    pShopItem = SNtlEventPrivateShopItem(pData)
    sShopItemData = pShopItem.sPrivateShopItemData


    match pShopItem.uiEventType:
        case PRIVATESHOP_EVENT_ITEM_INSERT:  # 물품 등록
            SetShopItemData(sShopItemData.byPrivateShopInventorySlotPos, sShopItemData)
        break
        case PRIVATESHOP_EVENT_ITEM_UPDATE:  # 물품 정보 변경
            m_aShopItemData[sShopItemData.byPrivateShopInventorySlotPos].dwZenny = sShopItemData.dwZenny
        break
        case PRIVATESHOP_EVENT_ITEM_DELETE:  # 물품 삭제
            SetShopItemData(sShopItemData.byPrivateShopInventorySlotPos, None)
        break
    UpdateShopItem()

#
# \brief 개인상점 아이템 데이터를 업데이트할 경우
def HandlePrivateShopItemDataInfo(self, pData) -> None:
    pShopItemDataInfo = SNtlEventPrivateShopItemDataInfo(pData)

    if pShopItemDataInfo.hOwnerSerial != GetNtlSLGlobal().GetSobAvatar().GetSerialID():
        SetShopItemData(pShopItemDataInfo.sPrivateShopItemData.byPrivateShopInventorySlotPos, pShopItemDataInfo.sPrivateShopItemData, False)
    UpdateShopItem()

#
# \brief 개인상점의 Item을 누군가가 찜한 경우
def HandlePrivateShopItemSelect(self, pData) -> None:
    pPrivateShopItemSelect = SNtlEventPrivateShopItemSelect(pData)

    # 아이템의 상태를 변경
    m_aShopItemData[pPrivateShopItemSelect.uiPrivateShopPos].byItemState = pPrivateShopItemSelect.uiItemState
    UpdateShopItem()

#
# \brief 개인상점의 Item을 누군가가 찜한 경우
def HandlePrivateShopSelectNfy(self, pData) -> None:
    pNotify = SDboEventPrivateShopSelectNfy(pData)

    if pNotify.uiItemState == sPRIVATESHOP_ITEM_DATA.PRIVATESHOP_VISITOR_SELECT_ITEM:
        pShopItem = &m_aShopItemData[pNotify.uiPrivateShopPos]
        CDboEventGenerator.RegPrivateShopCartItem(pShopItem.sItem.itemNo, PLACE_PRIVATESHOP, pShopItem.byPrivateShopInventorySlotPos, pShopItem.sItem.byStackcount, pShopItem.dwZenny, (void*)&pShopItem.sItem)

#
# \brief 개인상점의 물건을 누가 구매했을 경우
def HandlePrivateShopItemBuying(self, pData) -> None:
    pPrivateShopItemBuying = SNtlEventPrivateShopItemBuying(pData)

    for i in range(0, pPrivateShopItemBuying.uiBuyCount):
        sPrivateShopItemData = pPrivateShopItemBuying.asPrivateShopItemData[i]
        if sPrivateShopItemData.byPrivateShopInventorySlotPos != PRIVATESHOP_ITEMPOS_INVALID:
            SetShopItemData(sPrivateShopItemData.byPrivateShopInventorySlotPos, None)

    SetPage(m_uiPageCur)
    UpdateShopItem()

#
# \brief 개인상점 안의 아이템의 상태가 변경되었을 경우
def HandlePrivateShopItemState(self, pData) -> None:
    pPrivateShopItemSelect = SNtlEventPrivateShopItemState(pData)

    for i in range(0, pPrivateShopItemSelect.iStateCount):
        m_aShopItemData[i].byItemState = pPrivateShopItemSelect.auiItemState[i]
    UpdateShopItem()



#
# \brief 개인상점의 NameTag Update
def HandlePrivateShopNameTag(self, pData) -> None:
    pPrivateShopNameTag = SNtlEventPrivateShopNameTag(pData)

    if pPrivateShopNameTag.hOwnerSerial != INVALID_SERIAL_ID:
        pSobObject = GetNtlSobManager().GetSobObject(pPrivateShopNameTag.hOwnerSerial)

        match pPrivateShopNameTag.uiPrivateShopState:
            case PRIVATESHOP_STATE_CLOSE:
                GetBalloonManager().AddPrivateShopBalloon(pSobObject, GetDisplayStringManager().GetString("DST_PRIVATESHOP_NAMETAG_READY"), True)
            break
            case PRIVATESHOP_STATE_DATALOADING:
                GetBalloonManager().AddPrivateShopBalloon(pSobObject, GetDisplayStringManager().GetString("DST_PRIVATESHOP_NAMETAG_READY"), True)
            break
            case PRIVATESHOP_STATE_OPEN:
                awcBuffer = [None] * 256  # was WCHAR[256]
                if lstrlenW(pPrivateShopNameTag.pwcPrivateShopName) > 0:
                    swprintf_s(awcBuffer, L"%s%s", pPrivateShopNameTag.pwcPrivateShopName, (pPrivateShopNameTag.bIsOwnerEmpty ? GetDisplayStringManager().GetString("DST_PRIVATESHOP_NAMETAG_AWAY") : L""))
                else:
                    swprintf_s(awcBuffer, L"%s%s%s", Logic_GetName(GetNtlSobManager().GetSobObject(pPrivateShopNameTag.hOwnerSerial)), GetDisplayStringManager().GetString("DST_PRIVATESHOP_SHOPNAME_EMPTY"), (pPrivateShopNameTag.bIsOwnerEmpty ? GetDisplayStringManager().GetString("DST_PRIVATESHOP_NAMETAG_AWAY") : L""))
                GetBalloonManager().AddPrivateShopBalloon(pSobObject, awcBuffer, False)
            break
            case PRIVATESHOP_STATE_NONE:
                GetBalloonManager().FadeOutBalloon(pSobObject, CBalloonGui.TYPE_PRIVATESHOP)
            break

def SetShopItemData(self, uiPrivateShopPos, pShopItemData, bEvent) -> None:
    #DUMP_DEBUG_MSG( MakeStr( "SetShopItemData Pos = %d ShopItemData = %d", uiPrivateShopPos, pShopItemData ) );

    if pShopItemData:
        shopItemData = *pShopItemData
        if bEvent and shopItemData.hItem != INVALID_SERIAL_ID and not shopItemData.bIsSaveItem:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_PRIVATESHOP, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(shopItemData.sItem.byPlace), shopItemData.sItem.byPosition, shopItemData.hItem)
        if m_aShopItemData[uiPrivateShopPos].byPrivateShopInventorySlotPos == PRIVATESHOP_ITEMPOS_INVALID and pShopItemData.byPrivateShopInventorySlotPos != PRIVATESHOP_ITEMPOS_INVALID:
            m_uiItemCount += 1

            # WCHAR awcBuffer[256];
            # _itow_s(m_uiItemCount, awcBuffer, 10);
            # CDboEventGenerator::SayMessage(CHAT_TYPE_SYSTEM, L"", (int)wcslen(awcBuffer), awcBuffer);
        m_aShopItemData[uiPrivateShopPos] = *pShopItemData
    else:
        shopItemData = m_aShopItemData[uiPrivateShopPos]
        if bEvent and shopItemData.hItem != INVALID_SERIAL_ID and not shopItemData.bIsSaveItem:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_PRIVATESHOP, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(shopItemData.sItem.byPlace), shopItemData.sItem.byPosition, shopItemData.hItem)
        if m_aShopItemData[uiPrivateShopPos].byPrivateShopInventorySlotPos != PRIVATESHOP_ITEMPOS_INVALID:
            m_uiItemCount -= 1

            # WCHAR awcBuffer[256];
            # _itow_s(m_uiItemCount, awcBuffer, 10);
            # CDboEventGenerator::SayMessage(CHAT_TYPE_SYSTEM, L"", (int)wcslen(awcBuffer), awcBuffer);
        m_aShopItemData[uiPrivateShopPos] = sPRIVATESHOP_ITEM_DATA()

#
# \brief 효과를 렌더링 한다.
# 각 아이템 슬롯에 알맞은 상태를 그려준다.
# m_pItemSelect : 선택된 상태
# m_pItemFocus : 포커스 된 상태
def OnPaintEffect(self) -> None:
    if m_apDialogTab[TAB_SHOP].IsVisible():
        if m_pItemSelect != None:
            m_EffectSelect.Render()
        if m_pItemFocus != None:
            m_EffectFocus.Render()

def OnMove(self, iOldX, iOldY) -> None:
    rect = m_pThis.GetScreenRect()
    #m_BgLine.SetPositionbyParent(rect.left, rect.top);

    SetShopItemSelect(m_pItemSelect)
    SetShopItemFocus(m_pItemFocus)

    MoveLinkedPLGui(rect.left - iOldX, rect.top - iOldY)

def OnTabChanged(self, nIndex, nOldIndex) -> None:
    bBool = False

    rect = GetPosition()
    if nIndex == TAB_SHOP:
        bBool = True
    elif nIndex == TAB_NOTE:
        if not m_bSale:
            m_pShopNameInput.SetFocus()
        bBool = False

    m_apDialogTab[TAB_SHOP].Show(bBool)
    m_apDialogTab[TAB_SHOP].Enable(bBool)
    m_apDialogTab[TAB_NOTE].Show(not bBool)
    m_apDialogTab[TAB_NOTE].Enable(not bBool)

def OnClickedBtnClose(self, pComponent) -> None:
    match m_eShopType:
        case PRIVATESHOP_BUY:
            GetDboGlobal().GetGamePacketGenerator().SendPrivateShopLeaveReq(m_ShopData.hOwner)
            break
        case PRIVATESHOP_SELL:
            GetDboGlobal().GetGamePacketGenerator().SendPrivateShopExitReq()
            break

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_PRIVATESHOP, key.m_fX, key.m_fY)

def OnTabShopMouseLeave(self, pComponent) -> None:
    pass  # TODO(snake): port the rest of this
    #SetShopItemSelect(NULL);

def OnClickedBtnNext(self, pComponent) -> None:
    # 무엇인가를 들고 있을 경우
    if GetIconMoveManager().GetSrcPlace() == PLACE_PRIVATESHOP:
        GetIconMoveManager().IconMoveEnd()


    if m_uiPageCur < m_uiPageMax:

        SetPage(m_uiPageCur + 1)
    UpdateShopItem()

def OnClickedBtnPrev(self, pComponent) -> None:
    if GetIconMoveManager().GetSrcPlace() == PLACE_PRIVATESHOP:
        GetIconMoveManager().IconMoveEnd()

    if m_uiPageCur != 0:

        SetPage(m_uiPageCur - 1)
    UpdateShopItem()

def OnClickedBtnSale(self, pComponent) -> None:
    if m_bSale:
        #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString(DST_PRIVATESHOP_MSG_SALE_CLOSE), MBW_PRIVATESHOP_SALE_STOP, MBTF_OK | MBTF_CANCEL, TRUE);
        GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_SALE_CLOSE" )
    else:
        if GetChattingFilter().IsSlang(m_pShopNameInput.GetText()):
            #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString(DST_PRIVATESHOP_MSG_SHOPNAME_SLANGDER), MBW_NONE, MBTF_OK, TRUE);
            GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_SHOPNAME_SLANGDER" )
            return
        elif GetChattingFilter().IsSlang(m_pShopNoticeInput.GetText()):
            #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString(DST_PRIVATESHOP_MSG_NOTICE_SLANGDER), MBW_NONE, MBTF_OK, TRUE);
            GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_NOTICE_SLANGDER" )
            return
        if m_uiItemCount:
            #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString(DST_PRIVATESHOP_MSG_SALE_OPEN), MBW_PRIVATESHOP_SALE_START, MBTF_OK | MBTF_CANCEL, TRUE);
            GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_SALE_OPEN" )
        else:
            #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString(DST_PRIVATESHOP_MSG_SALE_ITEM), MBW_NONE, MBTF_OK, FALSE);
            GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_SALE_ITEM" )

def OnShopItemEnter(self, pShopItem) -> None:
    SetShopItemFocus(pShopItem)
    ShowInfoWindow(True, pShopItem)

def ShowInfoWindow(self, bIsShow, pShopItem) -> None:
    if bIsShow and pShopItem and pShopItem.GetSerial() != INVALID_SERIAL_ID:
        rect = pShopItem.GetShopItemRect()
        sItemData = m_aShopItemData[pShopItem.GetPos()].sItem
        if sItemData.bNeedToIdentify:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, None, DIALOG_PRIVATESHOP)

        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM_DATA, rect.left, rect.top, sItemData, DIALOG_PRIVATESHOP)
    else:
        if DIALOG_PRIVATESHOP == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)

def OnShopItemLeave(self, pShopItem) -> None:
    if pShopItem == pShopItem:
        SetShopItemFocus(None)
        ShowInfoWindow(False)

def OnShopItemClicked(self, pShopItem, Key) -> None:
    match m_eShopType:
        case PRIVATESHOP_BUY:
            # 현재는 마우스 오른쪽 버튼으로만 사용 가능하다.
            if Key.m_nID == UD_LEFT_BUTTON:
                if not GetIconMoveManager().IsActive():
                    if pShopItem.GetSerial() != INVALID_SERIAL_ID:
                        GetIconMoveManager().IconMovePickUp(pShopItem.GetSerial(), PLACE_PRIVATESHOP, pShopItem.GetPos(), pShopItem.GetCount(), pShopItem.GetIcon().GetTexture(), pShopItem.GetPrice(), (RwUInt32)&m_aShopItemData[pShopItem.GetPos()].sItem)
                        SetShopItemSelect(pShopItem)
                # GetAlarmManager()->AlarmMessage( DST_PRIVATESHOP_MSG_BUY_PROCESS );
            elif Key.m_nID == UD_RIGHT_BUTTON:
                if pShopItem.GetSerial() != INVALID_SERIAL_ID:
                    # CDboEventGenerator::RegPrivateShopCartItem(pShopItem->GetSerial(), PLACE_PRIVATESHOP, pShopItem->GetPos(),
                    # pShopItem->GetCount(), pShopItem->GetPrice(), (void*)&m_aShopItemData[pShopItem->GetPos()].sItem);

                    GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemSelectReq(m_ShopData.hOwner, pShopItem.GetPos(), True)
            break
        case PRIVATESHOP_SELL:
            if m_bSale:
                return

            if Key.m_nID == UD_LEFT_BUTTON:
                if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                    # peessi : 사용기간제한 속성추가로 인해 로직변경
                    pSobItemAttr = Logic_GetItemSobAttrFromSobSerial( GetIconMoveManager().GetSrcSerial() )
                    pTlbData = None

                    if pSobItemAttr:
                        pTlbData = pSobItemAttr.GetItemTbl()

                    if not pTlbData or (Logic_IsCanSellItem(pSobItemAttr) and Logic_IsCanUserTradeItem(pSobItemAttr) and Logic_IsCanSaveWarehouse(pSobItemAttr) and Logic_IsCanSaveCommonWarehouse(pSobItemAttr)):
                        # Cz To Kell : 아래 소스 수정
                        #if (pShopItem->GetSerial() != INVALID_SERIAL_ID)
                        if GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                            #CNtlSobItem*		pSobItem	= reinterpret_cast<CNtlSobItem*>(GetNtlSobManager()->GetSobObject(GetIconMoveManager()->GetSrcSerial()));
                            #CNtlSobItemAttr*	pSobItemAttr= reinterpret_cast<CNtlSobItemAttr*>(pSobItem->GetSobAttr());

                            if pSobItemAttr.GetStackNum() == GetIconMoveManager().GetStackCount():
                                uiPrivateShopPos = pShopItem.GetPos()
                                uiInventoryPlace = Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial())
                                uiInventoryPos = GetIconMoveManager().GetSrcSlotIdx()

                                GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemInsertReq( uiPrivateShopPos, uiInventoryPlace, uiInventoryPos)
                    else:
                        pwcString = GetDisplayStringManager().GetString("DST_PRIVATESHOP_MSG_ITEM_NOT_REG")
                        CDboEventGenerator.SayMessage(CHAT_TYPE_SYSTEM, L"", wcslen(pwcString), pwcString)
            elif Key.m_nID == UD_RIGHT_BUTTON:
                if pShopItem.GetSerial() != INVALID_SERIAL_ID:
                    uiPrivateShopPos = pShopItem.GetPos()
                    GetDboGlobal().GetGamePacketGenerator().SendPrivateShopItemDeleteReq(uiPrivateShopPos)

            break
    ShowInfoWindow(False)

#
# \brief 가격 버튼을 눌렀을 경우
# \param pShopItem		누른 개인상점의 아이템
# \param pComponent		Click된 컴포넌트
def OnShopItemPriceClicked(self, pShopItem, pComponent) -> None:
    # 가격 조정을 하기 위한 계산기 를 띄운다.
    rect = pComponent.GetScreenRect()
    CDboEventGenerator.CalcPopupShow(True, pShopItem.GetPos(), PLACE_PRIVATESHOP, rect.left - dPRIVATESHOP_UI_CALC_OFFSET, rect.top, NTL_MAX_USE_ZENI)




def SetUserInterface(self, eType, pShopData, bIsSale) -> None:
    m_eShopType = eType
    memcpy(m_ShopData, pShopData, len(sPRIVATESHOP_SHOP_DATA))

    # Buy : Sell
    bBool = False
    match eType:
        case PRIVATESHOP_BUY:
            m_pTabButton.ChangeTabText(TAB_SHOP, str(GetDisplayStringManager().GetString("DST_PRIVATESHOP_TAB_BUY_1")))
            m_pTabButton.ChangeTabText(TAB_NOTE, str(GetDisplayStringManager().GetString("DST_PRIVATESHOP_TAB_BUY_2")))

            m_pAwayButton.SetPosition(dPRIVATESHOP_UI_BUY_AWAY_LEFT, 413)
            bBool = False
            break
        case PRIVATESHOP_SELL:
            m_pTabButton.ChangeTabText(TAB_SHOP, str(GetDisplayStringManager().GetString("DST_PRIVATESHOP_TAB_SELL_1")))
            m_pTabButton.ChangeTabText(TAB_NOTE, str(GetDisplayStringManager().GetString("DST_PRIVATESHOP_TAB_SELL_2")))

            m_pAwayButton.SetPosition(dPRIVATESHOP_UI_SELL_AWAY_LEFT, 413)
            bBool = True
            break

    #Show & Enable
    m_pSaleButton.Show(bBool)
    m_pMailButton.Show(not bBool)

    # 공통 정보
    SetAway(pShopData.sSummaryPrivateShopData.bIsOwnerEmpty)
    m_pZenny.SetText(Logic_FormatZeni(Logic_GetZenny()))

    if lstrlenW(pShopData.sSummaryPrivateShopData.wcPrivateShopName) > 0:
        m_pTitle.SetText(pShopData.sSummaryPrivateShopData.wcPrivateShopName)
        m_pShopNameInput.SetText(pShopData.sSummaryPrivateShopData.wcPrivateShopName)
    else:
        awcBuffer = [None] * 256  # was WCHAR[256]
        swprintf_s(awcBuffer, L"%s%s", Logic_GetName(GetNtlSobManager().GetSobObject(pShopData.hOwner)), GetDisplayStringManager().GetString("DST_PRIVATESHOP_SHOPNAME_EMPTY"))

        m_pTitle.SetText(awcBuffer)
        m_pShopNameInput.SetText(awcBuffer)

    if lstrlenW(pShopData.wcNotice) > 0:
        SetNotice(pShopData.wcNotice)
    else:
        SetNotice(None)
    SetPage(m_uiPageCur)
    SetSale(bIsSale)

def SetShopItemSelect(self, pShopItem) -> None:
    m_pItemSelect = pShopItem
    if m_pItemSelect != None:
        m_EffectSelect.SetRect(m_pItemSelect.GetShopItemRect())

def SetShopItemFocus(self, pShopItem) -> None:
    m_pItemFocus = pShopItem
    if m_pItemFocus != None:
        m_EffectFocus.SetRect(m_pItemFocus.GetShopItemRect())

def Clear(self) -> None:
    SetNotice(None)
    SetSale(False)
    SetShopItemFocus(None)
    SetShopItemSelect(None)

    # Tab Setting
    m_pTabButton.SelectTab(TAB_SHOP, False)
    m_apDialogTab[TAB_SHOP].Show(True)
    m_apDialogTab[TAB_SHOP].Enable(True)
    m_apDialogTab[TAB_NOTE].Show(False)
    m_apDialogTab[TAB_NOTE].Enable(False)

    ClearShopItem()
    for i in range(0, NTL_MAX_PRIVATESHOP_INVENTORY):
        SetShopItemData(i, None)

    m_uiPageCur = 0
    m_eShopType = PRIVATESHOP_NONE
    m_ShopData = sPRIVATESHOP_SHOP_DATA()

def ClearShopItem(self) -> None:
    for i in range(0, SLOT_NUM):
        m_aShopItem[i].Clear()

#
# \brief Update
# 아이템의 상태가 변경된 것이 있는 것을 체크해준다.
def UpdateShopItem(self) -> None:
    CheckSoldOut()

    match m_eShopType:
        case PRIVATESHOP_BUY:
            iTopIndex = m_uiPageCur * SLOT_NUM
            iPos = 0
            iItemCount = 0

            for i in range(0, SLOT_NUM):
                for j in range(iPos, NTL_MAX_PRIVATESHOP_INVENTORY):
                    sPrivateShopItem = m_aShopItemData[j]
                    if sPrivateShopItem.sItem.itemNo != 0:
                        if iItemCount += 1 > iTopIndex:
                            iPos = j
                            break

                if iPos < NTL_MAX_PRIVATESHOP_INVENTORY and m_aShopItemData[iPos].sItem.itemNo != 0:
                    sPrivateShopItem = m_aShopItemData[iPos]
                    m_aShopItem[i].SetIcon(iPos, sPrivateShopItem.sItem.itemNo, sPrivateShopItem.sItem.byStackcount, sPrivateShopItem.dwZenny, sPrivateShopItem.byItemState, (sPrivateShopItem.sItem.bNeedToIdentify ? REGULAR_SLOT_ITEM_NOT_IDENTIFICATION : REGULAR_SLOT_ITEM_TABLE))
                    m_aShopItem[i].Show(True)
                    iPos += 1
                    continue

                # 구매자는 흥정 버튼이 보인다.
                m_aShopItem[i].Show(False)
            break
        case PRIVATESHOP_SELL:
            iTopIndex = m_uiPageCur * SLOT_NUM

            for i in range(0, SLOT_NUM):
                sPrivateShopItem = m_aShopItemData[iTopIndex + i]

                m_aShopItem[i].SetIcon((iTopIndex + i), (sPrivateShopItem.sItem.itemNo == 0 ? INVALID_SERIAL_ID : sPrivateShopItem.sItem.itemNo), sPrivateShopItem.sItem.byStackcount, sPrivateShopItem.dwZenny, sPrivateShopItem.byItemState, (sPrivateShopItem.sItem.bNeedToIdentify ? REGULAR_SLOT_ITEM_NOT_IDENTIFICATION : REGULAR_SLOT_ITEM_TABLE))

                if m_bSale or m_aShopItem[i].GetSerial() == INVALID_SERIAL_ID:
                    m_aShopItem[i].EnablePrice(False)
                else:
                    m_aShopItem[i].EnablePrice(True)
            break

def UpdateShopItemData(self) -> None:
    pPrivateShop = GetNtlSLGlobal().GetSobAvatar().GetPrivateShop()

    for i in range(0, NTL_MAX_PRIVATESHOP_INVENTORY):
        pShopItem = pPrivateShop.GetPrivateShopItemData(i)
        if not pShopItem.bIsSaveItem:
            continue

        m_aShopItemData[i] = *pShopItem

        if m_aShopItemData[i].byPrivateShopInventorySlotPos != PRIVATESHOP_ITEMPOS_INVALID:
            m_uiItemCount += 1

def SetPage(self, iPage, bCheckMax) -> None:
    if bCheckMax:
        match m_eShopType:
            case PRIVATESHOP_BUY:
                iNum = 0
                m_uiPageMax = 1
                for i in range(0, NTL_MAX_PRIVATESHOP_INVENTORY):
                    if m_aShopItemData[i].sItem.itemNo != 0:
                        if iNum += 1 > SLOT_NUM:
                            iNum = 1
                            m_uiPageMax += 1
                break
            case PRIVATESHOP_SELL:
                m_uiPageMax = NTL_MAX_PRIVATESHOP_INVENTORY / SLOT_NUM

    if iPage >= m_uiPageMax:
        m_uiPageCur = m_uiPageMax - 1
    else:
        m_uiPageCur = iPage

    m_pCurrentPage.Format(L"%u / %u", m_uiPageCur + 1, m_uiPageMax)

def SetSale(self, bSale) -> None:
    m_bSale = bSale

    #m_pSaleButton->SetDown(m_bSale);
    m_pShopNameInput.Enable(not m_bSale)

    m_pShopNoticeInput.Enable(not m_bSale)
    m_pAwayButton.ClickEnable(not m_bSale)

    if m_bSale:
        m_pSaleButton.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_SALE_STOP"))
        m_pNoticeMaxNum.Format(GetDisplayStringManager().GetString("DST_PRIVATESHOP_NOTICE_FOOT"), Logic_GetName(GetNtlSobManager().GetSobObject(m_ShopData.hOwner)))
    else:
        m_pSaleButton.SetText(GetDisplayStringManager().GetString("DST_PRIVATESHOP_SALE_START"))
        CalcNoticeMaxNum()

def SetAway(self, bAway) -> None:
    m_bAway = bAway

def OnGotFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = False

def OnClickedBtnMail(self, pComponent) -> None:
    if m_ShopData.hOwner != INVALID_SERIAL_ID:
        pPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject(m_ShopData.hOwner))
        pPlayerAttr = CNtlSobPlayerAttr(pPlayer.GetSobAttr())

        CDboEventGenerator.OpenSendMail(pPlayerAttr.GetName())

def OnClickedBtnAway(self, pComponent) -> None:
    SetAway(not m_bAway)

def OnPaintBtnAway(self) -> None:
    if m_bAway:
        m_surAwayCheck.Render()
    else:
        m_surAwayUnCheck.Render()

def OnMovedBtnAway(self, iOldX, iOldY) -> None:
    rect = m_pAwayButton.GetScreenRect()
    m_surAwayCheck.SetPositionbyParent(rect.left, rect.top)
    m_surAwayUnCheck.SetPositionbyParent(rect.left, rect.top)

def OnKeyUp(self, pComponenet, pDevice, key) -> None:
    if key.m_dwVKey == VK_TAB:
        if pComponenet == m_pShopNoticeInput:
            m_pShopNameInput.SetFocus()
        elif pComponenet == m_pShopNameInput:
            m_pShopNoticeInput.SetFocus()

def OnNoticeCharChanged(self, iLength) -> None:
    # Input Box의 최대 글자 수를 넘겼을 때 출력된다.
    CalcNoticeMaxNum()
    if iLength >= m_pShopNoticeInput.GetMaxLength():
        GetAlarmManager().AlarmMessage( "DST_PRIVATESHOP_MSG_NOTICE_BUFFEROVER" )


def SetNotice(self, pText) -> None:
    if pText:
        m_pShopNoticeInput.SetText(pText)
    else:
        m_pShopNoticeInput.Clear()

def CalcNoticeMaxNum(self) -> None:
    m_pNoticeMaxNum.Format("(%u/%u)", m_pShopNoticeInput.GetLength(),m_pShopNoticeInput.GetMaxLength())

def CheckSoldOut(self) -> None:
    bSoldOut = False
    if m_uiItemCount == 0 and m_bSale:
        bSoldOut = True

    if m_pSoldOut.IsVisible() != bSoldOut:
        m_pSoldOut.Show(bSoldOut)

    if m_pStbSoldOut.IsVisible() != bSoldOut:
        m_pStbSoldOut.Show(bSoldOut)
