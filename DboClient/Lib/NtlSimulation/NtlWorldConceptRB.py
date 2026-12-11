# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptRB.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptRB.cpp` (368 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlWorldConceptRB import *  # noqa: F403 (it is fine)

# shared
from NtlRankBattle import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)

def __init__(self):
    ChangeRBState( RANKBATTLE_BATTLESTATE_NONE )
    m_bFirstMatchStart = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def IsEnableAction(self, eAction) -> "RwBool":
    if not IsFirstMatchStart():
        return False

    # Set for each state
    match eAction:
        case E_ACTION_MOVE:
            case E_ACTION_ATTACK:
                case E_ACTION_LOOTING:
                    case E_ACTION_PICK_WORLD:
                        if m_eRBState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
                            return True
        break

        case E_ACTION_PICK_OBJECT:
            case E_ACTION_TARGETTING:
                if m_eRBState == RANKBATTLE_BATTLESTATE_STAGE_READY or m_eRBState == RANKBATTLE_BATTLESTATE_STAGE_RUN:
                    return True
        break

        case E_ACTION_CHANGE_HEADING:
            case E_ACTION_CAMERA_CONTROL:
                case E_ACTION_CHARGING:
                    case E_ACTION_CAN_COMMUNICATION:
                        return True

    return False

def Update(self, fElapsed) -> None:
    (self.*StateUpdate)( fElapsed )

def ChangeState(self, eState) -> None:
    CNtlWorldConceptController.ChangeState( eState )

    match eState:
        case WORLD_STATE_ENTER:
            # WorldConcept Initial settings. Or constructor.
            ChangeRBState(RANKBATTLE_BATTLESTATE_NONE)
        break
        case WORLD_STATE_EXIT:
            # WorldConcept The last setting to make. Or destructor.
            CNtlWorldConceptController.ChangeState(WORLD_STATE_NONE)
        break

def ChangeRBState(self, eRBState) -> None:
    match eRBState:
        case RANKBATTLE_BATTLESTATE_WAIT:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Wait
        break
        case RANKBATTLE_BATTLESTATE_DIRECTION:
            vPos = [ 0.0, 0.0, 0.0 ]
            GetNtlGameCameraManager().AddDTSplineSelfNode(vPos, 0.0, 0.0, 0.0, "Battle_arena_001")

            StateUpdate = CNtlWorldConceptRB.UpdateState_Direction
        break
        case RANKBATTLE_BATTLESTATE_STAGE_PREPARE:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_DT)
            ResetCamera()
            StateUpdate = CNtlWorldConceptRB.UpdateState_Stage_Ready
        break
        case RANKBATTLE_BATTLESTATE_STAGE_READY:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Stage_Run
        break
        case RANKBATTLE_BATTLESTATE_STAGE_RUN:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Stage_Finish
        break
        case RANKBATTLE_BATTLESTATE_MATCH_FINISH:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Boss_Direction
        break
        case RANKBATTLE_BATTLESTATE_BOSS_READY:
            ResetCamera()
            StateUpdate = CNtlWorldConceptRB.UpdateState_Boss_Ready
        break
        case RANKBATTLE_BATTLESTATE_BOSS_RUN:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Boss_Run
        break
        case RANKBATTLE_BATTLESTATE_BOSS_FINISH:
            StateUpdate = CNtlWorldConceptRB.UpdateState_Boss_Finish
        break
        case RANKBATTLE_BATTLESTATE_END:
            StateUpdate = CNtlWorldConceptRB.UpdateState_End
        break
        case RANKBATTLE_BATTLESTATE_NONE:
            case INVALID_RANKBATTLE_BATTLESTATE:
                StateUpdate = CNtlWorldConceptRB.UpdateState_None
        break

    m_eRBState = eRBState

def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool":
    pWorldTbl = API_GetTableContainer().GetWorldTable()
    pWorldTblData = sWORLD_TBLDAT( pWorldTbl.FindData(Logic_GetActiveWorldTableId()) )
    if pWorldTblData == None:
        return True

    if pWorldTblData.byWorldRuleType != GAMERULE_RANKBATTLE:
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
        uiResultCode = GAME_MATCH_CAN_NOT_USE_SKILL_IN_OUTOFAREA

        return False
    else:
        if m_eRBState != RANKBATTLE_BATTLESTATE_STAGE_RUN:
            uiResultCode = GAME_SKILL_INVALID_TARGET_APPOINTED
            return False

    return True

def IsRingOut(self, hSerialID) -> "RwBool":
    if hSerialID == INVALID_SERIAL_ID:
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    NTL_ASSERT(pAvatar, "Not exist sob avatar instance")

    pMember = pAvatar.GetRankBattle().FindMemberData( hSerialID )

    if pMember:
        if pMember.byState == RANKBATTLE_MEMBER_STATE_OUTOFAREA:
            return True
    else:
        DBO_WARNING_MESSAGE("Member: " << hSerialID << " not found")

    return False

def ResetCamera(self, arg1) -> None:
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vDir = pSobAvatar.GetDirection()
    fRotY = CNtlMath.LineToAngleY( vDir )

    GetNtlGameCameraManager().SetYaw( fRotY )
    GetNtlGameCameraManager().SetPitch( 10.0 )
    GetNtlGameCameraManager().SetDist( 20.0 )

def UpdateState_None(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Wait(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Direction(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Stage_Ready(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Stage_Run(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Stage_Finish(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Boss_Direction(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Boss_Ready(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Boss_Run(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_Boss_Finish(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateState_End(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
