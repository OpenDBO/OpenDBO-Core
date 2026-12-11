# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestProgressGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestProgressGui.cpp` (731 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestProgressGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# Gui
from GuiUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

QUEST_PROGRESS_INFO_WIDTH = 223
QUEST_PROGRESS_TIME_WIDTH = 80
QUEST_PROGRESS_GOALINFO_LIMITWIDTH_TIME = ( QUEST_PROGRESS_INFO_WIDTH - QUEST_PROGRESS_TIME_WIDTH )

QUEST_PROGRESS_AIM_HTML_X = 18
QUEST_PROGRESS_AIM_HTML_Y = 116
QUEST_PROGRESS_AIM_HTML_WIDTH = 231
QUEST_PROGRESS_AIM_HTML_HEIGHT = 147
QUEST_PROGRESS_AIM_HTML_Y_WITH_TARGETINFO = 161
QUEST_PROGRESS_AIM_HTML_HEIGHT_WITH_TARGETINFO = 102

g_GiveUp = 0

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CQuestCommonGui( pName )
    m_ppnlConversationBack = None
    m_phbxConversation = None

    m_pstbAimTargetTitle = None
    m_pstbAimTargetValue = None
    m_pstbAimTitle = None

    m_ppnlAimBack = None
    m_phbxAim = None

    m_pstbProgressTitle = None
    m_pstbTime = None
    m_pstbTimeTitle = None
    m_ppnlTimeBack = None
    m_ppnlProgressBack = None

    for i in range(0, QUEST_MAX_GOAL_COUNT):
        m_pstbProgressInfo[i] = None
        m_pstbProgressResult[i] = None

    m_pbtnQuestGiveUp = None
    m_ptbtTab = None

    m_bShowTimeUI = False

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pQuestGui) -> "RwBool":
    NTL_FUNCTION( "CQuestProgressGui::Create" )

    if not CNtlPLGui.Create( "", "gui\\QuestWnd.srf", "gui\\QuestProgress.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pbtnClose = (gui.CButton*)GetComponent( "btnExit" )
    m_pstbQuestTitle = (gui.CStaticBox*)GetComponent( "stbQuestTitle" )
    m_pstbQuestGrade = (gui.CStaticBox*)GetComponent( "stbQuestGrade" )
    m_pstbQuestLevel = (gui.CStaticBox*)GetComponent("stbQuestLevel")

    m_pstbRewardGetExpText = (gui.CStaticBox*)GetComponent("stbRewardGetExpText")
    m_pstbRewardGetExpAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetExpAmountText")
    m_pstbRewardGetZennyText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyText")
    m_pstbRewardGetZennyAmountText = (gui.CStaticBox*)GetComponent("stbRewardGetZennyAmountText")
    m_pstbRewardSelectText = (gui.CStaticBox*)GetComponent("stbRewardSelectText")
    m_pstbRewardSelectAmountText = (gui.CStaticBox*)GetComponent("stbRewardSelectAmountText")

    m_ppnlConversationBack = (gui.CPanel*)GetComponent( "pnlConvBack" )
    m_phbxConversation = (gui.CHtmlBox*)GetComponent( "hbxConv" )

    m_pstbAimTargetTitle = (gui.CStaticBox*)GetComponent( "stbTargetInfoTitle" )
    m_pstbAimTargetValue = (gui.CStaticBox*)GetComponent( "stbTargetInfoValue" )
    m_pstbAimTitle = (gui.CStaticBox*)GetComponent( "stbAimTitle" )

    m_phbxAim = (gui.CHtmlBox*)GetComponent( "hbxAim" )
    m_ppnlAimBack = (gui.CPanel*)GetComponent( "pnlAimBack" )
    m_pstbProgressTitle = (gui.CStaticBox*)GetComponent( "stbInfoTitle" )
    m_pstbTime = (gui.CStaticBox*)GetComponent( "stbLimitTime" )
    m_pstbTimeTitle = (gui.CStaticBox*)GetComponent( "stbLimitTimeTitle" )
    m_ppnlTimeBack = (gui.CPanel*)GetComponent( "pnlTimeBack" )

    m_ppnlProgressBack = (gui.CPanel*)GetComponent( "pnlInfoBack" )

    buf = [None] * GUI_TEXT_BUFFER_SIZE  # was RwChar[GUI_TEXT_BUFFER_SIZE]
    for i in range(0, QUEST_MAX_GOAL_COUNT):
        sprintf_s( buf, GUI_TEXT_BUFFER_SIZE, "stbGoalInfo%d", i + 1 )
        m_pstbProgressInfo[i] = (gui.CStaticBox*)GetComponent( buf )
        sprintf_s( buf, GUI_TEXT_BUFFER_SIZE, "stbGoalResult%d", i + 1 )
        m_pstbProgressResult[i] = (gui.CStaticBox*)GetComponent( buf )

    m_pstbStandardRewardTitle = (gui.CStaticBox*)GetComponent( "stbBasicRewardText" )
    m_pstbSelectRewardTitle = (gui.CStaticBox*)GetComponent( "stbSelectRewardText" )

    m_pbtnQuestClose = (gui.CButton*)GetComponent( "btnCancel" )
    m_pbtnQuestGiveUp = (gui.CButton*)GetComponent( "btnGiveUp" )
    m_ptbtTab = (gui.CTabButton*)GetComponent( "tabQuest" )

    m_pBtnHelp = (gui.CButton*)GetComponent("btnHelp")

    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect( self, CQuestProgressGui.OnClickedBtnHelp )
    m_slotClickExitButton = m_pbtnClose.SigClicked().Connect( self, CQuestProgressGui.OnClickExitButton )
    m_slotClickCloseButton = m_pbtnQuestClose.SigClicked().Connect( self, CQuestProgressGui.OnClickExitButton )
    m_slotClickGiveUpButton = m_pbtnQuestGiveUp.SigClicked().Connect( self, CQuestProgressGui.OnClickGiveUpButton )
    m_slotSelectChangeTabButton = m_ptbtTab.SigSelectChanged().Connect( self, CQuestProgressGui.OnSelectChangeTabButton )
    m_slotWheelMoveConv = m_phbxConversation.SigMouseWheel().Connect( self, CQuestProgressGui.OnWheelMoveConv )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CQuestProgressGui.OnCaptureMouseDown )

    m_slotMouseMove = m_pThis.SigMouseMove().Connect( self, CQuestProgressGui.OnMouseMove )
    m_slotMouseOut = m_pThis.SigMouseLeave().Connect( self, CQuestProgressGui.OnMouseOut )
    m_slotPaint = m_pbtnClose.SigPaint().Connect( self, CQuestProgressGui.OnPaint )
    m_slotMove = m_pThis.SigMove().Connect( self, CQuestProgressGui.OnMove )

    m_phbxConversation.SetLineSpace( 7 )
    m_phbxAim.SetLineSpace( 7 )

    # 보상영역 설정.
    SetRewardRectHardcode()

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
        pass  # TODO(snake): port the rest of this

    else:
        pass  # TODO(snake): port the rest of this


    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventShowQuestWindow_Nfy:
        pData = SNtlEventShowQuestWindow_Nfy( msg.pData )
        m_TSKey = pData.sTSKey

        SetSenderRecieverData( pData.uiEventType, pData.uiEventID, pData.bIsEventStarter )
        SetQuestData( pData )
        UpdateUIData( pData.eEvtInfoType, pData.uEvtInfoData, pData.uiTimeLimit )

        if pData.uiTimeLimit != 0xFFFFFFFF:
            m_bShowTimeUI = True
        else:
            m_bShowTimeUI = False

        CalcResultWidth()

        m_ptbtTab.SelectTab( AIM_TAB )
        SelectTabPage( AIM_TAB )

        GetDialogManager().OpenDialog( DIALOG_QUESTPROGRESS )
    elif msg.Id == g_EventUpdateQuestProgressInfo_Nfy:
        pData = SNtlEventUpdateQuestProgressInfo_Nfy( msg.pData )

        if IsShow() and pData.sTSKey.tID == m_TSKey.tID:
            UpdateUIData( pData.eEvtInfoType, pData.uEvtInfoData, pData.uiTimeLimit )
            CalcResultWidth()
    elif msg.Id == g_EventUpdateQuestState_Nfy:
        pData = SNtlEventUpdateQuestState_Nfy( msg.pData )

        if IsShow() and pData.sTSKey.tID == m_TSKey.tID:
            SetSenderRecieverData( pData.uiEventType, pData.uiEventID, pData.bIsEventStarter )

    elif msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )

        if pData.eTDType == ETD_QuestReward:
            if pData.sReward.sTSKey.tID == m_TSKey.tID:
                GetDialogManager().CloseDialog( DIALOG_QUESTPROGRESS )
    elif msg.Id == g_EventUnregQuest_Nfy:
        pDeleteData = SNtlEventUnregQuest_Nfy( msg.pData )

        if pDeleteData.sTSKey.tID == m_TSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTPROGRESS )
    elif msg.Id == g_EventRegQuest_Nfy:
        # 창이 열려있는 상태에서 같은 아이디면 창을 닫고 다시 띄운다.
        if not IsShow():
            return

        pData = SNtlEventRegQuest_Nfy( msg.pData )

        if m_TSKey.tID == pData.sTSKey.tID:
            GetDialogManager().CloseDialog( DIALOG_QUESTPROGRESS )

        CNtlSLEventGenerator.ShowQuestWindow( pData.sTSKey )

