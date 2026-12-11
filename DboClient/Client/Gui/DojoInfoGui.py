# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DojoInfoGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DojoInfoGui.cpp` (321 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DojoInfoGui import *  # noqa: F403 (it is fine)

# shared
from NPCTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# cleint
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_eTabPage(TAB_PAGE_INFO)
,m_hNPCSerial(INVALID_SERIAL_ID)


def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CDojoInfoGui::Create" )

    if not CNtlPLGui.Create("gui\\DojoAccount.rsr", "gui\\DojoInfo.srf", "gui\\DojoInfo.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pTabButton = (gui.CTabButton*)GetComponent( "TabButton" )

    m_pHelpButton = (gui.CButton*)GetComponent( "btnHelp" )
    m_pExitButton = (gui.CButton*)GetComponent( "btnExit" )

    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbTitle" )

    # 백라인
    m_srf3BackLine.SetType(CWindowby3.WT_HORIZONTAL)
    m_srf3BackLine.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineTop" ) )
    m_srf3BackLine.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineCenter" ) )
    m_srf3BackLine.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfBackLineBottom" ) )
    m_srf3BackLine.SetSize(303, 414)
    m_srf3BackLine.SetPositionfromParent(9, 50)

    # 정보 페이지
    m_pTabPage[TAB_PAGE_INFO] = NTL_NEW CDojoInfo_Info
    if not m_pTabPage[TAB_PAGE_INFO].Create(self):
        NTL_RETURN(False)

    # 전투 페이지
    m_pTabPage[TAB_PAGE_BATTLE] = NTL_NEW CDojoInfo_Battle
    if not m_pTabPage[TAB_PAGE_BATTLE].Create(self):
        NTL_RETURN(False)


    # 스트링
    m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_DOJO_INFO"))

    wstrText = GetDisplayStringManager().GetString("DST_DOJO_INFO_INFO")
    m_pTabButton.AddTab(wstrText)

    wstrText = GetDisplayStringManager().GetString("DST_DOJO_INFO_BATTLE")
    m_pTabButton.AddTab(wstrText)

    m_pTabButton.SelectTab(0)

    # default value
    m_pDialogName.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)

    # sig
    m_slotTabChanged = m_pTabButton.SigSelectChanged().Connect( self, CDojoInfoGui.OnTabChanged )
    m_slotHelpButton = m_pHelpButton.SigClicked().Connect(self, CDojoInfoGui.OnClicked_HelpButton)
    m_slotExitButton = m_pExitButton.SigClicked().Connect(self, CDojoInfoGui.OnClicked_ExitButton)

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CDojoInfoGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CDojoInfoGui.OnMouseUp )
    m_slotMove = m_pThis.SigMove().Connect( self, CDojoInfoGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CDojoInfoGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CDojoInfoGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CDojoInfoGui.OnPaint )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CDojoInfoGui.OnCaptureMouseDown )

    # OnMove를 통해 위치가 결정되는 컴포넌트를 위해서
    OnMove(100, 100)

    LinkMsg(g_EventNPCDialogOpen)
    LinkMsg(g_EventCharObjDelete)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventDojoNotify)
    LinkMsg(g_EventPostDialog)
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventScrambleDefaultInfoNotify)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CDojoInfoGui::Destroy")

    for i in range(0, NUM_TAB_PAGE):
        if m_pTabPage[i]:
            m_pTabPage[i].Destroy()
            NTL_DELETE(m_pTabPage[i])

    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventCharObjDelete)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventDojoNotify)
    UnLinkMsg(g_EventPostDialog)
    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventScrambleDefaultInfoNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SetPageType(self, iPage) -> "VOID":
    if iPage < 0 or iPage >= NUM_TAB_PAGE:
        return

    m_pTabButton.SelectTab(iPage)
    m_eTabPage = iPage

    for i in range(0, NUM_TAB_PAGE):
        if i == iPage:
            m_pTabPage[i].ActiveTab(True)
        else:
            m_pTabPage[i].ActiveTab(False)

def OnClicked_HelpButton(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_DOJO_INFO )

