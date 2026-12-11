# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLRankBattle.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLRankBattle.cpp` (575 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)

from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlRankBattle import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)

from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)
from GUISoundDefine import *  # noqa: F403 (it is fine)

from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlWorldConceptRB import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

def __init__(self):
    m_mapMyTeam.clear()
    m_mapEnemyTeam.clear()

    Init()

def __del__(self):
    m_mapMyTeam.clear()
    m_mapEnemyTeam.clear()

def Init(self) -> None:
    m_eResult = NONE
    m_bRoomOwner = False
    SetRBRequestState( RB_REQUEST_STATE_NONE )
    m_pTblDat = None

    m_nMyTeamWinScore = 0
    m_nEnemyTeamWinScore = 0

    .ZeroMemory( m_myRankScore, len( sRANKBATTLE_SCORE_INFO ) )

def ResetMatchData(self) -> None:
    m_eResult = NONE
    m_bRoomOwner = False
    SetRBRequestState( RB_REQUEST_STATE_NONE )
    m_pTblDat = None

    m_nMyTeamWinScore = 0
    m_nEnemyTeamWinScore = 0

def Create(self) -> "RwBool":
    pInfo = GetNtlSLGlobal().GetAvatarInfo()
    if pInfo:
        memcpy( m_myRankScore, pInfo.sRankBattleScoreInfo, len( sRANKBATTLE_SCORE_INFO ) )

    LinkMsg( g_EventRBJoin, (const RwChar*)0, 0x9000 )
    #LinkMsg( g_EventRBMatch, (const RwChar*)0, 0x9000 );
    LinkMsg( g_EventRBBattleStateUpdate, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBBattleTeamInfo, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBBattlePlayerState, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBBattleKillScoreUpdate, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBBattleStageFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBBattleMatchFinish, (const RwChar*)0, 0x9000 )
    LinkMsg( g_EventRBTotalScoreUpdate, (const RwChar*)0, 0x9000 )
    #LinkMsg( g_EventRBBattleEnd, (const RwChar*)0, 0x9000 );
    LinkMsg( g_EventCharRankPointResetNfy, (const RwChar*)0, 0x9000 )

    return True

