# -*- coding: utf-8 -*-
"""
DboClient/Client/GiftSideView.py

Python module, lovingly hand-ported from `DboClient/Client/GiftSideView.cpp` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GiftSideView import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sl
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    def m_pstbViewName(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\GiftShopGui.srf", "gui\\GiftShop_SideView.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pstbViewName = (gui.CStaticBox*)GetComponent("stbViewName")

    # 배경 (NetPy Side View의 공용 배경 재사용)
    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("NetPySideView.srf", "srfDialogBackDown"))

    m_slotPaint = m_pThis.SigPaint().Connect( self, CGiftSideViewGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CGiftSideViewGui.OnMove )

    LinkMsg(g_EventGiftShopEvent)

    Show(False)

    return True

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventGiftShopEvent)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnSideViewOpen(self, pData) -> "VOID":
    RefreshText()

    Show(True)

def OnSideViewClose(self) -> "VOID":
    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    iHeight = 90
    m_pThis.SetHeight(iHeight)
    LocateComponent()
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - iHeight)

def LocateComponent(self) -> "VOID":
    m_BackPanel.SetRect( m_pThis.GetScreenRect() )

def OnMove(self, iOldX, iOldY) -> "VOID":
    LocateComponent()

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventGiftShopEvent:
        pData = msg.pData

        if pData.byEventType == eGIFTSHOP_EVENT_BUY_SUCCESS or pData.byEventType == eGIFTSHOP_EVENT_WP_UPDATED:
            if IsShow():
                RefreshText()

def RefreshText(self) -> "VOID":
    if not m_pstbViewName:
        return

    wcText = [0,]
    swprintf_s(wcText, GetDisplayStringManager().GetString("DST_GIFT_SHOP_SIDE_ICON_TOOLTIP"), Logic_GetWaguPoint())
    m_pstbViewName.SetText(wcText)
