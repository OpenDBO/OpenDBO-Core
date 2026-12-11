# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestRewardGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestRewardGui.cpp` (408 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestRewardGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# gui
from GuiUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CQuestCommonGui( pName )
    m_pstbConversationTitle = None
    m_phbxConversation = None

    m_pbtnQuestReward = None
    m_pbtnRewardCancel = None

    m_bCanSelectReward = False

    m_nSelectIndex = -1

    m_bResult = False

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pQuestGui) -> "RwBool":
    NTL_FUNCTION( "CQuestListGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\QuestWnd.srf", "gui\\QuestReward.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pbtnClose = (gui.CButton*)GetComponent( "btnExit" )
    m_pstbQuestTitle = (gui.CStaticBox*)GetComponent( "stbQuestTitle" )
    m_pstbQuestGrade = (gui.CStaticBox*)GetComponent( "stbQuestGrade" )
    m_pstbQuestLevel = (gui.CStaticBox*)GetComponent("stbQuestLevel")

    m_pstbStandardRewardTitle = (gui.CStaticBox*)GetComponent( "stbBasicRewardText" )
    m_pstbSelectRewardTitle = (gui.CStaticBox*)GetComponent( "stbSelectRewardText" )

    m_pstbRewardGetExpText = (gui.CStaticBox*)GetComponent("stbRewardGetExpText")
    m_pstbRewardGetExpAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetExpAmountText")
    m_pstbRewardGetZennyText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyText")
    m_pstbRewardGetZennyAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyAmountText")
    m_pstbRewardSelectText = (gui.CStaticBox*)GetComponent("stbRewardSelectText")
    m_pstbRewardSelectAmountText = (gui.CStaticBox*)GetComponent("stbRewardSelectAmountText")

    m_pstbConversationTitle = (gui.CStaticBox*)GetComponent( "stbConvTitle" )
    m_phbxConversation = (gui.CHtmlBox*)GetComponent( "hbxConv" )

    m_pbtnQuestReward = (gui.CButton*)GetComponent( "btnReward" )
    m_pbtnRewardCancel = (gui.CButton*)GetComponent( "btnCancel" )

    m_slotMouseDown = m_pThis.SigMouseDown().Connect( self, CQuestRewardGui.OnMouseDown )
    m_slotMouseUp = m_pThis.SigMouseUp().Connect( self, CQuestRewardGui.OnMouseUp )
    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CQuestRewardGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CQuestRewardGui.OnMouseOut )
    m_slotPaint = m_pbtnClose.SigPaint().Connect( self, CQuestRewardGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CQuestRewardGui.OnMove )

    m_slotClickExitButton = m_pbtnClose.SigClicked().Connect( self, CQuestRewardGui.OnClickExitButton )
    m_slotClickRewardButton = m_pbtnQuestReward.SigClicked().Connect( self, CQuestRewardGui.OnClickRewardButton )
    m_slotClickCancelButton = m_pbtnRewardCancel.SigClicked().Connect( self, CQuestRewardGui.OnClickExitButton )
    m_slotWheelMoveConv = m_phbxConversation.SigMouseWheel().Connect( self, CQuestRewardGui.OnWheelMoveConv )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CQuestRewardGui.OnCaptureMouseDown )


    m_surSelectEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfSlotFocusEffect" ) )
    m_surSelectEffect.SetRectWH( 0, 0, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    m_phbxConversation.SetLineSpace( 7 )

    # 보상영역 설정.
    SetRewardRectHardcode()

    # 기본설정 세팅
    SetBasicUISetting()

    SelectIndex( -1 )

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

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )

        # peessi : 중복해서 Proposal이 날라오면 새로들어온 녀석을 Fail 응답처리.
        if m_pTCUnit:
            stEcho: "SNtlEventQuestDirect_Echo" = None
            stEcho.sProposal.bResult = False
            stEcho.sProposal.sTSKey = pData.sReward.sTSKey
            stEcho.eTDType = ETD_QuestReward
            stEcho.pTCUnit = pData.pTCUnit

            CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
            return

        SetQuestData( pData )

        if not IsShow() and not GetDialogManager().OpenDialog( DIALOG_QUESTREWARD, GetNtlSLGlobal().GetSobAvatar().GetSerialID() ):
            SendEchoEvent( False )
    elif msg.Id == g_EventDialog:
        pData = SDboEventDialog( msg.pData )

        if pData.iType == DIALOGEVENT_NPC_BYEBYE and pData.iDestDialog == DIALOG_QUESTREWARD:
            OnClickExitButton( None )
    elif msg.Id == g_EventUnregQuest_Nfy:
        pDeleteData = SNtlEventUnregQuest_Nfy( msg.pData )

        if pDeleteData.sTSKey.tID == m_TSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTREWARD )
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pData = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )

        if pData.tRmvTSId == m_TSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTREWARD )

def SetBasicUISetting(self, arg1) -> "VOID":
    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_REWARD_WINDOW_TITLE" ) )

    m_pbtnQuestReward.SetText( GetDisplayStringManager().GetString( "DST_QUEST_REWARD_BTN" ) )
    m_pbtnQuestReward.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnQuestReward.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnQuestReward.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnQuestReward.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnQuestReward.ApplyText()

    m_pbtnRewardCancel.SetText( GetDisplayStringManager().GetString( "DST_QUEST_CANCEL_BTN" ) )
    m_pbtnRewardCancel.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnRewardCancel.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnRewardCancel.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnRewardCancel.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnRewardCancel.ApplyText()

    m_pstbConversationTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_CONVERSATION" ) )