def SetBasicUISetting(self, arg1) -> "VOID":
    m_ptbtTab.SelectTab( CONV_TAB )
    SelectTabPage( CONV_TAB )

    # UI 세팅
    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_PROGRESS_WINDOW_TITLE" ) )
    m_pstbTimeTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_LIMIT_TIME" ) )
    m_pstbProgressTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_PROGRESS_INFO" ) )
    m_pstbAimTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_AIM" ) )

    m_pbtnQuestGiveUp.SetText( GetDisplayStringManager().GetString( "DST_QUEST_GIVEUP_BTN" ) )
    m_pbtnQuestGiveUp.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnQuestGiveUp.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnQuestGiveUp.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnQuestGiveUp.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnQuestGiveUp.ApplyText()

    m_pbtnQuestClose.SetText( GetDisplayStringManager().GetString( "DST_QUEST_CLOSE_BTN" ) )
    m_pbtnQuestClose.SetTextDownColor( NTL_BUTTON_DOWN_COLOR )
    m_pbtnQuestClose.SetTextFocusColor( NTL_BUTTON_FOCUS_COLOR )
    m_pbtnQuestClose.SetTextUpColor( NTL_BUTTON_UP_COLOR )
    m_pbtnQuestClose.SetTextDownCoordDiff( NTL_BUTTON_CLICK_DIFFX, NTL_BUTTON_CLICK_DIFFY )
    m_pbtnQuestClose.ApplyText()

    m_ptbtTab.AddTab( str( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_CONVERSATION" ) ) )
    m_ptbtTab.AddTab( str( GetDisplayStringManager().GetString( "DST_QUEST_TEXT_AIM" ) ) )
    m_ptbtTab.SelectTab( 0 )

def SetQuestData(self, pData) -> "VOID":
    # 제목
    SetQuestTitle( pData.uiQuestTitle, pData.uiQuestSort, pData.eGradeType )

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText: "sQUEST_TEXT_DATA_TBLDAT" = None

    # 내용
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiQuestContents ) )
    if pQuestText:
        m_phbxConversation.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
    else:
        m_phbxConversation.Clear()

    # 목표
    pQuestText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pData.uiQuestGoal ) )
    if pQuestText:
        m_phbxAim.SetHtmlFromMemory( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )
    else:
        m_phbxAim.Clear()

    ClearProgressInfo()

    for i in range(0, QUEST_MAX_REWARD_SLOT):
        SetRewardSlot( i, pData.sSelectReward[i])
        SetRewardSlot( i + QUEST_MAX_REWARD_SLOT, pData.sDefaultReward[i])

    m_pstbRewardGetExpAmountText.SetText(pData.uiRewardExp)
    m_pstbRewardGetZennyAmountText.SetText(pData.uiRewardZeni)

    # TMQ Quest는 포기할 수 없음
    if Logic_IsNormalQuest( pData.sTSKey.tID ):
        m_pbtnQuestGiveUp.Show( True )
    else:
        m_pbtnQuestGiveUp.Show( False )

    if IsAvailableSelect(0):
        m_pstbRewardSelectText.Show()
        m_pstbRewardSelectAmountText.Show()
    else:
        m_pstbRewardSelectText.Show(False)
        m_pstbRewardSelectAmountText.Show(False)

