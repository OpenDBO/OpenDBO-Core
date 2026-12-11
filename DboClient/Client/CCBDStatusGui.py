# -*- coding: utf-8 -*-
"""
DboClient/Client/CCBDStatusGui.py

Python module, lovingly hand-ported from `DboClient/Client/CCBDStatusGui.cpp` (334 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CCBDStatusGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)

# simul
from NtlWorldConceptCCBD import *  # noqa: F403 (it is fine)


CCCBDStatusGui* CCCBDStatusGui.m_pInstance = None


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def CreateInstance(self) -> "VOID":
    if m_pInstance:
        return

    m_pInstance = NTL_NEW CCCBDStatusGui("CCBDStatusGui")
    if not m_pInstance.Create():
        NTL_DELETE(m_pInstance)

    CNtlPLGuiManager.GetInstance().AddGui(m_pInstance)
    GetSideDialogManager().RegistDialog(SDIALOG_CCBD_STATUS, m_pInstance, CCCBDStatusGui.SwitchDialog)

def DestroyInstance(self) -> "VOID":
    if not m_pInstance:
        return

    GetSideDialogManager().UnRegistDialog(SDIALOG_CCBD_STATUS)
    GetNtlGuiManager().RemoveGui(m_pInstance)
    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)


def Init(self) -> None:
    m_bCountDown = False
    m_bHasCountDown = False
    m_fRemainTime = 0.0

def Create(self) -> "RwBool":
    NTL_FUNCTION("CCCBDStatusGui::Create")

    # Load window
    if not CNtlPLGui.Create("gui\\CCBDStatusGui.rsr", "gui\\CCBDStatusGui.srf", "gui\\CCBDStatusGui.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    # Get Component
    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pstbDialogName = (gui.CStaticBox*)GetComponent("stbDialogName")
    m_pstbDialogName.SetText(GetDisplayStringManager().GetString("DST_CCBD"))

    m_pbtnMinimize = (gui.CButton*)GetComponent("btnMinimize")
    m_slotClickedBtnMinimize = m_pbtnMinimize.SigClicked().Connect(self, CCCBDStatusGui.OnClickedBtnMinimize)

    m_pstbFloor = (gui.CStaticBox*)GetComponent("stbFloor")
    m_pstbFloor.SetTextColor(INFOCOLOR_3)

    m_pstbAimStatic = (gui.CStaticBox*)GetComponent("stbAimStatic")
    m_pstbAimStatic.SetTextColor(INFOCOLOR_3)

    m_pstbAim = (gui.CStaticBox*)GetComponent("stbAim")

    m_pstbLeftTimeStatic = (gui.CStaticBox*)GetComponent("stbLeftTimeStatic")
    m_pstbLeftTimeStatic.SetTextColor(INFOCOLOR_3)
    m_pstbLeftTimeStatic.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_REMAIN_TIME"))
    m_pstbLeftTimeStatic.Show(False)

    m_ppnlDisableItem = (gui.CPanel*)GetComponent("pnlDisableItem")
    m_ppnlDisableItem.SetToolTip(GetDisplayStringManager().GetString("DST_CCBD_STATUS_DISABLE_ITEM"))

    m_ppnlDisableChargeLPEP = (gui.CPanel*)GetComponent("pnlDisableChargeLPEP")
    m_ppnlDisableChargeLPEP.SetToolTip(GetDisplayStringManager().GetString("DST_CCBD_STATUS_DISABLE_CHARGE_LPEP"))

    m_ppnlDisableGetEXP = (gui.CPanel*)GetComponent("pnlDisableGetEXP")
    m_ppnlDisableGetEXP.SetToolTip(GetDisplayStringManager().GetString("DST_CCBD_STATUS_DISABLE_GET_EXP"))


    m_LeftTimeMinuteNumber.Create(ND_RIGHT, NVD_TOP, -5, dNCFLAG_NONE, 2)
    m_LeftTimeMinuteNumber.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_0"))
    m_LeftTimeMinuteNumber.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_1"))
    m_LeftTimeMinuteNumber.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_2"))
    m_LeftTimeMinuteNumber.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_3"))
    m_LeftTimeMinuteNumber.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_4"))
    m_LeftTimeMinuteNumber.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_5"))
    m_LeftTimeMinuteNumber.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_6"))
    m_LeftTimeMinuteNumber.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_7"))
    m_LeftTimeMinuteNumber.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_8"))
    m_LeftTimeMinuteNumber.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_9"))
    m_LeftTimeMinuteNumber.SetNumber(0)

    m_srfRemainSemiColon.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSemiColon"))

    m_LeftTimeSecondNumber.Create(ND_RIGHT, NVD_TOP, -5, dNCFLAG_NONE, 2)
    m_LeftTimeSecondNumber.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_0"))
    m_LeftTimeSecondNumber.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_1"))
    m_LeftTimeSecondNumber.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_2"))
    m_LeftTimeSecondNumber.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_3"))
    m_LeftTimeSecondNumber.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_4"))
    m_LeftTimeSecondNumber.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_5"))
    m_LeftTimeSecondNumber.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_6"))
    m_LeftTimeSecondNumber.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_7"))
    m_LeftTimeSecondNumber.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_8"))
    m_LeftTimeSecondNumber.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface("CommonNumber.srf", "srfSideNum_9"))
    m_LeftTimeSecondNumber.SetNumber(0)

    iXMinutePos = 35
    m_LeftTimeMinuteNumber.SetPosition(iXMinutePos, 56)
    m_srfRemainSemiColon.SetPositionfromParent(iXMinutePos + m_LeftTimeMinuteNumber.GetWidth(), 56)
    m_LeftTimeSecondNumber.SetPosition(iXMinutePos + m_LeftTimeMinuteNumber.GetWidth() + m_srfRemainSemiColon.GetWidth(), 56)


    m_slotMove = m_pThis.SigMove().Connect(self, CCCBDStatusGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CCCBDStatusGui.OnPaint)


    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    # Update
    GetNtlGuiManager().AddUpdateFunc(self)


    LinkMsg(g_EventCharReady)
    LinkMsg(g_EventBattleDungeonStateUpdate)
    LinkMsg(g_EventBattleDungeonLimitTime)


    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CCCBDStatusGui::Destroy")

    Init()

    GetNtlGuiManager().RemoveUpdateFunc(self)

    UnLinkMsg(g_EventCharReady)
    UnLinkMsg(g_EventBattleDungeonStateUpdate)
    UnLinkMsg(g_EventBattleDungeonLimitTime)


    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_CCBD) == False:
            return -1

        pWorldConcept = CNtlWorldConceptCCBD(GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_CCBD))
        if not pWorldConcept:
            DBO_FAIL("Not exist CCBD world concept")
            return -1

        Show(True)
    else:
        Init()

        Show(False)

    NTL_RETURN(True)

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventCharReady:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_CCBD) == False:
            NTL_RETURNVOID()


        if IsShow() == False:
            # Open Status GUI
            GetSideDialogManager().OpenDialog(SDIALOG_CCBD_STATUS)
    elif msg.Id == g_EventBattleDungeonStateUpdate:
        if IsShow() == False:
            DBO_WARNING_MESSAGE("Can not process ccbd state update because the status is not visible")
            return

        pEvent = SNtlEventBattleDungeonStateUpdate(msg.pData)

        pTextTable = API_GetTableContainer().GetTextAllTable().GetCSTextTble()

        # set floor
        m_pstbFloor.Format(GetDisplayStringManager().GetString("DST_CCBD_AGREE_CHALLENGE_STAGE"), pEvent.byStage)

        # set title text
        m_pstbAimStatic.SetText(pTextTable.GetText(pEvent.titleTblidx).c_str())

        # set sub title text
        m_pstbAim.SetText(pTextTable.GetText(pEvent.subTitleTblidx).c_str())

        # set time limit
        if pEvent.dwLimitTime > 0:
            m_fRemainTime = pEvent.dwLimitTime
            m_bCountDown = False
            m_bHasCountDown = True

            m_pstbLeftTimeStatic.Show(True)
    elif msg.Id == g_EventBattleDungeonLimitTime:
        if IsShow() == False:
            DBO_WARNING_MESSAGE("Can not process ccbd state update because the status is not visible")
            return

        pEvent = SNtlEventBattleDungeonLimitTime(msg.pData)

        if pEvent.bStart:
            m_pstbLeftTimeStatic.Show(True)

            # create the countdown
            m_bCountDown = True
            m_bHasCountDown = True
            m_fRemainTime = pEvent.dwLimitTime
        else:
            m_pstbLeftTimeStatic.Show(False)

            # destroy the countdown
            m_bCountDown = False
            m_fRemainTime = 0.0

            m_bHasCountDown = False

def Update(self, fElapsed) -> None:
    if IsShow() == False:
        return

    if m_bCountDown == False:
        return

    m_fRemainTime -= fElapsed
    if m_fRemainTime < 0.:
        m_fRemainTime = 0.0

    iMinute = m_fRemainTime / 60
    iSecond = m_fRemainTime % 60

    m_LeftTimeMinuteNumber.SetNumber(iMinute)
    m_LeftTimeSecondNumber.SetNumber(iSecond)

def OnPaint(self) -> None:
    if m_bHasCountDown:  # only render if countdown is available
        m_LeftTimeMinuteNumber.Render()
        m_LeftTimeSecondNumber.Render()
        m_srfRemainSemiColon.Render()

def OnMove(self, iOldX, iOldY) -> None:
    rtScreen = m_pThis.GetScreenRect()

    m_LeftTimeMinuteNumber.SetParentPos(rtScreen.left, rtScreen.top)
    m_LeftTimeSecondNumber.SetParentPos(rtScreen.left, rtScreen.top)
    m_srfRemainSemiColon.SetPositionbyParent(rtScreen.left, rtScreen.top)

def OnClickedBtnMinimize(self, pComponent) -> None:
    CDboEventGenerator.SideDialogEvent(SDIALOG_MESSAGE_MINIMIZE, SDIALOG_CCBD_STATUS, DIALOG_SIDEDIALOG_CONTROLLER)
