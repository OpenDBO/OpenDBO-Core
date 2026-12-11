# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharGroundMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharGroundMove.cpp` (2436 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorCharGroundMove import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# inventory
from NtlInventory import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# framework
from NtlCamera import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSlApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

FRAME_2 = (2.0 / 30.0)

# tw dead reckoning / collision report values
MOVE_COLLISION_CHECK_TIME = 0.5 // the avatar repeats its collision report at most self often
MOVE_GHOST_SNAP_TIME = 1.0 // held back by object collision self long, the prediction takes the free move
MOVE_PREDICT_SEED_RANGE = 30.0 // a server position further away than self is not trusted to seed the prediction
MOVE_SMOOTH_MIN_DIST = 0.1 // the shown position is pulled to the prediction above self distance
MOVE_SMOOTH_RATE = 0.8
MOVE_SMOOTH_RATE_BACK = 0.4 // pulling against the move direction
MOVE_SMOOTH_COLLISION_DIST = 0.3
MOVE_SMOOTH_COLLISION_MIN_RATE = 0.2
MOVE_LOCATION_SYNC_TIME = 0.5 // the moving avatar sends its position self often (not in tw)
MOVE_LOCATION_SYNC_TURN_TIME = 0.1 // sooner while it turns
MOVE_LOCATION_SYNC_TURN_COS = 0.9986 // cos(3 degrees)
MOVE_LOCATION_SYNC_STOPTURN_TIME = 0.05 // not turned self long after a turn, where the turn ended is sent
MOVE_TURNING_COS = 0.99999 // turned less than self in a frame, the avatar is not turning
MOVE_YAW_SAMPLE_MIN_TIME = 0.08 // headings closer than self do not measure the turn speed
MOVE_YAW_SAMPLE_MAX_TIME = 1.0 // further apart, the character was not turning
MOVE_YAW_MIN_DELTA = 0.035 // (2 degrees) a smaller change between headings is no turn
MOVE_YAW_EXTRAPOLATE_TIME = 0.2 // the turn goes on at the measured speed self long after a heading
MOVE_YAW_MAX_EXTRAPOLATE = 0.7 // (40 degrees) but never more than self
MOVE_TURN_SMOOTH_RATE = 15.0 // the shown facing follows the moving one (per second)


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_CHAR_GROUNDMOVE)
        SetBehaviorName(NTL_BENAME_CHAR_GROUNDMOVE)

        m_bSlowMove = False
        m_fSlowMoveTime = 0.0
        m_byDashState = DASH_STATE_MOVE
        m_pDashEffect = None
        m_pDashLine = None
        m_pDashEffectSmoke = None
        m_fEffectSmokeTime = 0.0
        m_bDashCameraEnable = False
        m_fPosChangeTime = 0.0
        m_byPosChangeCnt = 0
        m_byCollMoveImpossCnt = 0

        m_vPredictPos = ZeroAxis
        m_vPredictDir = ZeroAxis
        m_vGhostPos = ZeroAxis
        m_fGhostTime = 0.0
        m_bMoveCollision = False
        m_fForcedSpeed = 1.0
        m_vForcedDir = ZeroAxis

        m_bCollisionSent = False
        m_fLastCollisionRate = RwRealMAXVAL
        m_fCollisionCheckTime = MOVE_COLLISION_CHECK_TIME

        m_fLocationSyncTime = 0.0
        m_vLocationSyncDir = ZeroAxis
        m_vLastFrameDir = ZeroAxis
        m_fNoTurnTime = 0.0
        m_bTurnSyncPending = False

        m_fYawRate = 0.0
        m_fYawBudget = 0.0
        m_fYawExtrapolateTime = 0.0
        m_vYawSampleDir = ZeroAxis
        m_fYawSampleTime = 0.0

        m_fInterAnimTime = 0.0

def __del__(self):
    DestroyEndDashCamera()
    DestroyDashEffect()
    DestroyDashEffectSmoke()


def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    memcpy(m_MoveStuff, pBeData.GetMoveStuff(), len(SMoveStuff))

    if IsInMoveRound():
        Finish()
        return

    SetPathNode()
    SetTransform()
    CreateStartDashCamera()

    m_fDefaultWalkSpeed = Logic_GetDefaultFrontWalkSpeed(m_pActor)
    m_fDefaultRunSpeed = Logic_GetDefaultFrontRunSpeed(m_pActor)
    m_fDefaultBackSpeed = Logic_GetDefaultBackSpeed(m_pActor)

    ResetDeadReckoning(True)

    SetAnim(m_MoveStuff.byMoveFlags)

    # Idle -> Run 보간 애니메이션
    SetIdle2RunAnim()

    # Later, call base class enter.
    CNtlBehaviorBase.Enter()

def SetIdle2RunAnim(self) -> None:
    if m_pActor.GetSobProxy().GetDisableAniChange() or Logic_IsTransformSpinAttack(m_pActor) or Logic_IsTransformRollingAttack(m_pActor):
        return

    # 占쏙옙占신시울옙占쏙옙 占쏙옙占쏙옙 占쌍니몌옙占싱쇽옙占쏙옙 占쏙옙占싼댐옙.
    if Logic_GetPlayerRace(m_pActor) == RACE_NAMEK and Logic_IsTransform(m_pActor):
        return

    # Idle 占쌍니몌옙占싱쇽옙 占쏙옙占싹띰옙占쏙옙 占쏙옙환占싼댐옙.
    if not IsIdleAnimationPlaying():
        return

    # Idle -> Run Interpolation animation
    if m_MoveStuff.byMoveFlags == NTL_MOVE_F or m_MoveStuff.byType == NTL_MOVETARGET_LOC or m_MoveStuff.byType == NTL_MOVETARGET_ACTOR:
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
            pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
            if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):  # 스태프를 들고 있을때
                pSobProxy.SetBaseAnimation(NML_STAFF_IDLE_RUN_FRONT, False)
            else:  # �ƹ��͵� ��� ���� ������
                pSobProxy.SetBaseAnimation(IDLE_RUN_FRONT, False)
            m_bInterAnimEnd = False

def Exit(self) -> None:
    DestroyEndDashCamera()
    DestroyDashEffect()
    DestroyDashEffectSmoke()

    EndCollisionReport()

    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        if pBeData:
            pMoveSyncStuff = pBeData.GetMoveSyncStuff()
            pMoveSyncStuff.Clear()


    # 占쏙옙占쌩울옙 base class enter占쏙옙 호占쏙옙占싼댐옙.
    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    fElapsed = min(fElapsed, 0.2)

    if IsFinish() and not m_pActor.GetSobProxy().GetDisableAniChange():  # 애니메이션 변경안되는 상태에서는 끝내지 않는다. (회전공격을 위해)
        return

    # 占쏙옙占쏙옙 占쌍니몌옙占싱쇽옙 처占쏙옙 (2Frame 占식븝옙占쏙옙 占싱듸옙占싼댐옙)
    if not m_bInterAnimEnd:
        if m_fInterAnimTime < FRAME_2:
            m_fInterAnimTime += fElapsed
            return
        else:
            m_bInterAnimEnd = True
            m_fInterAnimTime = 0.0

    bFinish = False
    match m_MoveStuff.byType:
        case NTL_MOVETARGET_DIR:
            bFinish = UpdateDirectionMove(fElapsed)
        break
        case NTL_MOVETARGET_LOC:
            bFinish = UpdateLocationMove(fElapsed)
        break
        case NTL_MOVETARGET_ACTOR:
            if not Logic_IsTransformSpinAttack(m_pActor) and not Logic_IsTransformRollingAttack(m_pActor):  # When spin attack, do not move target.
                bFinish = UpdateTargetMove(fElapsed)
        break
        case NTL_MOVETARGET_DASH:
            UpdateDashMove(fElapsed)
        break
        case NTL_MOVETARGET_DASH_ACTOR:
            bFinish = UpdateDashTargetMove(fElapsed)
        break
        case _:
            bFinish = True

    if not bFinish:
        UpdateLocationSync(fElapsed)

    UpdateAnimSpeed()

    if bFinish and (not Logic_IsTransformSpinAttack(m_pActor) and not Logic_IsTransformRollingAttack(m_pActor)):
        Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlBehaviorCharGroundMove::HandleEvents")

    if pMsg.Id == g_EventAnimFootStep:
        if not m_sHStuff.bWaterAttr or m_sHStuff.fWorldHeight > m_sHStuff.fWaterHeight:
            FootStepMaterialProc(pMsg)
        else:
            vPos = m_pActor.GetPosition()
            pSobProxy = m_pActor.GetSobProxy()
            vPos.y = m_sHStuff.fWaterHeight
            pSobProxy.CreatePLEffect(NTL_VID_WATER_FOOT, vPos)

    elif pMsg.Id == g_EventSobEquipChange:
        byMoveType = m_MoveStuff.byType
        if byMoveType == NTL_MOVETARGET_DIR or byMoveType == NTL_MOVETARGET_LOC or byMoveType == NTL_MOVETARGET_ACTOR:
            SetAnim(m_MoveStuff.byMoveFlags)
    elif pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey

        if uiAnimKey == IDLE_RUN_FRONT or uiAnimKey == NML_STAFF_IDLE_RUN_FRONT:  # Completion processing of interpolation animation
            SetAnim(m_MoveStuff.byMoveFlags)
            m_bInterAnimEnd = True

        if m_byDashState == DASH_STATE_LANDING or m_byDashState == DASH_STATE_END:
            if uiAnimKey == NML_DASH_FRONT or uiAnimKey == NML_DASH_BACK or uiAnimKey == NML_DASH_LEFT or uiAnimKey == NML_DASH_RIGHT:
                Finish()
    elif pMsg.Id == g_EventSobMoveCollision:
        OnMoveCollision(SNtlEventSobMoveCollision( pMsg.pData ))
    elif pMsg.Id == g_EventSobMoveCollisionEnd:
        OnMoveCollisionEnd(SNtlEventSobMoveCollisionEnd( pMsg.pData ))
    elif pMsg.Id == g_EventSobChangeHeading:
        OnChangeHeading(SNtlEventSobChangeHeading( pMsg.pData ).vDir)
    elif pMsg.Id == g_EventSobMoveSync:
        pMoveSync = SNtlEventSobMoveSync( pMsg.pData )
        OnMoveSync(pMoveSync.vLoc, pMoveSync.vDir)

        # applied right away, the old move sync queue of the base class is not used by the ground move
        NTL_RETURN(NTL_FSM_EVENTRES_PASS)
    elif pMsg.Id == g_EventTransform:
        pEvent = pMsg.pData
        if pEvent.sApsectState.sAspectStateBase.byAspectStateId == ASPECTSTATE_INVALID:  # 占쏙옙占쏙옙 占쏙옙占쏙옙
            SetAnim(m_MoveStuff.byMoveFlags)

    NTL_RETURN(CNtlBehaviorCharMove.HandleEvents(pMsg))

