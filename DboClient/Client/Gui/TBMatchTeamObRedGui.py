# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBMatchTeamObRedGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TBMatchTeamObRedGui.cpp` (361 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TBMatchTeamObRedGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)

# Presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# Simulation
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# Dbo
from DboGlobal import *  # noqa: F403 (it is fine)


#///////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBMatchTeamRedMemberGui
#///////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Construction
def __init__(self):
    m_bCreate = False

#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self, pCharName, hMemberSerial) -> "RwBool":
    NTL_FUNCTION( "CTBMatchTeamRedMemberGui::Create" )

    if not CNtlPLGui.Create( "gui\\Observer.rsr", "gui\\TBMatchTeamObRedGui.srf", "gui\\TBMatchTeamObRedGui.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pPnlClass = (gui.CPanel*)GetComponent("pnlClass")
    m_pPnlLeader = (gui.CPanel*)GetComponent("pnlLeader")
    m_pStbLevel = (gui.CStaticBox*)GetComponent("stbLevel")
    m_pStbName = (gui.CStaticBox*)GetComponent("stbName")
    m_pPgbLp = (gui.CProgressBar*)GetComponent("pgbLp")
    m_pPgbEp = (gui.CProgressBar*)GetComponent("pgbEp")

    # Name
    m_pStbName.SetText( pCharName )

    # Member Data Update
    UpdateMemberData( hMemberSerial )

    # 이름, 레벨 및 각종 Status 세팅
    pPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject( hMemberSerial ))
    if pPlayer == None:
        DBO_FAIL( "CTBMatchIndiObBlueGui : must player handle is valid" << hMemberSerial )
        return False

    byClass = Logic_GetPlayerClass( pPlayer )
    m_pPnlClass.AddSurface( Logic_GetPCClassIconSurface( byClass, False ) )

    # Link
    LinkMsg( g_EventSobInfoUpdate, 0 )

    GetNtlGuiManager().AddUpdateFunc( self )
    m_bCreate = True

    Show( True )

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> "VOID":
    NTL_FUNCTION( "CTBMatchTeamRedMemberGui::Destroy" )

    if m_bCreate:
        GetNtlGuiManager().RemoveUpdateFunc( self )

    UnLinkMsg( g_EventSobInfoUpdate )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

#
# \brief Update
def Update(self, fElapsed) -> "VOID":
    m_LpGauge.Update( fElapsed, m_pPgbLp )
    m_EpGauge.Update( fElapsed, m_pPgbEp )

#
# \brief HandleEvents
def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate( msg.pData )

        if m_hMemberSerial != pUpdate.hSerialId:
            return

        if pUpdate.uiUpdateType & EVENT_AIUT_ATTR:
            UpdateMemberData( pUpdate.hSerialId )

def UpdateMemberData(self, hSerial) -> "VOID":
    # 이름, 레벨 및 각종 Status 세팅
    pPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject( hSerial ))
    if pPlayer == None:
        DBO_FAIL( "CTBMatchIndiObRedGui : must player handle is valid" << hSerial )
        return

    m_hMemberSerial = hSerial

    uiLp = Logic_GetLp( pPlayer )
    uiMaxLp = Logic_GetMaxLp( pPlayer )
    uiEp = Logic_GetEp( pPlayer )
    uiMaxEp = Logic_GetMaxEp( pPlayer )
    byLevel = Logic_GetLevel( pPlayer )

    m_pStbLevel.SetText( byLevel )
    m_pPgbLp.SetRange(0, uiMaxLp )
    m_pPgbEp.SetRange(0, uiMaxEp )

    # Gauge Animation
    m_LpGauge.SetValue( uiLp, uiMaxLp, m_pPgbLp )
    m_EpGauge.SetValue( uiEp, uiMaxEp, m_pPgbEp )

#///////////////////////////////////////////////////////////////////////////////////////////////////////////
# CTBMatch
#///////////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \brief Construction
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    def m_pMemberGui(arg0) -> ",":
        def m_byMemberNums() -> ",":
            def m_bCreate(arg0) -> ",":
                pass  # TODO(snake): port the rest of this


