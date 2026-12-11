# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/RBDirectionGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/RBDirectionGui.cpp` (333 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from RBDirectionGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)

# client
from DboGlobal import *  # noqa: F403 (it is fine)

RB_DIRECT_BASIS_WIDTH = 1024
RB_DIRECT_BASIS_HEIGHT = 768

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_bFirstStageReady = True

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, arg1) -> "RwBool":
    NTL_FUNCTION( "CRBBoardGui::Create" )

    if not CNtlPLGui.Create( "", "", "gui\\RBDirection.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )

    m_pdlgDirection = (gui.CDialog*)GetComponent( "dlgDirection" )
    m_pflaTitle = (gui.CFlash*)GetComponent( "flaTitle" )
    m_pflaKameTeam = (gui.CFlash*)GetComponent( "flaKameTeam" )
    m_pflaTsuruTeam = (gui.CFlash*)GetComponent( "flaTsuruTeam" )
    m_pflaVS = (gui.CFlash*)GetComponent( "flaVS" )

    m_stScore.Create((gui.CFlash*)GetComponent( "flaScore" ) )

    m_rtOriginalTitle = m_pflaTitle.GetPosition()
    m_rtOriginalKameTeam = m_pflaKameTeam.GetPosition()
    m_rtOriginalTsuruTeam = m_pflaTsuruTeam.GetPosition()
    m_rtOriginalVS = m_pflaVS.GetPosition()

    m_slotTitleMovieEnd = m_pflaTitle.SigMovieEnd().Connect( self, CRBDirectionGui.OnTitleMovieEnd )
    m_slotKameTeamMovieEnd = m_pflaKameTeam.SigMovieEnd().Connect( self, CRBDirectionGui.OnKameTeamMovieEnd )
    m_slotTsuruTeamMovieEnd = m_pflaTsuruTeam.SigMovieEnd().Connect( self, CRBDirectionGui.OnTsuruTeamMovieEnd )

    buf = [None] * 256  # was RwChar[256]
    for i in range(0, MAX_TEAM_MEMBER):
        sprintf_s( buf, 256, "flaKameTeamMember%d", i + 1 )
        m_pflaKameTeamMember[i] = (gui.CFlash*)GetComponent( buf )
        m_rtOriginalKameTeamMember[i] = m_pflaKameTeamMember[i].GetPosition()
        m_slotKameTeamMemberMovieEnd[i] = m_pflaKameTeamMember[i].SigMovieEnd().Connect( self, CRBDirectionGui.OnKameTeamMemberMovieEnd )

        sprintf_s( buf, 256, "flaTsuruTeamMember%d", i + 1 )
        m_pflaTsuruTeamMember[i] = (gui.CFlash*)GetComponent( buf )
        m_rtOriginalTsuruTeamMember[i] = m_pflaTsuruTeamMember[i].GetPosition()
        m_slotTsuruTeamMemberMovieEnd[i] = m_pflaTsuruTeamMember[i].SigMovieEnd().Connect( self, CRBDirectionGui.OnTsuruTeamMemberMovieEnd )

    LinkMsg( g_EventRBBattleStateUpdate )
    LinkMsg( g_EventRBBattleStageFinish )
    LinkMsg( g_EventResize )

    Show( True )
    m_pdlgDirection.Show( False )

    GetNtlGuiManager().AddUpdateFunc(self)

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    m_stScore.Destroy()

    GetNtlGuiManager().RemoveUpdateFunc( self )

    for i in range(0, MAX_TEAM_MEMBER):
        m_pflaKameTeamMember[i].Unload()
        m_pflaTsuruTeamMember[i].Unload()

    UnLinkMsg( g_EventRBBattleStateUpdate )
    UnLinkMsg( g_EventRBBattleStageFinish )
    UnLinkMsg( g_EventResize )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def Update(self, fElapsed) -> "VOID":
    if m_pdlgDirection.IsVisible():
        if m_pflaTitle.IsVisible():
            m_pflaTitle.Update(fElapsed)

        if m_pflaKameTeam.IsVisible():
            m_pflaKameTeam.Update(fElapsed)

        if m_pflaTsuruTeam.IsVisible():
            m_pflaTsuruTeam.Update(fElapsed)

        if m_pflaVS.IsVisible():
            m_pflaVS.Update(fElapsed)


        for i in range(0, MAX_TEAM_MEMBER):
            if m_pflaKameTeamMember[i].IsVisible():
                m_pflaKameTeamMember[i].Update(fElapsed)

            if m_pflaTsuruTeamMember[i].IsVisible():
                m_pflaTsuruTeamMember[i].Update(fElapsed)

    m_stScore.Update(fElapsed)

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRBBattleStateUpdate:
        pData = SNtlEventRBBattleStateUpdate( msg.pData )

        if pData.byBattleState == RANKBATTLE_BATTLESTATE_DIRECTION:
            # Set position
            ReCalcPosition(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

            pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()
            it: "CNtlRankBattle.MAP_RBMEMBER_ITER" = None
            i: "RwInt32" = None

            while True:  # was: for(i = 0, it = pRankBattle->GetBlueTeamMap()->begin(); it != pRankBattle->GetBlueTeamMap()->end(); ++i, ++it)  TODO(snake): figure out what this loop does
                pData = &(*it).second
                m_pflaKameTeamMember[i].SetVariable("Text_Box01.text", pData.wstrName.c_str())

            while True:  # was: for(i = 0, it = pRankBattle->GetRedTeamMap()->begin(); it != pRankBattle->GetRedTeamMap()->end(); ++i, ++it)  TODO(snake): figure out what this loop does
                pData = &(*it).second
                m_pflaTsuruTeamMember[i].SetVariable("Text_Box01.text", pData.wstrName.c_str())

            # Direction Show
            m_pdlgDirection.Show(True)

            m_pflaKameTeam.Show(False)
            m_pflaTsuruTeam.Show(False)
            m_pflaVS.Show(False)

            m_pflaKameTeam.PlayMovie(False)
            m_pflaTsuruTeam.PlayMovie(False)
            m_pflaVS.PlayMovie(False)

            for i in range(0, MAX_TEAM_MEMBER):
                m_pflaKameTeamMember[i].Show(False)
                m_pflaTsuruTeamMember[i].Show(False)
                m_pflaKameTeamMember[i].PlayMovie(False)
                m_pflaTsuruTeamMember[i].PlayMovie(False)

            m_pflaTitle.Show(True)
            m_pflaTitle.PlayMovie(True)
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
            if m_bFirstStageReady:
                m_pdlgDirection.Show( False )
                m_bFirstStageReady = False
            else:
                m_stScore.EndMovie()
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_READY:
            if m_bFirstStageReady:
                m_pdlgDirection.Show(False)
                m_bFirstStageReady = False
            else:
                m_stScore.EndMovie()
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
            pass  # TODO(snake): port the rest of this
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_MATCH_FINISH:
            m_stScore.EndMovie()
    elif msg.Id == g_EventRBBattleStageFinish:
        pData = SNtlEventRBBattleStageFinish( msg.pData )
        pScore = sRANKBATTLE_SCORE( pData.pStageScoreData )

        m_stScore.StartMovie()
        m_stScore.SetScore(pScore.byOwner, pScore.byChallenger)

    elif msg.Id == g_EventResize:
        pData = SNtlPLEventResize( msg.pData )
        ReCalcPosition( pData.iWidht, pData.iHeight )

def SizePosCalculation(self, pComponent, rtOriginal, nScreenWidth, nScreenHeight) -> "VOID":
    rtRect: "CRectangle" = None

    rtRect.SetRectWH( nScreenWidth * rtOriginal.left / RB_DIRECT_BASIS_WIDTH, nScreenHeight * rtOriginal.top / RB_DIRECT_BASIS_HEIGHT, nScreenWidth * rtOriginal.GetWidth() / RB_DIRECT_BASIS_WIDTH, nScreenHeight * rtOriginal.GetHeight() / RB_DIRECT_BASIS_HEIGHT )

    pComponent.SetPosition( rtRect )

def ReCalcPosition(self, nScreenWidth, nScreenHeight) -> "VOID":
    SizePosCalculation( m_pflaTitle, m_rtOriginalTitle, nScreenWidth, nScreenHeight )
    SizePosCalculation( m_pflaKameTeam, m_rtOriginalKameTeam, nScreenWidth, nScreenHeight )
    SizePosCalculation( m_pflaTsuruTeam, m_rtOriginalTsuruTeam, nScreenWidth, nScreenHeight )
    SizePosCalculation( m_pflaVS, m_rtOriginalVS, nScreenWidth, nScreenHeight )

    for i in range(0, MAX_TEAM_MEMBER):
        SizePosCalculation( m_pflaKameTeamMember[i], m_rtOriginalKameTeamMember[i], nScreenWidth, nScreenHeight )
        SizePosCalculation( m_pflaTsuruTeamMember[i], m_rtOriginalTsuruTeamMember[i], nScreenWidth, nScreenHeight )

    m_stScore.ReCalcPosition( nScreenWidth, nScreenHeight )
    m_pThis.SetSize( nScreenWidth, nScreenHeight )

def OnTitleMovieEnd(self, pComponent) -> "VOID":
    m_pflaTsuruTeam.Show(True)
    m_pflaTsuruTeam.PlayMovie(True)

def OnKameTeamMovieEnd(self, pComponent) -> "VOID":
    m_pflaKameTeamMember[0].Show(True)
    m_pflaKameTeamMember[0].PlayMovie(True)

def OnTsuruTeamMovieEnd(self, pComponent) -> "VOID":
    m_pflaTsuruTeamMember[0].Show(True)
    m_pflaTsuruTeamMember[0].PlayMovie(True)

def OnKameTeamMemberMovieEnd(self, pComponent) -> "VOID":
    i: "RwUInt32" = None
    for i in range(0, MAX_TEAM_MEMBER):
        if pComponent == m_pflaKameTeamMember[i]:
            i += 1  # i는 다음에 플레이 되는 인덱스
            break

    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if pRankBattle.GetBlueTeamMap().size() <= i:
        m_pflaVS.Show(True)
        m_pflaVS.PlayMovie(True)
    else:
        m_pflaKameTeamMember[i].Show(True)
        m_pflaKameTeamMember[i].PlayMovie(True)

def OnTsuruTeamMemberMovieEnd(self, pComponent) -> "VOID":
    i: "RwUInt32" = None
    for i in range(0, MAX_TEAM_MEMBER):
        if pComponent == m_pflaTsuruTeamMember[i]:
            i += 1  # i는 다음에 플레이 되는 인덱스
            break

    pRankBattle = GetNtlSLGlobal().GetSobAvatar().GetRankBattle()

    if pRankBattle.GetRedTeamMap().size() <= i:
        m_pflaKameTeam.Show(True)
        m_pflaKameTeam.PlayMovie(True)
    else:
        m_pflaTsuruTeamMember[i].Show(True)
        m_pflaTsuruTeamMember[i].PlayMovie(True)
