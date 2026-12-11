# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTB.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTB.cpp` (1199 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptTB import *  # noqa: F403 (it is fine)

# shared
from WorldTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

from PCTable import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLTBudokai import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pMatchTblDat = None
    m_eMatchType = INVALID_MATCHWORLD_TYPE
    m_eMatchState = INVALID_BYTE
    m_bEnterState = False
    m_wMyTeamType = INVALID_WORD
    m_byMatchDepth = INVALID_BYTE
    m_byMatchIndex = INVALID_BYTE
    StateUpdate = CNtlWorldConceptTB.UpdateState_Null

def __del__(self):
    ClearMemberData()

def IsEnableAction(self, eAction) -> "RwBool":
    # 각 상태에 맞게 세팅
    match eAction:
        case E_ACTION_CAN_COMMUNICATION:
            case E_ACTION_CHANGE_HEADING:
                case E_ACTION_CHARGING:
                    case E_ACTION_CAMERA_CONTROL:
                        case E_ACTION_MOVE:
                            case E_ACTION_PICK_WORLD:
                                case E_ACTION_PICK_OBJECT:
                                    case E_ACTION_TARGETTING:
                                        case E_ACTION_LOOTING:
                                            case E_ACTION_ATTACK:
                                                if m_eMatchType == MATCHWORLD_TYPE_MINOR_MATCH and m_eMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN or m_eMatchType == MATCHWORLD_TYPE_MINOR_MATCH and m_eMatchState == BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH or m_eMatchType == MATCHWORLD_TYPE_MAJOR_MATCH and m_eMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN or m_eMatchType == MATCHWORLD_TYPE_FINAL_MATCH and m_eMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
                                                    return True
        else:
            return False

    return False

def Update(self, fElapsed) -> None:
    (self.*StateUpdate)( fElapsed )

def ChangeState(self, eState) -> None:
    CNtlWorldConceptController.ChangeState( eState )

    match eState:
        case WORLD_STATE_ENTER:
            # WorldConcept 초기에 해야할 세팅. 혹은 생성자.
            # 여기서 테이블을 읽어서 현재 월드타입을 세팅해야함.
            break
        case WORLD_STATE_EXIT:
            # WorldConcept 마지막에 해야할 세팅. 혹은 소멸자.
            CNtlWorldConceptController.ChangeState( WORLD_STATE_NONE )
        break

def ChangeTBType(self, eTBType) -> None:
    m_eMatchType = eTBType

