# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestNarrationGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestNarrationGui.cpp` (1060 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestNarrationGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

QUEST_NARRATION_TEXT_INTERVAL = 0.025
QUEST_NARRATION_TEXT_FONTNUM = 1 // 3 . 1 占쏙옙 占쏙옙占쏙옙 -by Kell(09. 07. 15)

QUEST_NARRATION_PCMESSAGE_MARGIN_X = 60
QUEST_NARRATION_PCMESSAGE_POS_Y = 40
QUEST_NARRATION_PCMESSAGE_HEIGHT = 105

QUEST_NARRATION_PCMESSAGE_NAMEPOS_POS_Y = 10
QUEST_NARRATION_PCMESSAGE_NAMEPOS_MARGIN_X = 58
QUEST_NARRATION_PCMESSAGE_NAMEPOS_HEIGHT = 20

QUEST_NARRATION_PCMESSAGE_PCSELECT_HEIGHT = 25
QUEST_NARRATION_PCMESSAGE_PCSELECT_OFFSET_Y = 1
QUEST_NARRATION_PCMESSAGE_PCSELECT_MIRGIN_X = 60
QUEST_NARRATION_PCMESSAGE_PCSELECT_POS_Y = 40
QUEST_NARRATION_PCMESSAGE_PCSELECT_WHOLE_HEIGHT = 105

def __init__(self, arg1):
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Init(self, arg1) -> "VOID":
    InitQuestData()

    m_eUIState = STATE_NONE
    m_eTSState = eNARRATION_PROGRESS_STATE_INVALID
    m_eTextOutType = eNARRATION_DIALOG_DIR_TYPE_INVALID
    m_uiMaxLifeTime = INVALID_DWORD
    m_uiCurrentTime = 0

    m_flagOwnerType = 0
    m_eCurrentType = NONE

    m_bResult = True
    m_bySelectID = INVALID_BYTE
    #m_bShowPCMessageOnPCSelect = FALSE;

def InitQuestData(self, arg1) -> "VOID":
    m_pTCUnit = None
    m_TSKey.Init()

def Create(self, pQuestGui) -> "RwBool":
    m_pCinematicObject = GetNtlPLCinematicObject()
    m_pQuestGui = pQuestGui

    m_slotPCFrameUp = m_pCinematicObject.GetPCFrame().SigMouseUp().Connect( self, CQuestNarrationGui.OnMouseUp )
    m_slotMouseUp = m_pCinematicObject.GetDialog().SigMouseUp().Connect( self, CQuestNarrationGui.OnMouseUp )
    m_slotHtmlPageDone = m_pCinematicObject.GetHtmlText().SigPageDone().Connect( self, CQuestNarrationGui.OnHtmlPageDone )
    m_slotHtmlPCPageDone = m_pCinematicObject.GetPCMessage().SigPageDone().Connect( self, CQuestNarrationGui.OnHtmlPCPageDone )
    m_slotPCSelect1 = m_pCinematicObject.GetPCSelect( 0 ).SigClicked().Connect( self, CQuestNarrationGui.OnPCCSelect1 )
    m_slotPCSelect2 = m_pCinematicObject.GetPCSelect( 1 ).SigClicked().Connect( self, CQuestNarrationGui.OnPCCSelect2 )
    m_slotPCSelect3 = m_pCinematicObject.GetPCSelect( 2 ).SigClicked().Connect( self, CQuestNarrationGui.OnPCCSelect3 )
    m_slotPCSelect4 = m_pCinematicObject.GetPCSelect( 3 ).SigClicked().Connect( self, CQuestNarrationGui.OnPCCSelect4 )
    m_slotFocusSelect1 = m_pCinematicObject.GetPCSelect( 0 ).SigMouseEnter().Connect( self, CQuestNarrationGui.OnFocusSelect1 )
    m_slotFocusSelect2 = m_pCinematicObject.GetPCSelect( 1 ).SigMouseEnter().Connect( self, CQuestNarrationGui.OnFocusSelect2 )
    m_slotFocusSelect3 = m_pCinematicObject.GetPCSelect( 2 ).SigMouseEnter().Connect( self, CQuestNarrationGui.OnFocusSelect3 )
    m_slotFocusSelect4 = m_pCinematicObject.GetPCSelect( 3 ).SigMouseEnter().Connect( self, CQuestNarrationGui.OnFocusSelect4 )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this