def SetQuestData(self, pData) -> "VOID":
    # 다시 보내주어야할 Data
    m_pTCUnit = pData.pTCUnit
    m_TSKey = pData.sReward.sTSKey

    # Text Info
    pRewardData = &pData.sReward

    # Title
    SetQuestTitle( pRewardData.uiQuestTitle, pRewardData.uiQuestSort, pRewardData.eGradeType )

    # Body
    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pRewardData.uiQuestContents ) )
    if pQuestText:
        m_phbxConversation.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
    else:
        m_phbxConversation.Clear()

    # Reward Info
    SelectIndex( -1 )

    for i in range(0, QUEST_MAX_REWARD_SLOT):
        SetRewardSlot( i, pRewardData.sSelectReward[i])
        SetRewardSlot( i + QUEST_MAX_REWARD_SLOT, pRewardData.sDefaultReward[i])

    m_pstbRewardGetExpAmountText.SetText(pRewardData.uiRewardExp)
    m_pstbRewardGetZennyAmountText.SetText(pRewardData.uiRewardZeni)

    if IsAvailableSelect(0):
        m_bCanSelectReward = True

        m_pstbRewardSelectText.Show()
        m_pstbRewardSelectAmountText.Show()
    else:
        m_bCanSelectReward = False

        m_pstbRewardSelectText.Show(False)
        m_pstbRewardSelectAmountText.Show(False)

def SendEchoEvent(self, bConfirm) -> "VOID":
    if m_pTCUnit:
        stEcho: "SNtlEventQuestDirect_Echo" = None
        stEcho.sReward.bResult = bConfirm
        stEcho.sReward.sTSKey = m_TSKey
        stEcho.sReward.nSelRwdIdx = m_nSelectIndex
        stEcho.eTDType = ETD_QuestReward
        stEcho.pTCUnit = m_pTCUnit

        CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
        InitQuestData()

def SelectIndex(self, nIdx) -> "VOID":
    if not IsAvailableSelect( nIdx ):
        m_pstbRewardSelectAmountText.SetText(L"0 / 1")
        m_surSelectEffect.Show( False )
        m_nSelectIndex = -1
        return

    rtScreen = m_pThis.GetScreenRect()

    m_nSelectIndex = nIdx
    m_surSelectEffect.SetPosition( m_rtReward[nIdx].left + rtScreen.left, m_rtReward[nIdx].top + rtScreen.top )
    m_surSelectEffect.Show( True )

    m_pstbRewardSelectAmountText.SetText(L"1 / 1")

# CallBack Message
def OnMouseDown(self, key) -> "VOID":
    nClickIdx = GetRewardSlotIdx( key.m_fX, key.m_fY )

    if key.m_nID == UD_LEFT_BUTTON:
        if IsAvailableSelect( nClickIdx ):
            m_nLClickIdx = nClickIdx

    m_pThis.CaptureMouse()

def OnMouseUp(self, key) -> "VOID":
    nClickIdx = GetRewardSlotIdx( key.m_fX, key.m_fY )

    m_pThis.ReleaseMouse()

    if nClickIdx < 0 or not IsShow():
        m_nLClickIdx = -1
        return

    if key.m_nID == UD_LEFT_BUTTON:
        if m_nLClickIdx == nClickIdx:
            SelectIndex( nClickIdx )

        m_nLClickIdx = -1

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    CQuestCommonGui.OnMouseMove( nKey, nXPos, nYPos )

def OnMouseOut(self, pComponent) -> "VOID":
    CQuestCommonGui.OnMouseOut( pComponent )

def OnPaint(self, arg1) -> "VOID":
    CQuestCommonGui.OnPaint()

    if m_nSelectIndex >= 0:
        m_surSelectEffect.Render()

def OnMove(self, nX, nY) -> "VOID":
    CQuestCommonGui.OnMove( nX, nY )

    rtScreen = m_pThis.GetScreenRect()

    if m_nSelectIndex >= 0:
        m_surSelectEffect.SetPosition( m_rtReward[m_nSelectIndex].left + rtScreen.left, m_rtReward[m_nSelectIndex].top + rtScreen.top )

def OnClickExitButton(self, pComponent) -> "VOID":
    m_bResult = False
    GetDialogManager().CloseDialog( DIALOG_QUESTREWARD )

def OnClickRewardButton(self, pComponent) -> "VOID":
    if m_bCanSelectReward and m_nSelectIndex < 0:
        GetAlarmManager().AlarmMessage( "DST_MUST_SELECT_REWARD" )
        return

    m_bResult = True
    GetDialogManager().CloseDialog( DIALOG_QUESTREWARD )


def OnWheelMoveConv(self, nFlag, sDelta, pos) -> "VOID":
    pScrollBar = m_phbxConversation.GetScrollBar()

    nValue = pScrollBar.GetValue()
    nMaxValue = pScrollBar.GetMaxValue()
    nDelta = nValue - ( sDelta * 18 ) / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    pScrollBar.SetValue( nDelta )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_QUESTREWARD, key.m_fX, key.m_fY )
