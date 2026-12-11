# -*- coding: utf-8 -*-
"""
DboClient/Client/DwcSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/DwcSideIconGui.cpp` (189 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DwcSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

dDWC_SIDEVIEW_HEIGHT = 100


#//////////////////////////////////////////////////////////////////////////////
# CDwcSideIconGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_pbtnIcon(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("gui\\DWC.rsr", "gui\\DWC.srf", "gui\\DWC_SideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pbtnIcon = (gui.CButton*)GetComponent("btnIcon")
    m_slotIconButton = m_pbtnIcon.SigClicked().Connect(self, CDwcSideIconGui.OnIconButtonClicked)
    m_slotMouseEnter = m_pbtnIcon.SigMouseEnter().Connect(self, CDwcSideIconGui.OnMouseEnter)
    m_slotMouseLeave = m_pbtnIcon.SigMouseLeave().Connect(self, CDwcSideIconGui.OnMouseLeave)

    LinkMsg(g_EventDwcNotify)

    # tw: the icon waits for news of the dwc
    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventDwcNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventDwcNotify:
        pData = SDboEventDwcNotify(msg.pData)

        # tw: the challenge hides the icon when it opens
        if pData.byType == DWC_EVENT_CHALLENGE_OPEN:
            CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DWC)
            Show(False)
            return

        # a new card, or a new admission condition met (the login info has no achievement index)
        bNews = pData.byType == DWC_EVENT_MISSION_REWARD or (pData.byType == DWC_EVENT_ACHIEVEMENT and pData.uiValue != 0)
        if not bNews:
            return

        # the challenge open shows it already
        if GetDialogManager().IsOpenDialog(DIALOG_DWC_CHALLENGE):
            return

        Show(True)

def OnIconButtonClicked(self, pComponent) -> "VOID":
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DWC)

    # tw: the icon opens the challenge, the challenge hides the icon
    GetDialogManager().OpenDialog(DIALOG_DWC_CHALLENGE)
    Show(False)

def OnSideViewClosed(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnMouseEnter(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_DWC, None)

def OnMouseLeave(self, pComponent) -> None:
    CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DWC)


#//////////////////////////////////////////////////////////////////////////////
# CDwcSideViewGui

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    def m_pstbViewName(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    # tw: the view uses the background of the wagu machine side view
    if not CNtlPLGui.Create("gui\\WaguMachineSideIcon.rsr", "gui\\WaguMachineSideIcon.srf", "gui\\DWCsideView.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pstbViewName = (gui.CStaticBox*)GetComponent("stbViewName")
    m_pstbViewName.SetText(GetDisplayStringManager().GetString("DST_DWC_SIDE_VIEW"))

    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("WaguMachineSideIcon.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("WaguMachineSideIcon.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("WaguMachineSideIcon.srf", "srfDialogBackDown"))

    m_slotPaint = m_pThis.SigPaint().Connect(self, CDwcSideViewGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CDwcSideViewGui.OnMove)

    Show(False)

    return True

def Destroy(self) -> "VOID":
    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def OnSideViewOpen(self, pData) -> "VOID":
    Show(True)

def OnSideViewClose(self) -> "VOID":
    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    m_pThis.SetHeight(dDWC_SIDEVIEW_HEIGHT)
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - dDWC_SIDEVIEW_HEIGHT)
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnMove(self, iOldX, iOldY) -> "VOID":
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()
