# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DeliberationRankGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DeliberationRankGui.cpp` (235 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DeliberationRankGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# framework
from NtlStage import *  # noqa: F403 (it is fine)
from StageManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)


dREST_TIME = (3600.)
dSHOW_TIME = (3.)


#////////////////////////////////////////////////////////////////////////
#	CDeliberationRankGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, bGameStage) -> "RwBool":
    NTL_FUNCTION( "CDeliberationRankGui::Create" )

    if not CNtlPLGui.Create("gui\\DeliberationRank.rsr", "gui\\DeliberationRank.srf", "gui\\DeliberationRank.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_bGameStage = bGameStage

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDeliberationRankGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    if m_bGameStage:
        pGui = GetDialogManager().GetDialog(DIALOG_MINIMAP)
        if not pGui:
            return

        rtMiniMap = pGui.GetPosition()
        SetPosition(rtMiniMap.left - (10 + GetWidth()), 7)
    else:
        SetPosition(iWidth - (8 + GetWidth()), 7)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDeliberationRankGui::HandleEvents")

    if msg.Id == g_EventLoginMessage:
        pEvent = SDboEventLoginMessage( msg.pData )

        if LOGIN_EVENT_FINISH_LOADING_AND_MOVIE == pEvent.byMessage:
            LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            Show(True)
    elif msg.Id == g_EventResize:
        pPacket = SNtlPLEventResize( msg.pData )
        LocateComponent(pPacket.iWidht, pPacket.iHeight)

    NTL_RETURNVOID()



#////////////////////////////////////////////////////////////////////////
#	CDeliberationRankContainer
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pDeliberationRank(NULL)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CDeliberationRankContainer::HandleEvents")

    # default value
    m_tALARM_INFO.bGameStage = False
    m_tALARM_INFO.fElapsed = dREST_TIME
    m_tALARM_INFO.fShowTime = dSHOW_TIME

    pStage = CStageManager.GetInstance().GetActiveStage()
    if pStage:
        strStageName = pStage.GetName()
        if GAME_STAGE_NAME == strStageName:
            m_tALARM_INFO.bGameStage = True

    if not m_tALARM_INFO.bGameStage:
        CreateGui()


    LinkMsg(g_EventUpdateTick)
    LinkMsg(g_EventLoginMessage)
    LinkMsg(g_EventResize, None, 0)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    DestroyGui()

    UnLinkMsg(g_EventUpdateTick)
    UnLinkMsg(g_EventLoginMessage)
    UnLinkMsg(g_EventResize)

def Update(self, fElapsed) -> "VOID":
    # 일정 시간이 지나면 잠시동안 등급표시를 한다
    if not m_tALARM_INFO.bGameStage:
        return

    m_tALARM_INFO.fElapsed -= fElapsed
    if m_tALARM_INFO.fElapsed > 0.:
        return

    if not m_pDeliberationRank:
        CreateGui()

        if m_pDeliberationRank:
            m_pDeliberationRank.Show(True)

        GetAlarmManager().AlarmMessage("DST_DELIBERATION_RANK_MESSAGE")

    m_tALARM_INFO.fShowTime -= fElapsed
    if m_tALARM_INFO.fShowTime > 0.:
        return


    m_tALARM_INFO.fElapsed = dREST_TIME
    m_tALARM_INFO.fShowTime = dSHOW_TIME

    DestroyGui()

def CreateGui(self) -> "VOID":
    if m_pDeliberationRank:
        return

    m_pDeliberationRank = NTL_NEW CDeliberationRankGui("CDeliberationRankGui")
    if not m_pDeliberationRank.Create(m_tALARM_INFO.bGameStage):
        m_pDeliberationRank.Destroy()
        NTL_DELETE(m_pDeliberationRank)
        return

def DestroyGui(self) -> "VOID":
    if m_pDeliberationRank:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pDeliberationRank)
        m_pDeliberationRank.Destroy()
        NTL_DELETE(m_pDeliberationRank)

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDeliberationRankContainer::HandleEvents")

    if msg.Id == g_EventUpdateTick:
        fElapsed = *RwReal(msg.pData)
        Update(fElapsed)
    else:
        if m_pDeliberationRank:
            m_pDeliberationRank.HandleEvents(msg)

    NTL_RETURNVOID()