def StateUpdate(self, uiElapsedTime) -> "INT":
    match m_eUIState:
        case STATE_BEGIN:
            BeginStateDirection()
            break
        case STATE_ING:
            IngStateDirection()
            break
        case STATE_END:
            EndStateDirection()
            break
        case STATE_NONE:
            case STATE_WAIT_RES:
                return 1

    if m_uiMaxLifeTime != 0xFFFFFFFF:
        m_uiCurrentTime += uiElapsedTime

        if m_uiMaxLifeTime < m_uiCurrentTime:
            m_uiMaxLifeTime = 0xFFFFFFFF
            m_uiCurrentTime = 0

            if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
                m_bResult = True
                SetState( STATE_END, m_eCurrentType )
            else:
                SendResultToTS( True, m_bySelectID )

    return 1

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventQuestDirectForward:
        pData = SNtlEventQuestDirect_Forward( msg.pData )

        if pData.eTDType == ETD_QuestNarration:
            if ( pData.sNarration.eProgState == eNARRATION_PROGRESS_STATE_START or pData.sNarration.eProgState == eNARRATION_PROGRESS_STATE_SINGLE ):
                CNtlPLEventGenerator.ResetCinematic( SNtlEventResetCinematic.QUESTNARRATION )

            # �ٽ� �����־���� Data
            m_pTCUnit = pData.pTCUnit
            m_TSKey = pData.sNarration.sTSKey

            SetUIData( pData.sNarration )
        elif pData.eTDType == ETD_QuestNarrationUserSelect:
            if ( pData.sNarrationUserSelect.eProgState == eUSER_SEL_PROGRESS_STATE_START or pData.sNarrationUserSelect.eProgState == eUSER_SEL_PROGRESS_STATE_SINGLE ):
                CNtlPLEventGenerator.ResetCinematic( SNtlEventResetCinematic.QUESTNARRATION )

            # �ٽ� �����־���� Data
            m_pTCUnit = pData.pTCUnit
            m_TSKey = pData.sNarrationUserSelect.sTSKey

            SetUIData( pData.sNarrationUserSelect )
    elif msg.Id == g_EventESCinNarrationMode:
        if m_eUIState == STATE_ING or m_eUIState == STATE_IDLE:
            m_bResult = False

            SetState( STATE_END, ALL )

            #if( m_flagOwnerType & NPCMOB )
            #	SetState( STATE_END, NPCMOB );

            #if( m_flagOwnerType & PC )
            #	SetState( STATE_END, PC );

            #if( m_flagOwnerType & PC_SELECT )
            #	SetState( STATE_END, PC_SELECT );
    elif msg.Id == g_EventResetCinematic:
        pData = SNtlEventResetCinematic( msg.pData )

        if pData.eDemandResetObject != SNtlEventResetCinematic.QUESTNARRATION:
            if m_eUIState != STATE_NONE:
                SendResultToTS( False )
                SetState( STATE_NONE, NONE )
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pData = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )

        if pData.tRmvTSId == m_TSKey.tID:
            SendResultToTS( False )
            SetState( STATE_NONE, NONE )