#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Create
def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTBMatchTeamObRedGui::Create" )

    # Dummy Dialog
    rect: "CRectangle" = None
    rect.SetRectWH( 0, 0, 1, 1 )
    m_pThis = NTL_NEW gui.CDialog( rect, GetNtlGuiManager().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager() )

    LinkMsg( g_EventMajorMatchStateUpdate, 0 )
    LinkMsg( g_EventFinalMatchStateUpdate, 0 )

    Show( False )

    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> "VOID":
    DestroyMemberGui()

    NTL_DELETE( m_pThis )

    UnLinkMsg( g_EventMajorMatchStateUpdate )
    UnLinkMsg( g_EventFinalMatchStateUpdate )

def CreateMemberGui(self) -> "VOID":
    DestroyMemberGui()

    # 레드팀의 인원을 읽어온다.
    pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
    DBO_ASSERT( pTBWorldConcept, "CTBMatchIndiObRedGui : must World concept is valid" )

    pRedTeam = pTBWorldConcept.GetRedTeam()
    DBO_ASSERT( pRedTeam, "CTBmatchIndiObRedGui : must Budokai red team is valid" )

    # Size
    m_byMemberNums = pRedTeam.vecpMember.size()
    if m_byMemberNums == 0:
        return

    # Size수에 맞춰서 생성
    m_pMemberGui = NTL_NEW CTBMatchTeamRedMemberGui[m_byMemberNums]

    for i in range(0, m_byMemberNums):
        m_pMemberGui[i].Create( pRedTeam.vecpMember[i].wstrName.c_str(), pRedTeam.vecpMember[i].hSerial )

    # 전체화면에서 중간에 맞추기 위하여
    nHeight = (m_byMemberNums * dTEAMMEMBER_GUI_OFFSET_Y) - (dTEAMMEMBER_GUI_OFFSET_Y - dTEAMMEMBER_GUI_HEIGHT)
    nStartPosY = (GetDboGlobal().GetScreenHeight()/2) - (nHeight/2)
    for i in range(0, m_byMemberNums):
        m_pMemberGui[i].SetPosition( 0, nStartPosY + ( i * dTEAMMEMBER_GUI_OFFSET_Y ) )

    m_bCreate = True

def DestroyMemberGui(self) -> "VOID":
    if m_pMemberGui:
        for i in range(0, m_byMemberNums):
            m_pMemberGui[i].Destroy()
        NTL_ARRAY_DELETE( m_pMemberGui )
    m_byMemberNums = 0

    m_bCreate = False

#
# \brief Update
# \param fElapsed	(RwReal) 이전 업데이트에서 경과한 시간
def Update(self, fElapsed) -> "VOID":
    if m_bCreate:
        for i in range(0, m_byMemberNums):
            m_pMemberGui[i].Update( fElapsed )

#
# \brief HandleEvents
def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMajorMatchStateUpdate:
        pData = SNtlEventMajorMatchStateUpdate( msg.pData )
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CTBMatchTeamObBlueGui::HandleEvents : must World concept is valid" )

        if pData.bEnterState:
            # READY, RUN, FINISH 상태가 아니라면 해제한다.
            if pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY or pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN or pData.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
                if not m_bCreate:
                    # 참가자라면 리턴
                    pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
                    if pMember:
                        return

                    # 싱글 플레이 중이라면 리턴
                    if not pTBWorldConcept.IsPartyBattle():
                        return

                    # Team Info가 들어오면 생성한다.
                    CreateMemberGui()

            else:
                if m_bCreate:
                    DestroyMemberGui()
    elif msg.Id == g_EventFinalMatchStateUpdate:
        pData = SNtlEventFinalMatchStateUpdate( msg.pData )
        pTBWorldConcept = CNtlWorldConceptTB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_T_BUDOKAI ) )
        DBO_ASSERT( pTBWorldConcept, "CTBMatchTeamObBlueGui::HandleEvents : must World concept is valid" )

        if pData.bEnterState:
            # READY, RUN, FINISH 상태가 아니라면 해제한다.
            if pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY or pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN or pData.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
                if not m_bCreate:
                    # 참가자라면 리턴
                    pMember = pTBWorldConcept.FindMember( Logic_GetAvatarHandle() )
                    if pMember:
                        return

                    # 싱글 플레이 중이라면 리턴
                    if not pTBWorldConcept.IsPartyBattle():
                        return

                    # Team Info가 들어오면 생성한다.
                    CreateMemberGui()
            else:
                if m_bCreate:
                    DestroyMemberGui()