def UpdateData(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    SetAnim(m_MoveStuff.byMoveFlags)

    # tw: every move packet of another client restarts the prediction from the server position
    ResetDeadReckoning()

    # the move packet just sent the avatar position
    m_fLocationSyncTime = 0.0
    m_vLocationSyncDir = m_pActor.GetDirection()

def FootStepMaterialProc(self, pMsg) -> None:
    vPos = m_pActor.GetPosition()

    if m_pActor.GetClassID() == SLCLASS_AVATAR or m_pActor.GetClassID() == SLCLASS_MONSTER:
        pData = SNtlEventFootStep(pMsg.pData)
        pEvent = SEventFootStep(pData.pData)
        pEntity: "CNtlPLEntity" = None
        cSoundResoureName = [None] * 64  # was RwChar[64]
        cEffectResoureName = [None] * 64  # was RwChar[64]

        byMaterial = 0
        fHeight = 0.0

        # Cz : CNtlPLGlobal::m_pWHEntity ���强�� ������ GetWorldHeight�� ȣ���մϴ�.
        #		Performance占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占실뤄옙 占쏙옙占쏙옙歐占쏙옙 占싹울옙占쏙옙占싹댐옙.
        #		문제의 요지가 있을 경우 진성이를 호출해 주세요.
        if not (GetSceneManager().GetWorldHeight(vPos, fHeight, None) and CNtlPLGlobal.m_pWHEntity):
            byMaterial = GetSceneManager().GetWorldMaterialAttribute(vPos)

        iChannelGroup = (m_pActor.GetClassID() == SLCLASS_AVATAR)
        ? CHANNEL_GROUP_AVATAR_EFFECT_SOUND
        super().__init__()  # was a C++ initializer list: CHANNEL_GROUP_EFFECT_SOUND

        if pEvent.eFootStepMobType == FOOT_TYPE_LARGE or (m_pActor.GetFlags() & SLFLAG_LARGE_FOOT_SOUND):  # 占쏙옙占쏙옙 占쏙옙 占쏙옙占쌘깍옙 占쌀몌옙
            sprintf_s(cSoundResoureName, 64, "%s_L_%u.wav", NAMING_SOUND_FOOTSTEP, NtlRandomNumber(0, 3))

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = iChannelGroup
            tSoundParam.pcFileName = cSoundResoureName
            tSoundParam.bLoop = False
            tSoundParam.fVolume = NtlRandomNumber(0.7, 1.0)
            tSoundParam.fPitch = NtlRandomNumber(0.97, 1.03)
            tSoundParam.fXPos = vPos.x
            tSoundParam.fYPos = vPos.y
            tSoundParam.fZPos = vPos.z
            tSoundParam.fMinDistance = 7.0
            tSoundParam.fMaxDistance = 25.0

            GetSoundManager().Play(tSoundParam)
        else:  # 占싹뱄옙 占쏙옙 占쏙옙占쌘깍옙 占쌀몌옙
            sprintf_s(cSoundResoureName, 64, "%s_%u_%u.wav", NAMING_SOUND_FOOTSTEP, byMaterial, NtlRandomNumber(0, 3))

            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = iChannelGroup
            tSoundParam.pcFileName = cSoundResoureName
            tSoundParam.bLoop = False
            tSoundParam.fVolume = NtlRandomNumber(0.7, 1.0)
            tSoundParam.fPitch = NtlRandomNumber(0.97, 1.03)
            tSoundParam.fXPos = vPos.x
            tSoundParam.fYPos = vPos.y
            tSoundParam.fZPos = vPos.z
            tSoundParam.fMinDistance = 2.0
            tSoundParam.fMaxDistance = 10.0

            GetSoundManager().Play(tSoundParam)

        sprintf_s(cEffectResoureName, 64, "%s_%u_%c_%u", NAMING_EFFECT_FOOTSTEP, byMaterial, (pEvent.eFootStepType ? 'R' : 'L'), NtlRandomNumber(0, 1))
        if CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_EFFECT, cEffectResoureName):
            pEntity = m_pActor.GetSobProxy().CreatePLEffect(cEffectResoureName, vPos)
            if pEntity:
                pEntity.SetRotate(0.0, CNtlMath.LineToAngleY(m_pActor.GetDirection()), 0.0)

def IsInDestMoveRound(self) -> "RwBool":
    vPos = m_pActor.GetPosition()
    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, m_MoveStuff.vDest, vPos)
    vDir.y = 0.0
    fLen = RwV3dLength(vDir)
    if fLen < 0.05:
        return True

    return False

def IsInFollowMoveRound(self) -> "RwBool":
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_MoveStuff.hFollowSerialId))
    if pTargetActor == None:
        return True

    vPos = m_pActor.GetPosition()
    vDestPos = pTargetActor.GetPosition()
    # An object that floats on top of the terrain and drifts.
    if pTargetActor.GetFlags() & SLFLAG_CAN_GROUND_FLY:
        vDestPos.y -= Logic_GetGroundFlyHeight(pTargetActor)

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)

    # Obtain the current distance.
    fCurrLen = RwV3dLength(vDir)

    fInRange = m_MoveStuff.fFollowRange/**FOLLOW_ERROR_RANGE*/  # disable by daneos

    if fCurrLen <= fInRange:
        return True

    # 2d Check the distance.
    vDir.y = 0.0
    fCurrLen = RwV3dLength(vDir)
    if fCurrLen <= fInRange / 2.0:
        return True

    return False

def IsInMoveRound(self) -> "RwBool":
    if m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        return IsInDestMoveRound()
    elif m_MoveStuff.byType == NTL_MOVETARGET_ACTOR or m_MoveStuff.byType == NTL_MOVETARGET_DASH_ACTOR:
        return IsInFollowMoveRound()

    return False

def LimitPositionChangeCheck(self, fElapsed) -> None:
    m_fPosChangeTime += fElapsed
    m_byPosChangeCnt += 1
    if m_fPosChangeTime >= MOVE_POSITION_CHANGE_CHECK_TIME:
        if m_byPosChangeCnt >= 3:
            vPos = m_pActor.GetPosition()
            vSub: "RwV3d" = None
            RwV3dSubMacro(vSub, vPos, m_vChangeOldPos)
            if RwV3dLength(vSub) <= MOVE_POSITION_CHANGE_LIMIT_RANGE:
                Finish()
            else:
                RwV3dAssignMacro(m_vChangeOldPos, vPos)

        m_fPosChangeTime -= MOVE_POSITION_CHANGE_CHECK_TIME
        m_byPosChangeCnt = 0

def SetPathNode(self) -> None:
    if m_MoveStuff.byPathNodeNum:
        for i in range(0, m_MoveStuff.byPathNodeNum):
            AddPathNode(m_MoveStuff.arrPathNode[i])

        RwV3dAssignMacro(m_MoveStuff.vDest, m_MoveStuff.arrPathNode[0])