def SetUIData(self, pData) -> "VOID":
    if not CheckTSState( pData.eProgState, PC ):
        return

    #m_bShowPCMessageOnPCSelect = FALSE;
    m_eTSState = pData.eProgState
    m_eTextOutType = pData.eDialogDirType

    eOwnerType = NONE
    if pData.eOwnerType == eNARRATION_OWNER_NPC or pData.eOwnerType == eNARRATION_OWNER_MOB:
        eOwnerType = NPCMOB
    elif pData.eOwnerType == eNARRATION_OWNER_PC:
        eOwnerType = PC
    else:
        NTL_ASSERTFAIL( "CQuestNarrationGui::SetUIData : Invalid eOwnerType, tcID : " << pData.sTSKey.tID )

    if m_eTSState == eNARRATION_PROGRESS_STATE_START or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        SetState( STATE_BEGIN, eOwnerType )
    elif m_eTSState == eNARRATION_PROGRESS_STATE_END and pData.uiDialog == INVALID_TBLIDX:
        SetState( STATE_END, eOwnerType )
        return
    else:
        SetState( STATE_ING, eOwnerType )

    # �̹��� �ε� �� �̸� ���
    strFileName: "str" = None

    if pData.eOwnerType == eNARRATION_OWNER_NPC:
        pNPCData = sNPC_TBLDAT( API_GetTableContainer().GetNpcTable().FindData( pData.uiOwnerIdx ) )
        pNPCText = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
        if not m_pCinematicObject.SetImageTexture( pNPCData.szILLust, pData.eOwnerState ):
            # �׸��� ������ �⺻�� ���. �̷��� ������ ��� �׸� ���
            m_pCinematicObject.SetImageTexture( pNPCData.szILLust, 0 )
        m_pCinematicObject.ShowImage( True )
        m_pCinematicObject.SetName( pNPCText.GetText( pNPCData.Name ).c_str() )
    elif pData.eOwnerType == eNARRATION_OWNER_MOB:
        pMobData = sMOB_TBLDAT( API_GetTableContainer().GetMobTable().FindData( pData.uiOwnerIdx ) )
        pMobText = API_GetTableContainer().GetTextAllTable().GetMobTbl()
        if not m_pCinematicObject.SetImageTexture( pMobData.szILLust, pData.eOwnerState ):
            # �׸��� ������ �⺻�� ���. �̷��� ������ ��� �׸� ���
            m_pCinematicObject.SetImageTexture( pMobData.szILLust, 0 )
        m_pCinematicObject.ShowImage( True )
        m_pCinematicObject.SetName( pMobText.GetText( pMobData.Name ).c_str() )
    else:  # eNARRATION_OWNER_PC
        m_pCinematicObject.SetPCName( Logic_GetName( CNtlSob( GetNtlSLGlobal().GetSobAvatar() ) ) )

        #RwInt32 nWidth = m_pCinematicObject->GetWidth();
        #CRectangle rect;
        #rect.SetRectWH( QUEST_NARRATION_PCMESSAGE_MARGIN_X, QUEST_NARRATION_PCMESSAGE_POS_Y,
        #				nWidth - 2 * QUEST_NARRATION_PCMESSAGE_MARGIN_X, QUEST_NARRATION_PCMESSAGE_HEIGHT );
        #m_pCinematicObject->GetPCMessage()->SetPosition( rect );


        # 선택 모드 닫기.
        for i in range(0, CINEMATIC_MAX_PC_SELECT):
            m_pCinematicObject.GetPCSelect( i ).Show( False )

        m_pCinematicObject.GetPCSelectFocus().Show( False )

    # 풍占쏙옙占쏙옙화 占쏙옙占쏙옙.
    if eOwnerType == NPCMOB:
        if pData.eGUIType == eNARRATION_GUI_TYPE_NORMAL:
            m_pCinematicObject.SetBalloonType( CNtlPLCinematicObject.BALLOON_TYPE_NORMAL )
        elif pData.eGUIType == eNARRATION_GUI_TYPE_BOMB:
            m_pCinematicObject.SetBalloonType( CNtlPLCinematicObject.BALLOON_TYPE_BOMB )

    # ��ȭ ��½�Ÿ�� ����
    if eOwnerType == NPCMOB:
        if pData.eDialogDirType == eNARRATION_DIALOG_DIR_TYPE_NORMAL:
            m_pCinematicObject.GetHtmlText().SetAlpha( 255 )
            m_pCinematicObject.GetHtmlText().SetIntervalTextDisable()
        elif pData.eDialogDirType == eNARRATION_DIALOG_DIR_TYPE_BLENDING:
            m_pCinematicObject.GetHtmlText().SetAlpha( 0 )
            m_pCinematicObject.GetHtmlText().SetIntervalTextDisable()
        else:
            m_pCinematicObject.GetHtmlText().SetIntervalTextEnable( QUEST_NARRATION_TEXT_INTERVAL )
            m_pCinematicObject.GetHtmlText().SetPresentNum( QUEST_NARRATION_TEXT_FONTNUM )
    else:
        if pData.eDialogDirType == eNARRATION_DIALOG_DIR_TYPE_NORMAL:
            m_pCinematicObject.GetPCMessage().SetAlpha( 255 )
            m_pCinematicObject.GetPCMessage().SetIntervalTextDisable()
        elif pData.eDialogDirType == eNARRATION_DIALOG_DIR_TYPE_BLENDING:
            m_pCinematicObject.GetPCMessage().SetAlpha( 0 )
            m_pCinematicObject.GetPCMessage().SetIntervalTextDisable()
        else:
            m_pCinematicObject.GetPCMessage().SetIntervalTextEnable( QUEST_NARRATION_TEXT_INTERVAL )
            m_pCinematicObject.GetPCMessage().SetPresentNum( QUEST_NARRATION_TEXT_FONTNUM )

    # 占쏙옙화 占쌉뤄옙
    pTextData = sQUEST_TEXT_DATA_TBLDAT( API_GetTableContainer().GetQuestTextDataTable().FindData( pData.uiDialog ) )
    if pTextData:
        if eOwnerType == NPCMOB:
            m_pCinematicObject.SetHtmlText( pTextData.wstrText.c_str(), pTextData.wstrText.size() )
        else:
            m_pCinematicObject.SetPCMessage( pTextData.wstrText.c_str(), pTextData.wstrText.size() )
    else:
        if pData.uiDialog != INVALID_TBLIDX:
            buf = [None] * 256  # was WCHAR[256]
            swprintf_s( buf, 256, L"QuestTextTable (%u) is missing", pData.uiDialog )
            if eOwnerType == NPCMOB:
                m_pCinematicObject.SetHtmlText( buf, wcslen( buf ) )
            else:
                m_pCinematicObject.SetPCMessage( buf, wcslen( buf ) )
        else:
            m_pCinematicObject.GetBalloon().Show( False )  # 占쏙옙화 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙풍占쏙옙占쏙옙 표占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙.

    # 占시곤옙 占쌉뤄옙
    m_uiMaxLifeTime = pData.uiMaxLifeTime - CINEMATIC_MOVETIME * 1000
    m_uiCurrentTime = 0

