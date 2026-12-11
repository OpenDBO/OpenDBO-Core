# -*- coding: utf-8 -*-
"""
DboClient/Client/BroadCastSystem.py

Python module, lovingly hand-ported from `DboClient/Client/BroadCastSystem.cpp` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from BroadCastSystem import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# gui library
from gui_renderer import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)

# simulation layer
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    m_iTextValues = 1
    m_bIsPaused = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CBroadCastSystem::Create")

    if not CNtlPLGui.Create("", "gui\\Commercial.srf", "gui\\Commercial.frm"):
        NTL_RETURN(False)


    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_MSGBOX)
    m_pThis.SetClippingMode(True)
    m_stBackGround = (gui.CStaticBox*)GetComponent("stBackGround")
    m_stBackGround.SetClippingMode(True)
    m_stString = (gui.CStaticBox*)GetComponent("stString")
    m_stString.SetClippingMode(True)
    m_stString.SetText("")
    m_stSecondString = (gui.CStaticBox*)GetComponent("stSecondString")
    m_stSecondString.SetClippingMode(True)
    m_stSecondString.SetText("")

    m_slotMouseEnter = m_pThis.SigMouseEnter().Connect(self, CBroadCastSystem.OnMouseEnter)
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CBroadCastSystem.OnMouseLeave)

    LocateComponent(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    GetNtlGuiManager().AddUpdateFunc(self)

    Show(False)

    LinkMsg(g_EventBroadCastNfy, 0)
    LinkMsg(g_EventResize, 0)
    InitStringBoxFirst()
    InitStringBoxSecond()
    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CBroadCastSystem::Destroy")

    UnLinkMsg(g_EventBroadCastNfy)
    UnLinkMsg(g_EventResize)

    # added in Create, the gui manager would keep updating the deleted ticker (logout froze the client)
    GetNtlGuiManager().RemoveUpdateFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def LocateComponent(self, iWidth, iHeight) -> "VOID":
    m_pThis.SetPosition((iWidth - m_pThis.GetWidth()) / 2, iHeight - 170)

def ResizeEventHandler(self, msg) -> "VOID":
    pPacket = SNtlPLEventResize(msg.pData)
    LocateComponent(pPacket.iWidht, pPacket.iHeight)

def OnMouseEnter(self, pComponent) -> "VOID":
    m_bIsPaused = True

def OnMouseLeave(self, pComponent) -> "VOID":
    m_bIsPaused = False

def HandleEvents(self, msg) -> "VOID":

    pNotify = SDboEventBroadCastNfy(msg.pData)

    if msg.Id == g_EventBroadCastNfy:
        Text = [None] * 500  # was WCHAR[500]

        if pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_ITEMUPGRADE:
            swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_COMMERCIAL_ITEMUPGRADE"), pNotify.pData.sItemUpgrade.wszName, Logic_GetItemName(pNotify.pData.sItemUpgrade.tblidx), pNotify.pData.sItemUpgrade.byGrade)
            if m_iTextValues % 2 == 0:
                m_sTextTwo.push_back(Text)
            else:
                m_sTextOne.push_back(Text)

            Show(True)
            m_iTextValues += 1
        elif pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_ITEMMIX:
            pass  # TODO(snake): port the rest of this
        elif pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_TMQ:
            pass  # TODO(snake): port the rest of this
        elif pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_BUDOKAI:
            winner: "str" = None
            if pNotify.pData.sBudokaiRecord.byRank == 0:
                winner = GetDisplayStringManager().GetString("DST_BUDOKAI_PC_STATE_FINAL_WINNER")
            elif pNotify.pData.sBudokaiRecord.byRank == 1:
                winner = GetDisplayStringManager().GetString("DST_BUDOKAI_PC_STATE_SEMIFINAL_WINNER")
            elif pNotify.pData.sBudokaiRecord.byRank == 2:
                winner = GetDisplayStringManager().GetString("DST_BUDOKAI_PC_STATE_PRIZE_WINNER")

            if pNotify.pData.sBudokaiRecord.byMatchType == BUDOKAI_MATCH_TYPE_INDIVIDIAUL:
                if pNotify.pData.sBudokaiRecord.byBudokaiType == BUDOKAI_TYPE_JUNIOR:
                    swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_COMMERCIAL_BUDOKAI"), pNotify.pData.sBudokaiRecord.wSeason, GetDisplayStringManager().GetString("DST_BUDOKAI_TYPE_CHILD_TITLE"), GetDisplayStringManager().GetString("DST_BUDOKAI_NOTICE_SOLO"), pNotify.pData.sBudokaiRecord.awszMember[0], winner.c_str())

                    if m_iTextValues % 2 == 0:
                        m_sTextTwo.push_back(Text)
                    else:
                        m_sTextOne.push_back(Text)

                    Show(True)
                    m_iTextValues += 1
                else:
                    swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_COMMERCIAL_BUDOKAI"), pNotify.pData.sBudokaiRecord.wSeason, GetDisplayStringManager().GetString("DST_BUDOKAI_TYPE_ADULT_TITLE"), GetDisplayStringManager().GetString("DST_BUDOKAI_NOTICE_SOLO"), pNotify.pData.sBudokaiRecord.awszMember[0], winner.c_str())

                    if m_iTextValues % 2 == 0:
                        m_sTextTwo.push_back(Text)
                    else:
                        m_sTextOne.push_back(Text)

                    Show(True)
                    m_iTextValues += 1
            else:

                CharName: "str" = None

                for i in range(0, pNotify.pData.sBudokaiRecord.byMemberCount):
                    CharName += pNotify.pData.sBudokaiRecord.awszMember[i]
                    if i != pNotify.pData.sBudokaiRecord.byMemberCount - 1:
                        CharName += L", "

                if pNotify.pData.sBudokaiRecord.byBudokaiType == BUDOKAI_TYPE_JUNIOR:
                    swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_COMMERCIAL_BUDOKAI"), pNotify.pData.sBudokaiRecord.wSeason, GetDisplayStringManager().GetString("DST_BUDOKAI_TYPE_CHILD_TITLE"), GetDisplayStringManager().GetString("DST_BUDOKAI_NOTICE_PARTY"), CharName.c_str(), winner.c_str())

                    if m_iTextValues % 2 == 0:
                        m_sTextTwo.push_back(Text)
                    else:
                        m_sTextOne.push_back(Text)

                    Show(True)
                    m_iTextValues += 1
                else:
                    swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_COMMERCIAL_BUDOKAI"), pNotify.pData.sBudokaiRecord.wSeason, GetDisplayStringManager().GetString("DST_BUDOKAI_TYPE_ADULT_TITLE"), GetDisplayStringManager().GetString("DST_BUDOKAI_NOTICE_PARTY"), CharName.c_str(), winner.c_str())

                    if m_iTextValues % 2 == 0:
                        m_sTextTwo.push_back(Text)
                    else:
                        m_sTextOne.push_back(Text)

                    Show(True)
                    m_iTextValues += 1


        elif pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_WAGUWAGU_1ST:
            swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_WAGUWAGU_BROADINFO"), pNotify.pData.sWaguWagu1st.wszName, Logic_GetItemName(pNotify.pData.sWaguWagu1st.itemTblidx))

            if m_iTextValues % 2 == 0:
                m_sTextTwo.push_back(Text)
            else:
                m_sTextOne.push_back(Text)

            Show(True)
            m_iTextValues += 1
        elif pNotify.MsgType == DBO_BROADCASTING_MSG_TYPE_CCBD:
            CharName: "str" = None

            for i in range(0, pNotify.pData.sCCBD.byMemberCount):
                CharName += pNotify.pData.sCCBD.awszMember[i]
                if i != pNotify.pData.sCCBD.byMemberCount - 1:
                    CharName += L", "

            swprintf_s(Text, 500, GetDisplayStringManager().GetString("DST_BROADCAST_CCBD_CLEAR"), CharName.c_str(), pNotify.pData.sCCBD.byStage)
            if m_iTextValues % 2 == 0:
                m_sTextTwo.push_back(Text)
            else:
                m_sTextOne.push_back(Text)

            Show(True)
            m_iTextValues += 1
    elif msg.Id == g_EventResize:
        ResizeEventHandler(msg)



def Update(self, fElapsed) -> None:
    if not m_bIsPaused:
        if not m_sTextOne.empty():
            if m_bIsTwoTextOver or m_stString.GetScreenRect().right < m_stSecondString.GetScreenRect().left:
                m_fBoxPresentPosX -= (fElapsed * g_nTestVal)
                m_stString.SetPosition(m_fBoxPresentPosX, 19)
                if m_stString.GetText().empty():
                    m_stString.SetText(m_sTextOne.front().c_str())

                if m_stString.GetScreenRect().right < m_stBackGround.GetScreenRect().right:
                    m_bIsOneTextOver = True
                else:
                    m_bIsOneTextOver = False

                if m_stString.GetScreenRect().right < m_stBackGround.GetScreenRect().left:
                    InitStringBoxFirst()
                    m_sTextOne.erase(m_sTextOne.begin())

        if not m_sTextTwo.empty():
            if m_bIsOneTextOver or m_stSecondString.GetScreenRect().right < m_stString.GetScreenRect().left:
                m_fBoxPresentPosXTwo -= (fElapsed * g_nTestVal)
                m_stSecondString.SetPosition(m_fBoxPresentPosXTwo, 19)
                if m_stSecondString.GetText().empty():
                    m_stSecondString.SetText(m_sTextTwo.front().c_str())

                if m_stSecondString .GetScreenRect().right < m_stBackGround.GetScreenRect().right:
                    m_bIsTwoTextOver = True
                else:
                    m_bIsTwoTextOver = False

                if m_stSecondString.GetScreenRect().right < m_stBackGround.GetScreenRect().left:
                    InitStringBoxSecond()
                    m_sTextTwo.erase(m_sTextTwo.begin())

    if m_sTextOne.empty() and m_sTextTwo.empty():
        if m_pThis.IsVisible():
            m_iTextValues = 1
            Show(False)

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return True

def InitStringBox(self, pStringBox, bIsOver, fBoxPresentPosX) -> None:
    rtScreen = m_stBackGround.GetScreenRect()
    bIsOver = True
    fBoxPresentPosX = rtScreen.GetWidth() + 15
    pStringBox.Clear()
    pStringBox.SetPosition(fBoxPresentPosX, 19)

def InitStringBoxFirst(self) -> None:
    InitStringBox(m_stString, m_bIsOneTextOver, m_fBoxPresentPosX)

def InitStringBoxSecond(self) -> None:
    InitStringBox(m_stSecondString, m_bIsTwoTextOver, m_fBoxPresentPosXTwo)