def Destroy(self) -> None:
    UnLinkMsg( g_EventRBJoin )
    #UnLinkMsg( g_EventRBMatch );
    UnLinkMsg( g_EventRBBattleStateUpdate )
    UnLinkMsg( g_EventRBBattleTeamInfo )
    UnLinkMsg( g_EventRBBattlePlayerState )
    UnLinkMsg( g_EventRBBattleKillScoreUpdate )
    UnLinkMsg( g_EventRBBattleStageFinish )
    UnLinkMsg( g_EventRBBattleMatchFinish )
    UnLinkMsg( g_EventRBTotalScoreUpdate )
    #UnLinkMsg( g_EventRBBattleEnd );
    UnLinkMsg( g_EventCharRankPointResetNfy )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventRBBattleTeamInfo:
        NTL_ASSERT( m_pTblDat, "CNtlRankBattle::HandleEvent : Room doesn't have valid tblidx" )

        pData = SNtlEventRBBattleTeamInfo( msg.pData )
        pMemberInfo = sRANKBATTLE_MATCH_MEMBER_INFO( pData.pMemberList )

        m_mapMyTeam.clear()
        m_mapEnemyTeam.clear()

        # peessitemp : 임시. 나중에 Myteam EnemyTeam 구조 자체를 바꾼다.
        m_bRoomOwner = False
        for i in range(0, pData.byCount):
            if pMemberInfo[i].hPc == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                if pMemberInfo[i].byTeam == RANKBATTLE_TEAM_OWNER:
                    m_bRoomOwner = True
        #

        for i in range(0, pData.byCount):
            stRBMemberInfo: "stRankBattleMember" = None
            stRBMemberInfo.hSerial = pMemberInfo[i].hPc
            stRBMemberInfo.byState = pMemberInfo[i].byState

            if m_bRoomOwner:
                if pMemberInfo[i].byTeam == RANKBATTLE_TEAM_OWNER:
                    m_mapMyTeam[pMemberInfo[i].hPc] = stRBMemberInfo
                elif pMemberInfo[i].byTeam == RANKBATTLE_TEAM_CHALLENGER:
                    m_mapEnemyTeam[pMemberInfo[i].hPc] = stRBMemberInfo
                else:
                    NTL_ASSERTFAIL( "CNtlRankBattle::HandleEvent : Wrong Team Info" )
            else:
                if pMemberInfo[i].byTeam == RANKBATTLE_TEAM_OWNER:
                    m_mapEnemyTeam[pMemberInfo[i].hPc] = stRBMemberInfo
                elif pMemberInfo[i].byTeam == RANKBATTLE_TEAM_CHALLENGER:
                    m_mapMyTeam[pMemberInfo[i].hPc] = stRBMemberInfo
                else:
                    NTL_ASSERTFAIL( "CNtlRankBattle::HandleEvent : Wrong Team Info" )

        if m_pTblDat.byBattleMode == RANKBATTLE_MODE_PARTY:
            if m_bRoomOwner:
                m_MyTeamName = pData.wcOwnerPartyName
                m_EnemyTeamName = pData.wcChallengerPartyName
            else:
                m_MyTeamName = pData.wcChallengerPartyName
                m_EnemyTeamName = pData.wcOwnerPartyName

        m_nBlueTeamStraightWinScore = pData.wStraightWinCount
        m_nBlueTeamPerfectWinScore = pData.wPerfectWinCount

        SetRBRequestState( RB_REQUEST_STATE_IN_MATCH )
    elif msg.Id == g_EventRBJoin:
        pJoinData = SNtlEventRBJoin( msg.pData )

        if pJoinData.eType == SNtlEventRBJoin.STATE_JOIN:
            SetRBRequestState( RB_REQUEST_STATE_REQUEST )
            SetTblData( pJoinData.tblidx )
        elif pJoinData.eType == SNtlEventRBJoin.STATE_LEAVE:
            SetRBRequestState( RB_REQUEST_STATE_NONE )
            ResetMatchData()
        elif pJoinData.eType == SNtlEventRBJoin.STATE_START:
            pass  # TODO(snake): port the rest of this
            #if( pJoinData->wResultCode == GAME_SUCCESS )
            #	SetRBRequestState( RB_REQUEST_STATE_WAIT_MATCH );
        elif pJoinData.eType == SNtlEventRBJoin.STATE_CANCELED:
            SetRBRequestState( RB_REQUEST_STATE_NONE )
            ResetMatchData()
    #else if( msg.Id == g_EventRBRoom )
    #{
    #	SNtlEventRBRoom* pRoomData = reinterpret_cast<SNtlEventRBRoom*>( msg.pData );
    #
    #	if( pRoomData->type == SNtlEventRBRoom::ROOM_CREATE ||
    #		pRoomData->type == SNtlEventRBRoom::ROOM_JOIN_OWNER )
    #	{
    #		m_bRoomOwner = TRUE;
    #		SetTblData( pRoomData->tblidx );
    #		SetRBRequestState( RB_REQUEST_STATE_REQUEST );
    #	}
    #	else if( pRoomData->type == SNtlEventRBRoom::ROOM_CHALLENGE ||
    #			 pRoomData->type == SNtlEventRBRoom::ROOM_JOIN_CHALLENGE )
    #	{
    #		m_bRoomOwner = FALSE;
    #		SetTblData( pRoomData->tblidx );
    #		SetRBRequestState( RB_REQUEST_STATE_REQUEST );
    #	}
    #	else if( pRoomData->type == SNtlEventRBRoom::ROOM_LEAVE )
    #	{
    #		Init();
    #	}
    #}
    elif msg.Id == g_EventRBBattleStateUpdate:
        pRBWorldConcept = CNtlWorldConceptRB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_RANK_BATTLE ) )
        #NTL_ASSERT( pRBWorldConcept, "CNtlRankBattle::HandleEvents : must World concept is valid" );
        if not pRBWorldConcept:
            DBO_WARNING_MESSAGE( "CNtlRankBattle : g_EventRBBattleStateUpdate, no world concept. critical error" )

            byServerState = 0, byClientState = 0
            chState = [None] * 124  # was char[124]
            CNtlSLEventGenerator.SobGetState( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), byServerState, byClientState, chState)
            DBO_WARNING_MESSAGE( "AvatarServerState = " << byServerState << " , AvatarClientState = " << byClientState )

            return

        pData = SNtlEventRBBattleStateUpdate( msg.pData )
        pRBWorldConcept.ChangeRBState( pData.byBattleState )

        # Enter the name here ... assuming all objects are loaded at this time.
        if pData.byBattleState == RANKBATTLE_BATTLESTATE_DIRECTION:
            pSobObj = None

            it: "MAP_RBMEMBER_ITER" = None
            for it in range(m_mapMyTeam.begin(), m_mapMyTeam.end()):
                pMemberData = &(*it).second

                if pMemberData.byState == RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    continue

                pSobObj = GetNtlSobManager().GetSobObject( pMemberData.hSerial )
                NTL_ASSERT( pSobObj, "CNtlRankBattle::HandleEvents::DIRECTION : TeamInfo Handle is Null" )
                pPlayerAttr = CNtlSobPlayerAttr( pSobObj.GetSobAttr() )

                pMemberData.wstrName = Logic_GetName( pSobObj )
                pMemberData.byClass = pPlayerAttr.GetPcTbl().byClass

            for it in range(m_mapEnemyTeam.begin(), m_mapEnemyTeam.end()):
                pMemberData = &(*it).second

                if pMemberData.byState == RANKBATTLE_MEMBER_STATE_NOAPPLY:
                    continue

                pSobObj = GetNtlSobManager().GetSobObject( pMemberData.hSerial )
                NTL_ASSERT( pSobObj, "CNtlRankBattle::HandleEvents::DIRECTION : TeamInfo Handle is Null" )
                pPlayerAttr = CNtlSobPlayerAttr( pSobObj.GetSobAttr() )

                pMemberData.wstrName = Logic_GetName( pSobObj )
                pMemberData.byClass = pPlayerAttr.GetPcTbl().byClass

            if m_pTblDat.byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
                pSobObj = GetNtlSobManager().GetSobObject( GetNtlSLGlobal().GetSobAvatar().GetSerialID() )
                NTL_ASSERT( pSobObj, "CNtlRankBattle::HandleEvents : Avatar is Null" )
                m_MyTeamName = Logic_GetName( pSobObj )

                if m_mapEnemyTeam.size():
                    pMemberData = &(*m_mapEnemyTeam.begin()).second
                    if pMemberData.byState != RANKBATTLE_MEMBER_STATE_NOAPPLY:
                        pSobObj = GetNtlSobManager().GetSobObject( (*m_mapEnemyTeam.begin()).first )
                        NTL_ASSERT( pSobObj, "CNtlRankBattle::HandleEvents : EnemyTeam FirstMember is Null" )
                        m_EnemyTeamName = Logic_GetName( pSobObj )

            if m_pTblDat.byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
                CNtlSLEventGenerator.TSRankBattle( m_pTblDat.tblidx, eRB_COND_FLAG_PRIVATE_ENTER )
            else:
                CNtlSLEventGenerator.TSRankBattle( m_pTblDat.tblidx, eRB_COND_FLAG_PARTY_ENTER )
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
            #
            # sNtlSoundPlayParameta tSoundParam;
            # tSoundParam.iChannelGroup	= CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE;
            # tSoundParam.pcFileName		= GSD_JINGLE_PVP_START;
            # GetSoundManager()->Play(&tSoundParam);
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_PARTY_RANKBATTLE_BGM)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_START_PRIVATE_RANKBATTLE_BGM)
        elif pData.byBattleState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_JINGLE_PVP_END
            GetSoundManager().Play(tSoundParam)

            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_PARTY_RANKBATTLE_BGM)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_END_PRIVATE_RANKBATTLE_BGM)
    #else if( msg.Id == g_EventRBMatch )
    #{
    #	SNtlEventRBMatch* pMatchData = reinterpret_cast<SNtlEventRBMatch*>( msg.pData );

    #	if( pMatchData->type == SNtlEventRBMatch::MATCH_READY )
    #		SetRBRequestState( RB_REQUEST_STATE_WAIT_MATCH );
    #}
    elif msg.Id == g_EventRBBattleMatchFinish:
        pMatchFinish = SNtlEventRBBattleMatchFinish( msg.pData )
        pMatchResultData = sRANKBATTLE_MATCH_FINISH_INFO( pMatchFinish.pMatchResult )

        if IsRoomOwner():
            if pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_WIN_OWNER:
                m_eResult = WIN
            elif pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_WIN_CHALLENGER:
                m_eResult = LOSE
            elif pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_DRAW:
                m_eResult = DRAW
            else:
                m_eResult = NONE
        else:
            if pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_WIN_OWNER:
                m_eResult = LOSE
            elif pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_WIN_CHALLENGER:
                m_eResult = WIN
            elif pMatchResultData.byMatchWinner == RANKBATTLE_MATCH_DRAW:
                m_eResult = DRAW
            else:
                m_eResult = NONE

        if m_eResult == WIN:
            if m_pTblDat.byBattleMode == RANKBATTLE_MODE_INDIVIDUAL:
                CNtlSLEventGenerator.TSRankBattle( m_pTblDat.tblidx, eRB_COND_FLAG_PRIVATE_WIN )
            else:
                CNtlSLEventGenerator.TSRankBattle( m_pTblDat.tblidx, eRB_COND_FLAG_PARTY_WIN )
    elif msg.Id == g_EventRBBattlePlayerState:
        pPlayerState = SNtlEventRBBattlePlayerState( msg.pData )

        pMemberData = FindMemberData( pPlayerState.hSerial )
        #NTL_ASSERT( pMemberData, "CNtlRankBattle::GetRankBattleMemberBySerial : There is no matched data" );

        if pMemberData:
            pMemberData.byState = pPlayerState.byState
        else:
            pRBWorldConcept = CNtlWorldConceptRB( GetNtlWorldConcept().GetWorldConceptController( WORLD_PLAY_RANK_BATTLE ) )
            eRBState = -1

            if pRBWorldConcept:
                eRBState = pRBWorldConcept.GetRBState()

            byServerState = 0, byClientState = 0
            chState = [None] * 124  # was char[124]
            CNtlSLEventGenerator.SobGetState( GetNtlSLGlobal().GetSobAvatar().GetSerialID(), byServerState, byClientState, chState)

            DBO_WARNING_MESSAGE( "g_EventRBBattlePlayerStaet : Invalid MemberData in State [" << eRBState << "]" )
            DBO_WARNING_MESSAGE("AvatarServerState = " << byServerState << " , AvatarClientState = " << byClientState )
        # DebugInfo
        ##ifndef NDEBUG
        #		WCHAR buf[256];
        #		WCHAR* szState;
        #
        #		switch( pPlayerState->byState )
        #		{
        #		case RANKBATTLE_MEMBER_STATE_NONE : szState = L"NONE"; break;
        #		case RANKBATTLE_MEMBER_STATE_NORMAL : szState = L"NORMAL"; break;
        #		case RANKBATTLE_MEMBER_STATE_FAINT : szState = L"FAINT"; break;
        #		case RANKBATTLE_MEMBER_STATE_OUTOFAREA : szState = L"OUTOFAREA"; break;
        #		case RANKBATTLE_MEMBER_STATE_GIVEUP : szState = L"GIVEUP"; break;
        #		case RANKBATTLE_MEMBER_STATE_NOAPPLY : szState = L"NOAPPLY"; break;
        #		default: szState = L"ERROR"; break;
        #		}
        #
        #		CNtlSobPlayer* pPlayer = reinterpret_cast<CNtlSobPlayer*>( GetNtlSobManager()->GetSobObject( pPlayerState->hSerial ) );
        #		if( pPlayer )
        #		{
        #			swprintf_s( buf, 256, L"GU_RANKBATTLE_PLAYER_STATE_NFY\\n%s : [ %s state ]", Logic_GetName( pPlayer ), szState );
        #			CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_WARN );
        #		}
        ##endif
    elif msg.Id == g_EventRBBattleKillScoreUpdate:
        pass  # TODO(snake): port the rest of this
        #SNtlEventRBBattleKillScoreUpdate* pData = reinterpret_cast<SNtlEventRBBattleKillScoreUpdate*>( msg.pData );

        ##ifndef NDEBUG
        #		WCHAR buf[256];
        #		swprintf_s( buf, 256, L"GU_RANKBATTLE_KILLSCORE_UPDATE_NFY\\nOwnerKill : %u, ChallengerKill : %u", pData->byOwnerKillScore, pData->byChallengerKillScore );
        #		CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_WARN );
        ##endif
    elif msg.Id == g_EventRBBattleStageFinish:
        pData = SNtlEventRBBattleStageFinish( msg.pData )
        pScore = sRANKBATTLE_SCORE( pData.pStageScoreData )

        if m_bRoomOwner:
            m_nMyTeamWinScore = pScore.byOwner
            m_nEnemyTeamWinScore = pScore.byChallenger
        else:
            m_nMyTeamWinScore = pScore.byChallenger
            m_nEnemyTeamWinScore = pScore.byOwner

        ##ifndef NDEBUG
        #		WCHAR buf[256];
        #		swprintf_s( buf, 256, L"GU_RANKBATTLE_BATTLE_STAGE_FINISH_NFY\\nOwner : %u, Challenger : %u", pScore->byOwner, pScore->byChallenger );
        #		CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_WARN );
        ##endif
    elif msg.Id == g_EventRBTotalScoreUpdate:
        pData = SNtlEventRBTotalScoreUpdate( msg.pData )
        pTotalScore = sRANKBATTLE_SCORE_INFO( pData.pTotalScoreData )

        memcpy( m_myRankScore, pTotalScore, len( sRANKBATTLE_SCORE_INFO ) )

        ##ifndef NDEBUG
        #		WCHAR buf[256];
        #		swprintf_s( buf, 256, L"GU_RANKBATTLE_TOTAL_SCORE_NFY\\n BM:%u MSW:%u, SW:%u, MSKO:%u, SKO:%u, WC:%u, DC:%u, LC:%u, P:%f",
        #			pData->byBattleMode, pTotalScore->wMaxStraightWin, pTotalScore->wStraightWin, pTotalScore->wMaxStraightKOWin, pTotalScore->wStraightKOWin,
        #			pTotalScore->dwWin, pTotalScore->dwDraw, pTotalScore->dwLose, pTotalScore->fPoint );
        #		CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_WARN );
        ##endif
    # 랭크 포인트 초기화
    elif msg.Id == g_EventCharRankPointResetNfy:
        m_myRankScore.fPoint = 0.0
    #else if( msg.Id == g_EventRBBattleEnd )
    #{
    #	// 방의 승계는 이곳에서 정한다.
    #	SNtlEventRBBattleEnd* pData = reinterpret_cast<SNtlEventRBBattleEnd*>( msg.pData );

    #	if( pData->byWinner == RANKBATTLE_MATCH_WIN_CHALLENGER )
    #	{
    #		if( IsRoomOwner() )
    #			m_bRoomOwner = FALSE;
    #		else
    #			m_bRoomOwner = TRUE;
    #	}

    #	// 일단 요청상태로 변경. 진팀은 자동으로 RoomLeave에서 리셋된다.
    #	SetRBRequestState( RB_REQUEST_STATE_REQUEST );
    #}

