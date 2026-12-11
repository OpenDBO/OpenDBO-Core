# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/CCBDNotifyGui.cpp` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CCBDNotifyGui import *  # noqa: F403 (it is fine)


# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)

#client
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)

#shared
from NtlCCBD import *  # noqa: F403 (it is fine)



def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    def m_pCounterGui(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CCCBDNotifyGui::Create")

    if not CNtlPLGui.Create("", "", "gui\\CCBDNotifyGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)


    m_pflashNumber = (gui.CFlash*)GetComponent("flashNumber")
    m_slotFlashNumberEnd = m_pflashNumber.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)

    m_pflashNumber2 = (gui.CFlash*)GetComponent("flashNumber2")
    m_slotFlashNumber2End = m_pflashNumber2.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)

    m_pflashNumber3 = (gui.CFlash*)GetComponent("flashNumber3")
    m_slotFlashNumber3End = m_pflashNumber3.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)


    m_pflashNotify = (gui.CFlash*)GetComponent("flashNotify")
    m_slotFlashNotifyEnd = m_pflashNotify.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)

    m_pflashNotify2 = (gui.CFlash*)GetComponent("flashNotify2")
    m_slotFlashNotify2End = m_pflashNotify2.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)

    m_pflashOridinal = (gui.CFlash*)GetComponent("flashOridinal")
    m_slotFlashOridinalEnd = m_pflashOridinal.SigMovieEnd().Connect(self, CCCBDNotifyGui.OnMovieEnd_Notify)

    m_psttAim = (gui.CStaticBox*)GetComponent("sttAim")
    m_psttAim.SetTextColor(INFOCOLOR_7)
    m_psttAim.SetText(L"ABABCVBFVBDFHSHF")
    m_psttAim.Show(False)


    GetNtlGuiManager().AddUpdateFunc(self)

    # sig


    LinkMsg(g_EventBattleDungeonStageClear)
    LinkMsg(g_EventBattleDungeonFail)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CCCBDNotifyGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck(self)

    UnLinkMsg(g_EventBattleDungeonStageClear)
    UnLinkMsg(g_EventBattleDungeonFail)
    UnLinkMsg(g_EventResize)

    if m_pCounterGui:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pCounterGui)
        m_pCounterGui.Destroy()
        NTL_DELETE(m_pCounterGui)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pflashNumber.Update(fElapsed)
    m_pflashNumber2.Update(fElapsed)
    m_pflashNumber3.Update(fElapsed)
    m_pflashNotify.Update(fElapsed)
    m_pflashNotify2.Update(fElapsed)
    m_pflashOridinal.Update(fElapsed)

def LoadFlash(self, pFlash, acFileName) -> "RwBool":
    if pFlash.Load(acFileName) == False:
        DBO_WARNING_MESSAGE("Not eixst file : " << acFileName)

        FinishFlash()
        GetDialogManager().CloseDialog(DIALOG_CCBD_NOTIFY)

        return False

    LocateComponent()

    pFlash.SetFrameCallback(False)
    pFlash.PlayMovie(True)

    m_strFileName = acFileName

    return True

def LocateComponent(self) -> "VOID":
    rtFlash = m_pflashNumber.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()
    iCleintWidth = GetDboGlobal().GetScreenWidth()
    iCleintHeight = GetDboGlobal().GetScreenHeight()

    rtFlash.left = (iCleintWidth - iWidth) / 4
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight

    m_pflashNumber.SetPosition(rtFlash)
    m_pflashNumber.SetSize(iWidth, iHeight)


    rtFlash = m_pflashNumber2.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    rtFlash.left = (iCleintWidth - iWidth) / 3
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight

    m_pflashNumber2.SetPosition(rtFlash)
    m_pflashNumber2.SetSize(iWidth, iHeight)

    rtFlash = m_pflashNumber3.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    rtFlash.left = (iCleintWidth - iWidth) / 2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight

    m_pflashNumber3.SetPosition(rtFlash)
    m_pflashNumber3.SetSize(iWidth, iHeight)



    rtFlash = m_pflashNotify.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()
    rtFlash.left = (iCleintWidth - iWidth) / 2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight
    m_pflashNotify.SetPosition(rtFlash)

    rtFlash.left = (iCleintWidth - iWidth) / 2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight
    m_pflashNotify2.SetPosition(rtFlash)

    rtFlash.left = 0
    rtFlash.top = 0
    rtFlash.right = iCleintWidth
    rtFlash.bottom = iCleintHeight
    m_pflashNotify2.SetPosition(rtFlash)


    rtFlash = m_pflashOridinal.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    rtFlash.left = (iCleintWidth - iWidth) / 2
    rtFlash.right = rtFlash.left + iWidth
    rtFlash.top = (iCleintHeight - iHeight) / 5
    rtFlash.bottom = rtFlash.top + iHeight

    m_pflashOridinal.SetPosition(rtFlash)
    m_pflashOridinal.SetSize(iWidth, iHeight)


    m_pThis.SetWidth(iCleintWidth)
    m_pThis.SetHeight(iCleintHeight)

    if m_pCounterGui:
        m_pCounterGui.SetPosition(5, iCleintHeight - 125)

def FinishFlash(self) -> "VOID":
    m_strFileName.clear()

    m_pflashNumber.Unload()
    m_pflashNumber2.Unload()
    m_pflashNumber3.Unload()

    m_pflashNotify.Unload()
    m_pflashNotify2.Unload()

    m_pflashOridinal.Unload()

    Enable(False)

def OnMovieEnd_Notify(self, pComponent) -> None:
    Enable(False)

    GetDialogManager().CloseDialog(DIALOG_CCBD_NOTIFY)


def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        pass  # TODO(snake): port the rest of this
    else:
        FinishFlash()

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CCCBDNotifyGui::HandleEvents")

    if msg.Id == g_EventBattleDungeonStageClear:
        FinishFlash()

        pCCBD = GetNtlSLGlobal().GetSobAvatar().GetCCBD()

        if pCCBD.GetStage() == CCBD_MAX_STAGE:
            LoadFlash(m_pflashNotify, "CCBD_all_clear.swf")
        elif IsCCBDBossStage(pCCBD.GetStage()):
            LoadFlash(m_pflashNotify, "CCBD_Boss_clear.swf")
        else:
            LoadFlash(m_pflashNotify, "fs002.swf")

        GetDialogManager().OpenDialog(DIALOG_CCBD_NOTIFY)
    elif msg.Id == g_EventBattleDungeonFail:
        FinishFlash()
        LoadFlash(m_pflashNotify, "fs003.swf")  # needs to be above the counter gui, or counter gui numbers wont work

        m_pCounterGui = NTL_NEW CCounterGui("CounterGui")
        if m_pCounterGui.Create(COUNTER_DISPLAY_2, CCBD_FAIL_TIMER_IN_MS / 1000, COUNTER_QUADRANT_4) == False:
            m_pCounterGui.Destroy()
            NTL_DELETE(m_pCounterGui)
        else:
            CNtlPLGuiManager.GetInstance().AddGui(m_pCounterGui)
            m_pCounterGui.AlarmSound(True, CCBD_FAIL_TIMER_IN_MS / 1000)

            LocateComponent()

        GetDialogManager().OpenDialog(DIALOG_CCBD_NOTIFY)
    elif msg.Id == g_EventResize:
        LocateComponent()

    NTL_RETURNVOID()