def SetUIData(self, pData) -> "VOID":
    if not CheckTSState( pData.eProgState, PC_SELECT ):
        return

    m_eTSState = pData.eProgState
    # peessitemp: 문자 출력스타일이 없으므로 일단 이렇게...
    m_eTextOutType = eNARRATION_DIALOG_DIR_TYPE_INVALID

    if m_eTSState == eNARRATION_PROGRESS_STATE_START or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        SetState( STATE_BEGIN, PC_SELECT )
    else:
        SetState( STATE_ING, PC_SELECT )

    # �̸� ���
    m_pCinematicObject.SetPCName( Logic_GetName( CNtlSob( GetNtlSLGlobal().GetSobAvatar() ) ) )


    pTextData = None

    #// 말풍선 출력
    #if( pData->uiConv == INVALID_TBLIDX )
    #{
    #	m_bShowPCMessageOnPCSelect = FALSE;
    #}
    #else
    #{
    #	pTextData = reinterpret_cast<sQUEST_TEXT_DATA_TBLDAT*>( API_GetTableContainer()->GetQuestTextDataTable()->FindData( pData->uiConv ) );

    #	m_bShowPCMessageOnPCSelect = TRUE;
    #	m_pCinematicObject->GetImageFrame()->Show( true );

    #	if( pTextData )
    #	{
    #		m_pCinematicObject->SetHtmlText( pTextData->wstrText.c_str(), pTextData->wstrText.size() );
    #	}
    #	else
    #	{
    #		WCHAR buf[256];
    #		swprintf_s( buf, 256, L"Narration Branch Dialog QuestTextTable (%u) is missing", pData->uiConv );
    #		m_pCinematicObject->SetHtmlText( pTextData->wstrText.c_str(), pTextData->wstrText.size() );
    #	}
    #}

    # 占쏙옙화占쏙옙占쏙옙 占쏙옙占쏙옙.
    for i in range(0, CINEMATIC_MAX_PC_SELECT):
        if i >= pData.nBranchCnt:
            break
        else:
            pTextData = sQUEST_TEXT_DATA_TBLDAT( API_GetTableContainer().GetQuestTextDataTable().FindData( pData.asBranchInfo[i].uiBranchText ) )

            if pTextData:
                m_pCinematicObject.SetPCSelect( i, gui.GetHtmlFromMemoryString( pTextData.wstrText.c_str(), pTextData.wstrText.size() ) )
            else:
                if Logic_IsUIDevInfoVisible():
                    buf = [None] * 256  # was WCHAR[256]
                    swprintf_s( buf, 256, L"QuestTextTable : %u idx is Invalid", pData.asBranchInfo[i].uiBranchText )
                    m_pCinematicObject.SetPCSelect( i, buf )
                else:
                    m_pCinematicObject.SetPCSelect( i, L" " )

            m_byPCSelectID[i] = pData.asBranchInfo[i].tcID

    nPCFrameTextRegionHeight = m_pCinematicObject.GetPCFrame().GetHeight() - 19  # MagicalNumber : 占싱뱄옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싸븝옙占쏙옙 19 pixel 占쏙옙큼.
    m_pCinematicObject.SetPCSelectRegion( pData.nBranchCnt, nPCFrameTextRegionHeight, True )

    m_bySelectID = m_byPCSelectID[0]
    m_pCinematicObject.SetPCSelectValue( 0 )
    m_pCinematicObject.GetPCSelectFocus().Show( True )

    # 占시곤옙 占쌉뤄옙
    m_uiMaxLifeTime = 0xFFFFFFFF
    m_uiCurrentTime = 0

def SendResultToTS(self, bResult, bySelectID=0xff */) -> "VOID":
    stEcho: "SNtlEventQuestDirect_Echo" = None

    if m_eCurrentType == NPCMOB or m_eCurrentType == PC:
        stEcho.sNarration.sTSKey = m_TSKey
        stEcho.sNarration.bResult = bResult
        stEcho.pTCUnit = m_pTCUnit
        stEcho.eTDType = ETD_QuestNarration
    else:
        stEcho.sNarrationUserSelect.sTSKey = m_TSKey
        stEcho.sNarrationUserSelect.bResult = bResult
        stEcho.sNarrationUserSelect.tcSelID = bySelectID
        stEcho.pTCUnit = m_pTCUnit
        stEcho.eTDType = ETD_QuestNarrationUserSelect

    if m_pTCUnit:
        CNtlSLEventGenerator.QuestTriggerDirectEcho( stEcho )
        SetState( STATE_WAIT_RES, m_eCurrentType )
        InitQuestData()

