# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialConfirmGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TutorialConfirmGui.cpp` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TutorialConfirmGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

dFLASH_CONFIRM_NAME = "\\tutorial\\Tu_OK.swf"


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_iOffsetX(0)
,m_iOffsetY(0)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTutorialConfirmGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TutorialConfirm.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_TUTORIAL_FOCUS)

    m_pflashConfirm = (gui.CFlash*)GetComponent("flaConfirm")

    GetNtlGuiManager().AddUpdateFunc( self )

    # default value
    m_ShowHide.bShow = False
    m_ShowHide.fElapsedTime = 0.
    m_ShowHide.fRemainTime = 0.

    LinkMsg(g_EventResize)
    LinkMsg(g_EventTLDefaultSkin)
    LinkMsg(g_EventTLGuideIMGOk_ShowHide)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTutorialConfirmGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )

    FinishFlash()

    UnLinkMsg(g_EventResize)
    UnLinkMsg(g_EventTLDefaultSkin)
    UnLinkMsg(g_EventTLGuideIMGOk_ShowHide)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pflashConfirm.Update(fElapsed)

    if m_ShowHide.fRemainTime > 0.:
        byAlpha: "RwUInt8" = None

        m_ShowHide.fElapsedTime += fElapsed
        if m_ShowHide.fElapsedTime >= m_ShowHide.fRemainTime:
            m_ShowHide.fElapsedTime = m_ShowHide.fRemainTime

            if m_ShowHide.bShow == False:
                GetDialogManager().CloseDialog(DIALOG_TUTORIAL_CONFIRM)

        if m_ShowHide.bShow:
            byAlpha = CNtlMath.Interpolation(0, 255, m_ShowHide.fElapsedTime/m_ShowHide.fRemainTime)
        else:
            byAlpha = CNtlMath.Interpolation(255, 0, m_ShowHide.fElapsedTime/m_ShowHide.fRemainTime)


        m_pflashConfirm.SetAlpha(byAlpha)

        if m_ShowHide.fElapsedTime == m_ShowHide.fRemainTime:
            m_ShowHide.fRemainTime = 0.

def LoadFlash(self, acFileName) -> "RwBool":
    if m_pflashConfirm.Load(acFileName) == False:
        DBO_FAIL("Not eixst file : " << acFileName << ". You can continue the game.")
        FinishFlash()
        return False

    LocateComponent()
    m_pflashConfirm.PlayMovie(True)

    return True

def LocateComponent(self) -> "VOID":
    rtRect = m_pflashConfirm.GetFrameResolution()
    iWidth = rtRect.GetWidth()
    iHeight = rtRect.GetHeight()

    rtRect.left = (GetDboGlobal().GetScreenWidth() - iWidth)/2 + m_iOffsetX
    rtRect.right = rtRect.left + iWidth
    rtRect.top = (GetDboGlobal().GetScreenHeight() - iHeight)/2 + m_iOffsetY
    rtRect.bottom = rtRect.top + iHeight

    m_pflashConfirm.SetSize(iWidth, iHeight)

    SetPosition(rtRect)

def FinishFlash(self) -> "VOID":
    m_pflashConfirm.Unload()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)
        FinishFlash()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTutorialConfirmGui::HandleEvents")

    if msg.Id == g_EventResize:
        #SNtlPLEventResize* pEvent = reinterpret_cast<SNtlPLEventResize*>( msg.pData );
        LocateComponent()
    elif msg.Id == g_EventTLDefaultSkin:
        pEvent = SNtlEventTLDefaultSkin( msg.pData )

        m_iOffsetX = pEvent.vOkOffset.x
        m_iOffsetY = pEvent.vOkOffset.y
    elif msg.Id == g_EventTLGuideIMGOk_ShowHide:
        pEvent = SNtlEventTLGuideIMGOk_ShowHide( msg.pData )

        m_ShowHide.bShow = pEvent.bShow
        m_ShowHide.fRemainTime = pEvent.fFadeInOutTime

        if pEvent.bShow:
            LoadFlash(dFLASH_CONFIRM_NAME)
            GetDialogManager().OpenDialog(DIALOG_TUTORIAL_CONFIRM)

    NTL_RETURNVOID()
