# -*- coding: utf-8 -*-
"""
DboClient/Client/HLShopGiftConfirmGui.py

Python module, lovingly hand-ported from `DboClient/Client/HLShopGiftConfirmGui.cpp` (303 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HLShopGiftConfirmGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

# table
from HLSItemTable import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    m_hlsItemTblidx = INVALID_TBLIDX
    m_bHasEnoughCash = True

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHLShopGiftConfirmGui::Create")

    # Load window
    if not CNtlPLGui.Create("gui\\HLS.rsr", "gui\\HLSConfirm.srf", "gui\\HLSGiftFinalConfirm.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_srfBackground.SetType(CWindowby3.WT_HORIZONTAL)
    m_srfBackground.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSConfirm.srf", "srfConfirmBackTop"))
    m_srfBackground.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSConfirm.srf", "srfConfirmBackMiddle"))
    m_srfBackground.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSConfirm.srf", "srfConfirmBackBottom"))
    m_srfBackground.SetSize(334, 395)
    m_srfBackground.SetPositionfromParent(0, 0)

    m_pstbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_BUY_TITLE"))

    m_pstbConfirmGuide = (gui.CStaticBox*)GetComponent("stbConfirmGuide")
    m_pstbConfirmGuide.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_RESULT_GUIDE"))

    m_pdlgEachBuy = (gui.CDialog*)GetComponent("dlgEachBuy")

    m_ppnlBlackSlot = (gui.CPanel*)GetComponent("pnlBlackSlot")
    m_surBackSlot.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBackSlot"))
    m_surBackSlot.SetSize(m_ppnlBlackSlot.GetWidth(), m_ppnlBlackSlot.GetHeight())
    m_surBackSlot.SetPositionbyParent(m_ppnlBlackSlot.GetScreenRect().left, m_ppnlBlackSlot.GetScreenRect().top)

    m_pstbItemName = (gui.CStaticBox*)GetComponent("stbItemName")

    m_ppnlCashInfoBack = (gui.CPanel*)GetComponent("pnlCashInfoBack")

    m_pstbRequireCashTitle = (gui.CStaticBox*)GetComponent("stbRequireCashTitle")
    m_pstbRequireCashTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_NEED_CASH"))

    m_ppnlRequireCashBack = (gui.CPanel*)GetComponent("pnlRequireCashBack")
    m_ppnlCashMark0 = (gui.CPanel*)GetComponent("pnlCashMark0")

    m_pstbRequireCash = (gui.CStaticBox*)GetComponent("stbRequireCash")
    m_pstbRequireCash.SetText(L"0")

    m_pstbHaveCashTitle = (gui.CStaticBox*)GetComponent("stbHaveCashTitle")
    m_pstbHaveCashTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_HAVE_CASH"))

    m_ppnlHaveCashBack = (gui.CPanel*)GetComponent("pnlHaveCashBack")
    m_ppnlCashMark1 = (gui.CPanel*)GetComponent("pnlCashMark1")
    m_pstbHaveCash = (gui.CStaticBox*)GetComponent("stbHaveCash")
    m_pstbHaveCash.SetText(L"0")

    m_pstbRemainCashTitle = (gui.CStaticBox*)GetComponent("stbRemainCashTitle")
    m_pstbRemainCashTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_REMAIN_CASH"))

    m_ppnlRemainCashBack = (gui.CPanel*)GetComponent("pnlRemainCashBack")
    m_ppnlCashMark2 = (gui.CPanel*)GetComponent("pnlCashMark2")
    m_pstbRemainCash = (gui.CStaticBox*)GetComponent("stbRemainCash")
    m_pstbRemainCash.SetText(L"0")

    m_ppnlGiftInfoBack = (gui.CPanel*)GetComponent("pnlGiftInfoBack")

    m_pstbSelectPlayer = (gui.CStaticBox*)GetComponent("stbSelectPlayer")
    m_pstbSelectPlayer.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_GIFT_SELECT_PLAYER"))

    m_pstbCharacterTitle = (gui.CStaticBox*)GetComponent("stbCharacterTitle")
    m_pstbCharacterTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_GIFT_CHARACTER"))

    m_pstbCharacter = (gui.CStaticBox*)GetComponent("stbCharacter")

    m_pbtnBuy = (gui.CButton*)GetComponent("btnBuy")
    m_pbtnBuy.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_BTN_BUY"))
    m_slotClickedBtnBuy = m_pbtnBuy.SigClicked().Connect(self, CHLShopGiftConfirmGui.OnClickedBtnBuy)

    m_pbtnCancel = (gui.CButton*)GetComponent("btnCancel")
    m_pbtnCancel.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_BTN_CANCEL"))
    m_slotClickedBtnCancel = m_pbtnCancel.SigClicked().Connect(self, CHLShopGiftConfirmGui.OnClickedBtnClose)

    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickedBtnClose = m_pbtnClose.SigClicked().Connect(self, CHLShopGiftConfirmGui.OnClickedBtnClose)

    m_slotMove = m_pThis.SigMove().Connect(self, CHLShopGiftConfirmGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHLShopGiftConfirmGui.OnPaint)
    m_slotMouseEnterItem = m_ppnlBlackSlot.SigMouseEnter().Connect(self, CHLShopGiftConfirmGui.OnMouseEnterItem)
    m_slotMouseLeaveItem = m_ppnlBlackSlot.SigMouseLeave().Connect(self, CHLShopGiftConfirmGui.OnMouseLeaveItem)

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_HLSHOPBUY)


    LinkMsg(g_EventHLShopEventGift)
    LinkMsg(g_EventHLShopEventItemGiftRes)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CHLShopBuyGui::Destroy")

    UnLinkMsg(g_EventHLShopEventGift)
    UnLinkMsg(g_EventHLShopEventItemGiftRes)

    m_ItemSlot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if not bOpen:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP_GIFT_CONFIRM:
            GetInfoWndManager().ShowInfoWindow(False)

        m_bHasEnoughCash = True
        m_hlsItemTblidx = INVALID_TBLIDX
        m_ItemSlot.Clear()
        m_pstbCharacter.Clear()
    else:
        pass  # TODO(snake): port the rest of this

    NTL_RETURN(True)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHLShopEventGift:
        pData = SDboEventHLShopEventGift(msg.pData)
        if pData.bConfirm == True:
            m_hlsItemTblidx = pData.hlsItemIdx

            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

            # get hls item
            pHlsItemTbldat = API_GetTableContainer().GetHLSItemTable().FindData(pData.hlsItemIdx)

            # get item
            pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pHlsItemTbldat.itemTblidx)

            # set icon
            m_ItemSlot.Create(m_ppnlBlackSlot, DIALOG_HLSHOP_GIFT_CONFIRM, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
            m_ItemSlot.SetPosition_fromParent(2, 2)
            m_ItemSlot.SetParentPosition(m_ppnlBlackSlot.GetScreenRect().left, m_ppnlBlackSlot.GetScreenRect().top)

            m_ItemSlot.SetIcon(pItemTbldat.tblidx, pHlsItemTbldat.byStackCount)

            # set item name
            m_pstbItemName.SetText(pItemTextTable.GetText(pItemTbldat.Name).c_str())

            nPrice = pHlsItemTbldat.dwCash

            # set required cash
            m_pstbRequireCash.SetText(Logic_FormatZeni(nPrice))

            nHaveCash = Logic_GetHlsCash()

            #set have cash
            m_pstbHaveCash.SetText(Logic_FormatZeni(nHaveCash))

            #set remain cash
            nRemainCash = nHaveCash - nPrice
            if nRemainCash < 0:
                m_bHasEnoughCash = False

                m_pstbRemainCash.SetText(nRemainCash)
            else:
                m_pstbRemainCash.SetText(Logic_FormatZeni(nRemainCash))

            # set target name
            m_pstbCharacter.SetText(pData.wchPlayer)

            # close buy dialog
            GetDialogManager().CloseDialog(DIALOG_HLSHOP_GIFT)

            # open the dialog
            GetDialogManager().OpenDialog(DIALOG_HLSHOP_GIFT_CONFIRM)
    elif msg.Id == g_EventHLShopEventItemGiftRes:
        GetDialogManager().CloseDialog(DIALOG_HLSHOP_GIFT_CONFIRM)

def OnPaint(self) -> None:
    m_srfBackground.Render()
    m_surBackSlot.Render()
    m_ItemSlot.Paint()

def OnMove(self, iOldX, iOldY) -> None:
    rect = m_pThis.GetScreenRect()

    m_srfBackground.SetPositionbyParent(rect.left, rect.top)

    itemRect = m_ppnlBlackSlot.GetScreenRect()

    m_surBackSlot.SetPositionbyParent(itemRect.left, itemRect.top)
    m_ItemSlot.SetParentPosition(itemRect.left, itemRect.top)

def OnClickedBtnBuy(self, pComponent) -> None:
    if m_bHasEnoughCash:
        GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopGiftReq(m_hlsItemTblidx, m_pstbCharacter.GetText().c_str())
    else:
        GetAlarmManager().AlarmMessage("CASHITEM_FAIL_NEED_MORE_CASH", True)

def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_HLSHOP_GIFT_CONFIRM)

def OnMouseEnterItem(self, pComponent) -> None:
    ShowItemInfoWindow(True)

def OnMouseLeaveItem(self, pComponent) -> None:
    ShowItemInfoWindow(False)

def ShowItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_ItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_ppnlBlackSlot.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, m_ItemSlot.GetItemTable(), DIALOG_HLSHOP_GIFT_CONFIRM)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP_GIFT_CONFIRM:
            GetInfoWndManager().ShowInfoWindow(False)
