# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorVehicleMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorVehicleMove.cpp` (1715 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorVehicleMove import *  # noqa: F403 (it is fine)

from NtlMath import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from DboMovingAlgorithm import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)


# jump
JUMP_GRAVITY_SPEED = 11.0

# collision
MOVE_POSITION_CHANGE_CHECK_TIME = (0.5)
MOVE_POSITION_CHANGE_LIMIT_RANGE = (0.2)
COLLISION_MOVE_IMPOSSIBLE_COUNT = (3)

# move sync send
MOVE_SYNC_SEND_TIME = (0.5)

# falling
FALLING_CHECK_LEN = (2.)
FALLING_WALK_LEN = (1.)


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_fVelSumTime = 0.

    m_fInitAccelerator = 0.
    m_fDefAccelerator = 0.

    m_fDefVelocity = 0.
    m_fPreVelocity = 0.
    m_fCurVelocity = 0.

    m_fRotVelocity = 4.
    m_fYDirInterpRatio = 1.

    m_eMoveType = eVEHICLE_MOVE_TYPE_INVALID
    m_eTurnType = eVEHICLE_TRUN_TYPE_INVALID

    m_bStop = False

    m_fPosChangeTime = 0.
    m_byPosChangeCnt = 0

    m_byCollMoveImpossCnt = 0

    m_bServerSyncPos = False
    m_fServerSyncDist = 0.
    m_fCurrServerSyncDist = 0.
    m_fDeltaServerSyncDist = 0.

    m_bSyncSendCheck = False
    m_fSyncSendTime = 0.

    m_byGroundType = eVEHICLE_GROUND_TYPE_INVALID
    m_pPLRunSmoke = None
    m_pPLRunSpray = None

def __del__(self):
    m_byGroundType = eVEHICLE_GROUND_TYPE_INVALID
    DestroyRunSmokeEffect()
    DestroyRunSprayEffect()

def Enter(self) -> None:
    AttachPlayer( m_pActor.GetOwnerID(), m_pActor.GetSerialID() )

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    memcpy( m_MoveStuff, pMoveStuff, len(SMoveStuff) )

    m_fVelSumTime = 0.

    m_fInitAccelerator = Logic_GetFrontRunSpeed( m_pPlayer )
    m_fDefAccelerator = Logic_GetFrontRunSpeed( m_pPlayer )

    m_fDefVelocity = Logic_GetFrontRunSpeed( m_pPlayer )
    m_fPreVelocity = Logic_GetFrontRunSpeed( m_pPlayer )
    m_fCurVelocity = Logic_GetFrontRunSpeed( m_pPlayer )

    m_bStop = False

    SetServerSyncPosition( m_MoveStuff.vCurrLoc )
    SetSyncSendCheck( False )

def Exit(self) -> None:
    m_byGroundType = eVEHICLE_GROUND_TYPE_INVALID

    DestroyRunSmokeEffect()
    DestroyRunSprayEffect()

    DetachPlayer()

def Update(self, fElapsed) -> None:
    CNtlBehaviorBase.Update( fElapsed )

def HandleEvents(self, pMsg) -> "RwUInt32":
    UpdateEvent( pMsg )

    if pMsg.Id == g_EventAnimEnd:
        pData = pMsg.pData

        if pData.uiBaseAnimKey == VEHICLE_STOP:
            Finish()

    return CNtlBehaviorBase.HandleEvents( pMsg )

def UpdateData(self) -> None:
    pBeData = m_pActor.GetBehaviorData()
    pMoveStuff = pBeData.GetMoveStuff()

    memcpy( m_MoveStuff, pMoveStuff, len(SMoveStuff) )

    if m_bStop:
        m_fVelSumTime = 0.

        m_fInitAccelerator = Logic_GetFrontRunSpeed( m_pPlayer )
        m_fDefAccelerator = Logic_GetFrontRunSpeed( m_pPlayer )

        m_fDefVelocity = Logic_GetFrontRunSpeed( m_pPlayer )
        m_fPreVelocity = Logic_GetFrontRunSpeed( m_pPlayer )
        m_fCurVelocity = Logic_GetFrontRunSpeed( m_pPlayer )

        m_bStop = False

        SetServerSyncPosition( m_MoveStuff.vCurrLoc )
        SetSyncSendCheck( False )

def SetStop(self) -> None:
    m_bStop = True

    m_fPreVelocity = m_fCurVelocity
    m_fCurVelocity = 0.

def UpdateVelocity(self, fElapsed) -> None:
    if not m_bStop:
        # m_fDefVelocity would otherwise only ever be (re)read in UpdateData(), which isn't called
        # every frame - it only runs off specific input events (UpdateBehavior() is skipped whenever
        # the incoming keyboard-move flags match what's already set, i.e. holding the same direction
        # with no new key event, which is exactly the common "just driving straight" case). A fuel
        # item's speed bonus inserted while already riding would then only take effect on the next
        # event that does trigger it (e.g. turning). UpdateVelocity() runs every frame regardless, so
        # refresh the cap here instead; it just changes what m_fCurVelocity ramps toward below.
        m_fDefVelocity = Logic_GetFrontRunSpeed( m_pPlayer )

        m_fVelSumTime += fElapsed
        m_fPreVelocity = m_fCurVelocity
        m_fCurVelocity = ((m_fInitAccelerator + (m_fDefAccelerator * m_fVelSumTime * m_fVelSumTime) / 2.) * m_fVelSumTime) * ((eVEHICLE_GROUND_TYPE_WATER == m_byGroundType) ? DBO_SWIMMING_SPEED_RATIO : 1.)
        m_fCurVelocity = (m_fCurVelocity > m_fDefVelocity ? m_fDefVelocity : m_fCurVelocity )

    UpdateVehicleLoopSoundPosition()

