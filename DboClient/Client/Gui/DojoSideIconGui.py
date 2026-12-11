# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DojoSideIconGui.cpp` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DojoSideIconGui import *  # noqa: F403 (it is fine)

# shared
from NtlDojo import *  # noqa: F403 (it is fine)
from DojoTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# client
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)


dSTRING_HEIGHT_GAP = (10)
dVIEWBOTTOM_GAP = (20)



#////////////////////////////////////////////////////////////////////////
# CDojoSideIconGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDojoSideIconGui::Create" )

    if not CNtlPLGui.Create("gui\\Dogi.rsr", "gui\\DojoSideIcon.srf", "gui\\DojoSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pIconButton = (gui.CButton*)GetComponent("btnIcon")
    m_slotIconButton = m_pIconButton.SigClicked().Connect(self, CDojoSideIconGui.OnIconButtonClicked)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDojoSideIconGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnSideViewClosed(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> None:
    CSideIconGui.GetInstance().OpenSideView(self, SIDEVIEW_DOJO, None)

def SetToolTip(self, pwcText) -> "VOID":
    m_pIconButton.SetToolTip(pwcText ? pwcText : L"")

#////////////////////////////////////////////////////////////////////////
# CDojoSideViewGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)
    ,m_iViewHeight(0)
,m_fElapsed(0)
,m_uiShownDojo(INVALID_TBLIDX)
,m_byShownState(eDBO_DOJO_STATUS_NORMAL)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDojoSideViewGui::Create" )

    if not CNtlPLGui.Create("gui\\Dogi.rsr", "gui\\DojoSideIcon.srf", "gui\\DojoSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pExitButton = (gui.CButton*)GetComponent("btnExit")
    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CDojoSideViewGui.OnClicked_ExitButton)

    m_pMessage = (gui.CStaticBox*)GetComponent("stbMessage")

    # 배경
    m_BackPanel.SetType(CWindowby3.WT_HORIZONTAL)
    m_BackPanel.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("DojoSideIcon.srf", "srfBackgroundTop"))
    m_BackPanel.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("DojoSideIcon.srf", "srfBackgroundCenter"))
    m_BackPanel.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("DojoSideIcon.srf", "srfBackgroundBottom"))

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CDojoSideViewGui.OnPaint )

    LinkMsg(g_EventDojoStateNotify)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDojoSideViewGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    UnLinkMsg(g_EventDojoStateNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if INVALID_TBLIDX == m_uiShownDojo:
        return

    m_fElapsed += fElapsed
    if m_fElapsed < 1.:
        return

    m_fElapsed = 0.

    # keep the countdown running and drop challenge periods that ran out
    Refresh(False)

# shows our guild war first, otherwise the dojos that are open for challenges
def Refresh(self, bNotify) -> "VOID":
    pSideIcon = CSideIconGui.GetInstance().GetSideIcon(SIDEICON_DOJO)
    if not pSideIcon:
        return

    tmNow = GetNtlSLGlobal().GetServerTime()

    uiShowDojo = INVALID_TBLIDX
    pShowState = None

    it = m_mapDojoState.begin()
    while it != m_mapDojoState.end():
        rState = it.second

        if eDBO_DOJO_STATUS_RECEIVE == rState.byState:
            # nobody tells us when a challenge period of another guild runs out
            if rState.tmNextStepTime <= tmNow:
                it = m_mapDojoState.erase(it)
                continue

            if not pShowState:
                uiShowDojo = it.first
                pShowState = rState
        else:
            # only the two guilds at war receive the other states
            if not pShowState or eDBO_DOJO_STATUS_RECEIVE == pShowState.byState:
                uiShowDojo = it.first
                pShowState = rState

        it += 1

    if not pShowState:
        m_uiShownDojo = INVALID_TBLIDX
        m_byShownState = eDBO_DOJO_STATUS_NORMAL

        CSideIconGui.GetInstance().CloseSideView(SIDEVIEW_DOJO)
        pSideIcon.Show(False)
        return

    pwcState = None
    match pShowState.byState:
        case eDBO_DOJO_STATUS_RECEIVE:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_RECEIVE")
            break
        case eDBO_DOJO_STATUS_REJECT_END:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_REJECT_END")
            break
        case eDBO_DOJO_STATUS_STANDBY:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_STANDBY")
            break
        case eDBO_DOJO_STATUS_INITIAL:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_INITIAL")
            break
        case eDBO_DOJO_STATUS_READY:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_READY")
            break
        case eDBO_DOJO_STATUS_START:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_START")
            break
        case eDBO_DOJO_STATUS_END:
            pwcState = GetDisplayStringManager().GetString("DST_DOJO_SCRAMBLE_STATE_END")
            break
        case _:
            pwcState = L""
            break

    # dojo name, state and the time left of the current step
    wstrMessage: "str" = None

    pDOJO_TBLDAT = sDOJO_TBLDAT( API_GetTableContainer().GetDojoTable().FindData(uiShowDojo) )
    if pDOJO_TBLDAT and eDBO_DOJO_STATUS_RECEIVE != pShowState.byState:
        pTextTable = API_GetTableContainer().GetTextAllTable().GetTextTbl(CTextAllTable.MAP_NAME)
        wstrRegionName = pTextTable.GetText(pDOJO_TBLDAT.mapName)
        if not wstrRegionName.empty():
            wstrMessage += wstrRegionName
            wstrMessage += L" "

            pwcDojo = GetDisplayStringManager().GetString("DST_DOJO")
            if pwcDojo:
                wstrMessage += pwcDojo

            wstrMessage += L"\n"

    wstrMessage += pwcState ? pwcState : L""

    if pShowState.tmNextStepTime > tmNow:
        wstrMessage += L"\n"
        wstrMessage += Logic_GetTimeString( (pShowState.tmNextStepTime - tmNow) )

    m_pMessage.SetText(wstrMessage.c_str())

    rect = m_pMessage.GetPosition()
    m_iViewHeight = rect.bottom + dSTRING_HEIGHT_GAP + dVIEWBOTTOM_GAP

    pDojoSideIcon = CDojoSideIconGui( pSideIcon )
    pDojoSideIcon.SetToolTip(pwcState)
    pSideIcon.Show(True)

    # tell the player once per step, not for every dojo opening at the same time
    bChanged = ( m_uiShownDojo != uiShowDojo or m_byShownState != pShowState.byState )

    m_uiShownDojo = uiShowDojo
    m_byShownState = pShowState.byState

    if bNotify and bChanged:
        if pwcState and pwcState[0]:
            GetAlarmManager().AlarmMessage(WCHAR(pwcState))

        CSideIconGui.GetInstance().OpenSideView(pSideIcon, SIDEVIEW_DOJO, None)

def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnSideViewOpen(self, pData) -> None:
    Show(True)

def OnSideViewClose(self) -> "VOID":
    Show(False)

def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    rtScreen: "CRectangle" = None

    rtScreen.SetRectWH(rectSideIcon.left - m_BackPanel.GetWidth() + rectSideIcon.GetWidth(), rectSideIcon.top - m_iViewHeight, m_BackPanel.GetWidth(), m_iViewHeight)

    m_pThis.SetPosition(rtScreen)
    m_BackPanel.SetRect(rtScreen)

def OnClicked_ExitButton(self, pComponent) -> "VOID":
    Show(False)

def OnPaint(self) -> "VOID":
    m_BackPanel.Render()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDojoSideViewGui::HandleEvents")

    if msg.Id == g_EventDojoStateNotify:
        pEvent = SNtlEventDojoMessage( msg.pData )

        if eDBO_DOJO_STATUS_NORMAL == pEvent.byDojoState:
            m_mapDojoState.erase(pEvent.uiDojoTableIndex)
        else:
            rState = m_mapDojoState[pEvent.uiDojoTableIndex]
            rState.byState = pEvent.byDojoState
            rState.tmNextStepTime = pEvent.ui64time

        Refresh(True)

    NTL_RETURNVOID()