def ChangeTBState(self, eTBState, bEnterState) -> None:
    if bEnterState:
        match m_eMatchType:
            case MATCHWORLD_TYPE_MINOR_MATCH:
                match eTBState:
                    case BUDOKAI_MINORMATCH_STATE_NONE:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_None
                        break
                    case BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_WaitMinorMatch
                        break
                    case BUDOKAI_MINORMATCH_STATE_WAIT:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Wait
                        break
                    case BUDOKAI_MINORMATCH_STATE_DIRECTION:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Direction
                        break
                    case BUDOKAI_MINORMATCH_STATE_MATCH_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Match_Ready
                        break
                    case BUDOKAI_MINORMATCH_STATE_STAGE_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Stage_Ready
                        break
                    case BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Stage_Run
                        break
                    case BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Stage_Finish
                        break
                    case BUDOKAI_MINORMATCH_STATE_MATCH_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MinorMatch_Match_Finish
                        break
                    case BUDOKAI_MINORMATCH_STATE_END:
                        &CNtlWorldConceptTB.UpdateState_MinorMatch_End
                        break
                    case _:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_Null
                        break
            break
            case MATCHWORLD_TYPE_MAJOR_MATCH:
                match eTBState:
                    case BUDOKAI_MAJORMATCH_STATE_NONE:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_None
                        break
                    case BUDOKAI_MAJORMATCH_STATE_WAIT:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Wait
                        break
                    case BUDOKAI_MAJORMATCH_STATE_DIRECTION:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Direction
                        break
                    case BUDOKAI_MAJORMATCH_STATE_MATCH_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Match_Ready
                        break
                    case BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Stage_Ready
                        break
                    case BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Stage_Run
                        break
                    case BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Stage_Finish
                        break
                    case BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_MajorMatch_Match_Finish
                        break
                    case BUDOKAI_MAJORMATCH_STATE_END:
                        &CNtlWorldConceptTB.UpdateState_MajorMatch_End
                        break
                    case _:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_Null
                        break
            break
            case MATCHWORLD_TYPE_FINAL_MATCH:
                match eTBState:
                    case BUDOKAI_FINALMATCH_STATE_NONE:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_None
                        break
                    case BUDOKAI_FINALMATCH_STATE_WAIT:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Wait
                        break
                    case BUDOKAI_FINALMATCH_STATE_DIRECTION:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Direction
                        break
                    case BUDOKAI_FINALMATCH_STATE_MATCH_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Match_Ready
                        break
                    case BUDOKAI_FINALMATCH_STATE_STAGE_READY:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Stage_Ready
                        break
                    case BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Stage_Run
                        break
                    case BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Stage_Finish
                        break
                    case BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Match_Finish
                        break
                    case BUDOKAI_FINALMATCH_STATE_AWARDING:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_FinalMatch_Awarding
                        break
                    case BUDOKAI_FINALMATCH_STATE_END:
                        &CNtlWorldConceptTB.UpdateState_FinalMatch_End
                        break
                    case _:
                        StateUpdate = CNtlWorldConceptTB.UpdateState_Null
                        break
            break
            case _:
                StateUpdate = CNtlWorldConceptTB.UpdateState_Null
            break

        m_eMatchState = eTBState

    m_bEnterState = bEnterState

    # #ifdef BUDOKAI_TIME_DEBUG  (preprocessor? i barely know her)
    buf = [None] * 256  # was WCHAR[256]
    szType = [ L"MINOR", L"MAJOR", L"FINAL" ]
    WCHAR* szState[MAX_MATCHWORLD_TYPE][MAX_BUDOKAI_FINALMATCH_STATE] = [ L"NONE", L"WAIT_MINORMATCH", L"WAIT", L"DIRECTION", L"MATCH_READY", L"STAGE_READY", L"STAGE_RUN", L"STAGE_FINISH", L"MATCH_FINISH", L"END", L"ERROR",
    L"NONE", L"WAIT", L"DIRECTION", L"MATCH_READY", L"STAGE_READY", L"STAGE_RUN", L"STAGE_FINISH", L"MATCH_FINISH", L"END", L"ERROR", L"ERROR",
    L"NONE", L"WAIT", L"DIRECTION", L"MATCH_READY", L"STAGE_READY", L"STAGE_RUN", L"STAGE_FINISH", L"MATCH_FINISH", L"FINAL_DIRECTION", L"AWARDING", L"END" }

    swprintf_s( buf, 256, L"((MatchStateUpdate)) Type = %s, State = %s,(%d)", szType[m_eMatchType], szState[m_eMatchType][eTBState], eTBState )
    CNtlSLEventGenerator.SysMsg( buf, SNtlEventSysStringMsg.ACTION_NOTIFY | SNtlEventSysStringMsg.TYPE_CHAT_NOTICE )
    # #endif

def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool":
    pWorldTbl = API_GetTableContainer().GetWorldTable()
    pWorldTblData = sWORLD_TBLDAT( pWorldTbl.FindData(Logic_GetActiveWorldTableId()) )
    if pWorldTblData == None:
        return True

    if pWorldTblData.byWorldRuleType != GAMERULE_MINORMATCH and pWorldTblData.byWorldRuleType != GAMERULE_MAJORMATCH and pWorldTblData.byWorldRuleType != GAMERULE_FINALMATCH:
        return True

    fOutStartX = pWorldTblData.vOutSideBattleStartLoc.x
    fOutEndX = pWorldTblData.vOutSideBattleEndLoc.x

    fOutStartZ = pWorldTblData.vOutSideBattleStartLoc.z
    fOutEndZ = pWorldTblData.vOutSideBattleEndLoc.z

    fBattleStartX = pWorldTblData.vBattleStartLoc.x
    fBattleEndX = pWorldTblData.vBattleEndLoc.x

    fBattleStartZ = pWorldTblData.vBattleStartLoc.z
    fBattleEndZ = pWorldTblData.vBattleEndLoc.z

    if fBattleStartX > fBattleEndX:
        fBattleStartX = pWorldTblData.vBattleEndLoc.x
        fBattleEndX = pWorldTblData.vBattleStartLoc.x

    if fBattleStartZ > fBattleEndZ:
        fBattleStartZ = pWorldTblData.vBattleEndLoc.z
        fBattleEndZ = pWorldTblData.vBattleStartLoc.z

    if fOutStartX > fOutEndX:
        fOutStartX = pWorldTblData.vOutSideBattleEndLoc.x
        fOutEndX = pWorldTblData.vOutSideBattleStartLoc.x

    if fOutStartZ > fOutEndZ:
        fOutStartZ = pWorldTblData.vOutSideBattleEndLoc.z
        fOutEndZ = pWorldTblData.vOutSideBattleStartLoc.z


    if pDestPos.x < fOutStartX or pDestPos.x > fOutEndX or pDestPos.z < fOutStartZ or pDestPos.z > fOutEndZ:
        return False

    vCenter: "RwV2d" = None
    vCenter.x = (fBattleEndX - fBattleStartX)/2.0 + fBattleStartX
    vCenter.y = (fBattleEndZ - fBattleStartZ)/2.0 + fBattleStartZ

    bRingOut = IsRingOut(pActor.GetSerialID())
    if bRingOut:
        if pDestPos.x >= fBattleStartX and pDestPos.x <= fBattleEndX and pDestPos.z >= fBattleStartZ and pDestPos.z <= fBattleEndZ:
            RwV2d vCurrXDelta, vCurrYDelta, vDestXDelta, vDestYDelta

            vCurrXDelta.x = vCenter.x - pPos.x
            vCurrXDelta.y = 0.0

            vCurrYDelta.x = 0.0
            vCurrYDelta.y = vCenter.y - pPos.z

            vDestXDelta.x = vCenter.x - pDestPos.x
            vDestXDelta.y = 0.0

            vDestYDelta.x = 0.0
            vDestYDelta.y = vCenter.y - pDestPos.z

            fCurrXLen = RwV2dLength(vCurrXDelta)
            fCurrYLen = RwV2dLength(vCurrYDelta)
            fDestXLen = RwV2dLength(vDestXDelta)
            fDestYLen = RwV2dLength(vDestYDelta)

            if fDestXLen <= fCurrXLen or fDestYLen <= fCurrYLen:
                return False

            return True
        else:
            return True

    return True