def SetState(self, eState, eOwnerType) -> "VOID":
    if m_eUIState == eState and m_eCurrentType == eOwnerType:
        return

    match eState:
        case STATE_NONE:
            m_flagOwnerType = 0
        m_pCinematicObject.GetHtmlText().SetIntervalTextDisable()
        GetDialogManager().OffMode()
        GetNtlPLCinematicObject().SwitchDialog( False )
        GetDialogManager().OpenGMDialog()
        GetDialogManager().OpenDefaultDialog()
        GetNtlGuiManager().RemoveUpdateFunc( m_pCinematicObject )
        GetNtlWorldConcept().RemoveWorldPlayConcept( WORLD_PLAY_DIRECT )
        m_pCinematicObject.UnLinkUpdateCallBack()
        break
        case STATE_BEGIN:
            if not GetDialogManager().IsMode( DIALOGMODE_NARRATION ):
                GetDialogManager().OnMode( DIALOGMODE_NARRATION )
                GetNtlWorldConcept().AddWorldPlayConcept( WORLD_PLAY_DIRECT )
                GetNtlPLCinematicObject().SwitchDialog( True )

        if eOwnerType == NPCMOB:
            m_pCinematicObject.SetFocusOnNPCBar( True )

            if m_flagOwnerType & PC or m_flagOwnerType & PC_SELECT:
                pass  # TODO(snake): port the rest of this
                #m_pCinematicObject->GetPCAniClick()->Show( false );
                #m_pCinematicObject->GetPCAniClick()->SetAnimation( false );
                #m_pCinematicObject->GetImageFrame()->Raise();
            else:
                m_pCinematicObject.CinematicFadeOut( False, True )
                m_pCinematicObject.CinematicBackFadeOut( True )
                m_pCinematicObject.GetPCFrame().Show( False )

            m_pCinematicObject.GetHtmlText().Show( False )
            m_pCinematicObject.GetText().Show( False )
            m_pCinematicObject.GetImageFrame().Show( True )
            m_pCinematicObject.ShowImage( False )
            m_pCinematicObject.GetBalloon().Show( True )
            #m_pCinematicObject->GetClickAni()->Show( false );
            m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
            m_pCinematicObject.SetImageAlpha( 0 )
        elif eOwnerType == PC or eOwnerType == PC_SELECT:
            m_pCinematicObject.SetFocusOnNPCBar( False )

            if m_flagOwnerType & NPCMOB:
                pass  # TODO(snake): port the rest of this
                #m_pCinematicObject->GetClickAni()->Show( false );
                #m_pCinematicObject->GetClickAni()->SetAnimation( false );
                #m_pCinematicObject->GetPCFrame()->Raise();
            else:
                m_pCinematicObject.CinematicFadeOut( False, True )
                m_pCinematicObject.CinematicBackFadeOut( True )
                m_pCinematicObject.GetImageFrame().Show( False )

            m_pCinematicObject.GetPCMessage().Show( False )
            #m_pCinematicObject->GetPCAniClick()->Show( false );
            m_pCinematicObject.GetPCPCName().Show( True )
            m_pCinematicObject.GetPCSelectFocus().Show( False )
            m_pCinematicObject.GetPCFrame().Show( True )

        m_flagOwnerType |= eOwnerType

        m_pCinematicObject.ResetCinematicCurrentTime()
        GetNtlGuiManager().AddUpdateFunc( m_pCinematicObject )
        m_pCinematicObject.LinkUpdateCallBack( self, CQuestNarrationGui.StateUpdate )
        break
        case STATE_ING:
            if eOwnerType == NPCMOB:
                #m_pCinematicObject->GetPCAniClick()->Show( false );
                #m_pCinematicObject->GetClickAni()->Show( true );
                #m_pCinematicObject->GetClickAni()->SetAnimation( true );
                m_pCinematicObject.GetHtmlText().Show( True )

                m_pCinematicObject.SetFocusOnNPCBar( True )
                #if( m_eCurrentType == PC || m_eCurrentType == PC_SELECT )
                #	m_pCinematicObject->GetImageFrame()->Raise();
        elif eOwnerType == PC:
            #m_pCinematicObject->GetClickAni()->Show( false );
            #m_pCinematicObject->GetPCAniClick()->Show( true );
            #m_pCinematicObject->GetPCAniClick()->SetAnimation( true );
            m_pCinematicObject.GetPCMessage().Show( True )
            m_pCinematicObject.GetPCPCName().Show( True )

            m_pCinematicObject.SetFocusOnNPCBar( False )
            #if( m_eCurrentType == NPCMOB )
            #	m_pCinematicObject->GetPCFrame()->Raise();
        elif eOwnerType == PC_SELECT:
            #m_pCinematicObject->GetClickAni()->Show( false );
            #m_pCinematicObject->GetPCAniClick()->Show( false );
            #m_pCinematicObject->GetPCAniClick()->SetAnimation( false );
            m_pCinematicObject.GetPCMessage().Show( False )
            m_pCinematicObject.GetPCPCName().Show( True )

            m_pCinematicObject.SetFocusOnNPCBar( False )
            #if( m_eCurrentType == NPCMOB )
            #	m_pCinematicObject->GetPCFrame()->Raise();

        m_pCinematicObject.ResetCinematicCurrentTime()
        break
        case STATE_END:
            if eOwnerType == NPCMOB:
                #m_pCinematicObject->GetClickAni()->Show( false );
                #m_pCinematicObject->GetClickAni()->SetAnimation( false );
                m_pCinematicObject.GetImageFrame().SetAlpha( 255 )
                m_pCinematicObject.SetImageAlpha( 255 )

                if not ( ( m_flagOwnerType & PC ) or ( m_flagOwnerType & PC_SELECT ) ):
                    m_pCinematicObject.CinematicFadeIn( False, True )
                    m_pCinematicObject.CinematicBackFadeIn( True )

                #m_flagOwnerType &= ~NPCMOB;
        elif eOwnerType == PC or eOwnerType == PC_SELECT:
            #m_pCinematicObject->GetPCAniClick()->Show( false );
            #m_pCinematicObject->GetPCAniClick()->SetAnimation( false );
            m_pCinematicObject.GetPCFrame().SetAlpha( 255 )

            if not ( m_flagOwnerType & NPCMOB ):
                m_pCinematicObject.CinematicFadeIn( False, True )
                m_pCinematicObject.CinematicBackFadeIn( True )

            #m_flagOwnerType &= ~( PC | PC_SELECT );
        else:
            m_pCinematicObject.CinematicFadeIn( False, True )
            m_pCinematicObject.CinematicBackFadeIn( True )

            if m_flagOwnerType & NPCMOB:
                m_pCinematicObject.GetImageFrame().SetAlpha( 255 )
                m_pCinematicObject.SetImageAlpha( 255 )

            if m_flagOwnerType & ( PC | PC_SELECT ):
                m_pCinematicObject.GetPCFrame().SetAlpha( 255 )

        m_pCinematicObject.ResetCinematicCurrentTime()
        break

    m_eUIState = eState
    m_eCurrentType = eOwnerType