def SetTransform(self) -> None:
    vPos = m_pActor.GetPosition()
    RwV3dAssignMacro(m_vChangeOldPos, vPos)

    if m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        vDir: "RwV3d" = None
        RwV3dSubMacro(vDir, m_MoveStuff.vDest, vPos)
        vDir.y = 0.0
        if RwV3dLength(vDir) > 0.001:
            RwV3dNormalize(vDir, vDir)
        else:
            RwV3dAssignMacro(vDir, m_pActor.GetDirection())

        m_pActor.SetDirection(vDir)

    # it is determined whether it is a slow move.
    elif m_MoveStuff.byType == NTL_MOVETARGET_ACTOR:
        pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_MoveStuff.hFollowSerialId))
        if pTargetActor:
            vDestPos = pTargetActor.GetPosition()

            # ���� ���� ���� ���� ����ٴϴ� ��ü�� ���.
            if pTargetActor.GetFlags() & SLFLAG_CAN_GROUND_FLY:
                vDestPos.y -= Logic_GetGroundFlyHeight(pTargetActor)

            NTL_ASSERT(m_pActor != pTargetActor, "CNtlBehaviorCharGroundMove::SetTransform")

            vDir: "RwV3d" = None
            RwV3dSubMacro(vDir, vDestPos, vPos)

            # Obtain the current distance.
            vDir.y = 0.0
            fCurrLen = RwV3dLength(vDir)
            if fCurrLen - m_MoveStuff.fFollowRange < SLOW_MOVE_RANGE:
                pass  # TODO(snake): port the rest of this
                #   m_bSlowMove = TRUE; // by daneos

            RwV3dNormalize(vDir, vDir)
            m_pActor.SetDirection(vDir)

    elif m_MoveStuff.byType == NTL_MOVETARGET_DASH:
        m_fDashLadingDist = NTL_DASH_SPEED*DASH_LANDING_TIME

        Logic_GetWorldHeight(m_MoveStuff.vDest, m_sHStuff)
        m_MoveStuff.vDest.y = m_sHStuff.fFinialHeight
        m_fDashDestPosY = m_MoveStuff.vDest.y

def SetAnim(self, byMoveFlags) -> None:
    if m_pActor.GetSobProxy().GetDisableAniChange():
        return

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    if m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

        if byMoveFlags == NTL_MOVE_F or byMoveFlags == NTL_MOVE_F_TURN_L or byMoveFlags == NTL_MOVE_F_TURN_R:
            if Logic_IsTransformGreatNamek(m_pActor):  # Transformation
                uiNextAnimKey = TRANS_RUN_FRONT
            elif Logic_IsTransformSpinAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif Logic_IsTransformRollingAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                uiNextAnimKey = NML_STAFF_FRONT_RUN
            else:
                uiNextAnimKey = RUN_FRONT
        elif byMoveFlags == NTL_MOVE_B or byMoveFlags == NTL_MOVE_B_TURN_L or byMoveFlags == NTL_MOVE_B_TURN_R:
            if Logic_IsTransformGreatNamek(m_pActor):  # Transformation
                uiNextAnimKey = TRANS_RUN_BACK
            elif Logic_IsTransformSpinAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif Logic_IsTransformRollingAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                uiNextAnimKey = NML_STAFF_BACK_RUN
            else:
                uiNextAnimKey = RUN_BACK
        elif byMoveFlags == NTL_MOVE_L or byMoveFlags == NTL_MOVE_L_TURN_L or byMoveFlags == NTL_MOVE_L_TURN_R:
            pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
            if Logic_IsTransformSpinAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif Logic_IsTransformRollingAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            else:
                uiNextAnimKey = NML_MOVE_LEFT
        elif byMoveFlags == NTL_MOVE_R or byMoveFlags == NTL_MOVE_R_TURN_L or byMoveFlags == NTL_MOVE_R_TURN_R:
            pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
            if Logic_IsTransformSpinAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif Logic_IsTransformRollingAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            else:
                uiNextAnimKey = NML_MOVE_RIGHT
        elif byMoveFlags == NTL_MOVE_TURN_L:
            if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                uiNextAnimKey = NML_STAFF_LEFT_TURN
            else:
                uiNextAnimKey = TURN_LEFT
        elif byMoveFlags == NTL_MOVE_TURN_R:
            if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                uiNextAnimKey = NML_STAFF_RIGHT_TURN
            else:
                uiNextAnimKey = TURN_RIGHT
    elif m_MoveStuff.byType == NTL_MOVETARGET_LOC or m_MoveStuff.byType == NTL_MOVETARGET_ACTOR:
        bWalkMove = Logic_IsActorWalkMove(m_pActor, m_MoveStuff.byFormFlag)
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

        if bWalkMove:
            uiNextAnimKey = WALK_FRONT
        else:
            if Logic_IsTransformGreatNamek(m_pActor):  # 占쏙옙占신쏙옙
                uiNextAnimKey = TRANS_RUN_FRONT
            elif Logic_IsTransformSpinAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif Logic_IsTransformRollingAttack(m_pActor):
                uiNextAnimKey = TRANS_IDLE
            elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                uiNextAnimKey = NML_STAFF_FRONT_RUN
            else:
                uiNextAnimKey = RUN_FRONT
    elif m_MoveStuff.byType == NTL_MOVETARGET_DASH:
        if byMoveFlags == NTL_MOVE_F:
            uiNextAnimKey = NML_DASH_FRONT
        elif byMoveFlags == NTL_MOVE_B:
            uiNextAnimKey = NML_DASH_BACK
        elif byMoveFlags == NTL_MOVE_L:
            uiNextAnimKey = NML_DASH_LEFT
        else:
            uiNextAnimKey = NML_DASH_RIGHT

        bootsGrade = Logic_GetBootsGrade(m_pActor)
        match bootsGrade:
            case (0):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_01, NTL_VID_DASH_ACTIVE_02)
                break
            case (1):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (2):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (3):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (4):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (5):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREEN_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (6):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREEN_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (7):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREENT_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (8):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREENT_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (9):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (10):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (11):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (12):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (13):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_RED_01, NTL_VID_DASH_ACTIVE_RED_02)
                break
            case (14):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_REDT_01, NTL_VID_DASH_ACTIVE_REDT_02)
                break
            case (15):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_PURPLE_01, NTL_VID_DASH_ACTIVE_PURPLE_02)
                break

        UpdateDashEffect(byMoveFlags, m_MoveStuff.vDir)
    elif m_MoveStuff.byType == NTL_MOVETARGET_DASH_ACTOR:
        uiNextAnimKey = NML_DASH_FRONT

        vDir = m_pActor.GetDirection()

        bootsGrade = Logic_GetBootsGrade(m_pActor)
        match bootsGrade:
            case (0):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_01, NTL_VID_DASH_ACTIVE_02)
                break
            case (1):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (2):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (3):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (4):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_BLUE_01, NTL_VID_DASH_ACTIVE_BLUE_02)
                break
            case (5):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREEN_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (6):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREEN_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (7):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREENT_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (8):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_GREENT_01, NTL_VID_DASH_ACTIVE_GREEN_02)
                break
            case (9):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (10):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (11):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (12):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_YELLOW_01, NTL_VID_DASH_ACTIVE_YELLOW_02)
                break
            case (13):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_RED_01, NTL_VID_DASH_ACTIVE_RED_02)
                break
            case (14):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_REDT_01, NTL_VID_DASH_ACTIVE_REDT_02)
                break
            case (15):
                CreateDashEffect(byMoveFlags, NTL_VID_DASH_ACTIVE_PURPLE_01, NTL_VID_DASH_ACTIVE_PURPLE_02)
                break

        UpdateDashEffect(NTL_MOVE_F, vDir)

    if uiCurrAnimKey != uiNextAnimKey:
        pSobProxy.SetBaseAnimation(uiNextAnimKey)

def CreateStartDashCamera(self) -> None:
    if m_MoveStuff.byType != NTL_MOVETARGET_DASH:
        return

    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        return

    # camera screen motion blur
    GetNtlGameCameraManager().GetCamera().SetEnableBlur(True, 0.9)

    CNtlSLEventGenerator.CameraDash(m_pActor.GetSerialID(), Logic_GetDashSpeed(m_pActor), m_MoveStuff.vDest)

    m_bDashCameraEnable = True

def DestroyEndDashCamera(self) -> None:
    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        return

    if m_MoveStuff.byType != NTL_MOVETARGET_DASH:
        return

    if not m_bDashCameraEnable:
        return

    # camera screen motion blur
    GetNtlGameCameraManager().GetCamera().SetEnableBlur(False)

    CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_DASH)
    m_bDashCameraEnable = False

