# -*- coding: utf-8 -*-
"""
DboClient/Client/HLSSideView.py

Python module, lovingly hand-ported from `DboClient/Client/HLSSideView.cpp` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HLSSideView import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# sl
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\HLSSideView.srf", "gui\\HLSSideView.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    # background
    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSSideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSSideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("HLSSideView.srf", "srfDialogBackDown"))

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect(self, CHLSSideViewGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CHLSSideViewGui.OnMove)
    m_slotResize = m_pThis.SigMove().Connect(self, CHLSSideViewGui.OnResize)

    rect: "CRectangle" = None
    rect.SetRect(0, 17, 200, 31)

    m_pstbTitle = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
    m_pstbTitle.CreateFontStd(DEFAULT_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pstbTitle.SetTextColor(INFOCOLOR_0)
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_HLS_TITLE"))

    Show(False)

    m_pThis.SetHeight(60)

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
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - m_pThis.GetHeight())

def HandleEvents(self, msg) -> "VOID":
    pass  # TODO(snake): port the rest of this

def LocateComponent(self) -> "VOID":
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnMove(self, iOldX, iOldY) -> "VOID":
    LocateComponent()

def OnResize(self, iOldW, iOldH) -> "VOID":
    LocateComponent()

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()
