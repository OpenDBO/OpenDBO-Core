# -*- coding: utf-8 -*-
"""
DboClient/Client/DynamicFieldSideViewGui.py

Python module, lovingly hand-ported from `DboClient/Client/DynamicFieldSideViewGui.cpp` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DynamicFieldSideViewGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogDefine import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    DYNAMIC_FIELD_QUEST_IDS = [ 6860, 6861 ]

    SIDEVIEW_WIDTH = 250
    SIDEVIEW_HEIGHT = 190
    SIDEVIEW_LINE_HEIGHT = 14


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    def m_pstbTitle(arg0) -> ",":
        def m_pstbProgress(arg0) -> ",":
            def m_pstbMapInfo(arg0) -> ",":
                def m_pstbCount(arg0) -> ",":
                    def m_pstbInfo1(arg0) -> ",":
                        def m_pstbInfo2(arg0) -> ",":
                            def m_pstbQuest(arg0) -> ",":
                                def m_fRemainEventTime(f) -> ",":
                                    def m_nShownEventSecs() -> ",":
                                        memset(m_sCount, 0, len(m_sCount))

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\DynamicFieldSideView.srf", "gui\\DynamicFieldSideView.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("DynamicFieldSideView.srf", "srfDialogBackUp"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("DynamicFieldSideView.srf", "srfDialogBackCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("DynamicFieldSideView.srf", "srfDialogBackDown"))

    m_slotPaint = m_pThis.SigPaint().Connect(self, CDynamicFieldSideViewGui.OnPaint)
    m_slotMove = m_pThis.SigMove().Connect(self, CDynamicFieldSideViewGui.OnMove)

    m_pstbTitle = CreateStaticBox(15, COMP_TEXT_CENTER, DEFAULT_FONT_SIZE, INFOCOLOR_7)
    m_pstbTitle.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_TITLE_01"))

    m_pstbProgress = CreateStaticBox(40, COMP_TEXT_CENTER, 115, INFOCOLOR_5)

    m_pstbMapInfo = CreateStaticBox(60, COMP_TEXT_CENTER, 80, INFOCOLOR_5)
    m_pstbMapInfo.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_TITLE_04"))

    m_pstbCount = CreateStaticBox(80, COMP_TEXT_CENTER, DEFAULT_FONT_SIZE, INFOCOLOR_5)

    m_pstbInfo1 = CreateStaticBox(105, COMP_TEXT_LEFT, DEFAULT_FONT_SIZE, INFOCOLOR_0, 20)
    m_pstbInfo1.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_CONTENT_01"))

    m_pstbInfo2 = CreateStaticBox(125, COMP_TEXT_LEFT, DEFAULT_FONT_SIZE, INFOCOLOR_0, 20)
    m_pstbInfo2.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_CONTENT_06"))

    m_pstbQuest = CreateStaticBox(150, COMP_TEXT_CENTER, DEFAULT_FONT_SIZE, INFOCOLOR_14)

    LinkMsg(g_EventDynamicFieldCount)

    Show(False)

    return True

def Destroy(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck(self)

    UnLinkMsg(g_EventDynamicFieldCount)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def CreateStaticBox(self, nY, uiTextStyle, nFontHeight, color, nX=0*/) -> "gui.CStaticBox":
    rect: "CRectangle" = None
    rect.SetRectWH(nX, nY, SIDEVIEW_WIDTH - nX, SIDEVIEW_LINE_HEIGHT)

    # owned and deleted by m_pThis
    pStaticBox = NTL_NEW gui.CStaticBox(rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), uiTextStyle)
    pStaticBox.CreateFontStd(DEFAULT_FONT, nFontHeight, DEFAULT_FONT_ATTR)
    pStaticBox.SetTextColor(color)

    return pStaticBox

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventDynamicFieldCount:
        m_sCount = *SDboEventDynamicFieldCount(msg.pData)

        m_fRemainEventTime = m_sCount.nEventTime
        m_nShownEventSecs = -1

        if IsShow():
            RefreshProgressText()

def Update(self, fElapsed) -> "VOID":
    if not IsShow() or not m_sCount.IsEventActive():
        return

    m_fRemainEventTime -= fElapsed
    if m_fRemainEventTime < 0.0:
        m_fRemainEventTime = 0.0

    # only touch the text when the displayed second changes
    if m_fRemainEventTime != m_nShownEventSecs:
        RefreshProgressText()

def RefreshProgressText(self) -> "VOID":
    m_pstbProgress.Format(L"%.1f%%", m_sCount.GetProgressPercent())

    if m_sCount.IsEventActive():
        m_nShownEventSecs = m_fRemainEventTime

        m_pstbCount.Format(L"%02d:%02d:%02d", m_nShownEventSecs / 3600, (m_nShownEventSecs / 60) % 60, m_nShownEventSecs % 60)
    else:
        m_pstbCount.Format(L"%u / %u", m_sCount.dwCurCount, m_sCount.dwMaxCount)

def HasDynamicFieldQuest(self) -> "bool":
    pAgency = API_GetQuestAgency()
    if pAgency == None:
        return False

    for i in range(0, _countof(DYNAMIC_FIELD_QUEST_IDS)):
        if pAgency.FindProgressTrigger(DYNAMIC_FIELD_QUEST_IDS[i]):
            return True

    return False

def RefreshQuestText(self) -> "VOID":
    if HasDynamicFieldQuest():
        m_pstbQuest.SetTextColor(INFOCOLOR_9)
        m_pstbQuest.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_CONTENT_05"))
    else:
        m_pstbQuest.SetTextColor(INFOCOLOR_14)
        m_pstbQuest.SetText(GetDisplayStringManager().GetString("DST_DYNAMIC_FIELD_SIDEVIEW_CONTENT_04"))

def OnSideViewOpen(self, pData) -> "VOID":
    RefreshProgressText()
    RefreshQuestText()

    GetNtlGuiManager().AddUpdateFunc(self)

    Show(True)

def OnSideViewClose(self) -> "VOID":
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck(self)

    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    m_pThis.SetHeight(SIDEVIEW_HEIGHT)
    LocateComponent()
    m_pThis.SetPosition(rectSideIcon.left - m_pThis.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - SIDEVIEW_HEIGHT)

def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def LocateComponent(self) -> "VOID":
    m_BackPanel.SetRect(m_pThis.GetScreenRect())

def OnMove(self, iOldX, iOldY) -> "VOID":
    LocateComponent()

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()