def SetDashAnimEnd(self) -> None:
    if m_MoveStuff.byType == NTL_MOVETARGET_DASH:
        uiNextAnimKey: "RwUInt32" = None

        # if(m_MoveStuff.byMoveFlags == NTL_MOVE_F)
        # uiNextAnimKey = FLYING_MOVE_FRONT;
        # else if(m_MoveStuff.byMoveFlags == NTL_MOVE_B)
        # uiNextAnimKey = FLYING_MOVE_BACK;
        # else if(m_MoveStuff.byMoveFlags == NTL_MOVE_L)
        # uiNextAnimKey = NML_MOVE_LEFT;
        # else
        # uiNextAnimKey = NML_MOVE_RIGHT;

        pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
        pSobProxy.SetBaseAnimation(pSobProxy.GetBaseAnimationKey(), False)

#////////////////////////////////////////////////////////////////////////
# tw dead reckoning
#
# A character moved by another client is not simulated from where it is shown. The behavior
# keeps its own prediction that every server move restarts from the server position, and the
# shown position follows the prediction and is pulled onto it, so a correction slides instead
# of teleporting. When an object stops the prediction on this client but its owner reported
# nothing, the same move without object collision (the ghost) takes over after a second.
#////////////////////////////////////////////////////////////////////////

def IsDeadReckoning(self) -> "RwBool":
    # the avatar moves itself, everything else follows the server
    return m_pActor.GetClassID() != SLCLASS_AVATAR

def ResetDeadReckoning(self, bSnapDir) -> None:
    if not IsDeadReckoning():
        return

    vActorPos = m_pActor.GetPosition()
    vSeedPos = m_MoveStuff.vCurrLoc

    # some move events leave the current location empty
    vSub = vSeedPos - vActorPos
    if (vSeedPos.x == 0.0 and vSeedPos.z == 0.0) or RwV3dLength(vSub) > MOVE_PREDICT_SEED_RANGE:
        vSeedPos = vActorPos

    m_vPredictPos = vSeedPos
    m_vGhostPos = vSeedPos
    m_fGhostTime = 0.0

    vDir = m_MoveStuff.vDir
    vDir.y = 0.0
    if RwV3dLength(vDir) > 0.001:
        RwV3dNormalize(m_vPredictDir, vDir)
    else:
        m_vPredictDir = m_pActor.GetDirection()

    # a new move measures the turn from its heading again
    m_fYawRate = 0.0
    m_fYawBudget = 0.0
    m_fYawExtrapolateTime = 0.0
    m_vYawSampleDir = m_vPredictDir
    m_fYawSampleTime = 0.0

    # a move that starts faces its way at once, a changed move key turns the shown facing smoothly
    if bSnapDir and m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        m_pActor.SetDirection(m_vPredictDir)

def BeginDeadReckoning(self, vPos, vDir) -> "RwBool":
    bMoveGhost = False

    if m_fGhostTime > MOVE_GHOST_SNAP_TIME:
        # an object held the prediction back for a while, its owner went on without it
        if not m_bMoveCollision:
            m_vPredictPos = m_vGhostPos

        m_fGhostTime = 0.0
    elif m_fGhostTime >= 0.0001:
        bMoveGhost = True

    # the prediction lost track (far from where the character is shown), start over from there
    vShown = m_pActor.GetPosition()
    vSub = m_vPredictPos - vShown
    if RwV3dLength(vSub) > MOVE_PREDICT_SEED_RANGE:
        m_vPredictPos = vShown
        m_vGhostPos = vShown
        bMoveGhost = False

    vPos = m_vPredictPos
    vDir = m_vPredictDir

    return bMoveGhost

def MoveGhost(self, vDir, fSpeed, fElapsed) -> None:
    CNtlVector vHeading, vDest
    NtlGetDestination_Keyboard(vDir.x, vDir.y, vDir.z, fSpeed, m_vGhostPos.x, m_vGhostPos.y, m_vGhostPos.z, m_MoveStuff.byMoveFlags, fElapsed * 1000., 1.0, vHeading, vDest)

    m_vGhostPos.x = vDest.x
    m_vGhostPos.z = vDest.z

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, m_vGhostPos, sHStuff)
    m_vGhostPos.y = sHStuff.fFinialHeight

def EndDeadReckoning(self, vOldPos, vNewPos, vNewDir, fSpeed, fElapsed, bBlocked, bMoveGhost) -> None:
    # count how long an object holds the prediction back (not while its owner reports the same)
    if bBlocked:
        m_fGhostTime = m_bMoveCollision ? 0.0 : m_fGhostTime + fElapsed

    # the shown position makes the same step as the prediction, towards it
    vShown = m_pActor.GetPosition()
    vStep = vNewPos - vOldPos
    fStep = RwV3dLength(vStep)

    vFollowDir = vNewPos - vShown
    vDisplay = vShown
    if RwV3dLength(vFollowDir) > 0.0001:
        RwV3dNormalize(vFollowDir, vFollowDir)
        vDisplay = vShown + vFollowDir * fStep
    else:
        vFollowDir = ZeroAxis

    # and is pulled onto it
    vRemainDir = vNewPos - vDisplay
    fRemain = RwV3dLength(vRemainDir)
    if fRemain > MOVE_SMOOTH_MIN_DIST:
        RwV3dNormalize(vRemainDir, vRemainDir)

        fRate = RwV3dDotProduct(vFollowDir, vRemainDir) < 0.0 ? MOVE_SMOOTH_RATE_BACK : MOVE_SMOOTH_RATE

        fPullSpeed = fSpeed
        if m_MoveStuff.byType == NTL_MOVETARGET_DIR and m_bMoveCollision and fRemain < MOVE_SMOOTH_COLLISION_DIST:
            fPullSpeed = fSpeed * max(m_fForcedSpeed, MOVE_SMOOTH_COLLISION_MIN_RATE)

        fPull = fPullSpeed * fRate * fElapsed * fRemain
        if fPull > fRemain:
            fPull = fRemain

        vDisplay = vDisplay + vRemainDir * fPull

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vDisplay, sHStuff)
    if sHStuff.fFinialHeight > -500.:
        vDisplay.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vDisplay)
    SetShownDirection(vNewDir, fElapsed)

    m_vPredictPos = vNewPos
    m_vPredictDir = vNewDir

    if not bMoveGhost:
        m_vGhostPos = vNewPos

def OnMoveCollision(self, pCollision) -> None:
    # the avatar is the one reporting it
    if not IsDeadReckoning():
        return

    vDir = pCollision.vDir
    vDir.y = 0.0
    if RwV3dLength(vDir) > 0.001:
        RwV3dNormalize(vDir, vDir)
    else:
        vDir = m_vPredictDir

    vDirForced = pCollision.vDirForced
    vDirForced.y = 0.0
    if RwV3dLength(vDirForced) > 0.001:
        RwV3dNormalize(vDirForced, vDirForced)
    else:
        vDirForced = vDir

    m_MoveStuff.vDir = vDir
    m_vPredictDir = vDir
    m_vPredictPos = pCollision.vLoc
    m_vGhostPos = pCollision.vLoc
    m_pActor.SetDirection(m_vPredictDir)

    m_bMoveCollision = True
    m_fForcedSpeed = pCollision.fForcedSpeed
    m_vForcedDir = vDirForced

def OnMoveCollisionEnd(self, pCollisionEnd) -> None:
    if not IsDeadReckoning():
        return

    m_vPredictPos = pCollisionEnd.vLoc
    m_vGhostPos = pCollisionEnd.vLoc
    m_bMoveCollision = False
    m_fForcedSpeed = 1.0

# tw (0x60AF20): GU_CHAR_CHANGE_HEADING turns the move as well as the actor
def OnChangeHeading(self, vDir) -> None:
    vHeading = vDir
    vHeading.y = 0.0
    if RwV3dLength(vHeading) <= 0.001:
        return

    RwV3dNormalize(vHeading, vHeading)

    m_MoveStuff.vDir = vHeading

    if IsDeadReckoning():
        # the shown facing eases after the prediction
        m_vPredictDir = vHeading
        OnHeadingSample(vHeading)
        return

    m_pActor.SetDirection(vHeading)

# Position the moving player sent a moment ago (relayed by the server). Not in tw: without it
# a player steering with the mouse drifts away from where the others see it, every turn reaches
# them a little late and nothing corrects it until the next move key changes. The prediction is
# moved there, the shown position slides after it.
def OnMoveSync(self, vLoc, vDir) -> None:
    if not IsDeadReckoning():
        return

    m_vPredictPos = vLoc
    m_vGhostPos = vLoc
    m_fGhostTime = 0.0

    if m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        vHeading = vDir
        vHeading.y = 0.0
        if RwV3dLength(vHeading) > 0.001:
            RwV3dNormalize(vHeading, vHeading)
            m_MoveStuff.vDir = vHeading
            m_vPredictDir = vHeading
            OnHeadingSample(vHeading)

def Move_GetYaw(vDir) -> "RwReal":
    return atan2f(vDir.x, vDir.z)