def BeginStateDirection(self, arg1) -> "INT":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if fCurrentTime < CINEMATIC_MOVETIME:
        ucAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, 0.0, 255.0 )

        if m_eCurrentType == NPCMOB:
            if not ( m_flagOwnerType & PC or m_flagOwnerType & PC_SELECT ):
                m_pCinematicObject.CinematicFadeIn( True, False )
                m_pCinematicObject.CinematicBackFadeIn( False, fCurrentTime )

            m_pCinematicObject.GetImageFrame().SetAlpha( ucAlpha )
            m_pCinematicObject.SetImageAlpha( ucAlpha )
        else:
            if not ( m_flagOwnerType & NPCMOB ):
                m_pCinematicObject.CinematicFadeIn( True, False )
                m_pCinematicObject.CinematicBackFadeIn( False, fCurrentTime )

            #if( m_bShowPCMessageOnPCSelect )
            #{
            #	m_pCinematicObject->GetImageFrame()->SetAlpha( ucAlpha );
            #	m_pCinematicObject->SetImageAlpha( ucAlpha );
            #}

            m_pCinematicObject.GetPCFrame().SetAlpha( ucAlpha )
    else:
        if m_eCurrentType == NPCMOB:
            if not ( m_flagOwnerType & PC or m_flagOwnerType & PC_SELECT ):
                m_pCinematicObject.CinematicFadeIn( True, True )
                m_pCinematicObject.CinematicBackFadeIn( True )

            m_pCinematicObject.GetImageFrame().SetAlpha( 255 )
            m_pCinematicObject.SetImageAlpha( 255 )
        else:
            if not ( m_flagOwnerType & NPCMOB ):
                m_pCinematicObject.CinematicFadeIn( True, True )
                m_pCinematicObject.CinematicBackFadeIn( True )

            m_pCinematicObject.GetPCFrame().SetAlpha( 255 )

            #if( m_bShowPCMessageOnPCSelect )
            #{
            #	m_pCinematicObject->GetImageFrame()->SetAlpha( 255 );
            #	m_pCinematicObject->SetImageAlpha( 255 );
            #}

        SetState( STATE_ING, m_eCurrentType )

    return 1

