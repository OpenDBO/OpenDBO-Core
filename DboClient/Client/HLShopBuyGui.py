# -*- coding: utf-8 -*-
"""
DboClient/Client/HLShopBuyGui.py

Python module, lovingly hand-ported from `DboClient/Client/HLShopBuyGui.cpp` (279 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HLShopBuyGui import *  # noqa: F403 (it is fine)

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
    m_pstbTitle = None
    m_pdlgEachBuy = None
    m_ppnlBlackSlot = None
    m_pstbItemName = None
    m_pstbItemInfo = None
    m_ppnlCashInfoBack = None
    m_pstbRequireCashTitle = None
    m_ppnlRequireCashBack = None
    m_ppnlCashMark0 = None
    m_pstbRequireCash = None
    m_pstbHaveCashTitle = None
    m_ppnlHaveCashBack = None
    m_ppnlCashMark1 = None
    m_pstbHaveCash = None
    m_phtmlGuide = None
    m_pbtnBuy = None
    m_pbtnRecharge = None
    m_pbtnClose = None

    m_hlsItemTblidx = INVALID_TBLIDX

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHLShopBuyGui::Create")

    # Load window
    if not CNtlPLGui.Create("gui\\HLS.rsr", "gui\\HLSConfirm.srf", "gui\\HLSConfirm.frm"):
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
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_TITLE"))

    m_pdlgEachBuy = (gui.CDialog*)GetComponent("dlgEachBuy")

    m_ppnlBlackSlot = (gui.CPanel*)GetComponent("pnlBlackSlot")
    m_surBackSlot.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("HLS.srf", "srfBackSlot"))
    m_surBackSlot.SetSize(m_ppnlBlackSlot.GetWidth(), m_ppnlBlackSlot.GetHeight())
    m_surBackSlot.SetPositionbyParent(m_ppnlBlackSlot.GetScreenRect().left, m_ppnlBlackSlot.GetScreenRect().top)

    m_pstbItemName = (gui.CStaticBox*)GetComponent("stbItemName")
    m_pstbItemInfo = (gui.CStaticBox*)GetComponent("stbItemInfo")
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

    m_phtmlGuide = (gui.CHtmlBox*)GetComponent("htmlGuide")
    awchhtmlGuide = GetDisplayStringManager().GetString("DST_HLS_CONFIRM_HTML_GUIDE")
    m_phtmlGuide.SetHtmlFromMemory(awchhtmlGuide, wcslen(awchhtmlGuide))

    m_pbtnBuy = (gui.CButton*)GetComponent("btnBuy")
    m_pbtnBuy.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_BTN_BUY"))
    m_slotClickedBtnBuy = m_pbtnBuy.SigClicked().Connect(self, CHLShopBuyGui.OnClickedBtnBuy)

    m_pbtnRecharge = (gui.CButton*)GetComponent("btnRecharge")
    m_pbtnRecharge.SetText(GetDisplayStringManager().GetString("DST_HLS_CONFIRM_BTN_CASHCHARGE"))
    m_slotClickedBtnRecharge = m_pbtnRecharge.SigClicked().Connect(self, CHLShopBuyGui.OnClickedBtnRecharge)

    m_pbtnClose = (gui.CButton*)GetComponent("btnClose")
    m_slotClickedBtnClose = m_pbtnClose.SigClicked().Connect(self, CHLShopBuyGui.OnClickedBtnClose)

    m_slotMove = m_pThis.SigMove().Connect(self, CHLShopBuyGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHLShopBuyGui.OnPaint)
    m_slotMouseEnterItem = m_ppnlBlackSlot.SigMouseEnter().Connect(self, CHLShopBuyGui.OnMouseEnterItem)
    m_slotMouseLeaveItem = m_ppnlBlackSlot.SigMouseLeave().Connect(self, CHLShopBuyGui.OnMouseLeaveItem)


    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_HLSHOPBUY)

    LinkMsg(g_EventHLShopEventBuy)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CHLShopBuyGui::Destroy")

    UnLinkMsg(g_EventHLShopEventBuy)

    m_ItemSlot.Destroy()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    if not bOpen:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP_BUY:
            GetInfoWndManager().ShowInfoWindow(False)

        m_hlsItemTblidx = INVALID_TBLIDX
        m_ItemSlot.Clear()
    else:
        pass  # TODO(snake): port the rest of this


    NTL_RETURN(True)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHLShopEventBuy:
        pData = SDboEventHLShopEventBuy(msg.pData)
        if pData.bConfirm == False:
            m_hlsItemTblidx = pData.hlsItemIdx

            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

            # get hls item
            pHlsItemTbldat = API_GetTableContainer().GetHLSItemTable().FindData(pData.hlsItemIdx)

            # get item
            pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pHlsItemTbldat.itemTblidx)

            # set icon
            m_ItemSlot.Create(m_ppnlBlackSlot, DIALOG_HLSHOP_BUY, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
            m_ItemSlot.SetPosition_fromParent(2, 2)
            m_ItemSlot.SetParentPosition(m_ppnlBlackSlot.GetScreenRect().left, m_ppnlBlackSlot.GetScreenRect().top)

            m_ItemSlot.SetIcon(pItemTbldat.tblidx, pHlsItemTbldat.byStackCount)

            # set item name
            m_pstbItemName.SetText(pItemTextTable.GetText(pItemTbldat.Name).c_str())

            # set item info
            m_pstbItemInfo.SetText(pItemTextTable.GetText(pItemTbldat.Note).c_str())

            # set required cash
            m_pstbRequireCash.SetText(Logic_FormatZeni(pHlsItemTbldat.dwCash))

            #set have cash
            m_pstbHaveCash.SetText(Logic_FormatZeni(Logic_GetHlsCash()))

            # open the dialog
            GetDialogManager().OpenDialog(DIALOG_HLSHOP_BUY)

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
    if m_hlsItemTblidx != INVALID_TBLIDX:
        CDboEventGenerator.HLShopEventBuy(True, m_hlsItemTblidx)

def OnClickedBtnRecharge(self, pComponent) -> None:
    DBO_WARNING_MESSAGE("OnClickedBtnRecharge TO DO")

def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_HLSHOP_BUY)

def OnMouseEnterItem(self, pComponent) -> None:
    ShowItemInfoWindow(True)

def OnMouseLeaveItem(self, pComponent) -> None:
    ShowItemInfoWindow(False)

def ShowItemInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_ItemSlot.GetItemTable() != None:
        rect = m_ppnlBlackSlot.GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, m_ItemSlot.GetItemTable(), DIALOG_HLSHOP_BUY)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP_BUY:
            GetInfoWndManager().ShowInfoWindow(False)