def CanUseSkill(self, hSerialID, uiResultCode) -> "RwBool":
    bRingOut = IsRingOut(hSerialID)

    if bRingOut:
        # result code를 적재한다.
        uiResultCode = GAME_MATCH_CAN_NOT_USE_SKILL_IN_OUTOFAREA

        return False

    return True

def IsRingOut(self, hSerialID) -> "RwBool":
    if hSerialID == INVALID_SERIAL_ID:
        return True

    pMember = FindMember( hSerialID )

    if pMember:
        if pMember.byState == MATCH_MEMBER_STATE_OUTOFAREA:
            return True

        return False

    return True

def IsAttackableEnemy(self, hSerialId) -> "RwBool":
    iter_member = m_mapMembers.find( hSerialId )

    if iter_member != m_mapMembers.end():
        pMember = iter_member.second

        if pMember.pTeam.wTeamType == GetMyTeamType():
            return False

        if pMember.byState == MATCH_MEMBER_STATE_NORMAL:
            return True

    return False


def GetNearAttackableEnemy(self, pActor) -> "CNtlSobActor":
    iter_member: "MAP_TBMEMBER_ITER" = None

    RwReal fLen, fMinLen = FLT_MAX
    vPos = pActor.GetPosition()
    RwV3d vSub, vTarPos
    pTargetActor = None
    pSobActor: "CNtlSobActor" = None

    for iter_member in range(m_mapMembers.begin(), m_mapMembers.end()):
        pMember = iter_member.second
        hSerial = pMember.hSerial

        if pMember.pTeam.wTeamType == GetMyTeamType():
            continue

        if pMember.byState != MATCH_MEMBER_STATE_NORMAL:
            continue

        pSobActor = CNtlSobActor( GetNtlSobManager().GetSobObject( hSerial ) )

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

def IsPartyBattle(self, arg1) -> "RwBool":
    if not m_pMatchTblDat:
        return False

    return m_pMatchTblDat.byBattleMode

def FindMember(self, hSerialID) -> "stTBudokaiMember":
    iter = m_mapMembers.find( hSerialID )

    if iter != m_mapMembers.end():
        return iter.second

    return None

def FindTeam(self, wTeamID) -> "stTBudokaiTeam":
    iter = m_mapTeams.find( wTeamID )

    if iter != m_mapTeams.end():
        return iter.second

    return None

def GetMyTeam(self, arg1) -> "stTBudokaiTeam":
    iter = m_mapTeams.find( m_wMyTeamType )

    if iter != m_mapTeams.end():
        return iter.second

    return None

def GetEnemyTeam(self, arg1) -> "stTBudokaiTeam":
    iter: "MAP_TBTEAM_ITER" = None

    for iter in range(m_mapTeams.begin(), m_mapTeams.end()):
        if iter.first != m_wMyTeamType:
            return iter.second

    return None

def GetBlueTeam(self, arg1) -> "stTBudokaiTeam":
    iter: "MAP_TBTEAM_ITER" = None

    for iter in range(m_mapTeams.begin(), m_mapTeams.end()):
        if IsBlueTeam( iter.first ):
            return iter.second

    return None

def GetRedTeam(self, arg1) -> "stTBudokaiTeam":
    iter: "MAP_TBTEAM_ITER" = None

    for iter in range(m_mapTeams.begin(), m_mapTeams.end()):
        if IsRedTeam( iter.first ):
            return iter.second

    return None