def UpdateActorDir(self, fElapsed, vCurDir, vNextDir, vResultDir) -> None:
    vSrcDir = vCurDir
    vSrcDir.y = 0.

    if RwV3dNormalize( vSrcDir, vSrcDir ) <= 0.0001:
        vSrcDir.x = vSrcDir.y = 0.
        vSrcDir.z = 1.

    vDestDir = vNextDir
    vDestDir.y = 0.

    if RwV3dNormalize( vDestDir, vDestDir ) <= 0.0001:
        vDestDir.x = vDestDir.y = 0.
        vDestDir.z = 1.

    vRotDir = vDestDir - vSrcDir

    fRotDirLen = RwV3dNormalize( vRotDir, vRotDir )

    if fRotDirLen <= 0.0001:
        vResultDir = vDestDir
    else:
        if fRotDirLen - (m_fRotVelocity * fElapsed) < 0.0001:
            vResultDir = vDestDir
        else:
            vResultDir = vSrcDir + vRotDir * (m_fRotVelocity * fElapsed )
            RwV3dNormalize( vResultDir, vResultDir )

def UpdateActorSlop(self, fElapsed, vNextDir, vNextPos, fDirY, vResultDir, vResultPos) -> None:
    Logic_GetWorldSlopForVehicle( m_pVehicle, vNextPos, vNextDir, m_pActor.GetSobProxy().GetPLEntityDepth() / 3., vResultPos, vResultDir, 10., 10. )

    fCurYDir = fDirY
    fLerpYDir = vResultDir.y - fCurYDir

    fCurYDir += fLerpYDir * m_fYDirInterpRatio * fElapsed

    if fLerpYDir > 0.0001 and fCurYDir > vResultDir.y:
        fCurYDir = vResultDir.y
    elif fLerpYDir < 0.0001 and fCurYDir < vResultDir.y:
        fCurYDir = vResultDir.y

    vResultDir.y = fCurYDir

    RwV3dNormalize( vResultDir, vResultDir )

def UpdatePosition(self, vCurPos, vDestPos, vResultPos) -> None:
    vResultPos = vDestPos

    if vCurPos.y < vDestPos.y:
        fHeightGap = vDestPos.y - vCurPos.y
        fCurRideOnHeight = m_pVehicle.GetRideOnHeight() / 100.

        if fCurRideOnHeight - fHeightGap < 0.:
            vResultPos.y -= m_pVehicle.GetRideOnHeight() / 100.
            m_pVehicle.SetRideOnHeight( 0. )
        elif fCurRideOnHeight - fHeightGap < 0.35:
            vResultPos.y -= (fCurRideOnHeight - fHeightGap)
            m_pVehicle.SetRideOnHeight( m_pVehicle.GetRideOnHeight() - (fCurRideOnHeight - fHeightGap) )
    elif vCurPos.y > vDestPos.y:
        fMaxRideOnHeight = m_pVehicle.GetMaxRideOnHeight() / 100.
        fCurRideOnHeight = m_pVehicle.GetRideOnHeight() / 100.

        if fMaxRideOnHeight - fCurRideOnHeight > 0.:
            vResultPos.y += (fMaxRideOnHeight - fCurRideOnHeight)
            m_pVehicle.SetRideOnHeight( fMaxRideOnHeight )

def UpdateAnim(self) -> None:
    match m_MoveStuff.byMoveFlags:
        case NTL_MOVE_F:
            case NTL_MOVE_B:
                case NTL_MOVE_L:
                    case NTL_MOVE_R:
                        case NTL_MOVE_MOUSE_MOVEMENT:
                            case NTL_MOVE_FOLLOW_MOVEMENT:
                                if m_fCurVelocity < m_fDefVelocity:
                                    if m_fPreVelocity < m_fCurVelocity:
                                        if eVEHICLE_MOVE_TYPE_SPEED_UP != m_eMoveType:
                                            m_eMoveType = eVEHICLE_MOVE_TYPE_SPEED_UP

                                            Vehicle_Anim_Start()
                                    else:
                                        if eVEHICLE_MOVE_TYPE_SPEED_DOWN != m_eMoveType:
                                            m_eMoveType = eVEHICLE_MOVE_TYPE_SPEED_DOWN

                                            Vehicle_Anim_Stop()
                                else:
                                    if eVEHICLE_MOVE_TYPE_UNIFORM_VELOCITY != m_eMoveType:
                                        m_eMoveType = eVEHICLE_MOVE_TYPE_UNIFORM_VELOCITY

                                        Vehicle_Anim_Run()

                                m_eTurnType = eVEHICLE_TRUN_TYPE_INVALID
        break

        case NTL_MOVE_TURN_L:
            case NTL_MOVE_F_TURN_L:
                case NTL_MOVE_B_TURN_L:
                    case NTL_MOVE_L_TURN_L:
                        case NTL_MOVE_R_TURN_L:
                            case NTL_MOVE_F_TURN_L_JUMP:
                                case NTL_MOVE_B_TURN_L_JUMP:
                                    case NTL_MOVE_L_TURN_L_JUMP:
                                        case NTL_MOVE_R_TURN_L_JUMP:
                                            if eVEHICLE_TRUN_TYPE_LEFT != m_eTurnType:
                                                m_eTurnType = eVEHICLE_TRUN_TYPE_LEFT

                                                Vehicle_Anim_TurnLeft()

                                            m_eMoveType = eVEHICLE_MOVE_TYPE_INVALID
        break

        case NTL_MOVE_TURN_R:
            case NTL_MOVE_F_TURN_R:
                case NTL_MOVE_B_TURN_R:
                    case NTL_MOVE_L_TURN_R:
                        case NTL_MOVE_R_TURN_R:
                            case NTL_MOVE_F_TURN_R_JUMP:
                                case NTL_MOVE_B_TURN_R_JUMP:
                                    case NTL_MOVE_L_TURN_R_JUMP:
                                        case NTL_MOVE_R_TURN_R_JUMP:
                                            if eVEHICLE_TRUN_TYPE_RIGHT != m_eTurnType:
                                                m_eTurnType = eVEHICLE_TRUN_TYPE_RIGHT

                                                Vehicle_Anim_TurnRight()

                                            m_eMoveType = eVEHICLE_MOVE_TYPE_INVALID
        break

        case _:
            m_eMoveType = eVEHICLE_MOVE_TYPE_INVALID
            m_eTurnType = eVEHICLE_TRUN_TYPE_INVALID

            Vehicle_Anim_Run()
        break

    # The branches above only (re)trigger the run sound on eVEHICLE_MOVE_TYPE/eVEHICLE_TRUN_TYPE
    # edges, but the sound itself lives on this behavior instance, which gets torn down and
    # recreated across state transitions (e.g. jump -> falling -> landing -> moving again, or the
    # engine being cycled off/on while moving) - none of those edges necessarily fire again on the
    # fresh instance. Verify every frame instead so it heals regardless of how it got lost.
    if m_MoveStuff.byMoveFlags != NTL_MOVE_NONE and m_pVehicle and ( m_eVehicleSoundLoop != VEHICLE_SOUND_LOOP_RUN or not Vehicle_IsLoopSoundAlive() ):
        pBeData = CNtlBeCharData( m_pVehicle.GetBehaviorData() )
        pCtrlStuff = pBeData.GetCtrlStuff()

        if pCtrlStuff.sVehicle.bEngineOn:
            Vehicle_Anim_Run()

