# -*- coding: utf-8 -*-
"""
DboClient/Client/HLSSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/HLSSideIconGui.cpp` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HLSSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_pBtnHLS(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("gui\\HLS.rsr", "gui\\HLS.srf", "gui\\HLSSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pBtnHLS = (gui.CButton*)GetComponent("btnHLSSideIcon")
    m_slotHLSBtn = m_pBtnHLS.SigClicked().Connect(self, CHLSSideIconGui.OnIconButtonClicked)
    m_slotHLSMouseEnter = m_pBtnHLS.SigMouseEnter().Connect(self, CHLSSideIconGui.OnMouseEnter)
    m_slotHLSMouseLeave = m_pBtnHLS.SigMouseLeave().Connect(self, CHLSSideIconGui.OnMouseLeave)

    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()
    Show(False)

def HandleEvents(self, msg) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> "VOID":
    if GetDialogManager().IsOpenDialog(DIALOG_HLSHOP) == False:
        GetDboGlobal().GetGamePacketGenerator().SendCashItemHLShopStartReq()

def OnSideViewClosed(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnMouseEnter(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_HLS, None)

def OnMouseLeave(self, pComponent) -> None:
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_HLS)

def Show(self, bShow) -> None:
    __super.Show(bShow)
