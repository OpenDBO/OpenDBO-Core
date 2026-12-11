# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchObserverVersusGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMatchObserverVersusGui.cpp` (433 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMatchObserverVersusGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)

#
# \brief Construction
# \param pName	(const RwChar*) GUI 이름
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_byType = TYPE_INDI
    m_bTimeOn = False

#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this



#
# \brief Create
# 천하제일 무도회 개인전 또는 팀전의 관전자 Versus를 구성한다.
def Create(self) -> "RwBool":
    NTL_FUNCTION("CTBMatchObserverVersusGui::Create")

    if not CNtlPLGui.Create("gui\\Observer.rsr", "gui\\TBMatchObserverVersusGui.srf", "gui\\TBMatchObserverVersusGui.frm"):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pPnlRedPanel = (gui.CPanel*)GetComponent("pnlRedPanel")
    m_pPnlBluePanel = (gui.CPanel*)GetComponent("pnlBluePanel")
    m_pStbRedTeam = (gui.CStaticBox*)GetComponent("stbRedTeam")
    m_pStbBlueTeam = (gui.CStaticBox*)GetComponent("stbBlueTeam")
    m_pPnlScore = (gui.CPanel*)GetComponent("pnlScore")

    # Create Number
    CreateRedScoreNumber()
    CreateBlueScoreNumber()
    CreateLeftTimeNumber()

    m_slotMove = m_pThis.SigMove().Connect( self, CTBMatchObserverVersusGui.OnMove )
    m_slotPaint = m_pPnlScore.SigPaint().Connect( self, CTBMatchObserverVersusGui.OnPaint )

    LinkMsg( g_EventMajorMatchStateUpdate, 0 )
    LinkMsg( g_EventFinalMatchStateUpdate, 0 )
    LinkMsg( g_EventMajorMatchStageFinish, 0 )
    LinkMsg( g_EventFinalMatchStageFinish, 0 )

    # Add Update
    GetNtlGuiManager().AddUpdateFunc( self )

    Show( False )

    NTL_RETURN(True)

#
# \brief 레드팀의 점수에 쓰일 숫자를 생성한다.
def CreateRedScoreNumber(self) -> "VOID":
    m_numRedScore.Create( ND_CENTER, NVD_CENTER, 0 )
    m_numRedScore.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_0" ) )
    m_numRedScore.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_1" ) )
    m_numRedScore.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_2" ) )
    m_numRedScore.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_3" ) )
    m_numRedScore.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_4" ) )
    m_numRedScore.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_5" ) )
    m_numRedScore.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_6" ) )
    m_numRedScore.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_7" ) )
    m_numRedScore.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_8" ) )
    m_numRedScore.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_9" ) )

    rect = m_pThis.GetScreenRect()
    m_numRedScore.SetParentPos( rect.left, rect.top )
    m_numRedScore.SetPosition( 187, 29 )

#
# \brief 블루팀의 점수에 쓰일 숫자를 생성한다.
def CreateBlueScoreNumber(self) -> "VOID":
    m_numBlueScore.Create( ND_CENTER, NVD_CENTER, 0 )
    m_numBlueScore.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_0" ) )
    m_numBlueScore.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_1" ) )
    m_numBlueScore.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_2" ) )
    m_numBlueScore.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_3" ) )
    m_numBlueScore.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_4" ) )
    m_numBlueScore.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_5" ) )
    m_numBlueScore.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_6" ) )
    m_numBlueScore.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_7" ) )
    m_numBlueScore.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_8" ) )
    m_numBlueScore.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN9_9" ) )

    rect = m_pThis.GetScreenRect()
    m_numBlueScore.SetParentPos( rect.left, rect.top )
    m_numBlueScore.SetPosition( 326, 29 )