def CheckSwimming(self) -> None:
    byGroundType: "RwUInt8" = None

    hStuff: "SWorldHeightStuff" = None
    if not Logic_IsSwimmingActor( m_pActor, m_pActor.GetPosition(), hStuff ):
        byGroundType = eVEHICLE_GROUND_TYPE_GROUND
    else:
        byGroundType = eVEHICLE_GROUND_TYPE_WATER

    if m_byGroundType != byGroundType:
        match m_byGroundType:
            case eVEHICLE_GROUND_TYPE_GROUND:
                DestroyRunSmokeEffect()
            break
            case eVEHICLE_GROUND_TYPE_WATER:
                DestroyRunSprayEffect()
            break

        match byGroundType:
            case eVEHICLE_GROUND_TYPE_GROUND:
                CreateRunSmokeEffect()
            break

            case eVEHICLE_GROUND_TYPE_WATER:
                CreateRunSprayEffect()
            break

        m_byGroundType = byGroundType

def UpdateSwimEffect(self) -> None:
    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    vPos.y = m_sHStuff.fFinialHeight + 0.1

    mat: "RwMatrix" = None
    RwMatrixSetIdentity( mat )
    CNtlMath.MathRwMatrixAssign( mat, vPos, vDir )

    if m_pPLRunSmoke:
        m_pPLRunSmoke.SetMatrix( mat )

    if m_pPLRunSpray:
        m_pPLRunSpray.SetMatrix( mat )

def SetServerSyncPosition(self, vSyncPos) -> None:
    if m_pPlayer.GetFlags() & SLFLAG_SERVER_SENDER:
        return

    vSub: "RwV3d" = None
    vPos = m_pActor.GetPosition()
    RwV3dSubMacro( vSub, vSyncPos, vPos )

    vSub.y = 0

    m_bServerSyncPos = True
    m_fCurrServerSyncDist = 0.0
    m_fDeltaServerSyncDist = 0.0
    m_fServerSyncDist = RwV3dLength( vSub )

    RwV3dNormalize( m_vServerSyncDir, vSub )

def UpdateServerSyncPosition(self, fElapsed) -> None:
    if not m_bServerSyncPos:
        return

    if m_fServerSyncDist == m_fCurrServerSyncDist:
        m_bServerSyncPos = False
        return

    m_fDeltaServerSyncDist = m_fServerSyncDist * fElapsed

    if m_fCurrServerSyncDist + m_fDeltaServerSyncDist > m_fServerSyncDist:
        m_fDeltaServerSyncDist = m_fServerSyncDist - m_fCurrServerSyncDist
        m_fCurrServerSyncDist = m_fServerSyncDist
    else:
        m_fCurrServerSyncDist += m_fDeltaServerSyncDist

def SetSyncSendCheck(self, bSyncSendCheck) -> None:
    if m_bSyncSendCheck != bSyncSendCheck:
        m_fSyncSendTime = 0.

    m_bSyncSendCheck = bSyncSendCheck

def UpdateSendSyncCheck(self, fElapsed) -> None:
    if not m_bSyncSendCheck:
        return

    if not (m_pPlayer.GetFlags() & SLFLAG_SERVER_SENDER):
        return

    m_fSyncSendTime += fElapsed

    if m_fSyncSendTime >= MOVE_SYNC_SEND_TIME:
        if m_MoveStuff.byType == NTL_MOVETARGET_DIR:
            pass  # TODO(snake): port the rest of this
            #RwV3d vPos				= m_pActor->GetPosition();
            #RwV3d vDir				= m_pActor->GetDirection();

            #API_GetSLPacketGenerator()->SendChangePosition( vPos, vDir );
        elif m_MoveStuff.byType == NTL_MOVETARGET_LOC:
            pass  # TODO(snake): port the rest of this
            #RwV3d vPos				= m_pActor->GetPosition();
            #RwUInt8 byAvatarType	= m_pActor->GetServerSyncAvatarType();
            #API_GetSLPacketGenerator()->SendMouseMove( vPos, m_MoveStuff.vDest, byAvatarType );

        m_fSyncSendTime -= MOVE_SYNC_SEND_TIME