def MyTeamIsBlue(self, arg1) -> "RwBool":
    if m_eMatchType == MATCHWORLD_TYPE_MAJOR_MATCH or m_eMatchType == MATCHWORLD_TYPE_FINAL_MATCH:
        pMyTeam = GetMyTeam()

        if pMyTeam and IsBlueTeam( pMyTeam.wTeamType ):
            return True

    return False

def IsBlueTeam(self, wTeamType) -> "RwBool":
    if wTeamType == MATCH_TEAM_TYPE_TEAM1:
        return True

    return False

def IsRedTeam(self, wTeamType) -> "RwBool":
    if wTeamType == MATCH_TEAM_TYPE_TEAM2:
        return True

    return False

def SetMatchTbl(self, tblidx) -> None:
    if tblidx == INVALID_SERIAL_ID:
        m_pMatchTblDat = None
    else:
        m_pMatchTblDat = sRANKBATTLE_TBLDAT( API_GetTableContainer().GetRankBattleTable().FindData( tblidx ) )

def ClearMemberData(self, arg1) -> None:
    iterMember: "MAP_TBMEMBER_ITER" = None
    iterTeam: "MAP_TBTEAM_ITER" = None

    for iterMember in range(m_mapMembers.begin(), m_mapMembers.end()):
        pMember = iterMember.second
        NTL_DELETE( pMember )

    for iterTeam in range(m_mapTeams.begin(), m_mapTeams.end()):
        pTeam = iterTeam.second
        pTeam.vecpMember.clear()
        NTL_DELETE( pTeam )

    m_mapMembers.clear()
    m_mapTeams.clear()

    m_wMyTeamType = INVALID_WORD

def ResetCamera(self, arg1) -> None:
    GetNtlGameCameraManager().ResetCamera()
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vDir = pSobAvatar.GetDirection()
    fRotY = CNtlMath.LineToAngleY( vDir )

    GetNtlGameCameraManager().SetYaw( fRotY )
    GetNtlGameCameraManager().SetPitch( 10.0 )
    GetNtlGameCameraManager().SetDist( 20.0 )

def MajorResetCamera(self, arg1) -> None:
    pTable = API_GetTableContainer().GetBudokaiTable()
    if not pTable:
        return

    pTblInfo = pTable.GetBudokaiTblInfo()
    if not pTblInfo:
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    pMember = FindMember( pSobAvatar.GetSerialID() )
    if not pMember:
        return

    # 멤버의 Index를 알아야 한다.
    # 멤버의 Index와 TeamType으로 aMajorLoc의 좌표를 읽어온다.

    # MajocLoc 참조
    # FinalResetCamera 역시 동일 세팅
    vDir: "RwV3d" = None
    if pMember.pTeam.wTeamType == MATCH_TEAM_TYPE_TEAM1:
        vDir.x = pTblInfo.aMajorLoc[pMember.byIndex].vDir.x
        vDir.y = pTblInfo.aMajorLoc[pMember.byIndex].vDir.y
        vDir.z = pTblInfo.aMajorLoc[pMember.byIndex].vDir.z
    else:
        vDir.x = pTblInfo.aMajorLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.x
        vDir.y = pTblInfo.aMajorLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.y
        vDir.z = pTblInfo.aMajorLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.z

    fRotY = CNtlMath.LineToAngleY( vDir )

    GetNtlGameCameraManager().SetYaw( fRotY )
    GetNtlGameCameraManager().SetPitch( 10.0 )
    GetNtlGameCameraManager().SetDist( 20.0 )

def FinalResetCamera(self, arg1) -> None:
    pTable = API_GetTableContainer().GetBudokaiTable()
    if not pTable:
        return

    pTblInfo = pTable.GetBudokaiTblInfo()
    if not pTblInfo:
        return

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pSobAvatar:
        return

    pMember = FindMember( pSobAvatar.GetSerialID() )
    if not pMember:
        return

    # 멤버의 Index를 알아야 한다.
    # 멤버의 Index와 TeamType으로 aMajorLoc의 좌표를 읽어온다.

    # MajocLoc 참조
    # FinalResetCamera 역시 동일 세팅
    vDir: "RwV3d" = None
    if pMember.pTeam.wTeamType == MATCH_TEAM_TYPE_TEAM1:
        vDir.x = pTblInfo.aFinalLoc[pMember.byIndex].vDir.x
        vDir.y = pTblInfo.aFinalLoc[pMember.byIndex].vDir.y
        vDir.z = pTblInfo.aFinalLoc[pMember.byIndex].vDir.z
    else:
        vDir.x = pTblInfo.aFinalLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.x
        vDir.y = pTblInfo.aFinalLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.y
        vDir.z = pTblInfo.aFinalLoc[pMember.byIndex+NTL_MAX_MEMBER_IN_PARTY].vDir.z

    fRotY = CNtlMath.LineToAngleY( vDir )

    GetNtlGameCameraManager().SetYaw( fRotY )
    GetNtlGameCameraManager().SetPitch( 10.0 )
    GetNtlGameCameraManager().SetDist( 20.0 )

