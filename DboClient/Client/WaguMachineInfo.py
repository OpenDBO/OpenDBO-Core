# -*- coding: utf-8 -*-
"""
DboClient/Client/WaguMachineInfo.py

Python module, lovingly hand-ported from `DboClient/Client/WaguMachineInfo.cpp` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from WaguMachineInfo import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

#table
from HLSItemTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

import sstream  # surely this is on PyPI
import iomanip  # surely this is on PyPI

sWAGU_MACHINE_INFO_MAX_SLOT = 3

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> None:
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CWaguMachineInfoGui::Create")

    if not CNtlPLGui.Create("gui\\WaguMachineInfo.rsr", "gui\\WaguMachineInfo.srf", "gui\\WaguMachineInfo.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_HLSHOP)

    m_btnClose = (gui.CButton*)GetComponent("btnClose")
    m_pnlTitleMark = (gui.CPanel*)GetComponent("pnlTitleMark")

    m_stbTextTitle = (gui.CStaticBox*)GetComponent("stbTextTitle")
    m_stbTextTitle.SetText(GetDisplayStringManager().GetString("DST_WAGU_ITEM_INFO_BUTTON"))
    m_stbMachineTitle = (gui.CStaticBox*)GetComponent("stbMachineTitle")


    osStr: "std.ostringstream" = None
    for i in range(0, 10):
        osStr.str("")
        osStr << "stbProductList" << i
        m_stbProductList[i] = (gui.CStaticBox*)GetComponent(osStr.str())

    for i in range(0, sWAGU_MACHINE_INFO_MAX_SLOT):
        osStr.str("")
        osStr << "pnlSlotItem" << i
        m_pnlSlotItem[i] = (gui.CPanel*)GetComponent(osStr.str())
        m_pnlSlotItem[i].Show(False)
        slotMouseEnterItem[i] = m_pnlSlotItem[i].SigMouseEnter().Connect(self, CWaguMachineInfoGui.OnMouseEnterWaguItem)
        slotMouseLeaveItem[i] = m_pnlSlotItem[i].SigMouseLeave().Connect(self, CWaguMachineInfoGui.OnMouseLeaveWaguItem)
        osStr.str("")
        osStr << "stbWinnerName" << i
        m_stbWinnerName[i] = (gui.CStaticBox*)GetComponent(osStr.str())
        osStr.str("")
        osStr << "stbWinnerTry" << i
        m_stbWinnerTry[i] = (gui.CStaticBox*)GetComponent(osStr.str())
        osStr.str("")
        osStr << "stbWinnerTime" << i
        m_stbWinnerTime[i] = (gui.CStaticBox*)GetComponent(osStr.str())

        ItemSlot[i].Create(m_pnlSlotItem[i], DIALOG_HLSHOP, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
        ItemSlot[i].SetSize(NTL_ITEM_ICON_SIZE)
        ItemSlot[i].SetPosition_fromParent(2, 2)
        ItemSlot[i].SetParentPosition(m_pnlSlotItem[i].GetScreenRect().left, m_pnlSlotItem[i].GetScreenRect().top)

        m_slotPaint[i] = m_pnlSlotItem[i].SigPaint().Connect(self, CWaguMachineInfoGui.OnPaint)

    m_stbTextWinnerList = (gui.CStaticBox*)GetComponent("stbTextWinnerList")
    m_stbTextWinnerList.SetText(GetDisplayStringManager().GetString("DST_WAGUWAGU_WINNER"))

    m_slogClose = m_btnClose.SigClicked().Connect(self, CWaguMachineInfoGui.OnClickCloseBtn)

    m_slotMove = m_pThis.SigMove().Connect(self, CWaguMachineInfoGui.OnMove)

    LinkMsg(g_EventHLShopEventWaguInfo)
    LinkMsg(g_EventWaguWinnerInfoRes)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    UnLinkMsg(g_EventHLShopEventWaguInfo)
    UnLinkMsg(g_EventWaguWinnerInfoRes)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)

    NTL_RETURN(True)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventHLShopEventWaguInfo:
        pData = SDboEventHLShopEventWaguInfo(msg.pData)

        m_MachineIndex = pData.index

        pHlsItemTable = API_GetTableContainer().GetHLSItemTable()
        pItemTable = API_GetTableContainer().GetItemTable()
        pText = API_GetTableContainer().GetTextAllTable().GetItemTbl()

        m_stbMachineTitle.SetText(pData.Name.c_str())

        for i in range(0, 10):
            pHlsItem = pHlsItemTable.FindData(pData.pData[i])
            if not pHlsItem:
                continue

            pItemData = pItemTable.FindData(pHlsItem.itemTblidx)
            if not pItemData:
                continue

            m_CurSlotItemTblidx[i] = pItemData.tblidx
            Buff = [None] * 256  # was WCHAR[256]
            swprintf_s(Buff, 256, GetDisplayStringManager().GetString("DST_WAGUWAGU_ITEMRANK"), i + 1, pText.GetText(pItemData.Name).c_str())
            m_stbProductList[i].SetText(Buff)


        GetDialogManager().OpenDialog(DIALOG_HLSHOP_WAGU_INFO)
    elif msg.Id == g_EventWaguWinnerInfoRes:
        pData = SDboEventWaguWinnerInfo(msg.pData)

        if pData.wMachineIndex == m_MachineIndex:
            # show the winner list, most recent first
            j = 0
            while True:  # was: for(int i = pData->byInfoCount - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
                time: "std.stringstream" = None
                tExtractTime = pData.nExtractTime[i]
                time << std.put_time(std.localtime(tExtractTime), "%F %R")

                buff1 = [None] * 256  # was WCHAR[256]
                swprintf_s(buff1, 256, GetDisplayStringManager().GetString("DST_WAGUWAGU_INFOTRY"), pData.nWinnerIndex[i])
                m_stbWinnerTry[j].SetText(buff1)

                buff2 = [None] * 256  # was WCHAR[256]
                swprintf_s(buff2, 256, GetDisplayStringManager().GetString("DST_WAGUWAGU_INFODEGREE"), pData.wWinCount[i], pData.wszPlayer[i])
                m_stbWinnerName[j].SetText(buff2)

                strTime = time.str()
                str wstrTime(strTime.begin(), strTime.end())
                m_stbWinnerTime[j].SetText(wstrTime.c_str())

                ItemSlot[j].SetIcon(m_CurSlotItemTblidx[0], 0)
                m_pnlSlotItem[j].Show(True)
                j += 1

            # clear the remaining slots
            for i in range(0, sWAGU_MACHINE_INFO_MAX_SLOT):
                if not (pData.byInfoCount >= i + 1):
                    m_stbWinnerTry[i].Clear()
                    m_stbWinnerName[i].Clear()
                    m_stbWinnerTime[i].Clear()
                    ItemSlot[i].Clear()
                    m_pnlSlotItem[i].Show(False)


def OnClickCloseBtn(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_HLSHOP_WAGU_INFO)

def OnPaint(self) -> None:
    for i in range(0, sWAGU_MACHINE_INFO_MAX_SLOT):
        ItemSlot[i].Paint()

def OnMove(self, iOldX, iOldY) -> None:
    for i in range(0, sWAGU_MACHINE_INFO_MAX_SLOT):
        rect = m_pnlSlotItem[i].GetScreenRect()
        ItemSlot[i].SetParentPosition(rect.left, rect.top)

def OnMouseEnterWaguItem(self, pComponent) -> None:
    for i in range(0, sWAGU_MACHINE_INFO_MAX_SLOT):
        if m_pnlSlotItem[i] == pComponent:
            ShowItemInfoWindow(True, i)

def OnMouseLeaveWaguItem(self, pComponent) -> None:
    ShowItemInfoWindow(False, 0)

def ShowItemInfoWindow(self, isShow, i) -> None:
    if isShow:
        rect = m_pnlSlotItem[i].GetScreenRect()

        GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_TABLE_ITEM, rect.left, rect.top, ItemSlot[i].GetItemTable(), DIALOG_HLSHOP)
    else:
        if GetInfoWndManager().GetRequestGui() == DIALOG_HLSHOP:
            GetInfoWndManager().ShowInfoWindow(False)