def IngStateDirection(self, arg1) -> "INT":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if m_eTextOutType == eNARRATION_DIALOG_DIR_TYPE_NORMAL:
        if fCurrentTime >= CINEMATIC_TEXT_NORMALAPPEARTIME:
            SetState( STATE_IDLE, m_eCurrentType )
    elif m_eTextOutType == eNARRATION_DIALOG_DIR_TYPE_LINE:
        if m_eCurrentType == NPCMOB:
            m_pCinematicObject.GetHtmlText().Update( fCurrentTime )
        else:
            m_pCinematicObject.GetPCMessage().Update( fCurrentTime )
    elif m_eTextOutType == eNARRATION_DIALOG_DIR_TYPE_BLENDING:
        if fCurrentTime < CINEMATIC_TEXT_APPEARTIME:
            byAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_TEXT_APPEARTIME, 0.0, 255.0 )

            if m_eCurrentType == NPCMOB:
                m_pCinematicObject.GetHtmlText().SetAlpha( byAlpha )
            else:
                m_pCinematicObject.GetPCMessage().SetAlpha( byAlpha )

            #RwChar buf[256];
            #sprintf_s( buf, 256, "Ing State Value : %u", byAlpha );
            #NTL_WARNING( 0, buf );
        else:
            if m_eCurrentType == NPCMOB:
                m_pCinematicObject.GetHtmlText().SetAlpha( 255 )
            else:
                m_pCinematicObject.GetPCMessage().SetAlpha( 255 )

            SetState( STATE_IDLE, m_eCurrentType )

            #NTL_WARNING( 0, "Ing State End" );
    else:
        SetState( STATE_IDLE, m_eCurrentType )

    return 1

def EndStateDirection(self, arg1) -> "INT":
    fCurrentTime = m_pCinematicObject.GetCinematicCurrentTime()

    if fCurrentTime < CINEMATIC_MOVETIME:
        ucAlpha = gui.GetResultLineInterpolation( fCurrentTime, CINEMATIC_MOVETIME, 255.0, 0.0 )

        if m_eCurrentType == NPCMOB:
            if not ( m_flagOwnerType & PC or m_flagOwnerType & PC_SELECT ):
                m_pCinematicObject.CinematicFadeOut( True, False )
                m_pCinematicObject.CinematicBackFadeOut( False, fCurrentTime )

            m_pCinematicObject.GetImageFrame().SetAlpha( ucAlpha )
            m_pCinematicObject.SetImageAlpha( ucAlpha )
        elif m_eCurrentType == PC or m_eCurrentType == PC_SELECT:
            if not ( m_flagOwnerType & NPCMOB ):
                m_pCinematicObject.CinematicFadeOut( True, False )
                m_pCinematicObject.CinematicBackFadeOut( False, fCurrentTime )

            m_pCinematicObject.GetPCFrame().SetAlpha( ucAlpha )

            #if( m_bShowPCMessageOnPCSelect )
            #{
            #	m_pCinematicObject->GetImageFrame()->SetAlpha( ucAlpha );
            #	m_pCinematicObject->SetImageAlpha( ucAlpha );
            #}
        else:
            m_pCinematicObject.CinematicFadeOut( True, False )
            m_pCinematicObject.CinematicBackFadeOut( False, fCurrentTime )

            if m_flagOwnerType & NPCMOB:
                m_pCinematicObject.GetImageFrame().SetAlpha( ucAlpha )
                m_pCinematicObject.SetImageAlpha( ucAlpha )

            if m_flagOwnerType & ( PC | PC_SELECT ):
                m_pCinematicObject.GetPCFrame().SetAlpha( ucAlpha )
    else:
        SendResultToTS( m_bResult, m_bySelectID )

        if m_eCurrentType == NPCMOB:
            m_flagOwnerType &= ~NPCMOB

            if not ( m_flagOwnerType & PC or m_flagOwnerType & PC_SELECT ):
                m_pCinematicObject.CinematicFadeOut( True, True )
                m_pCinematicObject.CinematicBackFadeOut( True )
                SetState( STATE_NONE, NONE )

            m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
            m_pCinematicObject.SetImageAlpha( 0 )
        elif m_eCurrentType == PC or m_eCurrentType == PC_SELECT:
            m_flagOwnerType &= ~( PC | PC_SELECT )

            if not ( m_flagOwnerType & NPCMOB ):
                m_pCinematicObject.CinematicFadeOut( True, True )
                m_pCinematicObject.CinematicBackFadeOut( True )
                SetState( STATE_NONE, NONE )

            m_pCinematicObject.GetPCFrame().SetAlpha( 0 )

            #if( m_bShowPCMessageOnPCSelect )
            #{
            #	m_pCinematicObject->GetImageFrame()->SetAlpha( 0 );
            #	m_pCinematicObject->SetImageAlpha( 0 );
            #}
        else:
            m_pCinematicObject.CinematicFadeOut( True, True )
            m_pCinematicObject.CinematicBackFadeOut( True )
            m_pCinematicObject.GetImageFrame().SetAlpha( 0 )
            m_pCinematicObject.SetImageAlpha( 0 )
            m_pCinematicObject.GetPCFrame().SetAlpha( 0 )
            SetState( STATE_NONE, NONE )

    return 1