def EventHandler_MinorMatchStateUpdate(self, pData) -> None:
    pStateUpdate = SNtlEventMinorMatchStateUpdate( pData )
    ChangeTBState( pStateUpdate.byMatchState, pStateUpdate.bEnterState )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_DIRECTION:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_READY:
            ResetCamera()

            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_STOP)
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_STOP)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_STOP)

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_ROUND_END
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_RUN:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_PLAY)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_STAGE_FINISH:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_MATCH_RESULT
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT_MINORMATCH or pStateUpdate.byMatchState == BUDOKAI_MINORMATCH_STATE_WAIT:
            pass  # TODO(snake): port the rest of this


    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MatchStateUpdate)) Stage = %d", pStateUpdate->byStage );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MinorMatchTeamInfo(self, pData) -> None:
    ClearMemberData()

    pTeamData = SNtlEventMinorMatchTeamInfo( pData )
    pTeamInfo = sMATCH_MINORMATCH_TEAM_INFO_VAR( pTeamData.pData.Read( pTeamData.wTeamInfo_var ) )

    m_byMatchIndex = pTeamData.byMatchIndex

    NTL_ASSERT( m_pMatchTblDat, "CNtlWorldConceptTB::EventHandler_MinorMatchTeamInfo, Invalid Tbldat" )

    for i in range(0, pTeamData.byTeamCount):
        pTeam = NTL_NEW stTBudokaiTeam
        pMemberList = sMATCH_MEMBER_STATE_INFO( pTeamData.pData.Read( pTeamInfo[i].wMembers_var ) )

        wBuf = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1]
        wNameLenth = pTeamData.pData.GetSize( pTeamInfo[i].wTeamName_var )
        memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
        memcpy( wBuf, WCHAR( pTeamData.pData.Read( pTeamInfo[i].wTeamName_var ) ), wNameLenth )

        pTeam.wstrTeamName = wBuf
        pTeam.wTeamType = pTeamInfo[i].wTeamType

        for j in range(0, pTeamInfo[i].byMemberCount):
            pMember = NTL_NEW stTBudokaiMember

            hSerial = pMemberList[j].handle
            pMember.hSerial = hSerial
            pMember.byState = pMemberList[j].byState
            pMember.byLevel = pMemberList[j].byLevel
            pMember.byClass = pMemberList[j].byClass
            pMember.wWinCount = pMemberList[j].wWinCount
            pMember.wLoseCount = pMemberList[j].wLoseCount
            pMember.wDrawCount = pMemberList[j].wDrawCount
            pMember.byIndex = j

            if pMemberList[j].wGuildName != INVALID_WORD:
                memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
                memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wGuildName ) ), pTeamData.pData.GetSize( pMemberList[j].wGuildName ) )
                pMember.wstrGuildName = wBuf

            memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
            memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wCharName ) ), pTeamData.pData.GetSize( pMemberList[j].wCharName ) )
            pMember.wstrName = wBuf

            pMember.pTeam = pTeam

            m_mapMembers[hSerial] = pMember
            pTeam.vecpMember.push_back( pMember )

            if hSerial == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                m_wMyTeamType = pTeamInfo[i].wTeamType

        m_mapTeams[pTeamInfo[i].wTeamType] = pTeam

    #// peessitemp : for debug
    #CNtlSLEventGenerator::SysMsg( L"((MinorMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MinorMatchPlayerState(self, pData) -> None:
    pPlayerState = SNtlEventMinorMatchPlayerState( pData )

    pMember = FindMember( pPlayerState.hPlayer )

    if pMember:
        pMember.byState = pPlayerState.byPcState

    #// peessitemp : for debug
    #WCHAR buf[256];
    #WCHAR* string[6] = { L"NONE", L"NORMAL", L"FAINT", L"OUTOFAREA", L"GIVEUP", L"NOAPPLY" };
    #swprintf_s( buf, 256, L"((MinorMatchPlayerState)) hPC = %u, State = %s", pPlayerState->hPlayer, string[pPlayerState->byPcState] );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MinorMatchUpdateScore(self, pData) -> None:
    pUpdateScore = SNtlEventMinorMatchUpdateScore( pData )

    pTeam = FindTeam( pUpdateScore.wTeamType )

    if pTeam:
        pTeam.byTeamScore = pUpdateScore.byScore

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MinorMatchUpdateScore)) wTeamType = %u, byScore = %u, hSlayer = %u, hFainter = %u", pUpdateScore->wTeamType, pUpdateScore->byScore, pUpdateScore->hSlayer, pUpdateScore->hFainter );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MinorMatchTeamScore(self, pData) -> None:
    pTeamScore = SNtlEventMinorMatchTeamScore( pData )

    pTeam = None
    for i in range(0, pTeamScore.byCount):
        pTeam = FindTeam( pTeamScore.aTeamScore[i].teamType )

        if pTeam:
            pTeam.byTeamScore = pTeamScore.aTeamScore[i].byScore