#
# \brief TIME에 쓰일 숫자를 생성한다.
def CreateLeftTimeNumber(self) -> "VOID":
    m_numLeftTime.Create( ND_CENTER, NVD_CENTER, 0 )
    m_numLeftTime.SetSurface( 0, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_0" ) )
    m_numLeftTime.SetSurface( 1, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_1" ) )
    m_numLeftTime.SetSurface( 2, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_2" ) )
    m_numLeftTime.SetSurface( 3, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_3" ) )
    m_numLeftTime.SetSurface( 4, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_4" ) )
    m_numLeftTime.SetSurface( 5, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_5" ) )
    m_numLeftTime.SetSurface( 6, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_6" ) )
    m_numLeftTime.SetSurface( 7, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_7" ) )
    m_numLeftTime.SetSurface( 8, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_8" ) )
    m_numLeftTime.SetSurface( 9, GetNtlGuiManager().GetSurfaceManager().GetSurface( "CommonNumber2.srf", "srfN8_9" ) )
    m_numLeftTime.SetColorOnly( 255, 64, 2 )

    rect = m_pThis.GetScreenRect()
    m_numLeftTime.SetParentPos( rect.left, rect.top )
    m_numLeftTime.SetPosition( 253, 80 )

#
# \brief Destroy
def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTBMatchObserverVersusGui::Destroy")

    # Remove Update
    GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventMajorMatchStateUpdate )
    UnLinkMsg( g_EventFinalMatchStateUpdate )
    UnLinkMsg( g_EventMajorMatchStageFinish )
    UnLinkMsg( g_EventFinalMatchStageFinish )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief Update
# \param fElapsed	(RwReal) 이전 프레임에서 경과된 시간
def Update(self, fElapsed) -> "VOID":
    if m_bTimeOn:
        m_fTime -= fElapsed
        if m_fTime < -1.0:
            m_fTime = 0.0
            m_bTimeOn = False

        if m_numLeftTime.GetNumber() != m_fTime:
            m_numLeftTime.SetNumber( m_fTime )

#
# \brief HandleEvents
# \param msg		(RWS::CMsg&) Event 메시지 구조체
def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMajorMatchStateUpdate:
        pData = SNtlEventMajorMatchStateUpdate( msg.pData )

        if pData.bEnterState:
            # Match Ready 상태라면 점수를 초기화시켜준다.
            if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
                SetScore( 0, 0 )
                return

            # READY, RUN, FINISH 상태가 아니라면 해제한다.
            if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY or pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN or pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
                if not IsShow():
                    # 참가자라면 리턴
                    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
                    pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
                    if pMember:
                        return

                    Show( True )

                    SetVersusType()
                    SetInterfaceByType( m_byType )
                    SetAdjustPosition()
                    # SetCurrentScore();

                if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
                    SetTimer( True, pData.dwRemainTime )
            else:
                if IsShow():
                    Show( False )
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pData = SNtlEventFinalMatchStateUpdate( msg.pData )

        if pData.bEnterState:
            # Match Ready 상태라면 점수를 초기화시켜준다.
            if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
                SetScore( 0, 0 )
                return

            if pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY or pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN or pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
                if not IsShow():
                    # 참가자라면 리턴
                    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
                    pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
                    if pMember:
                        return

                    Show( True )

                    SetVersusType()
                    SetInterfaceByType( m_byType )
                    SetAdjustPosition()
                    # SetCurrentScore();


                if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
                    SetTimer( True, pData.dwRemainTime )
            else:
                if IsShow():
                    Show( False )
    elif msg.Id == g_EventMajorMatchUpdateScore or msg.Id == g_EventFinalMatchUpdateScore:
        pass  # TODO(snake): port the rest of this
        # SetCurrentScore();
    elif msg.Id == g_EventMajorMatchStageFinish:
        pData = SNtlEventMajorMatchStageFinish(msg.pData)

        SetScore( pData.pStageScore.byTeam2, pData.pStageScore.byTeam1 )
    elif msg.Id == g_EventFinalMatchStageFinish:
        pData = SNtlEventMajorMatchStageFinish(msg.pData)

        SetScore( pData.pStageScore.byTeam2, pData.pStageScore.byTeam1 )

#
# \brief 현재 VS GUI의 타입을 설정한다.
def SetVersusType(self) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CTBMatchObserverVersusGui : must World concept is valid" )

    # 개인전
    if not pTBWorldConcept.IsPartyBattle():
        m_byType = TYPE_INDI
    # 팀전
    else:
        m_byType = TYPE_TEAM

#
# \brief 타입에 따른 Interface를 세팅한다.
# \param byType		(RwUInt8) Interface Type
def SetInterfaceByType(self, byType) -> "VOID":
    match byType:
        case TYPE_INDI:
            m_pPnlRedPanel.Show( False )
            m_pStbRedTeam.Show( False )
            m_pPnlBluePanel.Show( False )
            m_pStbBlueTeam.Show( False )
        break
        case TYPE_TEAM:
            # Red 팀 이름 셋팅
            # Blue 팀 이름 세팅
            pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
            DBO_ASSERT( pTBWorldConcept, "CTBMatchObserverVersusGui : must World concept is valid" )

            # 학팀이 Red
            pRedTeam = pTBWorldConcept.GetRedTeam()
            DBO_ASSERT( pRedTeam, "CTBMatchObserverVersusGui : must Budokai red team is valid" )

            m_pStbRedTeam.SetText( pRedTeam.wstrTeamName.c_str() )

            pBlueTeam = pTBWorldConcept.GetBlueTeam()
            DBO_ASSERT( pBlueTeam, "CTBMatchObserverVersusGui : must Budokai Blue team is valid" )

            m_pStbBlueTeam.SetText( pBlueTeam.wstrTeamName.c_str() )
        break
        case _:
            DBO_FAIL( "CTBMatchObserverVersusGui : Interface type is exist" )
            break

def SetAdjustPosition(self) -> "VOID":
    rect = m_pThis.GetScreenRect()
    nNewPosX = (GetDboGlobal().GetScreenWidth()/2) - (rect.GetWidth()/2)
    SetPosition( nNewPosX, 0 )

def SetCurrentScore(self) -> "VOID":
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CTBMatchObserverVersusGui : must World concept is valid" )

    SetScore( pTBWorldConcept.GetRedTeam().byTeamScore, pTBWorldConcept.GetBlueTeam().byTeamScore )

#
# \brief 점수를 지정한다.
def SetScore(self, byRedScore, byBlueScore) -> "VOID":
    m_numRedScore.SetNumber( byRedScore )
    m_numBlueScore.SetNumber( byBlueScore )
#
# \brief 시간을 지정한다.
def SetTime(self, nTime) -> "VOID":
    m_numLeftTime.SetNumber( nTime )

def SetTimer(self, bPlay, fTime) -> "VOID":
    if bPlay:
        m_bTimeOn = True
        m_fTime = fTime / 1000.0
    else:
        m_bTimeOn = False
        m_fTime = 0.0

def OnPaint(self) -> "VOID":
    m_numRedScore.Render()
    m_numBlueScore.Render()

    if m_bTimeOn:
        m_numLeftTime.Render()

def OnMove(self, nOldX, nOldY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    m_numRedScore.SetParentPos( rtScreen.left, rtScreen.top )
    m_numBlueScore.SetParentPos( rtScreen.left, rtScreen.top )
    m_numLeftTime.SetParentPos( rtScreen.left, rtScreen.top )