def Move_WrapAngle(fAngle) -> "RwReal":
    while fAngle > rwPI:
        fAngle -= 2.0 * rwPI
    while fAngle < -rwPI:
        fAngle += 2.0 * rwPI

    return fAngle

def Move_GetYawDir(fYaw) -> "RwV3d":
    vDir: "RwV3d" = None
    vDir.x = sinf(fYaw)
    vDir.y = 0.0
    vDir.z = cosf(fYaw)

    return vDir

def Move_IsKeyboardTurn(byMoveFlags) -> "RwBool":
    return byMoveFlags >= NTL_MOVE_TURN_L and byMoveFlags <= NTL_MOVE_B_TURN_R_JUMP

# A heading of another client's character arrived (change heading or position sync). The turn
# speed is measured between headings far enough apart, the prediction then keeps turning at it
# for a moment: the headings come every 0.1 - 0.3 seconds while the mouse turns the character,
# followed one by one the character ran a polygon and was pulled back onto the curve each time.
def OnHeadingSample(self, vDir) -> None:
    if m_fYawSampleTime >= MOVE_YAW_SAMPLE_MIN_TIME:
        fRate = 0.0
        if m_fYawSampleTime <= MOVE_YAW_SAMPLE_MAX_TIME and RwV3dLength(m_vYawSampleDir) > 0.001:
            fDelta = Move_WrapAngle(Move_GetYaw(vDir) - Move_GetYaw(m_vYawSampleDir))
            if fabs(fDelta) > MOVE_YAW_MIN_DELTA:
                fRate = fDelta / m_fYawSampleTime

        m_fYawRate = fRate
        m_vYawSampleDir = vDir
        m_fYawSampleTime = 0.0

    m_fYawExtrapolateTime = 0.0
    m_fYawBudget = min(fabs(m_fYawRate) * MOVE_YAW_EXTRAPOLATE_TIME, MOVE_YAW_MAX_EXTRAPOLATE)

def ExtrapolateHeading(self, vDir, fElapsed) -> None:
    m_fYawSampleTime += fElapsed

    # a keyboard turn is in the move flags already, an object in the way sets the way itself
    if Move_IsKeyboardTurn(m_MoveStuff.byMoveFlags) or m_bMoveCollision:
        return

    if m_fYawRate == 0.0 or m_fYawBudget <= 0.0 or m_fYawExtrapolateTime >= MOVE_YAW_EXTRAPOLATE_TIME:
        return

    fStep = m_fYawRate * fElapsed
    if fabs(fStep) > m_fYawBudget:
        fStep = fStep > 0.0 ? m_fYawBudget : -m_fYawBudget

    m_fYawBudget -= fabs(fStep)
    m_fYawExtrapolateTime += fElapsed

    vDir = Move_GetYawDir(Move_GetYaw(vDir) + fStep)
    m_vPredictDir = vDir

# the shown facing turns after the predicted one instead of jumping to every heading
def SetShownDirection(self, vDir, fElapsed) -> None:
    vTarget = vDir
    vTarget.y = 0.0
    vCurr = m_pActor.GetDirection()
    vCurr.y = 0.0

    if RwV3dLength(vTarget) <= 0.001:
        return

    if RwV3dLength(vCurr) <= 0.001:
        m_pActor.SetDirection(vTarget)
        return

    fCurrYaw = Move_GetYaw(vCurr)
    fDelta = Move_WrapAngle(Move_GetYaw(vTarget) - fCurrYaw)
    if fabs(fDelta) < 0.01:
        RwV3dNormalize(vTarget, vTarget)
        m_pActor.SetDirection(vTarget)
        return

    fRate = 1.0 - expf(-MOVE_TURN_SMOOTH_RATE * fElapsed)
    vShown = Move_GetYawDir(fCurrYaw + fDelta * fRate)
    m_pActor.SetDirection(vShown)

def UpdateLocationSync(self, fElapsed) -> None:
    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        return

    if m_MoveStuff.byType != NTL_MOVETARGET_DIR and m_MoveStuff.byType != NTL_MOVETARGET_LOC:
        return

    m_fLocationSyncTime += fElapsed

    vDir = m_pActor.GetDirection()

    # a curve run with the mouse sends its heading only every 10 degrees, the others fall behind
    # on the inside of it; follow it closer
    vFlatDir = vDir
    vFlatSent = m_vLocationSyncDir
    vFlatDir.y = 0.0
    vFlatSent.y = 0.0
    bTurned = False
    bSentDir = False
    bTurning = False
    if RwV3dLength(vFlatDir) > 0.001:
        RwV3dNormalize(vFlatDir, vFlatDir)

        if RwV3dLength(vFlatSent) > 0.001:
            RwV3dNormalize(vFlatSent, vFlatSent)
            fSentDot = RwV3dDotProduct(vFlatDir, vFlatSent)
            bTurned = fSentDot < MOVE_LOCATION_SYNC_TURN_COS
            bSentDir = fSentDot >= MOVE_TURNING_COS

        # still turning this frame?
        if RwV3dLength(m_vLastFrameDir) > 0.001:
            bTurning = RwV3dDotProduct(vFlatDir, m_vLastFrameDir) < MOVE_TURNING_COS

        m_vLastFrameDir = vFlatDir

    m_fNoTurnTime = bTurning ? 0.0 : m_fNoTurnTime + fElapsed

    # the turn stopped: where it ended is sent at once, the others stop turning the character
    bTurnEnd = False
    if m_bTurnSyncPending and m_fNoTurnTime >= MOVE_LOCATION_SYNC_STOPTURN_TIME:
        if bSentDir:
            m_bTurnSyncPending = False
        else:
            bTurnEnd = True

    if m_fLocationSyncTime < MOVE_LOCATION_SYNC_TIME and not (bTurned and m_fLocationSyncTime >= MOVE_LOCATION_SYNC_TURN_TIME) and not bTurnEnd:
        return

    m_fLocationSyncTime = 0.0
    m_vLocationSyncDir = vDir
    m_bTurnSyncPending = bTurning or (bTurned and not bTurnEnd)

    API_GetSLPacketGenerator().SendChangePosition(m_pActor.GetPosition(), vDir)

#////////////////////////////////////////////////////////////////////////
# tw collision report: the avatar compares the step it should make with the step the object
# collision left it. While they differ it reports the position and how much of the step is
# left (immediately when it stops completely, else every MOVE_COLLISION_CHECK_TIME), the
# other clients move it the same way. When the steps match again the collision ends.
#////////////////////////////////////////////////////////////////////////

def UpdateCollisionReport(self, vOldPos, vMovePos, vFinalPos, vDir, fElapsed) -> None:
    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        return

    m_fCollisionCheckTime += fElapsed
    if m_fCollisionCheckTime > MOVE_COLLISION_CHECK_TIME:
        m_fCollisionCheckTime = MOVE_COLLISION_CHECK_TIME

    # compare on the ground plane, walking onto an object changes the height of the step only
    vMove = vMovePos - vOldPos
    vMoved = vFinalPos - vOldPos
    vMove.y = 0.0
    vMoved.y = 0.0
    fMove = RwV3dLength(vMove)
    fMoved = RwV3dLength(vMoved)

    if fabs(fMove - fMoved) <= 0.001:
        EndCollisionReport()
        return

    fRate = fMove >= 0.0001 ? fMoved / fMove : 0.0

    if (fRate < 0.0001 and m_fLastCollisionRate >= 0.0001) or m_fCollisionCheckTime >= MOVE_COLLISION_CHECK_TIME:
        API_GetSLPacketGenerator().SendCharMoveCollision(vFinalPos, vDir, fRate)

        m_fLastCollisionRate = fRate
        m_bCollisionSent = True
        m_fCollisionCheckTime = 0.0

def EndCollisionReport(self) -> None:
    if not m_bCollisionSent:
        return

    API_GetSLPacketGenerator().SendCharMoveCollisionEnd(m_pActor.GetPosition(), m_pActor.GetDirection())

    m_bCollisionSent = False
    m_fCollisionCheckTime = MOVE_COLLISION_CHECK_TIME
    m_fLastCollisionRate = RwRealMAXVAL

