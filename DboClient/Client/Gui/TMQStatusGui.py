# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TMQStatusGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TMQStatusGui.cpp` (450 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TMQStatusGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from TimeQuestTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventfunc import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldconceptTMQ import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from LittleQuestContainer import *  # noqa: F403 (it is fine)

# test
from GUISoundDefine import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dCOUPON_ICON_NAME = "TMQ_Coupon.png"


CTMQStatusGui* CTMQStatusGui.m_pInstance = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pTMQQuestContainer(None)

def __del__(self):
    Destroy()

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTMQStatusGui::Create" )

    if not CNtlPLGui.Create("", "gui\\TMQStatus.srf", "gui\\TMQStatus.frm"):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )
    m_pInfo = (gui.CStaticBox*)GetComponent("stbInfo")
    m_pPoint = (gui.CStaticBox*)GetComponent("stbPoint")
    m_pCurPoint = (gui.CStaticBox*)GetComponent("stbCurPoint")
    m_pQuest = (gui.CStaticBox*)GetComponent("stbQuest")
    m_pQuestTitle = (gui.CStaticBox*)GetComponent("stbQuestTitle")
    m_pQuestAim_1 = (gui.CStaticBox*)GetComponent("stbQuestAim_1")
    m_pQuestAim_2 = (gui.CStaticBox*)GetComponent("stbQuestAim_2")
    m_pQuestAim_3 = (gui.CStaticBox*)GetComponent("stbQuestAim_3")
    m_pQuestAim_4 = (gui.CStaticBox*)GetComponent("stbQuestAim_4")

    m_pDialogName.CreateFontStd(DEFAULT_FONT, 110, DEFAULT_FONT_ATTR)
    m_pDialogName.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_TITLE"))
    m_pInfo.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_INFO"))
    m_pPoint.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_POINT"))
    m_pCurPoint.SetText(L"0%")
    m_pQuest.SetText(GetDisplayStringManager().GetString("DST_TMQ_STATUS_QUEST"))

    # 스테이지 정보
    m_pStageButton = (gui.CButton*)GetComponent( "btnStageInfo" )
    m_pStageButton.SetToolTip(GetDisplayStringManager().GetString("DST_TMQ_STATUS_STATUS_INFO"))
    m_slotStageButton = m_pStageButton.SigClicked().Connect(self, CTMQStatusGui.OnClicked_InfoButton)

    # 최소화 버튼
    m_pMinimizeButton = (gui.CButton*)GetComponent( "btnMinimize" )
    m_slotMinimizeButton = m_pMinimizeButton.SigClicked().Connect(self, CTMQStatusGui.OnClicked_MinimizeButton)

    # 시나리오 버튼
    m_pSenarioButton = (gui.CButton*)GetComponent( "btnSenario" )
    m_pSenarioButton.SetToolTip(GetDisplayStringManager().GetString("DST_TMQ_STATUS_SENARIO"))
    m_slotSenarioButton = m_pSenarioButton.SigClicked().Connect(self, CTMQStatusGui.OnClicked_SenarioButton)

    # 다음 퀘스트 버튼
    m_pNextButton = (gui.CButton*)GetComponent( "btnNextQuest" )
    m_slotNextButton = m_pNextButton.SigClicked().Connect(self, CTMQStatusGui.OnClicked_NextButton)

    # 시나리오 버튼 업데이트 알림
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "TMQStatus.srf", "srfButtonEffect" )
    m_SenarioButtonFlicker.SetSurface( surface )
    m_SenarioButtonFlicker.SetTime( 1000.0, 0.5 )
    m_SenarioButtonFlicker.SetAlpha( 0, 255 )

    # 스테이지 버튼 업데이트 알림
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "TMQStatus.srf", "srfButtonEffect" )
    m_StageButtonFlicker.SetSurface( surface )
    m_StageButtonFlicker.SetTime( 1000.0, 0.5 )
    m_StageButtonFlicker.SetAlpha( 0, 255 )

    # TMQ 포인트 게이지
    m_pTMQGauge = (gui.CProgressBar*)GetComponent( "TMQGauge" )
    m_pTMQGauge.SetToolTip(GetDisplayStringManager().GetString("DST_TMQ_STATUS_EXPLAIN_POINT"))

    # TMQ 포인트 배경
    m_srfGaugeBack.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "TMQStatus.srf", "srfGaugeBack" ))
    m_srfGaugeBack.SetPositionfromParent(8, 116)

    # 쿠폰 슬롯
    m_CouponSlot.Create(m_pThis, SDIALOG_TMQ_STATUS, REGULAR_SLOT_SIMPLE_ICON, SDS_COUNT)
    m_CouponSlot.SetIcon(dCOUPON_ICON_NAME, 0)
    m_CouponSlot.SetPosition_fromParent(122, 93)

    # 구분선
    m_srfTMQContourLine_1.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSideContourLine" ))
    m_srfTMQContourLine_2.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSideContourLine" ))
    m_srfTMQContourLine_3.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSideContourLine" ))

    m_srfTMQContourLine_1.SetPositionfromParent(0, 30)
    m_srfTMQContourLine_2.SetPositionfromParent(0, 72)
    m_srfTMQContourLine_3.SetPositionfromParent(0, 135)

    # 쿠폰 슬롯 배경
    m_srfCouponSlot.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface( "TMQStatus.srf", "srfCouponSlot" ))
    m_srfCouponSlot.SetPositionfromParent(120, 91)

    m_pTMQQuestContainer = NTL_NEW CLittleQuestContainer
    if not m_pTMQQuestContainer.Create(eQUEST_SORT_TYPE_TIMEMACHINE, m_pQuestTitle, m_pQuestAim_1, m_pQuestAim_2, m_pQuestAim_3, m_pQuestAim_4):
        NTL_RETURN(False)

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotMove = m_pThis.SigMove().Connect( self, CTMQStatusGui.OnMove )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CTMQStatusGui.OnMouseMove )
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect( self, CTMQStatusGui.OnMouseLeave )
    m_slotPaint = m_pThis.SigPaint().Connect( self, CTMQStatusGui.OnPaint )
    m_slotPostPaint = m_pStageButton.SigPaint().Connect( self, CTMQStatusGui.OnPostPaint )

    Show(False)

    LinkMsg(g_EventCharReady)
    LinkMsg(g_EventTMQNotify)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTMQStatusGui::Destroy")

    CheckInfoWindow()
    GetNtlGuiManager().RemoveUpdateFunc( self )

    if m_pTMQQuestContainer:
        m_pTMQQuestContainer.Destroy()
        NTL_DELETE(m_pTMQQuestContainer)

    m_CouponSlot.Destroy()

    UnLinkMsg(g_EventCharReady)
    UnLinkMsg(g_EventTMQNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def CreateInstance(self) -> "VOID":
    if m_pInstance:
        return

    m_pInstance = NTL_NEW CTMQStatusGui("TMQStatusGui")
    if not m_pInstance.Create():
        NTL_DELETE(m_pInstance)

    CNtlPLGuiManager.GetInstance().AddGui(m_pInstance)
    GetSideDialogManager().RegistDialog( SDIALOG_TMQ_STATUS, m_pInstance, CTMQStatusGui.SwitchDialog )

def DestroyInstance(self) -> "VOID":
    if not m_pInstance:
        return

    GetSideDialogManager().UnRegistDialog(SDIALOG_TMQ_STATUS)
    GetNtlGuiManager().RemoveGui(m_pInstance)
    m_pInstance.Destroy()
    NTL_DELETE(m_pInstance)

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_SenarioButtonFlicker.Update(fElapsed)
    m_StageButtonFlicker.Update(fElapsed)

def SetTMQPoint(self, iPoint) -> "VOID":
    iCurPoint = iPoint % DBO_TIMEQUEST_COUNPON_CHANGE_POINT

    # m_pCurPoint (with a maximum value of 100) and m_pTMQGauge (with a maximum value of 1000) as a percentage
    m_pCurPoint.Format(L"%i%%", iCurPoint/10)
    m_pTMQGauge.SetPos(iCurPoint)

def ShowBonusTime(self, fBonusTime) -> "VOID":
    pass  # TODO(snake): port the rest of this

def CheckInfoWindow(self) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_TMQBOARD:
        GetInfoWndManager().ShowInfoWindow(False)

def OnClicked_MinimizeButton(self, pComponent) -> "VOID":
    CDboEventGenerator.SideDialogEvent(SDIALOG_MESSAGE_MINIMIZE, SDIALOG_TMQ_STATUS, DIALOG_SIDEDIALOG_CONTROLLER)

def OnClicked_SenarioButton(self, pComponent) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pTMQ = pAvatar.GetTMQ()
    pTIMEQUEST_TBLDAT = pTMQ.GetTMQTable()
    if not pTIMEQUEST_TBLDAT:
        DBO_FAIL("Not exist TMQ table")
        return

    uiFirstNum = pTIMEQUEST_TBLDAT.tblidx

    m_SenarioButtonFlicker.EndProc()

    # In the scenario, the value of the second value is 0
    CDboEventGenerator.QuestMessage(uiFirstNum, 0)

def OnClicked_InfoButton(self, pComponent) -> "VOID":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    pTMQ = pAvatar.GetTMQ()
    pTIMEQUEST_TBLDAT = pTMQ.GetTMQTable()
    if not pTIMEQUEST_TBLDAT:
        DBO_FAIL("Not exist TMQ table")
        return

    uiFirstNum = pTIMEQUEST_TBLDAT.tblidx

    m_StageButtonFlicker.EndProc()

    CDboEventGenerator.QuestMessage(uiFirstNum, pTMQ.GetStageNum())

def OnClicked_NextButton(self, pComponent) -> "VOID":
    m_pTMQQuestContainer.NextQuest()

def OnMove(self, iOldX, iOldY) -> "VOID":
    rtRect: "CRectangle" = None
    rtScreen = m_pThis.GetScreenRect()

    rtRect = m_pSenarioButton.GetPosition()
    m_SenarioButtonFlicker.SetCenterPos(rtScreen.left + rtRect.left + rtRect.GetWidth()/2, rtScreen.top + rtRect.top + rtRect.GetHeight()/2)

    rtRect = m_pStageButton.GetPosition()
    m_StageButtonFlicker.SetCenterPos(rtScreen.left + rtRect.left + rtRect.GetWidth()/2, rtScreen.top + rtRect.top + rtRect.GetHeight()/2)

    m_srfGaugeBack.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_srfTMQContourLine_1.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfTMQContourLine_2.SetPositionbyParent(rtScreen.left, rtScreen.top)
    m_srfTMQContourLine_3.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_srfCouponSlot.SetPositionbyParent(rtScreen.left, rtScreen.top)

    m_CouponSlot.SetParentPosition(rtScreen.left, rtScreen.top)

    CheckInfoWindow()

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    if m_CouponSlot.PtInRect(nX, nY) and m_CouponSlot.IsOnlyUsableIcon():
        if GetInfoWndManager().GetInfoWndState() != CInfoWndManager.INFOWND_JUST_WTEXT:
            rtScreen = m_pThis.GetScreenRect()
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_JUST_WTEXT, rtScreen.left + m_CouponSlot.GetX_fromParent(), rtScreen.top + m_CouponSlot.GetY_fromParent(), GetDisplayStringManager().GetString("DST_TMQ_STATUS_EXPLAIN_COUPON"), SDIALOG_TMQ_STATUS)

        return

    GetInfoWndManager().ShowInfoWindow( False )

