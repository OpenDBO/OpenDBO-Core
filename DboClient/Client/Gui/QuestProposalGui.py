# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestProposalGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestProposalGui.cpp` (340 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestProposalGui import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# gui
from GuiUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CQuestCommonGui( pName )
    m_pstbConversationTitle = None
    m_phbxConversation = None

    m_pstbAimTitle = None
    m_phbxAim = None

    m_pbtnQuestConfirm = None
    m_pbtnQuestReject = None

    m_bResult = False

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pQuestGui) -> "RwBool":
    NTL_FUNCTION( "CQuestListGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\QuestWnd.srf", "gui\\QuestProposal.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pbtnClose = (gui.CButton*)GetComponent( "btnExit" )
    m_pstbStandardRewardTitle = (gui.CStaticBox*)GetComponent( "stbBasicRewardText" )
    m_pstbSelectRewardTitle = (gui.CStaticBox*)GetComponent( "stbSelectRewardText" )

    m_pstbRewardGetExpText = (gui.CStaticBox*)GetComponent("stbRewardGetExpText")
    m_pstbRewardGetExpAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetExpAmountText")
    m_pstbRewardGetZennyText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyText")
    m_pstbRewardGetZennyAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyAmountText")
    m_pstbRewardSelectText = (gui.CStaticBox*)GetComponent("stbRewardSelectText")
    m_pstbRewardSelectAmountText = (gui.CStaticBox*)GetComponent("stbRewardSelectAmountText")

    m_pstbQuestTitle = (gui.CStaticBox*)GetComponent( "stbQuestTitle" )
    m_pstbQuestGrade = (gui.CStaticBox*)GetComponent( "stbQuestGrade" )
    m_pstbQuestLevel = (gui.CStaticBox*)GetComponent("stbQuestLevel")

    m_pstbConversationTitle = (gui.CStaticBox*)GetComponent( "stbConvTitle" )
    m_phbxConversation = (gui.CHtmlBox*)GetComponent( "hbxConv" )
    m_pstbAimTitle = (gui.CStaticBox*)GetComponent( "stbAimTitle" )
    m_phbxAim = (gui.CHtmlBox*)GetComponent( "hbxAim" )

    m_pbtnQuestConfirm = (gui.CButton*)GetComponent( "btnConfirm" )
    m_pbtnQuestReject = (gui.CButton*)GetComponent( "btnReject" )

    m_pBtnHelp = (gui.CButton*)GetComponent( "btnHelp" )

    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect( self, CQuestProposalGui.OnClickedBtnHelp )
    m_slotClickExitButton = m_pbtnClose.SigClicked().Connect( self, CQuestProposalGui.OnClickRejectButton )
    m_slotClickConfirmButton = m_pbtnQuestConfirm.SigClicked().Connect( self, CQuestProposalGui.OnClickCinfirmButton )
    m_slotClickRejectButton = m_pbtnQuestReject.SigClicked().Connect( self, CQuestProposalGui.OnClickRejectButton )

    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CQuestProposalGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CQuestProposalGui.OnMouseOut )
    m_slotPaint = m_pbtnClose.SigPaint().Connect( self, CQuestProposalGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CQuestProposalGui.OnMove )
    m_slotWheelMoveConv = m_phbxConversation.SigMouseWheel().Connect( self, CQuestProposalGui.OnWheelMoveConv )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CQuestProposalGui.OnCaptureMouseDown )

    m_phbxConversation.SetLineSpace( 7 )
    m_phbxAim.SetLineSpace( 7 )

    # 보상영역 설정.
    SetRewardRectHardcode()

    # 기본설정 세팅
    SetBasicUISetting()

    Show( False )

    m_pQuestGui = pQuestGui

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    DeleteAllRewardSlot()

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show( bOpen )

    if bOpen:
        m_bResult = False
    else:
        SendEchoEvent( m_bResult )

    return 1