def UpdateDirectionMove(self, fElapsed) -> "RwBool":
    bDeadReckoning = IsDeadReckoning()
    bMoveGhost = False

    RwV3d vPos, vDir
    if bDeadReckoning:
        bMoveGhost = BeginDeadReckoning(vPos, vDir)
        ExtrapolateHeading(vDir, fElapsed)
    else:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()

    vOldPos = vPos
    fOldActorHeight = vPos.y
    RwV3d vNewPos, vNewDir

    fSpeed = Logic_GetFrontRunSpeed(m_pActor)
    m_fAnimSpeed = 1.0

    bTurn = False

    if m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_R:
        bTurn = True
    else:
        m_fAnimSpeed = fSpeed / m_fDefaultRunSpeed

    # tw: while its client reports an object in the way, the character moves the reported way, slower
    vMoveDir = vDir
    fMoveSpeed = fSpeed
    if bDeadReckoning and m_bMoveCollision:
        vMoveDir = m_vForcedDir
        fMoveSpeed = fSpeed * m_fForcedSpeed

    #Handles keyboard movement
    CNtlVector vHeading, vDest
    NtlGetDestination_Keyboard(vMoveDir.x, vMoveDir.y, vMoveDir.z, fMoveSpeed, vPos.x, vPos.y, vPos.z, m_MoveStuff.byMoveFlags, fElapsed * 1000., 1.0, vHeading, vDest)

    CNtlMath.MathRwV3dAssign(vNewPos, vDest.x, vPos.y, vDest.z)
    CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, 0.0, vHeading.z)

    if bMoveGhost:
        MoveGhost(vMoveDir, fMoveSpeed, fElapsed)

    Logic_GetWorldHeight(m_pActor, vNewPos, m_sHStuff)
    vNewPos.y = m_sHStuff.fFinialHeight

    vMovePos = vNewPos
    byColliResult = NTL_CHARACTER_COLLI_NONE
    bBlocked = False
    if not bTurn:
        if ObjectCollision(vNewPos, fOldActorHeight, fSpeed, fElapsed, byColliResult):
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()

            # falling ends the move, so does an object stopping the avatar
            if not bDeadReckoning or (pMoveStuff.byMoveResult & NTL_MOVE_RESULT_FALLING):
                if byColliResult != NTL_CHARACTER_COLLI_NONE:
                    pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

                return True

            # an object stops the character on this client only, its server move goes on
            pMoveStuff.byMoveResult &= ~NTL_MOVE_RESULT_COLLISION
            vNewPos = vOldPos
            bBlocked = True
        elif byColliResult != NTL_CHARACTER_COLLI_NONE:
            bBlocked = True

    if bDeadReckoning:
        EndDeadReckoning(vOldPos, vNewPos, vNewDir, fSpeed, fElapsed, bBlocked, bMoveGhost)
        return False

    m_pActor.SetPosition(vNewPos)
    m_pActor.SetDirection(vNewDir)

    if not bTurn:
        UpdateCollisionReport(vOldPos, vMovePos, vNewPos, vNewDir, fElapsed)

    # 일정 시간 동안 이동한 거리가 limit 거리 안에 있으면? 멈춘다.
    if not bTurn and byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        LimitPositionChangeCheck(fElapsed)

    return False

def UpdateLocationMove(self, fElapsed) -> "RwBool":
    #-------------------------------------
    # speed 占쏙옙 anim speed 占쏙옙占쏙옙.
    bWalkMove = Logic_IsActorWalkMove(m_pActor, m_MoveStuff.byFormFlag)
    fSpeed: "RwReal" = None
    if bWalkMove:
        fSpeed = Logic_GetFrontWalkSpeed(m_pActor)
        m_fAnimSpeed = fSpeed / m_fDefaultWalkSpeed
    else:
        fSpeed = Logic_GetFrontRunSpeed(m_pActor)
        m_fAnimSpeed = fSpeed / m_fDefaultRunSpeed

    #-------------------------------------
    # Obtain the current distance.

    bDeadReckoning = IsDeadReckoning()

    vPos: "RwV3d" = None
    if bDeadReckoning:
        vPredictDir: "RwV3d" = None
        BeginDeadReckoning(vPos, vPredictDir)
    else:
        vPos = m_pActor.GetPosition()

    vOldPos = vPos
    fOldActorHeight = vPos.y
    vDestPos = m_MoveStuff.vDest
    vDir = vDestPos - vPos
    vDir.y = 0.0
    fCurrLen = RwV3dLength(vDir)
    if fCurrLen > 0.001:
        RwV3dNormalize(vDir, vDir)
    else:
        RwV3dAssignMacro(vDir, m_pActor.GetDirection())  # Keep current direction if at destination
    vDelta = vDir * fElapsed * fSpeed

    #-------------------------------------
    # The current remaining distance is less than the next distance to travel.
    if fCurrLen <= RwV3dLength(vDelta):
        bColliResult = NTL_CHARACTER_COLLI_NONE
        if fElapsed >= 0.5:
            if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
                RwV3dAssignMacro(vPos, vDestPos)
                bCollMoveImPossible: "RwBool" = None
                bColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed)

                if bColliResult == NTL_CHARACTER_COLLI_OBJECT:
                    if bCollMoveImPossible:
                        m_byCollMoveImpossCnt += 1

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        # Only apply terrain height if valid (not the -999 sentinel when sector is unloaded)
        if m_sHStuff.fFinialHeight > -500.:
            vPos.y = m_sHStuff.fFinialHeight

        if bDeadReckoning:
            EndDeadReckoning(vOldPos, vPos, vDir, fSpeed, fElapsed, False, False)
        else:
            m_pActor.SetPosition(vPos)

        if bColliResult == NTL_CHARACTER_COLLI_OBJECT:
            # If there is a collision but neither movement is possible, it stops.
            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pBeData.GetMoveStuff().byMoveResult |= NTL_MOVE_RESULT_COLLISION


                return True

            LimitPositionChangeCheck(fElapsed)

            return False

        if PopPathNode(m_MoveStuff.vDest):
            return False

        # the move ends, the shown position stops where the server put the character
        if bDeadReckoning:
            m_pActor.SetPosition(vPos)

        return True
    else:  # The current remaining distance is not less than the next travel distance.
        vPos += vDelta

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        # Only apply terrain height if valid (not the -999 sentinel when sector is unloaded)
        if m_sHStuff.fFinialHeight > -500.:
            vPos.y = m_sHStuff.fFinialHeight

        vMovePos = vPos

        # object 충돌 처리.
        byColliResult = NTL_CHARACTER_COLLI_NONE
        if ObjectCollision(vPos, fOldActorHeight, fSpeed, fElapsed, byColliResult):
            if byColliResult != NTL_CHARACTER_COLLI_NONE:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())

                pMoveStuff = pBeData.GetMoveStuff()
                pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION  # NTL_MOVE_RESULT_FALLING; // BY DANEOS

                # by daneos
                # SCtrlStuff *pCtrlStuff = pBeData->GetCtrlStuff();
                #
                # pCtrlStuff->uExtra.sFalling.vFallingDir = m_pActor->GetDirection();
                #
                # pCtrlStuff->uExtra.sFalling.byMoveFlags = m_MoveStuff.byMoveFlags;
                # pCtrlStuff->uExtra.sFalling.fSpeed = (m_MoveStuff.byMoveFlags == NTL_MOVE_B) ? fSpeed * NTL_BACKWARD_MOVEMENT_SPEED_RATE : fSpeed;
                # pCtrlStuff->uExtra.sFalling.fSearchHeight = m_sHStuff.fFinialHeight;

            return True

        if bDeadReckoning:
            EndDeadReckoning(vOldPos, vPos, vDir, fSpeed, fElapsed, False, False)
        else:
            m_pActor.SetDirection(vDir)
            m_pActor.SetPosition(vPos)

            UpdateCollisionReport(vOldPos, vMovePos, vPos, vDir, fElapsed)

        if byColliResult == NTL_CHARACTER_COLLI_NONE:
            return False

        # If the distance traveled within a certain time is within the limit distance? It stops.
        if byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            LimitPositionChangeCheck(fElapsed)

        return False

