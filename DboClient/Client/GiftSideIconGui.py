# -*- coding: utf-8 -*-
"""
DboClient/Client/GiftSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/GiftSideIconGui.cpp` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GiftSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_pBtnGift(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("gui\\GiftShopGui.rsr", "gui\\GiftShopGui.srf", "gui\\GiftShop_SideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pBtnGift = (gui.CButton*)GetComponent("btnIcon")
    if m_pBtnGift:
        m_slotGiftBtn = m_pBtnGift.SigClicked().Connect(self, CGiftSideIconGui.OnIconButtonClicked)
        m_slotGiftMouseEnter = m_pBtnGift.SigMouseEnter().Connect(self, CGiftSideIconGui.OnMouseEnter)
        m_slotGiftMouseLeave = m_pBtnGift.SigMouseLeave().Connect(self, CGiftSideIconGui.OnMouseLeave)

    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()
    Show(False)

def HandleEvents(self, msg) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> "VOID":
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_GIFT)

    GetDialogManager().SwitchDialog(DIALOG_GIFTSHOP)

def OnSideViewClosed(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnMouseEnter(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_GIFT, None)

def OnMouseLeave(self, pComponent) -> None:
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_GIFT)

def Show(self, bShow) -> None:
    __super.Show(bShow)