def LimitPositionChangeCheck(self, fElapsed, vDestPos) -> "RwBool":
    m_fPosChangeTime += fElapsed

    m_byPosChangeCnt += 1

    if m_fPosChangeTime >= MOVE_POSITION_CHANGE_CHECK_TIME:
        if m_byPosChangeCnt >= 3:
            vPos = vDestPos
            vSub: "RwV3d" = None

            RwV3dSubMacro( vSub, vPos, m_vChangeOldPos )

            if RwV3dLength( vSub ) <= MOVE_POSITION_CHANGE_LIMIT_RANGE:
                return False
            else:
                RwV3dAssignMacro( m_vChangeOldPos, vPos )

        m_fPosChangeTime -= MOVE_POSITION_CHANGE_CHECK_TIME
        m_byPosChangeCnt = 0

    return True


def CreateRunSmokeEffect(self) -> None:
    vPos = m_pActor.GetPosition()
    m_pPLRunSmoke = m_pActor.GetSobProxy().CreatePLEffect( NTL_VID_VEHICLE_RUN_SMOKE, vPos )

def DestroyRunSmokeEffect(self) -> None:
    if m_pPLRunSmoke:
        m_pPLRunSmoke.Finish()
        m_pPLRunSmoke = None

def CreateRunSprayEffect(self) -> None:
    vPos = m_pActor.GetPosition()
    m_pPLRunSpray = m_pActor.GetSobProxy().CreatePLEffect( NTL_VID_VEHICLE_RUN_SPRAY, vPos )

def DestroyRunSprayEffect(self) -> None:
    if m_pPLRunSpray:
        m_pPLRunSpray.Finish()
        m_pPLRunSpray = None


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetBehaviorId( NTL_BEID_VEHICLE_MOVE )
        SetBehaviorName( NTL_BENAME_VEHICLE_MOVE )

        m_pHermiteMoveSpline = NTL_NEW CDboHermiteMoveSpline

        m_fMoveDist = 0.

def __del__(self):
    NTL_DELETE( m_pHermiteMoveSpline )

def Enter(self) -> None:
    CNtlBehaviorVehicleMoveBase.Enter()

    m_fMoveDist = 0.

    InitTraceOfMoving()

def Exit(self) -> None:
    CNtlBehaviorVehicleMoveBase.Exit()

def Update(self, fElapsed) -> None:
    if m_bStop:
        UpdateAnim()
        return

    CNtlBehaviorVehicleMoveBase.Update( fElapsed )

    UpdateSendSyncCheck( fElapsed )

    UpdateServerSyncPosition( fElapsed )

    UpdateVelocity( fElapsed )

    vCurDir = m_pActor.GetDirection()
    vCurPos = m_pActor.GetPosition()

    fOldMoveDist = m_fMoveDist
    m_fMoveDist += m_fCurVelocity * fElapsed

    fTimeRatio = m_fMoveDist / m_pHermiteMoveSpline.GetMaxDistance()

    if fTimeRatio >= 1.:
        fTimeRatio = 1.

        SetStop()

    RwV3d vDestDir, vDestPos

    m_pHermiteMoveSpline.GetPosAndDir( fTimeRatio, vDestDir, vDestPos )

    if m_bServerSyncPos:
        vDestPos.x += m_vServerSyncDir.x * m_fDeltaServerSyncDist
        vDestPos.z += m_vServerSyncDir.z * m_fDeltaServerSyncDist

    vDestPos.y = vCurPos.y
    Logic_GetWorldHeight( vDestPos, m_sHStuff )
    vDestPos.y = m_sHStuff.fFinialHeight + m_pVehicle.GetRideOnHeight() / 100.

    byColliResult = NTL_CHARACTER_COLLI_NONE

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        if not ( NTL_MOVE_TURN_L == m_MoveStuff.byMoveFlags or NTL_MOVE_TURN_R == m_MoveStuff.byMoveFlags ):
            bCollMoveImPossible: "RwBool" = None

            byColliResult = Logic_VehicleCollisionEx( m_pVehicle, vDestPos, m_fDefVelocity, vDestPos, bCollMoveImPossible, fElapsed )

            if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT == byColliResult:
                Finish()

                return
            elif byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                if bCollMoveImPossible:
                    m_byCollMoveImpossCnt += 1
                else:
                    m_byCollMoveImpossCnt = 0

                SetSyncSendCheck( True )

                m_fMoveDist = fOldMoveDist
            else:
                SetSyncSendCheck( False )

            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                Finish()

                return

    vTempPos: "RwV3d" = None
    UpdatePosition( vCurPos, vDestPos, vTempPos )

    vTempDir = vDestDir
    RwV3d vResultDir, vResultPos
    UpdateActorSlop( fElapsed, vTempDir, vTempPos, vCurDir.y, vResultDir, vResultPos )
    vResultPos.y = vTempPos.y

    # falling state check
    if m_pActor.GetFlags() & SLFLAG_FALLING_ENABLE and vCurPos.y - vDestPos.y > FALLING_CHECK_LEN:
        pBeData = m_pActor.GetBehaviorData()

        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_FALLING

        pCtrlStuff = pBeData.GetCtrlStuff()

        vSub = vDestPos - vCurPos
        vSub.y = 0.
        RwV3dNormalize( pCtrlStuff.uExtra.sFalling.vFallingDir, vSub )

        pCtrlStuff.uExtra.sFalling.byMoveDirection = m_MoveStuff.byMoveFlags

        if m_MoveStuff.byMoveFlags == NTL_MOVE_B:
            pCtrlStuff.uExtra.sFalling.fSpeed = m_fDefVelocity * NTL_BACKWARD_MOVEMENT_SPEED_RATE
        else:
            pCtrlStuff.uExtra.sFalling.fSpeed = m_fDefVelocity

        pCtrlStuff.uExtra.sFalling.fSearchHeight = vDestPos.y

        Finish()

        return

    if not ( NTL_MOVE_TURN_L == m_MoveStuff.byMoveFlags or NTL_MOVE_TURN_R == m_MoveStuff.byMoveFlags ):
        if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT != byColliResult:
            if not LimitPositionChangeCheck( fElapsed, vDestPos ):
                Finish()

                return

    vUpdateDir: "RwV3d" = None
    UpdateActorDir( fElapsed, vCurDir, vDestDir, vUpdateDir )

    vResultDir = vUpdateDir
    vResultPos = vDestPos

    m_pActor.SetDirection( vResultDir )
    m_pActor.SetPosition( vResultPos )

    CheckSwimming()

    UpdateSwimEffect()

    UpdateAnimFlag( vCurDir, vDestDir )

    UpdateAnim()

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlBehaviorVehicleMoveBase.HandleEvents( pMsg )