def CheckTSState(self, eTSState, eOwnerType) -> "RwBool":
    if m_eUIState == STATE_NONE:
        if eTSState != eNARRATION_PROGRESS_STATE_START and eTSState != eNARRATION_PROGRESS_STATE_SINGLE:
            m_eCurrentType = eOwnerType
            SendResultToTS( False )
            return False

    return True

def OnMouseUp(self, key) -> "VOID":
    if m_eCurrentType != PC_SELECT:
        if m_eUIState == STATE_ING:
            if m_eTextOutType == eNARRATION_DIALOG_DIR_TYPE_BLENDING:
                m_pCinematicObject.SetCinematicCurrentTime( CINEMATIC_TEXT_APPEARTIME )
            elif m_eTextOutType == eNARRATION_DIALOG_DIR_TYPE_LINE:
                m_pCinematicObject.GetHtmlText().SetSkipPage()
        elif m_eUIState == STATE_IDLE:
            if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
                m_bResult = True
                SetState( STATE_END, m_eCurrentType )
            else:
                SendResultToTS( True )

def OnHtmlPageDone(self, nPage) -> "VOID":
    if m_eUIState == STATE_ING:
        if m_pCinematicObject.GetHtmlText().GetIntervalPageNums() <= nPage + 1:
            SetState( STATE_IDLE, m_eCurrentType )
        else:
            m_pCinematicObject.GetHtmlText().SetNextPage()

def OnHtmlPCPageDone(self, nPage) -> "VOID":
    if m_eUIState == STATE_ING:
        if m_pCinematicObject.GetPCMessage().GetIntervalPageNums() <= nPage + 1:
            SetState( STATE_IDLE, m_eCurrentType )
        else:
            m_pCinematicObject.GetPCMessage().SetNextPage()

def OnPCCSelect1(self, pComponent) -> "VOID":
    if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        m_bResult = True
        m_bySelectID = m_byPCSelectID[0]
        SetState( STATE_END, m_eCurrentType )
    else:
        SendResultToTS( True, m_byPCSelectID[0] )

    m_pCinematicObject.DisableAllPCSelect()

def OnPCCSelect2(self, pComponent) -> "VOID":
    if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        m_bResult = True
        m_bySelectID = m_byPCSelectID[1]
        SetState( STATE_END, m_eCurrentType )
    else:
        SendResultToTS( True, m_byPCSelectID[1] )

    m_pCinematicObject.DisableAllPCSelect()

def OnPCCSelect3(self, pComponent) -> "VOID":
    if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        m_bResult = True
        m_bySelectID = m_byPCSelectID[2]
        SetState( STATE_END, m_eCurrentType )
    else:
        SendResultToTS( True, m_byPCSelectID[2] )

    m_pCinematicObject.DisableAllPCSelect()

def OnPCCSelect4(self, pComponent) -> "VOID":
    if m_eTSState == eNARRATION_PROGRESS_STATE_END or m_eTSState == eNARRATION_PROGRESS_STATE_SINGLE:
        m_bResult = True
        m_bySelectID = m_byPCSelectID[3]
        SetState( STATE_END, m_eCurrentType )
    else:
        SendResultToTS( True, m_byPCSelectID[3] )

    m_pCinematicObject.DisableAllPCSelect()

def OnFocusSelect1(self, pComponent) -> "VOID":
    m_pCinematicObject.SetPCSelectValue( 0 )

def OnFocusSelect2(self, pComponent) -> "VOID":
    m_pCinematicObject.SetPCSelectValue( 1 )

def OnFocusSelect3(self, pComponent) -> "VOID":
    m_pCinematicObject.SetPCSelectValue( 2 )

def OnFocusSelect4(self, pComponent) -> "VOID":
    m_pCinematicObject.SetPCSelectValue( 3 )