def OnClicked_ExitButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog(DIALOG_DOJO_INFO)

def OnTabChanged(self, nIndex, nOldIndex) -> "VOID":
    if nIndex < 0 or nIndex >= NUM_TAB_PAGE:
        return

    m_eTabPage = nIndex

    m_pTabPage[nOldIndex].ActiveTab(False)
    m_pTabPage[nIndex].ActiveTab(True)

def OnMouseDown(self, key) -> "VOID":
    m_pTabPage[m_eTabPage].OnMouseDown(key)

def OnMouseUp(self, key) -> "VOID":
    m_pTabPage[m_eTabPage].OnMouseUp(key)

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_srf3BackLine.SetPositionbyParent(rtScreen.left, rtScreen.top)

    for i in range(0, NUM_TAB_PAGE):
        m_pTabPage[i].OnMove(iOldX, iOldY)

    MoveLinkedPLGui(rtScreen.left - iOldX, rtScreen.top - iOldY)

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    m_pTabPage[m_eTabPage].OnMouseMove(nFlags, nX, nY)

def OnMouseLeave(self, pComponent) -> "VOID":
    m_pTabPage[m_eTabPage].OnMouseLeave(pComponent)

def OnPaint(self) -> "VOID":
    m_srf3BackLine.Render()

    m_pTabPage[m_eTabPage].OnPaint()

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_DOJO_INFO, key.m_fX, key.m_fY)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        hTarget = Logic_GetAvatarTargetHandle()
        pNPC_TBLDAT = Logic_GetNPCDataFromSob(hTarget)
        if not pNPC_TBLDAT:
            DBO_WARNING_MESSAGE("Not exist NPC TABLE of handle : " << hTarget )
            Logic_CancelNpcFacing()
            return -1

        GetDboGlobal().GetGamePacketGenerator().SendDojo_NPCInfoReq(hTarget)

        for i in range(0, NUM_TAB_PAGE):
            m_pTabPage[i].SwitchDialog(True, pNPC_TBLDAT.contentsTblidx)
    else:
        m_hNPCSerial = INVALID_SERIAL_ID

        Logic_CancelNpcFacing()

        for i in range(0, NUM_TAB_PAGE):
            m_pTabPage[i].SwitchDialog(False)

    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CDojoInfoGui::HandleEvents")

    if msg.Id == g_EventNPCDialogOpen:
        pEvent = SDboNpcDialogOpen( msg.pData )

        if pEvent.eDialog != DIALOG_DOJO_INFO:
            return

        # 같은 NPC
        if m_hNPCSerial == pEvent.hSerialId:
            return

        # 다른 NPC와 대화를 하는 경우이다
        if m_hNPCSerial != INVALID_SERIAL_ID:
            GetDialogManager().CloseDialog(DIALOG_DOJO_INFO)
            return

        m_hNPCSerial = pEvent.hSerialId

        GetDialogManager().OpenDialog(DIALOG_DOJO_INFO, m_hNPCSerial)
    elif msg.Id == g_EventCharObjDelete:
        pDeleteSerial = RwUInt32( msg.pData )

        if m_hNPCSerial == *pDeleteSerial:
            # NPC 서버가 다운되거나 하여 갑자기 NPC가 사라지는 경우
            GetDialogManager().CloseDialog(DIALOG_DOJO_INFO)
    elif msg.Id == g_EventDialog:
        pEvent = msg.pData

        if pEvent.iDestDialog == DIALOG_DOJO_INFO:
            if pEvent.iType == DIALOGEVENT_NPC_BYEBYE or pEvent.iType == DIALOGEVENT_OPEN_FAIL_NPC_DIALOG:
                GetDialogManager().CloseDialog(DIALOG_DOJO_INFO)
    elif msg.Id == g_EventDojoNotify or msg.Id == g_EventPostDialog or msg.Id == g_EventNotifyGuild or msg.Id == g_EventScrambleDefaultInfoNotify:
        for i in range(0, NUM_TAB_PAGE):
            m_pTabPage[i].HandleEvents(msg)

    NTL_RETURNVOID()