def IsAttackableEnemy(self, hSerialId) -> "RwBool":
    it = m_mapEnemyTeam.find( hSerialId )

    if it == m_mapEnemyTeam.end():
        return False

    if (*it).second.byState == RANKBATTLE_MEMBER_STATE_ATTACKABLE:
        return True

    return False

def GetNearAttackableEnemy(self, pActor) -> "CNtlSobActor":
    it: "MAP_RBMEMBER_ITER" = None

    RwReal fLen, fMinLen = FLT_MAX
    vPos = pActor.GetPosition()
    RwV3d vSub, vTarPos
    pTargetActor = None
    pSobActor: "CNtlSobActor" = None

    for it in range(m_mapEnemyTeam.begin(), m_mapEnemyTeam.end()):
        if (*it).second.byState != RANKBATTLE_MEMBER_STATE_ATTACKABLE:
            continue

        pSobActor = CNtlSobActor( GetNtlSobManager().GetSobObject( (*it).second.hSerial ) )

        if not Logic_CanTargetted(pSobActor) or not Logic_CanAttacked(pSobActor):
            continue

        vTarPos = pSobActor.GetPosition()
        RwV3dSubMacro( vSub, vTarPos, vPos )
        fLen = RwV3dLength( vSub )

        if fLen > 50.0:
            continue

        if fLen < fMinLen:
            fMinLen = fLen
            pTargetActor = pSobActor

    return pTargetActor

def SetTblData(self, tblidx) -> None:
    if tblidx == INVALID_SERIAL_ID:
        m_pTblDat = None
    else:
        m_pTblDat = sRANKBATTLE_TBLDAT( API_GetTableContainer().GetRankBattleTable().FindData( tblidx ) )

def IsPartyBattle(self, arg1) -> "RwBool":
    if not m_pTblDat:
        return False

    return m_pTblDat.byBattleMode

def IsEnableRBBoard(self, arg1) -> "RwBool":
    if GetRBRequestState() == RB_REQUEST_STATE_WAIT_MATCH or GetRBRequestState() == RB_REQUEST_STATE_IN_MATCH:
        return False
    else:
        return True

def FindMemberData(self, hSerialID) -> "CNtlRankBattle.stRankBattleMember":
    it = m_mapMyTeam.find( hSerialID )

    if it == m_mapMyTeam.end():
        it = m_mapEnemyTeam.find( hSerialID )

        if it == m_mapEnemyTeam.end():
            return None

    return &(*it).second