def UpdateData(self) -> None:
    CNtlBehaviorVehicleMoveBase.UpdateData()

    m_fMoveDist = 0.

    InitTraceOfMoving()

    vCurDir = m_pActor.GetDirection()
    UpdateAnimFlag( vCurDir, vCurDir )

def InitTraceOfMoving(self) -> None:
    m_pHermiteMoveSpline.Init()

    vAddPos: "RwV3d" = None

    vAddPos = m_pActor.GetPosition(); vAddPos.y = 0.
    m_pHermiteMoveSpline.AddNodePos( vAddPos )

    vVehicleDir = m_pActor.GetDirection(); vVehicleDir.y = 0.
    if RwV3dNormalize( vVehicleDir, vVehicleDir ) <= 0.:
        vVehicleDir.x = vVehicleDir.y = 0.
        vVehicleDir.z = 1.

    vVehiclePos = m_pActor.GetPosition(); vVehiclePos.y = 0.

    vMoveDir = m_MoveStuff.vDest - vVehiclePos
    vMoveDir.y = 0.
    if RwV3dNormalize( vMoveDir, vMoveDir ) > 0.:
        vAddPos = vVehiclePos + (vMoveDir * 2.) + vVehicleDir
        m_pHermiteMoveSpline.AddNodePos( vAddPos )

    vAddPos = m_MoveStuff.vDest
    vAddPos.y = 0.
    m_pHermiteMoveSpline.AddNodePos( vAddPos )

    m_pHermiteMoveSpline.BuildSpline()

def UpdateAnimFlag(self, vCurDir, vNextDir) -> None:
    m_MoveStuff.byMoveFlags = NTL_MOVE_F


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetBehaviorId( NTL_BEID_VEHICLE_MOVE )
        SetBehaviorName( NTL_BENAME_VEHICLE_MOVE )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlBehaviorVehicleMoveBase.Enter()

def Exit(self) -> None:
    CNtlBehaviorVehicleMoveBase.Exit()

def Update(self, fElapsed) -> None:
    if m_bStop:
        UpdateAnim()
        return

    CNtlBehaviorVehicleMoveBase.Update( fElapsed )

    UpdateSendSyncCheck( fElapsed )

    m_bServerSyncPos = False  # BY DANEOS NOT SURE IF NEEDED
    UpdateServerSyncPosition( fElapsed )

    UpdateVelocity( fElapsed )

    vCurDir = m_pActor.GetDirection()
    vCurPos = m_pActor.GetPosition()

    CNtlVector vNextDir, vNextPos

    NtlGetDestination_Keyboard( vCurDir.x, vCurDir.y, vCurDir.z, m_fCurVelocity, vCurPos.x, vCurPos.y, vCurPos.z, m_MoveStuff.byMoveFlags, (fElapsed*1000.), 1., vNextDir, vNextPos )

    RwV3d vDestDir, vDestPos
    CNtlMath.MathRwV3dAssign( vDestDir, vNextDir.x, 0.0, vNextDir.z )
    CNtlMath.MathRwV3dAssign( vDestPos, vNextPos.x, vNextPos.y, vNextPos.z )

    if m_bServerSyncPos:
        vDestPos.x += m_vServerSyncDir.x * m_fDeltaServerSyncDist
        vDestPos.z += m_vServerSyncDir.z * m_fDeltaServerSyncDist

    Logic_GetWorldHeight( vDestPos, m_sHStuff )
    vDestPos.y = m_sHStuff.fFinialHeight + m_pVehicle.GetRideOnHeight() / 100.

    byColliResult = NTL_CHARACTER_COLLI_NONE

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        if not ( NTL_MOVE_TURN_L == m_MoveStuff.byMoveFlags or NTL_MOVE_TURN_R == m_MoveStuff.byMoveFlags ):
            bCollMoveImPossible: "RwBool" = None

            byColliResult = Logic_VehicleCollisionEx( m_pVehicle, vDestPos, m_fDefVelocity, vDestPos, bCollMoveImPossible, fElapsed )

            if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT == byColliResult:
                Finish()

                return
            elif byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                if bCollMoveImPossible:
                    m_byCollMoveImpossCnt += 1
                else:
                    m_byCollMoveImpossCnt = 0

                SetSyncSendCheck( True )
            else:
                SetSyncSendCheck( False )

            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                Finish()

                return

    vTempPos: "RwV3d" = None
    UpdatePosition( vCurPos, vDestPos, vTempPos )

    vTempDir = vDestDir
    RwV3d vResultDir, vResultPos
    UpdateActorSlop( fElapsed, vTempDir, vTempPos, vCurDir.y, vResultDir, vResultPos )
    vResultPos.y = vTempPos.y

    # falling state check
    if m_pActor.GetFlags() & SLFLAG_FALLING_ENABLE and vCurPos.y - vDestPos.y > FALLING_CHECK_LEN:
        pBeData = m_pActor.GetBehaviorData()

        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_FALLING

        pCtrlStuff = pBeData.GetCtrlStuff()

        vSub = vDestPos - vCurPos
        vSub.y = 0.
        RwV3dNormalize( pCtrlStuff.uExtra.sFalling.vFallingDir, vSub )

        pCtrlStuff.uExtra.sFalling.byMoveDirection = m_MoveStuff.byMoveFlags

        if m_MoveStuff.byMoveFlags == NTL_MOVE_B:
            pCtrlStuff.uExtra.sFalling.fSpeed = m_fDefVelocity * NTL_BACKWARD_MOVEMENT_SPEED_RATE
        else:
            pCtrlStuff.uExtra.sFalling.fSpeed = m_fDefVelocity

        pCtrlStuff.uExtra.sFalling.fSearchHeight = vDestPos.y

        Finish()

        return

    if not ( NTL_MOVE_TURN_L == m_MoveStuff.byMoveFlags or NTL_MOVE_TURN_R == m_MoveStuff.byMoveFlags ):
        if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT != byColliResult:
            if not LimitPositionChangeCheck( fElapsed, vDestPos ):
                Finish()

                return

    m_pActor.SetDirection( vResultDir )
    m_pActor.SetPosition( vResultPos )

    CheckSwimming()

    UpdateSwimEffect()

    UpdateAnim()

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventKeyboardMoveStop:
        SetStop()

    return CNtlBehaviorVehicleMoveBase.HandleEvents( pMsg )