def UpdateUIData(self, eEvtInfoType, puEvtInfoData, uiTimeLimit) -> "VOID":
    ClearProgressInfo()

    if eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
        pMobTable = API_GetTableContainer().GetMobTable()
        pMobText = API_GetTableContainer().GetTextAllTable().GetMobTbl()

        for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL):
            nTblIdx = pMobTable.FindTblidxByGroup( puEvtInfoData.sMobKillCnt[i].uiMobIdx )
            pMobData = sMOB_TBLDAT( pMobTable.FindData( nTblIdx ) )
            if not pMobData:
                continue

            UpdateResultItem( pMobText.GetText( pMobData.Name ).c_str(), puEvtInfoData.sMobKillCnt[i].nCurMobCnt, puEvtInfoData.sMobKillCnt[i].nMobCnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( puEvtInfoData.sMobKillItemCnt[i].uiMobLIIdx ) )

            if not pItemData:
                continue

            UpdateResultItem( pQuestItemText.GetText( pItemData.ItemName ).c_str(), puEvtInfoData.sMobKillItemCnt[i].nCurMobLICnt, puEvtInfoData.sMobKillItemCnt[i].nMobLICnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for i in range(0, uSTOC_EVT_DATA.MAX_DELIVERY_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( puEvtInfoData.sDeliveryItemCnt[i].uiItemIdx ) )

            if not pItemData:
                continue

            UpdateResultItem( pQuestItemText.GetText( pItemData.ItemName ).c_str(), puEvtInfoData.sDeliveryItemCnt[i].nCurItemCnt, puEvtInfoData.sDeliveryItemCnt[i].nItemCnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for i in range(0, uSTOC_EVT_DATA.MAX_OBJECT_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( puEvtInfoData.sObjectItemCnt[i].uiItemIdx ) )

            if not pItemData:
                continue

            UpdateResultItem( pQuestItemText.GetText( pItemData.ItemName ).c_str(), puEvtInfoData.sObjectItemCnt[i].nCurItemCnt, puEvtInfoData.sObjectItemCnt[i].nItemCnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for i in range(0, uSTOC_EVT_DATA.MAX_PUBLIC_MOB_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( puEvtInfoData.sPublicMobItemCnt[i].uiItemIdx ) )

            if not pItemData:
                continue

            UpdateResultItem( pQuestItemText.GetText( pItemData.ItemName ).c_str(), puEvtInfoData.sPublicMobItemCnt[i].nCurItemCnt, puEvtInfoData.sPublicMobItemCnt[i].nItemCnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
        pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

        for i in range(0, uSTOC_EVT_DATA.MAX_CUSTOM_EVT_CNT):
            pQuestTextData = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( puEvtInfoData.sCustomEvtCnt[i].uiQTextTblIdx ) )

            if not pQuestTextData:
                continue

            strQuestText = gui.GetHtmlFromMemoryString( pQuestTextData.wstrText.c_str(), pQuestTextData.wstrText.size() )
            UpdateResultItem( strQuestText.c_str(), puEvtInfoData.sCustomEvtCnt[i].nCurCnt, puEvtInfoData.sCustomEvtCnt[i].nMaxCnt, i )
    elif eEvtInfoType == eSTOC_EVT_DATA_TYPE_VISIT:
        pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()

        for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
            pQuestTextData = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( puEvtInfoData.sVisitEvt[i].uiIndicatorQText ) )

            if not pQuestTextData:
                continue

            wstrText = gui.GetHtmlFromMemoryString( pQuestTextData.wstrText.c_str(), pQuestTextData.wstrText.size() )
            UpdateResultItem( wstrText.c_str(), puEvtInfoData.sVisitEvt[i].bCompleted, i )

    # 시간.
    if uiTimeLimit != 0xffffffff:
        uiTime: "RwUInt32" = None
        uiMinute: "RwUInt32" = None
        uiSecond: "RwUInt32" = None

        if uiTimeLimit <= 0:
            uiMinute = 0
            uiSecond = 0
        else:
            uiTime = uiTimeLimit / 1000
            uiMinute = uiTime / 60
            uiSecond = uiTime % 60

        m_pstbTime.Format( "%02d : %02d", uiMinute, uiSecond )
    else:
        m_pstbTime.Clear()

def SetSenderRecieverData(self, uiEventType, uiEventID, bStarter) -> "VOID":
    rectAim: "CRectangle" = None
    if uiEventType == eEVENT_GEN_TYPE_CLICK_NPC:
        m_pstbAimTargetTitle.Show( True )
        rectAim.SetRectWH( QUEST_PROGRESS_AIM_HTML_X, QUEST_PROGRESS_AIM_HTML_Y_WITH_TARGETINFO, QUEST_PROGRESS_AIM_HTML_WIDTH, QUEST_PROGRESS_AIM_HTML_HEIGHT_WITH_TARGETINFO )

        if bStarter:
            m_pstbAimTargetTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_SENDER" ) )
        else:
            m_pstbAimTargetTitle.SetText( GetDisplayStringManager().GetString( "DST_QUEST_RECIEVER" ) )

        pNpcTable = API_GetTableContainer().GetNpcTable()
        pNpcTextTable = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
        pNpcData = sNPC_TBLDAT( pNpcTable.FindData( uiEventID ) )

        m_pstbAimTargetValue.SetText( pNpcTextTable.GetText( pNpcData.Name ).c_str() )
    else:
        m_pstbAimTargetTitle.Show( False )
        rectAim.SetRectWH( QUEST_PROGRESS_AIM_HTML_X, QUEST_PROGRESS_AIM_HTML_Y, QUEST_PROGRESS_AIM_HTML_WIDTH, QUEST_PROGRESS_AIM_HTML_HEIGHT )
    m_phbxAim.SetPosition( rectAim )

def UpdateResultItem(self, pInfo, nCurVal, nTargetVal, i) -> "VOID":
    m_pstbProgressInfo[i].SetText( pInfo )
    m_pstbProgressResult[i].Format( L" : %d / %d", nCurVal, nTargetVal )

    nFitWidth = m_pstbProgressResult[i].GetFitWidthToString()
    m_pstbProgressResult[i].SetWidth( nFitWidth )

def UpdateResultItem(self, pInfo, bComplete, i) -> "VOID":
    if i >= QUEST_MAX_GOAL_COUNT:
        return

    m_pstbProgressInfo[i].SetText( pInfo )
    m_pstbProgressResult[i].Clear()

    nFitWidth = m_pstbProgressResult[i].GetFitWidthToString()
    m_pstbProgressResult[i].SetWidth( nFitWidth )

def CalcResultWidth(self, arg1) -> "VOID":
    if m_bShowTimeUI:
        for i in range(0, QUEST_MAX_GOAL_COUNT):
            nWidth = m_pstbProgressInfo[i].GetFitWidthToString()
            nResultWidth = m_pstbProgressResult[i].GetWidth()

            if nWidth > QUEST_PROGRESS_GOALINFO_LIMITWIDTH_TIME - nResultWidth:
                nWidth = QUEST_PROGRESS_INFO_WIDTH - nResultWidth
                m_pstbProgressInfo[i].SetToolTip( m_pstbProgressInfo[i].GetText() )
            else:
                m_pstbProgressInfo[i].DeleteToolTip()

            m_pstbProgressInfo[i].SetWidth( nWidth )
            m_pstbProgressResult[i].SetPosition( m_pstbProgressInfo[i].GetPosition().left + nWidth, m_pstbProgressResult[i].GetPosition().top )

        #if( m_ptbtTab->GetSelectedButtonIndex() == AIM_TAB )
        #{
        #	m_pstbTimeTitle->Show( true );
        #	m_pstbTime->Show( true );
        #	m_ppnlTimeBack->Show( true );
        #}
        #else
        #{
        #	m_pstbTimeTitle->Show( false );
        #	m_pstbTime->Show( false );
        #	m_ppnlTimeBack->Show( false );
        #}
    else:
        for i in range(0, QUEST_MAX_GOAL_COUNT):
            nWidth = m_pstbProgressInfo[i].GetFitWidthToString()
            nResultWidth = m_pstbProgressResult[i].GetWidth()

            if nWidth > QUEST_PROGRESS_INFO_WIDTH - nResultWidth:
                nWidth = QUEST_PROGRESS_INFO_WIDTH - nResultWidth
                m_pstbProgressInfo[i].SetToolTip( m_pstbProgressInfo[i].GetText() )
            else:
                m_pstbProgressInfo[i].DeleteToolTip()

            m_pstbProgressInfo[i].SetWidth( nWidth )
            m_pstbProgressResult[i].SetPosition( m_pstbProgressInfo[i].GetPosition().left + nWidth, m_pstbProgressResult[i].GetPosition().top )

        #m_pstbTimeTitle->Show( false );
        #m_pstbTime->Show( false );
        #m_ppnlTimeBack->Show( false );

def SelectTabPage(self, eTab) -> "VOID":
    if eTab == CONV_TAB:
        m_phbxConversation.Show( True )

        m_phbxAim.Show( False )

        m_pstbProgressTitle.Show( False )

        for i in range(0, QUEST_MAX_GOAL_COUNT):
            m_pstbProgressInfo[i].Show( False )
            m_pstbProgressResult[i].Show( False )

        m_ppnlConversationBack.Show( True )
        m_ppnlAimBack.Show( False )
        m_ppnlProgressBack.Show( False )

        m_pstbTimeTitle.Show( False )
        m_pstbTime.Show( False )
        m_ppnlTimeBack.Show( False )
    else:
        m_phbxConversation.Show( False )

        m_phbxAim.Show( True )

        m_pstbProgressTitle.Show( True )

        for i in range(0, QUEST_MAX_GOAL_COUNT):
            m_pstbProgressInfo[i].Show( True )
            m_pstbProgressResult[i].Show( True )

        m_ppnlConversationBack.Show( False )
        m_ppnlAimBack.Show( True )
        m_ppnlProgressBack.Show( True )

        if m_bShowTimeUI:
            m_pstbTimeTitle.Show( True )
            m_pstbTime.Show( True )
            m_ppnlTimeBack.Show( True )
        else:
            m_pstbTimeTitle.Show( False )
            m_pstbTime.Show( False )
            m_ppnlTimeBack.Show( False )

def ClearProgressInfo(self, arg1) -> "VOID":
    for i in range(0, QUEST_MAX_GOAL_COUNT):
        m_pstbProgressInfo[i].Clear()
        m_pstbProgressInfo[i].DeleteToolTip()
        m_pstbProgressResult[i].Clear()
        m_pstbProgressResult[i].DeleteToolTip()

# CallBack Message
def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    CQuestCommonGui.OnMouseMove( nKey, nXPos, nYPos )

def OnMouseOut(self, pComponent) -> "VOID":
    CQuestCommonGui.OnMouseOut( pComponent )

def OnPaint(self, arg1) -> "VOID":
    CQuestCommonGui.OnPaint()

def OnMove(self, nX, nY) -> "VOID":
    CQuestCommonGui.OnMove( nX, nY )

def OnClickExitButton(self, pComponent) -> "VOID":
    GetDialogManager().CloseDialog( DIALOG_QUESTPROGRESS )

def OnClickGiveUpButton(self, pComponent) -> "VOID":
    data: "sMsgBoxData" = None
    data.sTSKey = m_TSKey
    data.uiQuestTitle = m_uiTitleIdx
    GetAlarmManager().FormattedAlarmMessage( "DST_QUEST_GIVEUP_MESSAGE", False, data, m_pstbQuestTitle.GetText().c_str() )
    GetDialogManager().CloseDialog( DIALOG_QUESTPROGRESS )

def OnSelectChangeTabButton(self, nCurIndex, nPrevIndex) -> "VOID":
    SelectTabPage( nCurIndex )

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
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_QUESTPROGRESS, key.m_fX, key.m_fY )

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_QUESTPROGRESS )