def OnMouseLeave(self, pComponent) -> "VOID":
    GetInfoWndManager().ShowInfoWindow( False )

def OnPaint(self) -> "VOID":
    m_srfCouponSlot.Render()

    m_srfGaugeBack.Render()

    m_srfTMQContourLine_1.Render()
    m_srfTMQContourLine_2.Render()
    m_srfTMQContourLine_3.Render()

    if m_CouponSlot.GetCount() > 0:
        m_CouponSlot.Paint()

def OnPostPaint(self) -> "VOID":
    m_SenarioButtonFlicker.Render()
    m_StageButtonFlicker.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TIME_MACHINE) == False:
            return -1

        pTMQWorldConcept = CNtlWorldConceptTMQ( GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_TIME_MACHINE) )
        if not pTMQWorldConcept:
            DBO_FAIL("Not exist TMQ world concept")
            return -1

        if pTMQWorldConcept.GetTMQState() < WORLD_STATE_TMQ_WAIT or pTMQWorldConcept.GetTMQState() >= WORLD_STATE_TMQ_END:
            return -1

        Show(True)
    else:
        Show(False)
        CheckInfoWindow()

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CTMQStatusGui::HandleEvents")

    if msg.Id == g_EventCharReady:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TIME_MACHINE) == False:
            NTL_RETURNVOID()


        if GetSideDialogManager().IsOpenDialog(SDIALOG_TMQ_STATUS) == False:
            pTMQ = GetNtlSLGlobal().GetSobAvatar().GetTMQ()
            if not pTMQ:
                DBO_FAIL("Not exist TMQ table")
                NTL_RETURNVOID()

            # Open TMQ related window in TMQ status
            GetSideDialogManager().OpenDialog(SDIALOG_TMQ_STATUS)
    elif msg.Id == g_EventTMQNotify:
        pEvent = SNtlEventTMQNotify( msg.pData )

        match pEvent.uiEventType:
            case TET_INFOMATION_NFY:
                if pEvent.uiValue == TIMEQUEST_INFORMATION_TYPE_SCENARIO:
                    OnClicked_SenarioButton(None)
                    m_SenarioButtonFlicker.StartProc(True)
                else:
                    OnClicked_InfoButton(None)
                    m_StageButtonFlicker.StartProc(True)
            break
            case TET_COUPON_COUNT:
                m_CouponSlot.SetCount(pEvent.uiValue)
            break
            case TET_TMQ_POINT:
                SetTMQPoint(pEvent.uiValue)
            break
            case TET_GAME_TIME:
                ShowBonusTime(pEvent.uiValue)
            break

    NTL_RETURNVOID()