def UpdateData(self) -> None:
    CNtlBehaviorVehicleMoveBase.UpdateData()


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetBehaviorId( NTL_BEID_VEHICLE_MOVE )
        SetBehaviorName( NTL_BENAME_VEHICLE_MOVE )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlBehaviorVehicleMouseMove.Enter()

    m_vTargetPos = m_pActor.GetPosition()

    bSlowDown: "RwBool" = None
    if eTARGET_UPDATE_TYPE_STOP == UpdateTargetPos( bSlowDown ):
        SetStop()

def Exit(self) -> None:
    CNtlBehaviorVehicleMouseMove.Exit()

def Update(self, fElapsed) -> None:
    if m_bStop:
        UpdateAnim()
        return

    bSlowDown: "RwBool" = None
    eUpdateType = UpdateTargetPos( bSlowDown )

    if eTARGET_UPDATE_TYPE_STOP == eUpdateType:
        SetStop()

        return

    UpdateVelocity( fElapsed )

    vCurDir = m_pActor.GetDirection()
    vCurPos = m_pActor.GetPosition()

    fOldMoveDist = m_fMoveDist
    m_fMoveDist += m_fCurVelocity * (bSlowDown ? fElapsed * 0.5 : fElapsed)

    fMaxDist = m_pHermiteMoveSpline.GetMaxDistance()

    fTimeRatio = (fMaxDist <= 0.0001 ? 1. : m_fMoveDist / fMaxDist)

    if fTimeRatio >= 1.:
        fTimeRatio = 1.

        SetStop()

    RwV3d vDestDir, vDestPos

    m_pHermiteMoveSpline.GetPosAndDir( fTimeRatio, vDestDir, vDestPos )

    if m_bServerSyncPos:
        vDestPos.x += m_vServerSyncDir.x * m_fDeltaServerSyncDist
        vDestPos.z += m_vServerSyncDir.z * m_fDeltaServerSyncDist

    vDestPos.y = vCurPos.y
    Logic_GetWorldHeight( vDestPos, m_sHStuff )
    vDestPos.y = m_sHStuff.fFinialHeight + m_pVehicle.GetRideOnHeight() / 100.

    byColliResult = NTL_CHARACTER_COLLI_NONE

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        if not ( NTL_MOVE_TURN_L == m_MoveStuff.byMoveFlags or NTL_MOVE_TURN_R == m_MoveStuff.byMoveFlags ):
            bCollMoveImPossible: "RwBool" = None

            byColliResult = Logic_VehicleCollisionEx( m_pVehicle, vDestPos, m_fDefVelocity, vDestPos, bCollMoveImPossible, fElapsed )

            if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT == byColliResult:
                Finish()

                return
            elif byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                if bCollMoveImPossible:
                    m_byCollMoveImpossCnt += 1
                else:
                    m_byCollMoveImpossCnt = 0

                SetSyncSendCheck( True )

                m_fMoveDist = fOldMoveDist
            else:
                SetSyncSendCheck( False )

            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                Finish()

                return

    vTempPos: "RwV3d" = None
    UpdatePosition( vCurPos, vDestPos, vTempPos )

    vTempDir = vDestDir
    RwV3d vResultDir, vResultPos
    UpdateActorSlop( fElapsed, vTempDir, vTempPos, vCurDir.y, vResultDir, vResultPos )
    vResultPos.y = vTempPos.y

    if NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT != byColliResult:
        if not LimitPositionChangeCheck( fElapsed, vDestPos ):
            Finish()

            return

    vUpdateDir: "RwV3d" = None
    UpdateActorDir( fElapsed, vCurDir, vDestDir, vUpdateDir )

    vResultDir = vUpdateDir
    vResultPos = vDestPos

    m_pActor.SetDirection( vResultDir )
    m_pActor.SetPosition( vResultPos )

    CheckSwimming()

    UpdateSwimEffect()

    UpdateAnimFlag( vCurDir, vDestDir )

    UpdateAnim()

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlBehaviorVehicleMouseMove.HandleEvents( pMsg )

def UpdateData(self) -> None:
    CNtlBehaviorVehicleMouseMove.UpdateData()