def EventHandler_MinorMatchStageFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventMinorMatchStageFinish* pStageFinish = reinterpret_cast<SNtlEventMinorMatchStageFinish*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #WCHAR* string[4] = { L"SUCCESS", L"DRAW", L"WIN", L"TIMEOVER" };
    #swprintf_s( buf, 256, L"((MinorMatchStageFinish)) Result = %s, TeamType = %d", string[pStageFinish->byStageResult], pStageFinish->wStageWinner );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );

    #//

def EventHandler_MinorMatchMatchFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #// peessitemp : for debug
    #CNtlSLEventGenerator::SysMsg( L"((MinorMatchFinish))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchStateUpdate(self, pData) -> None:
    pStateUpdate = SNtlEventMajorMatchStateUpdate( pData )
    ChangeTBState( pStateUpdate.byMatchState, pStateUpdate.bEnterState )

    if pStateUpdate.bEnterState:
        if pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_DIRECTION:
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_READY:
            MajorResetCamera()

            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_STOP)
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_RUN:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_PLAY)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_STAGE_FINISH:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_STOP)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_STOP)

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_ROUND_END
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_MATCH_FINISH:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_MATCH_RESULT
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_MAJORMATCH_STATE_WAIT:
            MajorResetCamera()

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MajorMatchStateUpdate)) Stage = %d", pStateUpdate->byStage );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchTeamInfo(self, pData) -> None:
    ClearMemberData()

    pTeamData = SNtlEventMajorMatchTeamInfo( pData )
    pTeamInfo = sMATCH_MAJORMATCH_TEAM_INFO_VAR( pTeamData.pData.Read( pTeamData.wTeamInfo_var ) )

    m_byMatchDepth = pTeamData.byMatchDepth
    m_byMatchIndex = pTeamData.byMatchIndex

    NTL_ASSERT( m_pMatchTblDat, "CNtlWorldConceptTB::EventHandler_MajorMatchTeamInfo, Invalid Tbldat" )

    for i in range(0, pTeamData.byTeamCount):
        pTeam = NTL_NEW stTBudokaiTeam
        pMemberList = sMATCH_MEMBER_STATE_INFO( pTeamData.pData.Read( pTeamInfo[i].wMembers_var ) )

        wBuf = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1]
        wNameLenth = pTeamData.pData.GetSize( pTeamInfo[i].wTeamName_var )
        memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
        memcpy( wBuf, WCHAR( pTeamData.pData.Read( pTeamInfo[i].wTeamName_var ) ), wNameLenth )

        pTeam.wstrTeamName = wBuf
        pTeam.wTeamType = pTeamInfo[i].wTeamType

        for j in range(0, pTeamInfo[i].byMemberCount):
            pMember = NTL_NEW stTBudokaiMember

            hSerial = pMemberList[j].handle
            pMember.hSerial = hSerial
            pMember.byState = pMemberList[j].byState
            pMember.byLevel = pMemberList[j].byLevel
            pMember.byClass = pMemberList[j].byClass
            pMember.wWinCount = pMemberList[j].wWinCount
            pMember.wLoseCount = pMemberList[j].wLoseCount
            pMember.wDrawCount = pMemberList[j].wDrawCount
            pMember.byIndex = j

            if pMemberList[j].wGuildName != INVALID_WORD:
                memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
                memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wGuildName ) ), pTeamData.pData.GetSize( pMemberList[j].wGuildName ) )
                pMember.wstrGuildName = wBuf

            memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
            memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wCharName ) ), pTeamData.pData.GetSize( pMemberList[j].wCharName ) )
            pMember.wstrName = wBuf

            pMember.pTeam = pTeam

            m_mapMembers[hSerial] = pMember
            pTeam.vecpMember.push_back( pMember )

            if hSerial == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                m_wMyTeamType = pTeamInfo[i].wTeamType

        m_mapTeams[pTeamInfo[i].wTeamType] = pTeam

    #// peessitemp : for debug
    #CNtlSLEventGenerator::SysMsg( L"((MajorMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchPlayerState(self, pData) -> None:
    pPlayerState = SNtlEventMajorMatchPlayerState( pData )

    pMember = FindMember( pPlayerState.hPlayer )

    if pMember:
        pMember.byState = pPlayerState.byPcState

    #// peessitemp : for debug
    #WCHAR buf[256];
    #WCHAR* string[6] = { L"NONE", L"NORMAL", L"FAINT", L"OUTOFAREA", L"GIVEUP", L"NOAPPLY" };
    #swprintf_s( buf, 256, L"((MajorMatchPlayerState)) hPC = %u, State = %s", pPlayerState->hPlayer, string[pPlayerState->byPcState] );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchUpdateScore(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventMajorMatchUpdateScore* pUpdateScore = reinterpret_cast<SNtlEventMajorMatchUpdateScore*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MajorMatchUpdateScore) Team1 = %u, Team2 = %u", pUpdateScore->pStageScore->byTeam1, pUpdateScore->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((MajorMatchUpdateScore))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchStageFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventMajorMatchStageFinish* pStageFinish = reinterpret_cast<SNtlEventMajorMatchStageFinish*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MajorMatchStageFinish) Result = %d, SWinner = %u, Team1 = %u, Team2 = %u", pStageFinish->byStageResult, pStageFinish->wStageWinner, pStageFinish->pStageScore->byTeam1, pStageFinish->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((MajorMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_MajorMatchMatchFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventMajorMatchMatchFinish* pMatchFinish = reinterpret_cast<SNtlEventMajorMatchMatchFinish*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((MajorMatchMatchFinish) Result = %d, MWinner = %u, Team1 = %u, Team2 = %u", pMatchFinish->byMatchResult, pMatchFinish->wMatchWinner, pMatchFinish->pStageScore->byTeam1, pMatchFinish->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((MajorMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchStateUpdate(self, pData) -> None:
    pStateUpdate = SNtlEventFinalMatchStateUpdate( pData )
    ChangeTBState( pStateUpdate.byMatchState, pStateUpdate.bEnterState )

    if GetEnterState():
        # peessitemp:
        if pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_DIRECTION:
            m_byMatchDepth = BUDOKAI_MATCH_DEPTH_4
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_READY:
            FinalResetCamera()

            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_STOP)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_FINALDIRECTION:
            m_byMatchDepth = BUDOKAI_MATCH_DEPTH_2
            CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_DIRECTION_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_RUN:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_PLAY)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_PLAY)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_STAGE_FINISH:
            if IsPartyBattle():
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PARTY_BGM_STOP)
            else:
                CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_TB_PRIVATE_BGM_STOP)

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_ROUND_END
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_MATCH_FINISH:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE
            tSoundParam.pcFileName = GSD_TB_MATCH_RESULT
            GetSoundManager().Play(tSoundParam)
        elif pStateUpdate.byMatchState == BUDOKAI_FINALMATCH_STATE_WAIT:
            FinalResetCamera()

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((FinalMatchStateUpdate)) Stage = %d", pStateUpdate->byStage );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchTeamInfo(self, pData) -> None:
    ClearMemberData()

    pTeamData = SNtlEventFinalMatchTeamInfo( pData )
    pTeamInfo = sMATCH_FINALMATCH_TEAM_INFO_VAR( pTeamData.pData.Read( pTeamData.wTeamInfo_var ) )

    m_byMatchDepth = pTeamData.byMatchDepth
    m_byMatchIndex = pTeamData.byMatchIndex

    NTL_ASSERT( m_pMatchTblDat, "CNtlWorldConceptTB::EventHandler_FinalMatchTeamInfo, Invalid Tbldat" )

    for i in range(0, pTeamData.byTeamCount):
        pTeam = NTL_NEW stTBudokaiTeam
        pMemberList = sMATCH_MEMBER_STATE_INFO( pTeamData.pData.Read( pTeamInfo[i].wMembers_var ) )

        wBuf = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE+1]
        wNameLenth = pTeamData.pData.GetSize( pTeamInfo[i].wTeamName_var )
        memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
        memcpy( wBuf, WCHAR( pTeamData.pData.Read( pTeamInfo[i].wTeamName_var ) ), wNameLenth )

        pTeam.wstrTeamName = wBuf
        pTeam.wTeamType = pTeamInfo[i].wTeamType

        for j in range(0, pTeamInfo[i].byMemberCount):
            pMember = NTL_NEW stTBudokaiMember

            hSerial = pMemberList[j].handle
            pMember.hSerial = hSerial
            pMember.byState = pMemberList[j].byState
            pMember.byLevel = pMemberList[j].byLevel
            pMember.byClass = pMemberList[j].byClass
            pMember.wWinCount = pMemberList[j].wWinCount
            pMember.wLoseCount = pMemberList[j].wLoseCount
            pMember.wDrawCount = pMemberList[j].wDrawCount
            pMember.byIndex = j

            if pMemberList[j].wGuildName != INVALID_WORD:
                memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
                memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wGuildName ) ), pTeamData.pData.GetSize( pMemberList[j].wGuildName ) )
                pMember.wstrGuildName = wBuf

            memset( wBuf, 0, len( WCHAR ) *( NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1 ) )
            memcpy( wBuf, WCHAR( pTeamData.pData.Read( pMemberList[j].wCharName ) ), pTeamData.pData.GetSize( pMemberList[j].wCharName ) )
            pMember.wstrName = wBuf

            pMember.pTeam = pTeam

            m_mapMembers[hSerial] = pMember
            pTeam.vecpMember.push_back( pMember )

            if hSerial == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                m_wMyTeamType = pTeamInfo[i].wTeamType

        m_mapTeams[pTeamInfo[i].wTeamType] = pTeam

    #// peessitemp : for debug
    #CNtlSLEventGenerator::SysMsg( L"((FinalMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchPlayerState(self, pData) -> None:
    pPlayerState = SNtlEventFinalMatchPlayerState( pData )

    pMember = FindMember( pPlayerState.hPlayer )

    if pMember:
        pMember.byState = pPlayerState.byPcState

    #// peessitemp : for debug
    #WCHAR buf[256];
    #WCHAR* string[6] = { L"NONE", L"NORMAL", L"FAINT", L"OUTOFAREA", L"GIVEUP", L"NOAPPLY" };
    #swprintf_s( buf, 256, L"((FinalMatchPlayerState)) hPC = %u, State = %s", pPlayerState->hPlayer, string[pPlayerState->byPcState] );
    #CNtlSLEventGenerator::SysMsg( buf, SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchUpdateScore(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventFinalMatchUpdateScore* pUpdateScore = reinterpret_cast<SNtlEventFinalMatchUpdateScore*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((FinalMatchUpdateScore) Team1 = %u, Team2 = %u", pUpdateScore->pStageScore->byTeam1, pUpdateScore->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((FinalMatchUpdateScore))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchStageFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventFinalMatchStageFinish* pStageFinish = reinterpret_cast<SNtlEventFinalMatchStageFinish*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((FinalMatchStageFinish) Result = %d, SWinner = %u, Team1 = %u, Team2 = %u", pStageFinish->byStageResult, pStageFinish->wStageWinner, pStageFinish->pStageScore->byTeam1, pStageFinish->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((FinalMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//