def SendEchoEvent(self, bConfirm) -> "VOID":
    if m_pTCUnit:
        stEcho: "SNtlEventQuestDirect_Echo" = None
        stEcho.sProposal.bResult = bConfirm
        stEcho.sProposal.sTSKey = m_TSKey
        stEcho.eTDType = ETD_QuestProposal
        stEcho.pTCUnit = m_pTCUnit

        CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
        InitQuestData()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )

        # peessi : 중복해서 Proposal이 날라오면 새로들어온 녀석을 Fail 응답처리.
        if m_pTCUnit:
            stEcho: "SNtlEventQuestDirect_Echo" = None
            stEcho.sProposal.bResult = False
            stEcho.sProposal.sTSKey = pData.sProposal.sTSKey
            stEcho.eTDType = ETD_QuestProposal
            stEcho.pTCUnit = pData.pTCUnit

            CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
            return

        SetQuestData( pData )

        if not pData.sProposal.bDisplaySummary:
            if not IsShow() and not GetDialogManager().OpenDialog( DIALOG_QUESTPROPOSAL, GetNtlSLGlobal().GetSobAvatar().GetSerialID() ):
                SendEchoEvent( False )
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )

        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_QUESTPROPOSAL:
            OnClickRejectButton( None )
    elif msg.Id == g_EventUnregQuest_Nfy:
        pDeleteData = SNtlEventUnregQuest_Nfy( msg.pData )

        if pDeleteData.sTSKey.tID == m_TSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTPROPOSAL )
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pData = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )

        if pData.tRmvTSId == m_TSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTPROPOSAL )

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_PROPOSAL_WINDOW_TITLE" ) )

    m_pstbConversationTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_CONVERSATION" ) )
    m_pstbAimTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_AIM" ) )

    m_pbtnQuestConfirm.SetText( GetDisplayStringManager().GetString( "DST_QUEST_ACCEPT_BTN" ) )
    m_pbtnQuestConfirm.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnQuestConfirm.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnQuestConfirm.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnQuestConfirm.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnQuestConfirm.ApplyText()

    m_pbtnQuestReject.SetText( GetDisplayStringManager().GetString( "DST_QUEST_REJECT_BTN" ) )
    m_pbtnQuestReject.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnQuestReject.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnQuestReject.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnQuestReject.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFY, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnQuestReject.ApplyText()

def SetQuestData(self, pData) -> "VOID":
    # 다시 보내주어야할 Data
    m_pTCUnit = pData.pTCUnit
    m_TSKey = pData.sProposal.sTSKey

    pProposalData = &pData.sProposal

    # 제목
    SetQuestTitle( pProposalData.uiQuestTitle, pProposalData.uiQuestSort, pProposalData.eGradeType )

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText: "sQUEST_TEXT_DATA_TBLDAT" = None

    # 내용
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pProposalData.uiQuestContents ) )
    if pQuestText:
        m_phbxConversation.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
    else:
        m_phbxConversation.Clear()

    # 목표
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pProposalData.uiQuestGoal ) )
    if pQuestText:
        m_phbxAim.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
    else:
        m_phbxAim.Clear()

    # 보상정보
    for i in range(0, QUEST_MAX_REWARD_SLOT):
        SetRewardSlot( i, pProposalData.sSelectReward[i])
        SetRewardSlot( i + QUEST_MAX_REWARD_SLOT, pProposalData.sDefaultReward[i])

    m_pstbRewardGetExpAmountText.SetText(pProposalData.uiRewardExp)
    m_pstbRewardGetZennyAmountText.SetText(pProposalData.uiRewardZeni)

    if IsAvailableSelect(0):
        m_pstbRewardSelectText.Show()
        m_pstbRewardSelectAmountText.Show()
    else:
        m_pstbRewardSelectText.Show(False)
        m_pstbRewardSelectAmountText.Show(False)

# CallBack Message

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    CQuestCommonGui.OnMouseMove( nKey, nXPos, nYPos )

def OnMouseOut(self, pComponent) -> "VOID":
    CQuestCommonGui.OnMouseOut( pComponent )

def OnPaint(self, arg1) -> "VOID":
    CQuestCommonGui.OnPaint()

def OnMove(self, nX, nY) -> "VOID":
    CQuestCommonGui.OnMove( nX, nY )

def OnClickCinfirmButton(self, pComponent) -> "VOID":
    m_bResult = True
    GetDialogManager().CloseDialog( DIALOG_QUESTPROPOSAL )

def OnClickRejectButton(self, pComponent) -> "VOID":
    m_bResult = False
    GetDialogManager().CloseDialog( DIALOG_QUESTPROPOSAL )

def OnWheelMoveConv(self, nFlag, sDelta, pos) -> "VOID":
    pScrollBar = m_phbxConversation.GetScrollBar()

    nValue = pScrollBar.GetValue()
    nMaxValue = pScrollBar.GetMaxValue()
    nDelta = nValue - ( sDelta * 18 )/ GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    pScrollBar.SetValue( nDelta )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_QUESTPROPOSAL, key.m_fX, key.m_fY )

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_QUESTPROPOSAL )