def UpdateTargetPos(self, bSlowDown) -> "CNtlBehaviorVehicleFollowMove.eTARGET_UPDATE_TYPE":
    pTargetActor = GetNtlSobManager().GetSobObject( m_MoveStuff.hFollowSerialId )

    if None == pTargetActor:
        return eTARGET_UPDATE_TYPE_STOP

    vTargetPos = pTargetActor.GetPosition(); vTargetPos.y = 0.
    vSub = vTargetPos - m_vTargetPos
    vSub.y = 0.
    fSubDist = RwV3dLength( vSub )

    if fSubDist >= 1.:
        m_vTargetPos = vTargetPos

        m_fMoveDist = 0.

        InitTraceOfMoving()

    vMoveDir = vTargetPos - m_pActor.GetPosition(); vMoveDir.y = 0.
    fMoveDist = RwV3dNormalize( vMoveDir, vMoveDir )

    fVehicleRadius = m_pActor.GetSobProxy().GetPLEntityWidth()
    fVehicleRadius = (fVehicleRadius < m_pActor.GetSobProxy().GetPLEntityDepth()) ? m_pActor.GetSobProxy().GetPLEntityDepth() : fVehicleRadius

    fTargetRadius = pTargetActor.GetSobProxy().GetPLEntityWidth()
    fTargetRadius = (fTargetRadius < pTargetActor.GetSobProxy().GetPLEntityDepth()) ? pTargetActor.GetSobProxy().GetPLEntityDepth() : fTargetRadius

    if fVehicleRadius + fTargetRadius >= fMoveDist:
        return eTARGET_UPDATE_TYPE_STOP

    bSlowDown = False

    if fMoveDist < SLOW_DOWN_DIST:
        bSlowDown = True

    return eTARGET_UPDATE_TYPE_MOVE

def InitTraceOfMoving(self) -> None:
    m_pHermiteMoveSpline.Init()

    vAddPos: "RwV3d" = None

    vAddPos = m_pActor.GetPosition(); vAddPos.y = 0.
    m_pHermiteMoveSpline.AddNodePos( vAddPos )

    vVehicleDir = m_pActor.GetDirection(); vVehicleDir.y = 0.
    if RwV3dNormalize( vVehicleDir, vVehicleDir ) <= 0.0001:
        vVehicleDir.x = vVehicleDir.y = 0.
        vVehicleDir.z = 1.

    vVehiclePos = m_pActor.GetPosition(); vVehiclePos.y = 0.

    vMoveDir = m_vTargetPos - vVehiclePos
    vMoveDir.y = 0.
    if RwV3dNormalize( vMoveDir, vMoveDir ) > 0.:
        vAddPos = vVehiclePos + (vMoveDir * 2.) + vVehicleDir
        m_pHermiteMoveSpline.AddNodePos( vAddPos )

    vAddPos = m_vTargetPos
    vAddPos.y = 0.
    m_pHermiteMoveSpline.AddNodePos( vAddPos )

    m_pHermiteMoveSpline.BuildSpline()


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        m_fMoveSpeed = 0.
        m_fMoveFinishTime = 0.
        m_fMoveCurTime = 0.

        m_bStop = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    AttachPlayer( m_pActor.GetOwnerID(), m_pActor.GetSerialID() )

    UpdateData()

def Exit(self) -> None:
    DetachPlayer()

def Update(self, fElapsed) -> None:
    m_fMoveCurTime += fElapsed

    if m_fMoveCurTime >= m_fMoveFinishTime:
        m_fMoveCurTime = m_fMoveFinishTime

        if not m_bStop:
            m_bStop = True

            Vehicle_Anim_Stop()

    vNextDir = m_MoveStuff.vDir
    vNextPos = m_vSourcePos + m_vMoveDir * m_fMoveSpeed * m_fMoveCurTime

    RwV3d vResultDir, vResultPos
    UpdateActorSlop( fElapsed, vNextDir, vNextPos, 0., vResultDir, vResultPos )

    Logic_GetWorldHeight(vResultPos, m_sHStuff)
    vResultPos.y = m_sHStuff.fFinialHeight + m_pVehicle.GetRideOnHeight() / 100.

    m_pActor.SetDirection( vResultDir )
    m_pActor.SetPosition( vResultPos )

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventAnimEnd:
        pData = pMsg.pData

        if pData.uiBaseAnimKey == VEHICLE_STOP:
            Finish()

    return CNtlBehaviorBase.HandleEvents( pMsg )

def UpdateData(self) -> None:
    pBeData = m_pActor.GetBehaviorData()
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy( m_MoveStuff, pMoveStuff, len(SMoveStuff) )

    m_vSourcePos = m_pActor.GetPosition()

    m_vMoveDir = m_MoveStuff.vDest - m_vSourcePos
    m_vMoveDir.y = 0.
    RwV3dNormalize( m_vMoveDir, m_vMoveDir )

    m_fMoveSpeed = Logic_GetFrontRunSpeed( m_pPlayer )

    m_fMoveFinishTime = RwV3dNormalize( m_vMoveDir, m_vMoveDir ) / m_fMoveSpeed

    m_fMoveCurTime = 0.

    m_pActor.SetDirection( m_MoveStuff.vDir )

    m_bStop = False


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_byFallingState = FALIINGSTATE_WALK
        m_fFallingSpeed = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    AttachPlayer( m_pActor.GetOwnerID(), m_pActor.GetSerialID() )

    vDir = m_pActor.GetDirection(); vDir.y = 0.; RwV3dNormalize( vDir, vDir )
    m_pActor.SetDirection( vDir )

    pBeData = m_pActor.GetBehaviorData()
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_vFallingPos = m_pActor.GetPosition()
    m_vFallingDir = pCtrlStuff.uExtra.sFalling.vFallingDir
    m_fFallingHeight = pCtrlStuff.uExtra.sFalling.fSearchHeight
    m_fFallingWalkSpeed = pCtrlStuff.uExtra.sFalling.fSpeed * 0.5

    CNtlBehaviorBase.Enter()

