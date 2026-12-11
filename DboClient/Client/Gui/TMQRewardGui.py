# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQRewardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TMQRewardGui.cpp` (388 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TMQRewardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from TimeQuestTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventfunc import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from QuestGuiDef import *  # noqa: F403 (it is fine)
from ResultNarrationGui import *  # noqa: F403 (it is fine)
from CounterGui import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # Number Effect
    dNUMEFFECT_START_RATE = 30.
    dNUMEFFECT_END_RATE = 1.
    dNUMEFFECT_TIME = 0.5

    # 각 CNumberGui가 한자리 숫자만을 표시하기에 부득이 여기서 하드코딩으로 숫자간 간격을 조절한다
    dNUM_GAP = -2

CTMQRewardGui* CTMQRewardGui.m_pInstance = None


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pNarrationGui(None)
,m_pCounterGui(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTMQRewardGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TMQReward.frm"):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    rect: "CRectangle" = None
    rtScreen = m_pThis.GetScreenRect()

    # Additional compensation confirmation button
    m_pConfirmButton = (gui.CButton*)GetComponent( "btnConfirm" )
    m_pConfirmButton.SetText( GetDisplayStringManager().GetString("DST_LOBBY_OK") )
    m_pConfirmButton.Show(False)
    m_slotConfirmButton = m_pConfirmButton.SigClicked().Connect(self, CTMQRewardGui.OnConfirmButton)

    # Background Flash
    m_pFlashBackground = (gui.CFlash*)GetComponent("flaBackground")
    m_pFlashBackground.SetResizeType(gui.CFlash.EXACTFIT)

    # Flashing TMQ Results
    m_pFlashResult = (gui.CFlash*)GetComponent("flaResult")
    m_pFlashResult.SetFrameCallback(True)
    m_slotFrameCallbackResult = m_pFlashResult.SigFSCallBack().Connect( self, CTMQRewardGui.OnFrameCallback_Result )



    m_srfEXPText.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPText" ) )

    m_ExpNumberGui.Create(ND_CENTER)
    m_ExpNumberGui.SetSurface(0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum0" ))
    m_ExpNumberGui.SetSurface(1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum1" ))
    m_ExpNumberGui.SetSurface(2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum2" ))
    m_ExpNumberGui.SetSurface(3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum3" ))
    m_ExpNumberGui.SetSurface(4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum4" ))
    m_ExpNumberGui.SetSurface(5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum5" ))
    m_ExpNumberGui.SetSurface(6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum6" ))
    m_ExpNumberGui.SetSurface(7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum7" ))
    m_ExpNumberGui.SetSurface(8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum8" ))
    m_ExpNumberGui.SetSurface(9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber.srf", "srfEXPNum9" ))
    m_ExpNumberGui.SetNumGap(5)

    Init()

    # sig
    #m_slotMove			= m_pThis->SigMove().Connect( this, &CTMQRewardGui::OnMove );
    m_slotPaint = m_pFlashBackground.SigPaint().Connect( self, CTMQRewardGui.OnPaint )

    LinkMsg(g_EventQuestDirectForward)
    LinkMsg(g_EventTMQCleintState)
    LinkMsg(g_EventTMQNotify)
    LinkMsg(g_EventResize)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTMQRewardGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    if m_pNarrationGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pNarrationGui )
        m_pNarrationGui.Destroy()
        NTL_DELETE( m_pNarrationGui )

    if m_pCounterGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pCounterGui )
        m_pCounterGui.Destroy()
        NTL_DELETE( m_pCounterGui )

    UnLinkMsg(g_EventQuestDirectForward)
    UnLinkMsg(g_EventTMQCleintState)
    UnLinkMsg(g_EventTMQNotify)
    UnLinkMsg(g_EventResize)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CreateInstance(self) -> "VOID":
    if m_pInstance:
        return

    m_pInstance = NTL_NEW CTMQRewardGui("TMQRewardGui")
    if not m_pInstance.Create():
        NTL_DELETE(m_pInstance)

    CNtlPLGuiManager.GetInstance().AddGui(m_pInstance)

def DestroyInstance(self) -> "VOID":
    if not m_pInstance:
        return

    GetNtlGuiManager().RemoveGui(m_pInstance)
    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_pFlashBackground.Update(fElapsed)
    m_pFlashResult.Update(fElapsed)

    m_NumberZoomHelper.Update(fElapsed)

def Init(self) -> "VOID":
    m_pConfirmButton.Show(False)

def LoadFlash(self, pcFileName, pFlash) -> "VOID":
    if pFlash.Load(pcFileName) == False:
        if pcFileName:
            acBuffer = ""
            sprintf_s(acBuffer, 256, "CTMQRewardGui::LoadFlash, Not exist %s flash file", pcFileName)
            NtlLogFilePrint(acBuffer)

    pFlash.PlayMovie(False)

    rtRect = pFlash.GetFrameResolution()
    pFlash.SetSize(rtRect.GetWidth(), rtRect.GetHeight())

def OnConfirmButton(self, pComponent) -> "VOID":
    if m_pNarrationGui:
        CNtlPLGuiManager.GetInstance().RemoveGui( m_pNarrationGui )
        m_pNarrationGui.Destroy()
        NTL_DELETE( m_pNarrationGui )


    GetDialogManager().OpenGMDialog()
    GetDialogManager().OpenDefaultDialog()
    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    SwitchDialog(False)

def OnFrameCallback_Result(self, pcParam, pcParam2) -> "VOID":
    #DBO_WARNING_MESSAGE("pcParam: " << pcParam);
    #DBO_WARNING_MESSAGE("pcParam2: " << pcParam2);
    if strcmp(pcParam, "TextEnd1") == 0:
        m_pFlashResult.Invoke("Mission_Result", "%d", 1)
    elif strcmp(pcParam, "TextEnd_cleartime") == 0:
        #	DBO_WARNING_MESSAGE("PLAY ZOOM NUMBER EFFECT");
        m_NumberZoomHelper.RemoveAll()

        m_NumberZoomHelper.AddNumberGui(m_ExpNumberGui, dNUMEFFECT_START_RATE, dNUMEFFECT_END_RATE, dNUMEFFECT_TIME)

        m_NumberZoomHelper.Play(True)


def OnMove(self, iOldX, iOldY) -> "VOID":
    CRectangle rtScreen(0, 0, GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
    rtRect: "CRectangle" = None
    iPibotX = rtScreen.GetWidth()/2
    iPibotY = rtScreen.GetHeight()/2

    m_pThis.SetPosition(rtScreen)

    m_pConfirmButton.SetPosition(iPibotX + 300, iPibotY + 60)

    # 배경 플래쉬
    rtRect = rtScreen
    rtRect.top = (rtScreen.GetHeight() - m_pFlashResult.GetHeight())/2
    rtRect.bottom = rtRect.top + m_pFlashBackground.GetHeight()
    m_pFlashBackground.SetPosition(rtRect)

    # 결과 플래쉬
    m_pFlashResult.SetPosition((rtScreen.GetWidth() - m_pFlashResult.GetWidth())/2, (rtScreen.GetHeight() - m_pFlashResult.GetHeight())/2)


    rtRect = m_pThis.GetScreenRect()

    m_ExpNumberGui.SetPosition(iPibotX - m_ExpNumberGui.GetWidth(), iPibotY + 20)
    m_srfEXPText.SetPosition(iPibotX - m_srfEXPText.GetWidth() / 2, iPibotY - 40)

    if m_pCounterGui:
        m_pCounterGui.SetPosition(5, rtScreen.bottom - 125)

def OnPaint(self) -> "VOID":
    m_ExpNumberGui.Render()
    m_srfEXPText.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        Show(False)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTMQRewardGui::HandleEvents")

    if msg.Id == g_EventQuestDirectForward:
        pEvent = SNtlEventQuestDirect_Forward( msg.pData )

        if pEvent.eTDType != ETD_QuestReward:
            return

        if pEvent.sReward.eRewardType != eREWARD_CONTAINER_TYPE_TMQ:
            return

        Init()

        m_ExpNumberGui.SetNumber(pEvent.sReward.uiRewardExp)  # to do tmq exp reward

        LoadFlash("TMQ_result_bg.swf", m_pFlashBackground)
        LoadFlash("TMQ_result.swf", m_pFlashResult)

        m_pFlashBackground.PlayMovie(True)
        m_pFlashResult.PlayMovie(True)

        m_pConfirmButton.Show(True)

        # As soon as the reward window is opened, all other dialogs are closed
        GetDialogManager().CloseAll()
        SwitchDialog(True)

        # NPC 나레이션
        if not m_pNarrationGui:
            m_pNarrationGui = NTL_NEW CResultNarrationGui("TMQNarrationGui")
            if not m_pNarrationGui.Create():
                m_pNarrationGui.Destroy()
                NTL_DELETE(m_pNarrationGui)
            CNtlPLGuiManager.GetInstance().AddGui( m_pNarrationGui )

            pwcText = GetDisplayStringManager().GetString("DST_TMQ_RESULT_NARRATION")
            if pwcText:
                m_pNarrationGui.SetData("TMQ_result_npc.swf", pwcText)

        OnMove(0, 0)
    elif msg.Id == g_EventTMQNotify:
        pEvent = SNtlEventTMQNotify( msg.pData )

        # 제한시간
        if pEvent.uiEventType == TET_TIME_UNTIL_TELEPORT_TO_MAINWORLD:
            fLimitedTime = pEvent.uiValue/1000.
            GetNtlGuiManager().AddUpdateFunc( self )

            # bottom left countdown
            m_pCounterGui = NTL_NEW CCounterGui("CounterGui")
            if not m_pCounterGui.Create(COUNTER_DISPLAY_2, fLimitedTime, COUNTER_QUADRANT_4):
                m_pCounterGui.Destroy()
                NTL_DELETE(m_pCounterGui)
            CNtlPLGuiManager.GetInstance().AddGui(m_pCounterGui)
            m_pCounterGui.AlarmSound(True, fLimitedTime)

            m_pCounterGui.SetPosition(5, GetDboGlobal().GetScreenHeight() - 125)
    elif msg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( msg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TIME_MACHINE:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_TMQ_FAIL:
            SwitchDialog(False)
    elif msg.Id == g_EventResize:
        if IsShow():
            OnMove(0, 0)

    NTL_RETURNVOID()