def UpdateTargetMove(self, fElapsed) -> "RwBool":
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_MoveStuff.hFollowSerialId))
    if pTargetActor == None:
        return True

    #RwReal fFollowRange = m_MoveStuff.fFollowRange * FOLLOW_ERROR_RANGE; // I do not know why I multiply by 0.9. This causes problems with skill activation distance. (by agebreak 2009.08.5)
    fFollowRange = m_MoveStuff.fFollowRange

    vPos = m_pActor.GetPosition()
    vDestPos = pTargetActor.GetPosition()
    fOldActorHeight = vPos.y

    # ���� ���� ���� ���� ����ٴϴ� ��ü�� ���.
    if pTargetActor.GetFlags() & SLFLAG_CAN_GROUND_FLY:
        vDestPos.y -= Logic_GetGroundFlyHeight(pTargetActor)

    # If the target is an actor to swim, ignore y
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(pTargetActor, pTargetActor.GetPosition(), hStuff):
        vDestPos.y = vPos.y = 0.0

    vDir = vDestPos - vPos

    # Obtain the current distance.
    fCurrLen = RwV3dLength(vDir)
    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    m_pActor.SetDirection(vDir)

    if fCurrLen < fFollowRange:
        vPos.x = vDestPos.x - vDir.x*fFollowRange
        vPos.z = vDestPos.z - vDir.z*fFollowRange

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)

        return True

    fSpeed = SLOW_MOVE_SPEED
    if not m_bSlowMove:
        bWalkMove = Logic_IsActorWalkMove(m_pActor, m_MoveStuff.byFormFlag)
        if bWalkMove:
            fSpeed = Logic_GetFrontWalkSpeed(m_pActor)
            m_fAnimSpeed = fSpeed / m_fDefaultWalkSpeed
        else:
            fSpeed = Logic_GetFrontRunSpeed(m_pActor)
            m_fAnimSpeed = fSpeed / m_fDefaultRunSpeed

    vDelta = vDir * fSpeed * fElapsed

    # The current remaining distance is less than the moving delta distance.
    fDeltaLen = RwV3dLength(vDelta)
    if fCurrLen < fDeltaLen + fFollowRange:
        vPos.x = vDestPos.x - vDir.x*fFollowRange
        vPos.z = vDestPos.z - vDir.z*fFollowRange

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)
        return True

    # 占쏙옙표 update
    vPos += vDelta

    Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
    vPos.y = m_sHStuff.fFinialHeight

    # slow move일 경우.
    if m_bSlowMove:
        m_fSlowMoveTime += fElapsed
        if m_fSlowMoveTime > SLOW_MOVE_TIME:
            return True

    # �浹 üũ.
    byColliResult = NTL_CHARACTER_COLLI_NONE

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        bCollMoveImPossible: "RwBool" = None
        byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed)

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            if bCollMoveImPossible:
                m_byCollMoveImpossCnt += 1
            else:
                m_byCollMoveImpossCnt = 0

            vPos.y = m_sHStuff.fFinialHeight
        elif byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            if m_byDashState == DASH_STATE_MOVE:
                SetDashAnimEnd()
                m_byDashState = DASH_STATE_END
                return False
            else:
                return True

        # If there is a collision but neither movement is possible, it stops.
        if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

            return True

    # 占쏙옙占쏙옙 체크
    if CheckFalling(fOldActorHeight, m_sHStuff.fFinialHeight, fSpeed, NTL_MOVE_F):
        return True

    m_pActor.SetPosition(vPos)

    if byColliResult == NTL_CHARACTER_COLLI_NONE:
        return False

    # ���� �ð� ���� �̵��� �Ÿ��� limit �Ÿ� �ȿ� ������? �����.
    if byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        LimitPositionChangeCheck(fElapsed)

    return False

def UpdateDashMove(self, fElapsed) -> "RwBool":
    if m_byDashState == DASH_STATE_END:
        m_fEffectSmokeTime += fElapsed
        if m_fEffectSmokeTime > 0.1:
            DestroyDashEffect()
            DestroyDashEffectSmoke()

        return True

    vPos = m_pActor.GetPosition()
    vNewPos: "CNtlVector" = None

    vDestPos = m_MoveStuff.vDest


    vDir = vDestPos - vPos
    v2dSub = vDir
    v2dSub.y = 0.0

    f2dCurrLen = RwV3dLength(v2dSub)
    fCurrLen = RwV3dLength(vDir)

    if m_byDashState == DASH_STATE_MOVE:
        if fCurrLen <= m_fDashLadingDist:
            m_byDashState = DASH_STATE_LANDING
            SetDashAnimEnd()

    fDashSpeed = Logic_GetDashSpeed(m_pActor)

    if f2dCurrLen <= NTL_EPSILON or fCurrLen <= fDashSpeed * fElapsed:
        # The defense code when a lot of elapsed time comes because of loading.
        # Defending code for height
        # The height is determined by the current coordinates of character + height.

        bSuccess = False
        byColliResult = NTL_CHARACTER_COLLI_NONE
        if fElapsed >= 0.5:
            if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
                RwV3dAssignMacro(vPos, vDestPos)
                bCollMoveImPossible: "RwBool" = None

                byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fDashSpeed, vPos, bCollMoveImPossible, fElapsed)

                if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                    if bCollMoveImPossible:
                        m_byCollMoveImpossCnt += 1

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight
        m_MoveStuff.vDest.y = m_sHStuff.fFinialHeight
        vDir.y = 0.0

        m_pActor.SetPosition(vPos)

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            # If there is a collision but neither movement is possible, it stops.
            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

                bSuccess = True
            else:
                LimitPositionChangeCheck(fElapsed)
                bSuccess = False

            return False
        else:
            bSuccess = True

        if bSuccess:
            if m_byDashState == DASH_STATE_MOVE:
                SetDashAnimEnd()

            DestroyEndDashCamera()

            m_byDashState = DASH_STATE_END

    RwV3dNormalize(vDir, vDir)
    fSpeed = fDashSpeed * fElapsed

    # data�� �ε��Ͽ� ���ڱ� elapsed time�� ũ�� ���� ��� �̷� ��찡 �����
    if fSpeed >= fCurrLen:
        fSpeed = fCurrLen
        vPos += vDir * fSpeed
        vPos.y = max(m_MoveStuff.vDest.y, vPos.y)
    else:
        vPos += vDir * fSpeed
        fCurrPosY = vPos.y

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = max(m_sHStuff.fFinialHeight, vPos.y)

        if fCurrPosY < vPos.y and m_MoveStuff.vDest.y < vPos.y:
            m_MoveStuff.vDest.y = vPos.y + fabs(fCurrPosY - vPos.y)
        else:
            m_MoveStuff.vDest.y = m_fDashDestPosY

    byColliResult = NTL_CHARACTER_COLLI_NONE
    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        vOld2DPos: "RwV2d" = None
        vOld2DPos.x = vPos.x
        vOld2DPos.y = vPos.z

        bCollMoveImPossible: "RwBool" = None
        vNewPosV3d: "RwV3d" = None
        byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fDashSpeed, vNewPosV3d, bCollMoveImPossible, fElapsed)

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            if bCollMoveImPossible:
                m_byCollMoveImpossCnt += 1
            else:
                m_byCollMoveImpossCnt = 0

            vPos.x = vNewPosV3d.x
            vPos.z = vNewPosV3d.z

            vNew2DPos: "RwV2d" = None
            vNew2DPos.x = vPos.x
            vNew2DPos.y = vPos.z
            RwV2dSubMacro(vNew2DPos, vNew2DPos, vOld2DPos)

            fCollDeltaLen = RwV2dLength(vNew2DPos)
            vNewPos.y += fCollDeltaLen*4

            Logic_GetWorldHeight(m_pActor, vNewPosV3d, m_sHStuff)
            if vPos.y <= m_sHStuff.fFinialHeight:
                vPos.y = m_sHStuff.fFinialHeight

            if m_MoveStuff.vDest.y < vPos.y:
                m_MoveStuff.vDest.y = vPos.y + 0.01
        elif byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            if m_byDashState == DASH_STATE_MOVE:
                SetDashAnimEnd()
                m_byDashState = DASH_STATE_END
                return False
            else:
                return True

        # If there is a collision but neither movement is possible, it stops.
        if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

            if m_byDashState == DASH_STATE_MOVE:
                SetDashAnimEnd()

            m_byDashState = DASH_STATE_END
            return True

    m_pActor.SetPosition(vPos)

    # ���� �ð� ���� �̵��� �Ÿ��� limit �Ÿ� �ȿ� ������? �����.
    if byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        LimitPositionChangeCheck(fElapsed)

    # effect position update
    if m_pDashEffect:
        vPos = vPos + m_vDashEffOffset
        m_pDashEffect.SetPosition(vPos)

    UpdateDashLineEffect(vPos, vDir)

    if m_pDashEffectSmoke:
        m_pDashEffectSmoke.SetPosition(vPos)

    return False


def UpdateDashTargetMove(self, fElapsed) -> "RwBool":
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_MoveStuff.hFollowSerialId))
    if pTargetActor == None:
        return True

    fFollowRange = m_MoveStuff.fFollowRange/**FOLLOW_ERROR_RANGE*/  # disable by daneos

    vPos = m_pActor.GetPosition()
    vDestPos = pTargetActor.GetPosition()

    # ���� ���� ���� ���� ����ٴϴ� ��ü�� ���.
    if pTargetActor.GetFlags() & SLFLAG_CAN_GROUND_FLY:
        vDestPos.y -= Logic_GetGroundFlyHeight(pTargetActor)

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)

    # 占쏙옙占쏙옙 占쏙옙占쏙옙 占신몌옙占쏙옙 占쏙옙占싼댐옙.
    fCurrLen = RwV3dLength(vDir)
    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    m_pActor.SetDirection(vDir)

    if fCurrLen < fFollowRange:
        vPos.x = vDestPos.x - vDir.x*fFollowRange
        vPos.z = vDestPos.z - vDir.z*fFollowRange

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)

        return True

    fSpeed = Logic_GetDashSpeed(m_pActor)
    if m_MoveStuff.byType == NTL_MOVETARGET_DASH_ACTOR:  # if we dash with skill
        fSpeed = NTL_ACTIVE_DASH_SPEED

    vDelta: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDelta, vDir.x * fElapsed * fSpeed, 0.0, vDir.z*fElapsed*fSpeed)

    # The current remaining distance is less than the moving delta distance.
    fDeltaLen = RwV3dLength(vDelta)
    if fCurrLen < fDeltaLen + fFollowRange:
        vPos.x = vDestPos.x - vDir.x*fFollowRange
        vPos.z = vDestPos.z - vDir.z*fFollowRange

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)
        return True

    # position update
    RwV3dAdd(vPos, vPos, vDelta)

    Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
    vPos.y = m_sHStuff.fFinialHeight

    byColliResult = NTL_CHARACTER_COLLI_NONE
    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        bCollMoveImPossible: "RwBool" = None
        byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed)

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            if bCollMoveImPossible:
                m_byCollMoveImpossCnt += 1
            else:
                m_byCollMoveImpossCnt = 0

            Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
            vPos.y = m_sHStuff.fFinialHeight
        elif byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            if m_byDashState == DASH_STATE_MOVE:
                SetDashAnimEnd()
                m_byDashState = DASH_STATE_END
                return False
            else:
                return True

        # If there is a collision but neither movement is possible, it stops.
        if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

            return True

    # 占쏙옙占싸울옙 占쏙옙표 setting
    m_pActor.SetPosition(vPos)

    # ���� �ð� ���� �̵��� �Ÿ��� limit �Ÿ� �ȿ� ������? �����.
    if byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
        LimitPositionChangeCheck(fElapsed)

    # effect update
    # effect position update
    UpdateDashEffect(NTL_MOVE_F, vDir)

    return False