def Exit(self) -> None:
    DetachPlayer()

    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    if m_byFallingState == FALIINGSTATE_END:
        return

    m_fFallingSpeed = m_fFallingSpeed - (JUMP_GRAVITY_SPEED * fElapsed)

    vDir = m_pActor.GetDirection()
    vPos = m_pActor.GetPosition()

    UpdatePositionMove( vPos, fElapsed )

    if m_byFallingState == FALIINGSTATE_WALK:
        UpdateWalking( vPos, fElapsed )
    elif m_byFallingState == FALIINGSTATE_FALLING:
        UpdateFalling( vPos, fElapsed )
    elif m_byFallingState == FALIINGSTATE_MOVE_LADNDING:
        UpdateMoveLanding( vPos, fElapsed )
    elif m_byFallingState == FALIINGSTATE_WATER_LADNDING:
        UPdateWaterLanding( vPos, fElapsed )

    bLandSuccess = False

    if m_fFallingHeight + FALLING_CHECK_LEN / 2.0 < m_sHStuff.fFinialHeight + GetHeightOffset():
        if vPos.y <= m_sHStuff.fFinialHeight + GetHeightOffset():
            bLandSuccess = True
    else:
        if vPos.y < m_fFallingHeight + FALLING_CHECK_LEN / 2.0 and vPos.y < m_sHStuff.fFinialHeight + GetHeightOffset():
            bLandSuccess = True

    if bLandSuccess:
        vPos.y = m_sHStuff.fFinialHeight + GetHeightOffset()

        ChangeFallingState( FALIINGSTATE_END )

    pBeData = m_pActor.GetBehaviorData()
    pMoveStuff = pBeData.GetMoveStuff()

    CNtlVector vHeading, vDest
    NtlGetDestination_Jump( vDir.x, vDir.y, vDir.z, m_fFallingSpeed, vPos.x, vPos.y, vPos.z, m_vFallingDir.x, m_vFallingDir.z, pMoveStuff.byMoveFlags, (fElapsed*1000.), 1.0, vHeading, vDest )

    vNewDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign( vNewDir, vHeading.x, 0.0, vHeading.z )

    m_pActor.SetPosition( vPos )
    m_pActor.SetDirection( vNewDir )

def UpdateData(self) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION( "CNtlBehaviorVehicleFalling::HandleEvents" )

    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey

        if uiAnimKey == VEHICLE_LANDING:
            Finish()

    NTL_RETURN( NTL_FSM_EVENTRES_PASS )

def SetAnimFalling(self) -> None:
    Vehicle_Anim_Run()

def SetAnimMoveLanding(self) -> None:
    Vehicle_Anim_Landing()

    vPos = m_pActor.GetPosition()
    vPos.y = m_sHStuff.fFinialHeight + GetHeightOffset()
    m_pActor.GetSobProxy().CreatePLEffect( NTL_VID_VEHICLE_LANDING_NORMAL, vPos )

def SetAnimWaterLanding(self) -> None:
    Vehicle_Anim_Landing()

    vPos = m_pActor.GetPosition()
    vPos.y = m_sHStuff.fFinialHeight + GetHeightOffset()
    m_pActor.GetSobProxy().CreatePLEffect( NTL_VID_VEHICLE_LANDING_WATER, vPos )

def LandingCheck(self, vPos) -> "RwBool":
    bLandSuccess = False

    if m_fFallingHeight + FALLING_CHECK_LEN / 2. < m_sHStuff.fFinialHeight + GetHeightOffset():
        if vPos.y <= m_sHStuff.fFinialHeight + GetHeightOffset() + 0.25:
            bLandSuccess = True
    else:
        if vPos.y < m_fFallingHeight + FALLING_CHECK_LEN / 2.0 and vPos.y <= m_sHStuff.fFinialHeight + GetHeightOffset() + 0.25:
            bLandSuccess = True

    if bLandSuccess:
        if Logic_IsSwimming( m_pActor, vPos, m_sHStuff.fWorldHeight, m_sHStuff.fWaterHeight ):
            ChangeFallingState( FALIINGSTATE_WATER_LADNDING )
        else:
            ChangeFallingState( FALIINGSTATE_MOVE_LADNDING )

        return True

    return False

def UpdatePositionMove(self, vPos, fElapsed) -> None:
    vOldPos: "RwV3d" = None
    RwV3dAssignMacro( vOldPos, vPos )

    fSpeed = m_fFallingWalkSpeed * fElapsed

    vPos.x += m_vFallingDir.x * fSpeed
    vPos.y += m_fFallingSpeed * fElapsed
    vPos.z += m_vFallingDir.z * fSpeed

    Logic_GetWorldHeight( m_pActor, vPos, m_sHStuff )

    vNextPos: "RwV3d" = None
    RwV3dAssignMacro( vNextPos, vPos )

    bCollMoveImPossible: "RwBool" = None
    byColliResult = Logic_VehicleCollisionEx( m_pVehicle, vPos, fSpeed, vNextPos, bCollMoveImPossible, fElapsed )

    if byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        vPos.x = vOldPos.x
        vPos.z = vOldPos.z
    else:
        vPos.x = vNextPos.x
        vPos.z = vNextPos.z

def UpdateWalking(self, vPos, fElapsed) -> None:
    vSub: "RwV3d" = None
    RwV3dSubMacro( vSub, vPos, m_vFallingPos )
    fWalkLen = RwV3dLength( vSub )

    if fWalkLen > FALLING_WALK_LEN:
        ChangeFallingState( FALIINGSTATE_FALLING )

    LandingCheck( vPos )

def UpdateFalling(self, vPos, fElapsed) -> None:
    LandingCheck( vPos )

def UpdateMoveLanding(self, vPos, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UPdateWaterLanding(self, vPos, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def ChangeFallingState(self, byFallingState) -> None:
    match byFallingState:
        case FALIINGSTATE_WALK:
            break
        case FALIINGSTATE_FALLING:
            SetAnimFalling()
        break
        case FALIINGSTATE_MOVE_LADNDING:
            SetAnimMoveLanding()
        break
        case FALIINGSTATE_WATER_LADNDING:
            SetAnimWaterLanding()
        break
        case FALIINGSTATE_END:
            if m_byFallingState == FALIINGSTATE_WATER_LADNDING:
                Finish()
        break

    m_byFallingState = byFallingState

def GetHeightOffset(self) -> "RwReal":
    return m_pVehicle.GetRideOnHeight() / 100.