def EventHandler_FinalMatchMatchFinish(self, pData) -> None:
    pass  # TODO(snake): port the rest of this
    #SNtlEventFinalMatchMatchFinish* pMatchFinish = reinterpret_cast<SNtlEventFinalMatchMatchFinish*>( pData );

    #// peessitemp : for debug
    #WCHAR buf[256];
    #swprintf_s( buf, 256, L"((FinalMatchMatchFinish) Result = %d, MWinner = %u, Team1 = %u, Team2 = %u", pMatchFinish->byMatchResult, pMatchFinish->wMatchWinner, pMatchFinish->pStageScore->byTeam1, pMatchFinish->pStageScore->byTeam2 );
    #CNtlSLEventGenerator::SysMsg( L"((FinalMatchTeamInfo))", SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
    #//
def UpdateState_Null(self, fElpased) -> None:
    pass

def UpdateState_MinorMatch_None(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_WaitMinorMatch(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Wait(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Direction(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Match_Ready(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Stage_Ready(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Stage_Run(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Stage_Finish(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_Match_Finish(self, fElapsed) -> None:
    pass
def UpdateState_MinorMatch_End(self, fElapsed) -> None:
    # lleo52
    CNtlSLEventGenerator.TSBudokai()

def UpdateState_MajorMatch_None(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Wait(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Direction(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Match_Ready(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Stage_Ready(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Stage_Run(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Stage_Finish(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_Match_Finish(self, fElapsed) -> None:
    pass
def UpdateState_MajorMatch_End(self, fElapsed) -> None:
    # lleo52
    CNtlSLEventGenerator.TSBudokai()

def UpdateState_FinalMatch_None(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Wait(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Direction(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Match_Ready(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Stage_Ready(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Stage_Run(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Stage_Finish(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Match_Finish(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Final_Direction(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_Awarding(self, fElapsed) -> None:
    pass
def UpdateState_FinalMatch_End(self, fElapsed) -> None:
    # lleo52
    CNtlSLEventGenerator.TSBudokai()