def CreateDashEffect(self, uiMoveDirFlags, pKey1, pKey2) -> None:
    if not m_pActor:
        return

    DestroyDashEffect()
    DestroyDashEffectSmoke()

    pPLChar = m_pActor.GetSobProxy().GetPLMainEntity()

    m_pDashEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey1)
    pPLChar.Attach(m_pDashEffect)

    m_pDashEffectSmoke = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pKey2)
    pPLChar.Attach(m_pDashEffectSmoke)

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        m_pDashLine = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_DASH_LINE)

def DestroyDashEffect(self) -> None:
    if m_pDashEffect:
        m_pDashEffect.Finish()
        m_pDashEffect = None

    if m_pDashLine:
        m_pDashLine.Finish()
        m_pDashLine = None

def DestroyDashEffectSmoke(self) -> None:
    if m_pDashEffectSmoke:
        #		GetSceneManager()->DeleteEntity(m_pDashEffectSmoke);
        m_pDashEffectSmoke.Finish()
        m_pDashEffectSmoke = None

def UpdateDashEffect(self, uiMoveDirFlags, vDir) -> None:
    vPos = m_pActor.GetPosition()

    # 占쌘울옙 占쏙옙占쏙옙 占쌕댐옙 effect
    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    RwV3dAssignMacro(mat.at, vDir)
    RwV3dCrossProduct(mat.right, mat.at, CNtlPLGlobal.m_vYAxisV3)
    RwV3dNormalize(mat.right, mat.right)
    RwV3dCrossProduct(mat.up, mat.at, mat.right)
    RwV3dNormalize(mat.up, mat.up)
    RwV3dAssignMacro(mat.up, CNtlPLGlobal.m_vYAxisV3)
    RwMatrixUpdate(mat)

    # effect 占쏙옙占쏙옙 setting.
    if uiMoveDirFlags == NTL_MOVE_F:
        CNtlMath.MathRwV3dAssign(m_vDashEffOffset, vDir.x*0.6, 0.86, vDir.z*0.6)
    elif uiMoveDirFlags == NTL_MOVE_B:
        CNtlMath.MathRwV3dAssign(m_vDashEffOffset, vDir.x*0.45, 0.86, vDir.z*0.45)
    elif uiMoveDirFlags == NTL_MOVE_L:
        CNtlMath.MathRwV3dAssign(m_vDashEffOffset, vDir.x*0.6, 0.86, vDir.z*0.6)
    else:
        CNtlMath.MathRwV3dAssign(m_vDashEffOffset, vDir.x*0.6, 0.86, vDir.z*0.6)

    if m_pDashEffectSmoke:
        m_pDashEffectSmoke.SetPosition(vPos)

    if m_pDashLine:
        m_pDashLine.SetMatrix(mat)

    RwV3dAdd(vPos, vPos, m_vDashEffOffset)
    RwMatrixTranslate(mat, vPos, rwCOMBINEPOSTCONCAT)

    if m_pDashEffect:
        m_pDashEffect.SetMatrix(mat)

def UpdateDashLineEffect(self, vPos, vDir) -> None:
    if m_pDashLine:
        m_pDashLine.SetPosition(vPos)

        # 카占쌨띰옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
        pMatrix = RwFrameGetMatrix( RwCameraGetFrame( CNtlPLGlobal.m_RwCamera ) )
        pCamDir = RwMatrixGetAt( pMatrix )

        fValue = RwV3dDotProduct(vDir, pCamDir)
        if fValue < -0.9:
            m_pDashLine.SetAlpha(80)
        else:
            m_pDashLine.SetAlpha(255)


def CheckFalling(self, fOldActorHeight, fFinalHeight, fSpeed, byMoveFlag, pNewPos=None */) -> "RwBool":
    if m_pActor.GetFlags() & SLFLAG_FALLING_ENABLE and fOldActorHeight - fFinalHeight > FALLING_CHECK_LEN:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())

        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_FALLING

        pCtrlStuff = pBeData.GetCtrlStuff()

        if pNewPos:
            vSub = *pNewPos - m_pActor.GetPosition()
            vSub.y = 0.0
            RwV3dNormalize(pCtrlStuff.uExtra.sFalling.vFallingDir, vSub)
        else:
            pCtrlStuff.uExtra.sFalling.vFallingDir = m_pActor.GetDirection()

        pCtrlStuff.uExtra.sFalling.byMoveDirection = byMoveFlag
        pCtrlStuff.uExtra.sFalling.fSpeed = (byMoveFlag == NTL_MOVE_B)? fSpeed * NTL_BACKWARD_MOVEMENT_SPEED_RATE: fSpeed
        pCtrlStuff.uExtra.sFalling.fSearchHeight = m_sHStuff.fFinialHeight

        return True

    return False

def ObjectCollision(self, vPos, fOldActorHeight, fSpeed, fElapsed, pColliResult) -> "RwBool":
    byColliResult = NTL_CHARACTER_COLLI_NONE

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        #RwV2d vOld2DPos;
        #vOld2DPos.x = vPos.x;
        #vOld2DPos.y = vPos.z;

        bCollMoveImPossible: "RwBool" = None
        byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed)
        *pColliResult = byColliResult

        # If there is a collision due to the slope of the terrain or the property, it stops in place.
        if byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            return True

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            m_byCollMoveImpossCnt = bCollMoveImPossible ? m_byCollMoveImpossCnt += 1 : 0

            # I do not know why this code is ?? (by agebreak 09.08.13)

            # - lleo52 09.08.18
            # The reason for entering the following code is to prevent it from falling into an object.
            # Test results after comment processing show no problem
            # First of all, you should comment out the code below and watch the situation.

            #RwV2d vNew2DPos;
            #vNew2DPos.x = vPos.x;
            #vNew2DPos.y = vPos.z;
            #RwReal fOffset = CNtlMath::GetLength(vNew2DPos, vOld2DPos) * 2;
            #vPos.y += fOffset;

            Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
            vPos.y = m_sHStuff.fFinialHeight
            #////////////////////////////////////////////////////////////////////////
        elif byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT and Logic_IsDirectMode(m_pActor):
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pBeData.GetMoveStuff().byMoveResult |= NTL_MOVE_RESULT_COLLISION

            return True

    # If there is a collision but neither movement is possible, it stops.
    if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pBeData.GetMoveStuff().byMoveResult |= NTL_MOVE_RESULT_COLLISION

        return True

    # falling state check
    if CheckFalling(fOldActorHeight, m_sHStuff.fFinialHeight, fSpeed, m_MoveStuff.byMoveFlags, vPos):
        # If falling, reset height to the old one but update X and Z to account for delta sync offsets.
        vPos.y = fOldActorHeight
        m_pActor.SetPosition(vPos)

        return True

    return False

def IsIdleAnimationPlaying(self) -> "RwBool":
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()

    if uiCurrAnimKey == TRANS_IDLE or uiCurrAnimKey == NML_IDLE_01 or uiCurrAnimKey == NML_IDLE_LOOP or uiCurrAnimKey == NML_IDLE_02 or uiCurrAnimKey == NML_STAFF_IDLE_LOOP or uiCurrAnimKey == NML_STAFF_IDLE_01 or uiCurrAnimKey == NML_STAFF_IDLE_02 or uiCurrAnimKey == NML_DGUN_IDLE_LOOP or uiCurrAnimKey == NML_DGUN_IDLE_01 or uiCurrAnimKey == NML_DGUN_IDLE_02:
        return True

    return False
