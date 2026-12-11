# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharActState.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharActState.cpp` (7191 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharActState import *  # noqa: F403 (it is fine)

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlDirection import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from ChatCommandTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)
from VehicleTable import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

# sound
from WorldSoundDefine import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMAgent import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlBehaviorChar import *  # noqa: F403 (it is fine)
from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)
from NtlBehaviorCharGroundMove import *  # noqa: F403 (it is fine)
from NtlBehaviorCharSwimmingMove import *  # noqa: F403 (it is fine)
from NtlBehaviorCharJump import *  # noqa: F403 (it is fine)
from NtlBehaviorCharAirMove import *  # noqa: F403 (it is fine)
from NtlBehaviorCharAdjustMove import *  # noqa: F403 (it is fine)
from NtlBehaviorCharIdlePattern import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)
from NtlSobSyncStatus import *  # noqa: F403 (it is fine)
from NtlFSMCharActEventProc import *  # noqa: F403 (it is fine)
from NtlFSMEventQueuingHelper import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldConceptDBC import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)
from NtlSlVisualLogic import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlSobVehicle import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_CREATE)
        SetStateName(NTL_FSMSN_CREATE)
        SetFlags(NTL_FSMSF_NOT_ALL)

def Enter(self) -> None:
    m_byReadyCnt = 0

    pSobProxy = m_pActor.GetSobProxy()

    if m_pActor.IsAirMode():
        pSobProxy.SetBaseAnimation(FLYING_STAND_IDLE)
    else:
        pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

    m_pActor.EnableVisible(False)

    CNtlFSMCharActStateBase.Enter()

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    bReady = Logic_GetWorldHeight(m_pActor, vPos, sHStuff)

    if bReady:
        m_byReadyCnt += 1

    if m_byReadyCnt >= 2:
        Finish()
        SetNextStateId(NTL_FSMSID_SPAWN)


def IsActorActiveState(self) -> "RwBool":
    return False

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):


    def __init__(self):
        SetStateId(NTL_FSMSID_SPAWN)
        SetStateName(NTL_FSMSN_SPAWN)
        SetFlags(NTL_FSMSF_NOT_ALL)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBehavior = NTL_NEW CNtlBehaviorCharSpawn
    AddBehavior(pBehavior)

def Exit(self) -> None:
    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
        API_GetSLPacketGenerator().SendCharReady(m_pActor.GetServerSyncAvatarType())

        CNtlSLEventGenerator.CharReady()

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

def IsActorActiveState(self) -> "RwBool":
    return True


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_IDLE)
        SetStateName(NTL_FSMSN_IDLE)
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)

        m_bWaterIn = False
        m_bAdjustMoveCheck = False
        m_fGravitySpeed = 0.0
        m_fIdleCurrTime = 0.0
        m_fIdleTime = NtlRandomNumber(10.0, 20.0)
        m_fCalcHeightTime = 0.0
        m_byIdleState = -1
        m_pPLSwimIdle = None
        m_pIdlePattern = None

def __del__(self):
    if m_pPLSwimIdle:
        m_pPLSwimIdle.Finish()
        m_pPLSwimIdle = None

    NTL_DELETE(m_pIdlePattern)


def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    #
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byType = NTL_MOVETARGET_NONE
    pMoveStuff.byMoveFlags = NTL_MOVE_NONE


    # monster일 경우, move pattern 적용.
    if Logic_IsMovePatternApply(m_pActor):
        m_pIdlePattern = NTL_NEW CNtlBehaviorCharIdlePattern
        m_pIdlePattern.SetActor(m_pActor)

    #
    CheckSwimming()

    if not m_bWaterIn:
        if m_pActor.GetSobProxy().GetDisableAniChange() == False:  # required for rolling/spinning
            SetAnim(0)

        if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION and not Logic_IsGroundFlyActor(m_pActor) and not Logic_IsAirMode(m_pActor):
            vPos = m_pActor.GetPosition()
            sHStuff: "SWorldHeightStuff" = None
            Logic_GetWorldHeight(m_pActor, vPos, sHStuff)

            if vPos.y < sHStuff.fFinialHeight:
                ChangeIdleState(STATE_IDLE_LOOP)
            elif vPos.y >= sHStuff.fFinialHeight and vPos.y <= sHStuff.fFinialHeight + 0.1:
                ChangeIdleState(STATE_IDLE_SLIP)
            else:
                ChangeIdleState(STATE_IDLE_TOPDOWN)
                DBO_WARNING_MESSAGE("GO IDLE 1")

            # If you are on a trigger object, check the height because the object may disappear.
            if CNtlPLGlobal.m_pWHEntity:
                pObj = GetNtlSobManager().GetSobObject(CNtlPLGlobal.m_pWHEntity.GetSerialID())
                if pObj and pObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
                    m_pActor.SetActorFlags(m_pActor.GetActorFlags() | SLFLAG_ACTOR_CALC_HEIGHT)
        else:
            ChangeIdleState(STATE_IDLE_LOOP)

def Exit(self) -> None:
    # monster일 경우
    if m_pIdlePattern:
        #		Logic_GetMovePatternSync(m_pActor->GetSerialID(), 0);

        NTL_DELETE( m_pIdlePattern )

    m_pActor.SetActorFlags(m_pActor.GetActorFlags() & ~SLFLAG_ACTOR_CALC_HEIGHT)

    if m_pPLSwimIdle:
        m_pPLSwimIdle.Finish()
        m_pPLSwimIdle = None

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    # If it is a vehicle driver, it only performs basic update processing
    if Logic_IsVehicleDriver( m_pActor ):
        return

    if Logic_IsAirMode(m_pActor):
        return

    if m_bWaterIn:
        return

    # Fear check. In the case of fear, he runs away in a random direction.
    if Logic_IsCondition(m_pActor, CHARCOND_FLAG_TERROR):
        UpdateTerror(fElapsed)
        return

    if m_pActor.GetActorFlags() & SLFLAG_ACTOR_CALC_HEIGHT:
        UpdateCalcHeight(fElapsed)

    if m_byIdleState == STATE_IDLE_TOPDOWN:
        UpdateTopDown(fElapsed)
    elif m_byIdleState == STATE_IDLE_SLIP:
        UpdateSlipping(fElapsed)
    else:
        UpdateLoop(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActIdleState::HandleEvents")

    if pMsg.Id == g_EventSobEquipChange:
        pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
        uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
        if uiCurrAnimKey == NML_IDLE_01 or uiCurrAnimKey == NML_IDLE_02 or uiCurrAnimKey == NML_STAFF_IDLE_01 or uiCurrAnimKey == NML_IDLE_02 or uiCurrAnimKey == SWIM_IDLE or uiCurrAnimKey == FLYING_STAND_IDLE:
            NTL_RETURN(NTL_FSM_EVENTRES_PASS)

        SetAnim(0)

        NTL_RETURN(NTL_FSM_EVENTRES_PASS)
    elif pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey
        if uiAnimKey == NML_IDLE_01 or uiAnimKey == NML_IDLE_02 or uiAnimKey == NML_STAFF_IDLE_01 or uiAnimKey == NML_STAFF_IDLE_02:
            # monster idle pattern coding을 따로 한다.
            if m_pIdlePattern:
                m_pIdlePattern.NextUnit()
            else:
                SetAnim(0)
        elif uiAnimKey == SOC_AGREE:
            if Logic_IsGambleActor(m_pActor):
                CNtlSLEventGenerator.GambleAniEnd(m_pActor.GetSerialID())
    elif pMsg.Id == g_EventTerrainClick or pMsg.Id == g_EventKeyboardMove or pMsg.Id == g_EventKeyboardMoveStop:
        if pMsg.Id == g_EventKeyboardMoveStop:
            if m_bWaterIn:
                NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
            else:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                pMoveStuff.byType = NTL_MOVETARGET_NONE
                pMoveStuff.byMoveFlags = NTL_MOVE_NONE

                NTL_RETURN(NTL_FSM_EVENTRES_QUEUING_REFRESH)

        if m_byIdleState == STATE_IDLE_TOPDOWN:
            DBO_WARNING_MESSAGE("if(m_byIdleState == STATE_IDLE_TOPDOWN)")
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)  # if we do this, then character some times dont swim. BY DANEOS

    elif pMsg.Id == g_EventMouseDashMove or pMsg.Id == g_EventKeyboardDashMove:
        if m_bWaterIn:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventGambleAniStart:
        m_pActor.GetSobProxy().SetBaseAnimation(SOC_AGREE, False)
    elif pMsg.Id == g_EventSobMovePatternSync:
        if m_pIdlePattern:
            m_pIdlePattern.SyncUnit()

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

def SetAnim(self, byAnimOrder) -> None:
    # idle pattern이 있는 monster일 경우에는 적용 안한다.
    if m_pIdlePattern:
        return

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    # 나메크 변신 체크
    if Logic_IsTransformGreatNamek(m_pActor):
        uiNextAnimKey = TRANS_IDLE
        pSobProxy.SetBaseAnimation(uiNextAnimKey)
        return

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

    if byAnimOrder == 0:
        uiNextAnimKey = Logic_GetIdleAnimationID(m_pActor)
        if uiCurrAnimKey != uiNextAnimKey:
            pSobProxy.SetBaseAnimation(uiNextAnimKey)
    elif byAnimOrder == 1:
        if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            uiNextAnimKey = NML_STAFF_IDLE_01
        else:
            uiNextAnimKey = NML_IDLE_01

        if Logic_IsDragonBallNPCActor(m_pActor.GetSerialID()):
            return

        if uiCurrAnimKey != uiNextAnimKey:
            pSobProxy.SetBaseAnimation(uiNextAnimKey, False)
    else:


        if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            uiNextAnimKey = NML_STAFF_IDLE_02
        else:
            uiNextAnimKey = NML_IDLE_02

        if Logic_IsDragonBallNPCActor(m_pActor.GetSerialID()):
            return

        if uiCurrAnimKey != uiNextAnimKey:
            pSobProxy.SetBaseAnimation(uiNextAnimKey, False)

def CheckSwimming(self) -> "RwBool":
    if m_bWaterIn:
        return True

    vPos = m_pActor.GetPosition()
    sHStuff: "SWorldHeightStuff" = None
    bWaterIn = Logic_IsSwimmingActor(m_pActor, vPos, sHStuff)
    if bWaterIn:
        m_bWaterIn = bWaterIn

    if m_bWaterIn:
        vPos.y = sHStuff.fFinialHeight
        m_pActor.SetPosition(vPos)

        pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
        pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )

        pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.3)
        pSobProxy.SetBaseAnimation(SWIM_IDLE, True)

        vPos.y = sHStuff.fWaterHeight
        pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_SWIM_IDLE, vPos)
        if pPLEntity and not pPLEntity.IsAutoDelete():
            m_pPLSwimIdle = pPLEntity

        uiFlags = GetFlags()
        uiFlags |= NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE |
        NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_ATTACK_CAN |
        NTL_FSMSF_NOT_HURT_CAN | NTL_FSMSF_NOT_RUNJUMP

        SetFlags(uiFlags)

    return m_bWaterIn

def UpdateTopDown(self, fElapsed) -> None:
    m_fGravitySpeed += fElapsed*(-1.0)

    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)

    if vPos.y + m_fGravitySpeed <= sHStuff.fFinialHeight:
        vPos.y = sHStuff.fFinialHeight

        if not m_bWaterIn:
            CheckSwimming()

        ChangeIdleState(STATE_IDLE_SLIP)
    else:
        vPos.y += m_fGravitySpeed

    m_pActor.SetPosition(vPos)



def UpdateSlipping(self, fElapsed) -> None:
    RwV3d vNewPos, vPos
    bSlipping = Logic_CharacterSlipping(m_pActor, vNewPos, fElapsed)
    if not bSlipping:
        ChangeIdleState(STATE_IDLE_LOOP)
        return
    else:
        vPos = m_pActor.GetPosition()
        if vPos.y - vNewPos.y >= 0.3:
            vNewPos.y = vPos.y
            DBO_WARNING_MESSAGE("GO IDLE 3")
            ChangeIdleState(STATE_IDLE_TOPDOWN)
            return

    if not CheckSwimming():
        pass  # TODO(snake): port the rest of this
        #// 충돌 체크
        #SWorldHeightStuff sHstuff;
        #Logic_GetWorldHeight(m_pActor, &vNewPos, sHstuff);
        #RwUInt8 byColliResult = NTL_CHARACTER_COLLI_NONE;
        #if(m_pActor->GetFlags() & SLFLAG_OBJECT_COLLISION)
        #{
        #    RwBool bCollMoveImPossible;
        #    byColliResult = Logic_CharacterCollisionEx(m_pActor, &vNewPos, NTL_DASH_SPEED, vNewPos, bCollMoveImPossible, fElapsed);

        #    if(byColliResult == NTL_CHARACTER_COLLI_OBJECT)
        #    {
        #        vNewPos.y = sHstuff.fFinialHeight;
        #        ChangeIdleState(STATE_IDLE_LOOP);
        #    }
        #    else if(byColliResult == NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT)
        #    {
        #        ChangeIdleState(STATE_IDLE_LOOP);
        #    }
        #}

        #// Falling üũ
        #if( m_pActor->GetFlags() & SLFLAG_FALLING_ENABLE && vNewPos.y - sHstuff.fFinialHeight > FALLING_CHECK_LEN)
        #{
        #    CNtlBeCharData *pBeData = reinterpret_cast<CNtlBeCharData*>(m_pActor->GetBehaviorData());
        #    SMoveStuff *pMoveStuff = pBeData->GetMoveStuff();
        #    pMoveStuff->byMoveResult |= NTL_MOVE_RESULT_FALLING;

        #    SCtrlStuff *pCtrlStuff = pBeData->GetCtrlStuff();

        #    RwV3d vFallingDir = vNewPos - vPos;
        #    RwV3dNormalize(&vFallingDir, &vFallingDir);
        #    pCtrlStuff->uExtra.sFalling.byMoveDirection		= NTL_MOVE_NONE;
        #    pCtrlStuff->uExtra.sFalling.vFallingDir		= vFallingDir;
        #    pCtrlStuff->uExtra.sFalling.fSearchHeight	= sHstuff.fFinialHeight;
        #    pCtrlStuff->uExtra.sFalling.fSpeed          = Logic_GetFrontRunSpeed(m_pActor);
        #
        #    Finish();
        #    SetNextStateId(NTL_FSMSID_FALLING);
        #}

    m_pActor.SetPosition(vNewPos)

def UpdateLoop(self, fElapsed) -> None:
    if m_pIdlePattern:
        m_pIdlePattern.Update(fElapsed)
    else:
        m_fIdleCurrTime += fElapsed

        if m_fIdleCurrTime >= m_fIdleTime:
            m_fIdleCurrTime = 0.0

            pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
            uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()

            if uiCurrAnimKey == NML_IDLE_LOOP or uiCurrAnimKey == NML_STAFF_IDLE_LOOP:
                m_fIdleTime = NtlRandomNumber(10.0, 20.0)
                SetAnim((rand() % 2 + 1))

def ChangeIdleState(self, byState) -> None:
    m_byIdleState = byState

    if byState == STATE_IDLE_TOPDOWN:
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_SKIP_SITDOWN | NTL_FSMSF_NOT_CAHNGE_HEADING)

    elif byState == STATE_IDLE_SLIP:
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_NOT_SOCIALUSE)
        GetFSMAgent().EventProc()

    elif byState == STATE_IDLE_LOOP:
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)

        #RwV3d vPos = m_pActor->GetPosition();

        #SWorldHeightStuff sHStuff;
        # Logic_GetWorldHeight(m_pActor, &vPos, sHStuff);
        # vPos.y = sHStuff.fFinialHeight;
        #
        # m_pActor->SetPosition(&vPos);

# Recalculate the height.
def UpdateCalcHeight(self, fElapsed) -> None:
    m_fCalcHeightTime += fElapsed
    if m_fCalcHeightTime > 0.5:  # It is calculated in 0.5 second.
        m_fCalcHeightTime = 0.0

        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_pActor, vPos, sHStuff)

        if abs(vPos.y - sHStuff.fFinialHeight) > 0.3:  # If the difference in actual height is greater than 0.3
            m_pActor.SetActorFlags(m_pActor.GetActorFlags() & ~SLFLAG_ACTOR_CALC_HEIGHT)
            Finish()
            SetNextStateId(NTL_FSMSID_FALLING)

def UpdateTerror(self, fElapsed) -> None:
    # 자기 자신이거나, 자신의 펫인 경우에만 처리한다.
    if m_pActor.GetClassID() == SLCLASS_AVATAR or m_pActor.GetOwnerID() == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
        Logic_RandomMove(m_pActor, DBO_MAX_TERROR_MOVEMENT_DISTANCE)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_MOVE)
        SetStateName(NTL_FSMSN_MOVE)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP)

        m_hFrameSkipId = INVAID_HFRAMESKIPID
        m_fUpdateElapsed = 0.0

def __del__(self):
    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        pFrameSkipScheduler.RemoveFrameSkip(m_hFrameSkipId)
        m_hFrameSkipId = INVAID_HFRAMESKIPID

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # avatar or summon pet
    if not (m_pActor.GetFlags() & SLFLAG_SERVER_SENDER):
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        m_hFrameSkipId = pFrameSkipScheduler.AddScheduler()

    # It determines whether it is a fly move or a ground move.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        if m_pActor.GetFlags() & SLFLAG_CAMERASHAKE_ENABLE:
            if pMoveStuff.byType == NTL_MOVETARGET_DIR or pMoveStuff.byType == NTL_MOVETARGET_LOC or pMoveStuff.byType == NTL_MOVETARGET_ACTOR:
                CNtlSLEventGenerator.CameraSmoothingMove(True)

        pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_FLY:
        if m_pActor.GetFlags() & SLFLAG_CAMERASHAKE_ENABLE:
            if pMoveStuff.byType == NTL_MOVETARGET_DIR or pMoveStuff.byType == NTL_MOVETARGET_LOC or pMoveStuff.byType == NTL_MOVETARGET_ACTOR:
                CNtlSLEventGenerator.CameraSmoothingMove(True)

        pBehavior = NTL_NEW CNtlBehaviorCharAirMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_SPLINE:
        pBehavior = NTL_NEW CNtlBehaviorCharSplineMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_BUS:
        # Behavior가 이미 생성 되었있는 경우는 생성하지 않는다
        pBehavior = NTL_NEW CNtlBehaviorBusMove
        AddBehavior(pBehavior)

def Exit(self) -> None:
    if m_pActor.GetFlags() & SLFLAG_CAMERASHAKE_ENABLE:
        CNtlSLEventGenerator.CameraSmoothingMove(False)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    m_fUpdateElapsed += fElapsed

    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        if pFrameSkipScheduler.IsFrameSkip(m_hFrameSkipId):
            return

    fElapsed = m_fUpdateElapsed
    m_fUpdateElapsed = 0.0


    CNtlFSMCharActStateBase.Update(fElapsed)

    if not IsFinish():
        # If it is water, go to the swimming state. (If there is no water, the Height is -9999.0f)
        if GetSceneManager().GetWorldWaterHeight(m_pActor.GetPosition()) > -9998.0:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            byType = pMoveStuff.byType
            if byType == NTL_MOVETARGET_DIR or byType == NTL_MOVETARGET_LOC or byType == NTL_MOVETARGET_ACTOR:
                vPos = m_pActor.GetPosition()
                sHStuff: "SWorldHeightStuff" = None
                if Logic_IsSwimmingActor(m_pActor, vPos, sHStuff):
                    pMoveStuff.byForm = NTL_MOVEFORM_SWIMMING

                    Finish()
                    SetNextStateId(NTL_FSMSID_SWIMMING)
    else:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        if pMoveStuff.byMoveResult & NTL_MOVE_RESULT_FALLING:
            Finish()
            SetNextStateId(NTL_FSMSID_FALLING)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActMoveState::HandleEvents")


    if pMsg.Id == g_EventActionMapJump:
        # event queue
        if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            if pMoveStuff.byType == NTL_MOVETARGET_LOC:
                AgentQueuingTerrainClick(GetFSMAgent(), pMoveStuff.vDest)
    elif pMsg.Id == g_EventActionMapHalt:
        Finish()
        SetNextStateId(NTL_FSMSID_IDLE)
    elif pMsg.Id == g_EventSobSecondDestMove:
        # 버스인 경우
        if Logic_IsBus( m_pActor ):
            FSMEvent_CharActSobSecondDestMove( m_pActor, SNtlEventSobSecondDestMove(pMsg.pData) )

            NTL_RETURN(CNtlFSMStateBase.HandleEvents(pMsg))

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SWIMMING)
        SetStateName(NTL_FSMSN_SWIMMING)
        SetFlags(NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_HURT_CAN | NTL_FSMSF_NOT_RUNJUMP)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # fly move인지 ground move인지를 판단한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if pMoveStuff.byForm == NTL_MOVEFORM_SWIMMING:
        pBehavior = NTL_NEW CNtlBehaviorCharSwimmingMove
        AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    if not IsFinish():
        # If it is not water, go to the ground moving state.

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        if not Logic_IsSwimmingActor(m_pActor, vPos, sHStuff):
            pMoveStuff.byForm = NTL_MOVEFORM_GROUND
            pMoveStuff.vCurrLoc = vPos

            Finish()
            SetNextStateId(NTL_FSMSID_MOVE)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActMoveSwimming::HandleEvents")

    if pMsg.Id == g_EventMouseDashMove or pMsg.Id == g_EventKeyboardDashMove:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventActionMapHalt:
        Finish()
        SetNextStateId(NTL_FSMSID_IDLE)


    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_ADJUSTMOVE)
        SetStateName(NTL_FSMSN_ADJUSTMOVE)
        SetFlags(NTL_FSMSF_NOT_HURT_STATE)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # fly move인지 ground move인지를 판단한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    # 유효 범위 검색.
    vPos = m_pActor.GetPosition()
    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, pMoveStuff.vDest, vPos)
    vDir.y = 0.0
    fLen = RwV3dLength(vDir)
    if fLen < 0.01:
        return

    pMoveStuff.byType = NTL_MOVETARGET_LOC

    if m_pActor.IsAirMode():
        pMoveStuff.byForm = NTL_MOVEFORM_FLY
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY
    else:
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_RUN

    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        pBehavior = NTL_NEW CNtlBehaviorCharGroundAdjustMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_FLY:
        pass  # TODO(snake): port the rest of this
    else:
        pass  # TODO(snake): port the rest of this

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_DASH)
        SetStateName(NTL_FSMSN_DASH)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_pGroundMove = None

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # It determines whether it is a fly move or a ground move.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        m_pGroundMove = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(m_pGroundMove)

    # fluorspar
    # There is a problem because we have to queue various actions during dash.
    #    Logic_SetClickDisable(m_pActor, TRUE);

def Exit(self) -> None:
    #    Logic_SetClickDisable(m_pActor, FALSE);

    if m_pGroundMove:
        CNtlSLEventGenerator.TSSkillUse_Dash( m_pActor.GetSerialID() )

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    if GetBehaviorCount() > 0:
        if m_pGroundMove and m_pGroundMove.GetDashState() == CNtlBehaviorCharGroundMove.DASH_STATE_END:
            if GetFSMAgent().IsQueuingEventExist():
                Finish()
            else:
                #				Logic_SetClickDisable(m_pActor, FALSE);
                SetFlags(GetFlags() & ~NTL_FSMSF_NOT_MOVE)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActDashState::HandleEvents")

    if m_pGroundMove:
        if pMsg.Id == g_EventKeyboardMove:
            pKeyboardMove = SNtlEventKeyboardMove(pMsg.pData)

            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()

            pMoveStuff.byMoveFlags = pMoveStuff.byMoveFlags

            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventKeyboardMoveStop:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventTerrainClick:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventSobAttackSelect:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventActionMapSkillUse:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventActionMapHTBUse:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        elif pMsg.Id == g_EventActionMapItemUse:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SITDOWN)
        SetStateName(NTL_FSMSN_SITDOWN)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_SKIP_SITDOWN | NTL_FSMSF_NOT_CAHNGE_HEADING)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation을 setting 한다.
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        pSobProxy.SetBaseAnimation(NML_STAFF_SIT_DOWN, False)
    else:
        pSobProxy.SetBaseAnimation(SIT_DOWN, False)

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSitDownState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        Finish()
        SetNextStateId(NTL_FSMSID_SIT)

    elif pMsg.Id == g_EventActionMapSitAndStand:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventActionMapCharging:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SIT)
        SetStateName(NTL_FSMSN_SIT)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_SKIP_SITDOWN | NTL_FSMSF_NOT_CAHNGE_HEADING)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation을 setting 한다.
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        pSobProxy.SetBaseAnimation(NML_STAFF_SIT_IDLE, True)
    else:
        pSobProxy.SetBaseAnimation(SIT_IDLE, True)

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventActionMapCharging:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_STANDUP)
        SetStateName(NTL_FSMSN_STANDUP)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_CAHNGE_HEADING)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation을 setting 한다.
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        pSobProxy.SetBaseAnimation(NML_STAFF_SIT_UP, False)
    else:
        pSobProxy.SetBaseAnimation(SIT_UP, False)

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStandUpState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        Finish()

    elif pMsg.Id == g_EventActionMapSitAndStand:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventActionMapCharging:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SMOOTH_HEADING)
        SetStateName(NTL_FSMSN_SMOOTH_HEADING)

        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_RUNJUMP)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    #

    pBehavior = NTL_NEW CNtlBehaviorSmoothHeading
    AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSmoothHeadingState::HandleEvents")

    if pMsg.Id == g_EventInputChangeHeading:
        pChangeHeading = SNtlEventInputChangeHading( pMsg.pData )
        if pChangeHeading.bSoothing:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            pCtrlStuff.uExtra.sRotate.fDeltaAngleY = pChangeHeading.fDeltaAngleY

            pCtrlStuff.uExtra.sRotate.bSetAngleX = pChangeHeading.bSetAngleX
            pCtrlStuff.uExtra.sRotate.fDeltaAngleX = pChangeHeading.fDeltaAngleX

            UpdateBehavior()

            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)


    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_TRIGGER_OPERATE)
        SetStateName(NTL_FSMSN_TRIGGER_OPERATE)

        SetFlags(NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT)

def SetAnim(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )

    if pTarActor:
        pDirectLinkTbl = API_GetTableContainer().GetDirectionLinkTable()
        pDirectLinkTblData = sDIRECTION_LINK_TBLDAT( pDirectLinkTbl.FindData(pCtrlStuff.uExtra.sOperate.uiTblId) )
        if pDirectLinkTblData:
            pSobProxy = m_pActor.GetSobProxy()

            if pDirectLinkTblData.dwAnimationID == INVALID_DWORD:
                pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)
            else:
                pSobProxy.SetBaseAnimation(pDirectLinkTblData.dwAnimationID)

        vPos = m_pActor.GetPosition()
        vTarPos = pTarActor.GetPosition()
        vDir: "RwV3d" = None

        RwV3dSubMacro(vDir, vTarPos, vPos)
        vDir.y = 0.0

        RwV3dNormalize(vDir, vDir)

        m_pActor.SetDirection(vDir)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_hTargetSerialId = pCtrlStuff.uExtra.sOperate.hTargetSerialId

    # animation
    SetAnim()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # CNtlFSMCharActStateBase::Update 함수를 호출하지 않는다.
    # 자동으로 상태가 끝내는 것을 없앤다..

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActTriggerOperateState::HandleEvents")

    if pMsg.Id == g_EventSobStanding:
        Finish()
        SetNextStateId(NTL_FSMSID_IDLE)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

    elif pMsg.Id == g_EventSobTargetSelect:
        pSobTargetSelect = SNtlEventSobTargetSelect(pMsg.pData)

        if m_hTargetSerialId == pSobTargetSelect.hSerialId:
            pSobTargetSelect.bSuccess = False
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_JUMP)
        SetStateName(NTL_FSMSN_JUMP)
        SetFlags(NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_GROUNDMOVE)

        m_hFrameSkipId = INVAID_HFRAMESKIPID
        m_fUpdateElapsed = 0.0

def __del__(self):
    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        pFrameSkipScheduler.RemoveFrameSkip(m_hFrameSkipId)
        m_hFrameSkipId = INVAID_HFRAMESKIPID

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # avatar or summon pet
    if not (m_pActor.GetFlags() & SLFLAG_SERVER_SENDER):
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        m_hFrameSkipId = pFrameSkipScheduler.AddScheduler()

    pBehavior = NTL_NEW CNtlBehaviorCharJump
    AddBehavior(pBehavior)

    m_bMoveQueueing = False

    if m_pActor.GetClassID() == SLCLASS_PLAYER:
        SetFlags(GetFlags() & ~NTL_FSMSF_NOT_JUMP)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    m_fUpdateElapsed += fElapsed

    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        if pFrameSkipScheduler.IsFrameSkip(m_hFrameSkipId):
            return

    fElapsed = m_fUpdateElapsed
    m_fUpdateElapsed = 0.0

    CNtlFSMCharActStateBase.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActJumpState::HandleEvents")

    if pMsg.Id == g_EventKeyboardMove:
        pKeyboardMove = SNtlEventKeyboardMove( pMsg.pData )

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        byNewMoveFlag = JumpKeyMapping(pMoveStuff.byMoveFlags, pKeyboardMove.byMoveFlags)

        #	DBO_WARNING_MESSAGE("CNtlFSMCharActJumpState::g_EventKeyboardMove: pMoveStuff->byMoveFlags: " << (int)pMoveStuff->byMoveFlags << " pKeyboardMove->byMoveFlags: " << (int)pKeyboardMove->byMoveFlags << " byNewMoveFlag: " << (int)byNewMoveFlag);

        pMoveStuff.byMoveFlags = byNewMoveFlag

        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventKeyboardMoveStop:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        byNewMoveFlag = NTL_MOVE_NONE

        if pMoveStuff.byMoveFlags != NTL_MOVE_NONE:
            byNewMoveFlag = JumpKeyStopMapping(pMoveStuff.byMoveFlags)

        #	DBO_WARNING_MESSAGE("g_EventKeyboardMoveStop: byMoveFlags: " << (int)pMoveStuff->byMoveFlags << " byNewMoveFlag: " << (int)byNewMoveFlag);

        pMoveStuff.byMoveFlags = byNewMoveFlag

        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventMouseDashMove:
        FSMEvent_CharActMouseDashMove(m_pActor, SNtlEventMouseDashMove(pMsg.pData))

        Finish()
        SetNextStateId(NTL_FSMSID_DASH)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
    elif pMsg.Id == g_EventKeyboardDashMove:
        FSMEvent_CharActKeyboardDashMove(m_pActor, SNtlEventKeyboardDashMove(pMsg.pData))

        Finish()
        SetNextStateId(NTL_FSMSID_DASH)

        NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
    elif pMsg.Id == g_EventSobMove:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()

        pMove = SNtlEventSobMove( pMsg.pData )

        if m_bMoveQueueing:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

        if not pMove.bMouseMove:
            pMoveStuff.byType = NTL_MOVETARGET_DIR

            if m_pActor.IsAirMode():
                pMoveStuff.byForm = NTL_MOVEFORM_FLY
            else:
                pMoveStuff.byForm = NTL_MOVEFORM_GROUND

            pMoveStuff.byFormFlag = pMove.byFormFlag
            pMoveStuff.byMoveFlags = pMove.byMoveFlags

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobMoveStop:
        if m_bMoveQueueing:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventInputChangeHeading:
        pChangeHeading = SNtlEventInputChangeHading( pMsg.pData )
        if not pChangeHeading.bSoothing:
            m_pActor.SetDeltaAngleY(pChangeHeading.fDeltaAngleY)

            if pChangeHeading.bSetAngleX:
                m_pActor.SetDeltaAngleX(pChangeHeading.fDeltaAngleX)

            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventSobJumpEnd:
        # Because you are in a jump state .. If you tell me to finish the jump ... I can not finish it right now.
        # So if you get a move command during the jump ... you have to queue it.

        m_bMoveQueueing = True

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobDirectionFloat:
        pFloat = SNtlEventSobDirectionFloat(pMsg.pData)

        FSMEvent_CharActSobDirectionFloat(m_pActor, pFloat)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_AIR_JUMP)
        SetStateName(NTL_FSMSN_AIR_JUMP)

        # TO DO
        SetFlags(NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_GROUNDMOVE)

        m_hFrameSkipId = INVAID_HFRAMESKIPID
        m_fUpdateElapsed = 0.0

def __del__(self):
    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        pFrameSkipScheduler.RemoveFrameSkip(m_hFrameSkipId)
        m_hFrameSkipId = INVAID_HFRAMESKIPID

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # avatar or summon pet
    if not (m_pActor.GetFlags() & SLFLAG_SERVER_SENDER):
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        m_hFrameSkipId = pFrameSkipScheduler.AddScheduler()

    pBehavior = NTL_NEW CNtlBehaviorCharAirMove
    AddBehavior(pBehavior)

    # tw: taking off is a TS skill use (the flight practice quests wait for it)
    CNtlSLEventGenerator.TSSkillUse_Type(m_pActor.GetSerialID(), eEVENT_SKILL_TYPE_AIR_JUMP)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    m_fUpdateElapsed += fElapsed

    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        if pFrameSkipScheduler.IsFrameSkip(m_hFrameSkipId):
            return

    fElapsed = m_fUpdateElapsed
    m_fUpdateElapsed = 0.0

    CNtlFSMCharActStateBase.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActAirJumpState::HandleEvents")

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FALLING)
        SetStateName(NTL_FSMSN_FALLING)
        SetFlags(NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ATTACK_CAN)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    #---------------------------------------------------------

    # event queue
    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER and m_pActor.IsAirMode() == False:  # dont do the following if flying
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        if pMoveStuff.byType == NTL_MOVETARGET_LOC:
            AgentQueuingTerrainClick(GetFSMAgent(), pMoveStuff.vDest)
        elif pMoveStuff.byType == NTL_MOVETARGET_DIR:
            AgentQueuingKeyboardMove(GetFSMAgent(), pMoveStuff.byMoveFlags)

    pBehavior = NTL_NEW CNtlBehaviorCharFalling
    AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActFallingState::HandleEvents")

    if pMsg.Id == g_EventKeyboardMove:
        pKeyboardMove = SNtlEventKeyboardMove( pMsg.pData )

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()

        pMoveStuff.byMoveFlags = JumpKeyMapping(pMoveStuff.byMoveFlags, pKeyboardMove.byMoveFlags)

        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventKeyboardMoveStop:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.byType = NTL_MOVETARGET_NONE
        pMoveStuff.byMoveFlags = NTL_MOVE_NONE

        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventSobMove:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

    elif pMsg.Id == g_EventSobMoveStop:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

    elif pMsg.Id == g_EventInputChangeHeading:
        pChangeHeading = SNtlEventInputChangeHading( pMsg.pData )
        if not pChangeHeading.bSoothing:
            m_pActor.SetDeltaAngleY(pChangeHeading.fDeltaAngleY)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobDirectionFloat:
        pFloat = SNtlEventSobDirectionFloat(pMsg.pData)

        FSMEvent_CharActSobDirectionFloat(m_pActor, pFloat)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_CHARGING)
        SetStateName(NTL_FSMSN_CHARGING)
        SetFlags(NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_bCharging = True
        m_fTime = 0.0

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.SetBaseAnimation(NML_CHARGE_START, False)

    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
        CNtlSLEventGenerator.ChargingNfy(True)

    pSobProxy.CreateRpChargeEffect()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
        CNtlSLEventGenerator.ChargingNfy(False)

    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.DeleteRpChargeEffect()

    CNtlSLEventGenerator.TSSkillUse_Charging( m_pActor.GetSerialID() )

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    # It does not process anything, so it does not exit the state.

    if not m_bCharging:
        m_fTime += fElapsed
        if m_fTime >= 2.0:
            Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActChargingState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        if pAnimEnd.uiBaseAnimKey == NML_CHARGE_START:
            pSobProxy = m_pActor.GetSobProxy()
            pSobProxy.SetBaseAnimation(NML_CHARGE_LOOP, True)
        elif pAnimEnd.uiBaseAnimKey == NML_CHARGE_END:
            Finish()
    elif pMsg.Id == g_EventActionMapCharging:
        pCharging = SNtlEventActionMapCharging( pMsg.pData )
        if pCharging.bStartOrEnd:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
        else:
            if m_bCharging:
                m_bCharging = False
                pSobProxy = m_pActor.GetSobProxy()
                pSobProxy.SetBaseAnimation(NML_CHARGE_END, False)
                SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)
                NTL_RETURN(NTL_FSM_EVENTRES_PASS)
    elif pMsg.Id == g_EventSobStanding:
        m_bCharging = False
        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.SetBaseAnimation(NML_CHARGE_END, False)
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_BLOCKING)
        SetStateName(NTL_FSMSN_BLOCKING)
        SetFlags(NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_bEquipedStuff = False
        m_bGuardCrush = False

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pSobProxy = m_pActor.GetSobProxy()

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData:
        m_bEquipedStuff = Logic_IsEquipedStaffWeapon(pItemTblData)

    if m_bEquipedStuff:
        pSobProxy.SetBaseAnimation(BTL_STAFF_BLOCK_START, False)
    else:
        pSobProxy.SetBaseAnimation(BTL_DEF_BLOCK_START, False)

    pSobProxy.CreateGuardEffect()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlSLEventGenerator.TSSkillUse_Guard( m_pActor.GetSerialID() )

    pProxy = m_pActor.GetSobProxy()
    pProxy.DeleteGuardEffect()

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    # It does not process anything, so it does not exit the state.

    if m_bGuardCrush:
        m_fCrushTime += fElapsed
        if m_fCrushTime >= 0.5:
            uiFlags = GetFlags()
            uiFlags = uiFlags & (~NTL_FSMSF_NOT_HURT_STATE)
            SetFlags(uiFlags)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActBlockingState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        if pAnimEnd.uiBaseAnimKey == BTL_DEF_BLOCK_END or pAnimEnd.uiBaseAnimKey == BTL_STAFF_BLOCK_END or pAnimEnd.uiBaseAnimKey == BTL_DEF_GUARD_CRUSH:
            Finish()
    elif pMsg.Id == g_EventSobStanding:
        if m_bGuardCrush:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

        pSobProxy = m_pActor.GetSobProxy()
        if m_bEquipedStuff:
            pSobProxy.SetBaseAnimation(BTL_STAFF_BLOCK_END, False)
        else:
            pSobProxy.SetBaseAnimation(BTL_DEF_BLOCK_END, False)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobGuardCrush:
        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.SetBaseAnimation(BTL_DEF_GUARD_CRUSH, False)

        m_bGuardCrush = True
        m_fCrushTime = 0.0

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventActionMapBlocking:
        pBlocking = SNtlEventActionMapBlocking( pMsg.pData )
        if pBlocking.bStartOrEnd:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
        else:
            pSobProxy = m_pActor.GetSobProxy()
            if not (pSobProxy.GetBaseAnimationKey() == BTL_STAFF_BLOCK_END or pSobProxy.GetBaseAnimationKey() == BTL_DEF_BLOCK_END):
                if m_bEquipedStuff:
                    pSobProxy.SetBaseAnimation(BTL_STAFF_BLOCK_END, False)
                else:
                    pSobProxy.SetBaseAnimation(BTL_DEF_BLOCK_END, False)

                NTL_RETURN(NTL_FSM_EVENTRES_PASS)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FOLLOW)
        SetStateName(NTL_FSMSN_FOLLOW)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_byMoveForm = NTL_MOVEFORM_GROUND

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # fly move인지 ground move인지를 판단한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pCtrlStuff = pBeData.GetCtrlStuff()

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId))

    if Logic_InFollowRange(m_pActor, pTargetActor, pCtrlStuff.fFollowRange):
        Finish()
        return

    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_SWIMMING:
        pBehavior = NTL_NEW CNtlBehaviorCharSwimmingMove
        AddBehavior(pBehavior)
    elif pMoveStuff.byForm == NTL_MOVEFORM_FLY:
        pBehavior = NTL_NEW CNtlBehaviorCharAirMove
        AddBehavior(pBehavior)

    m_byMoveForm = pMoveStuff.byForm

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    # It grasps the land or water and changes the behavior.
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), hStuff):
        if m_byMoveForm != NTL_MOVEFORM_SWIMMING:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharSwimmingMove
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_SWIMMING
    else:
        if m_byMoveForm != NTL_MOVEFORM_GROUND:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_GROUND

    if IsFinish():
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()
        pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )
        if pTarActor:
            if Logic_IsOperationTriggerActor(pTarActor):
                pCtrlStuff.uExtra.sOperate.uiOperateTime = 0
                pCtrlStuff.uExtra.sOperate.uiTblId = Logic_GetDirectIdTriggerActor(pTarActor)

                SetNextStateId(NTL_FSMSID_TRIGGER_OPERATE)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActFollowState::HandleEvents")


    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FIGHTING_FOLLOW)
        SetStateName(NTL_FSMSN_FIGHTING_FOLLOW)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # fly move인지 ground move인지를 판단한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pCtrlStuff = pBeData.GetCtrlStuff()

    pMoveStuff.byType = NTL_MOVETARGET_ACTOR
    pMoveStuff.hFollowSerialId = pCtrlStuff.hTargetSerialId
    pMoveStuff.fFollowRange = pCtrlStuff.fFollowRange

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId))
    if Logic_InFollowRange(m_pActor, pTargetActor, pCtrlStuff.fFollowRange):
        Finish()
        return

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        API_GetSLPacketGenerator().SendCharFollowMove(pCtrlStuff.hTargetSerialId, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_AUTO_ATTACK, m_pActor.GetServerSyncAvatarType())
        CNtlSLEventGenerator.SobSendAttackEnd(m_pActor.GetSerialID())

    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(pBehavior)
    else:
        pass  # TODO(snake): port the rest of this

    m_byMoveForm = pMoveStuff.byForm

    # 어택모드를 켠다.
    CNtlSLEventGenerator.SobAutoAttackMode(m_pActor.GetSerialID(), True)

def Exit(self) -> None:
    # 어택 모드를 끈다.
    CNtlSLEventGenerator.SobAutoAttackMode(m_pActor.GetSerialID(), False)

    CNtlFSMCharActStateBase.Exit()


def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActFightingFollowState::HandleEvents")

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    # 육지인지 물속인지 파악하여 행동을 변경하여 준다.
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), hStuff):
        if m_byMoveForm != NTL_MOVEFORM_SWIMMING:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharSwimmingMove()
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_SWIMMING
    else:
        if m_byMoveForm != NTL_MOVEFORM_GROUND:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_GROUND

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FIGHTING_POSE)
        SetStateName(NTL_FSMSN_FIGHTING_POSE)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_STANDUP)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # time setting
    m_fTime = 0.0
    m_bIsPlayInterAni = False
    m_bAdjustMoveCheck = False

    # animation setting
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    # 변신때는 애니메이션을 안하고 바로 Idle로 간다.
    if Logic_IsTransformGreatNamek(m_pActor):
        pSobProxy.SetBaseAnimation(TRANS_IDLE)
    elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        pSobProxy.SetBaseAnimation(BTL_STAFF_FP_LOOP)
    else:
        pSobProxy.SetBaseAnimation(BTL_DEF_FP_LOOP)

    # ground fly를 위해서
    # 위치를 다시한번 셋팅한다.
    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
    vPos.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vPos)

    # 위치 보정을 해야하는 class인지를 check한다.
    if not FSMUtil_IsStandingAdjustMoveClass(m_pActor):
        m_bAdjustMoveCheck = True

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    m_fTime += fElapsed

    # Coordinate correction check.
    # CNtlFSMCharActAgent *pCharActAgent = reinterpret_cast<CNtlFSMCharActAgent*>(GetFSMAgent());
    # if(pCharActAgent->IsActiveAdjustPosition() && !m_bAdjustMoveCheck)
    # {
    # if(m_fTime > 0.3f)
    # {
    # if(FSMUtil_StandingAdjustMove(this, m_pActor))
    # {
    # Finish();
    # SetNextStateId(NTL_FSMSID_MOVE);
    # return;
    # }
    #
    # m_bAdjustMoveCheck = TRUE;
    # }
    # }


    if m_fTime >= 1.0:
        pCharActAgent = CNtlFSMCharActAgent(GetFSMAgent())
        if not pCharActAgent.IsFightingMode():
            SetPose2IdleAnim()
            return

        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pCtrlStuff = pBeData.GetCtrlStuff()

        pTarSobActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )
        if pTarSobActor == None:
            SetPose2IdleAnim()
            return

        if pTarSobActor.IsDie():
            SetPose2IdleAnim()
            return

        pBaseState = pTarSobActor.GetCurrentState()
        if pBaseState == None:
            SetPose2IdleAnim()
            return

        uiStateId = pBaseState.GetStateId()
        if uiStateId == NTL_FSMSID_FAINTING or uiStateId == NTL_FSMSID_DIE:
            SetPose2IdleAnim()
            return

        if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
            if not Logic_IsEnemyTargetFromActor(m_pActor, pCtrlStuff.hTargetSerialId):
                SetPose2IdleAnim()
                return

        m_fTime = 0.0

    # Since there is no behavior here, it is not necessary to update the state.
    #	CNtlFSMCharActStateBase::Update(fElapsed);


def SetPose2IdleAnim(self) -> None:
    if m_bIsPlayInterAni:
        return

    uiClassId = m_pActor.GetClassID()

    if uiClassId == SLCLASS_AVATAR or uiClassId == SLCLASS_PLAYER:
        pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
        # When it transforms, it goes to Idle immediately without animation.
        if Logic_IsTransformGreatNamek(m_pActor):
            pSobProxy.SetBaseAnimation(TRANS_IDLE)
            Finish()
            SetNextStateId(NTL_FSMSID_IDLE)
        elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):  # While holding a staff
            pSobProxy.SetBaseAnimation(BTL_STAFF_FP_IDLE, False)
        else:  # When you are not carrying anything
            pSobProxy.SetBaseAnimation(BTL_DEF_FP_IDLE, False)
    else:
        Finish()
        SetNextStateId(NTL_FSMSID_IDLE)

    m_bIsPlayInterAni = True

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        if pAnimEnd.uiBaseAnimKey == BTL_DEF_FP_IDLE or pAnimEnd.uiBaseAnimKey == BTL_GUN_FP_IDLE or pAnimEnd.uiBaseAnimKey == BTL_STAFF_FP_IDLE or pAnimEnd.uiBaseAnimKey == BTL_DGUN_FP_IDLE:
            Finish()
            SetNextStateId(NTL_FSMSID_IDLE)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_eState = EAHD_NONE
        m_pActor = None
        m_fCurrTime = 0.0
        m_fHitDelay = 0.1

def __del__(self):
    pSobProxy = m_pActor.GetSobProxy()
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetAnimUpdate(True)

def EnterState(self, eState) -> None:
    match eState:
        case EAHD_PAUSE:
            m_fCurrTime = 0.0
            pSobProxy = m_pActor.GetSobProxy()
            pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
            pPLCharacter.SetAnimUpdate(False)
        break
        case EAHD_FAST:
            m_fCurrTime = 0.0
            pSobProxy = m_pActor.GetSobProxy()
            pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
            pPLCharacter.SetAnimUpdate(True)

            fAnimSpeed = pPLCharacter.GetAnimSpeed()
            fAnimSpeed = fAnimSpeed * 2.0

            pPLCharacter.SetAnimSpeed(fAnimSpeed)
        break
        case EAHD_FINISH:
            m_fCurrTime = 0.0
            pSobProxy = m_pActor.GetSobProxy()
            pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
            pPLCharacter.SetAnimUpdate(True)

            fAnimSpeed = pPLCharacter.GetAnimSpeed()
            #	fAnimSpeed = fAnimSpeed / 2.0f;

            pPLCharacter.SetAnimSpeed(fAnimSpeed)
        break

def ExitState(self, eState) -> None:
    match eState:
        case EAHD_PAUSE:
            break
        case EAHD_FAST:
            break
        case EAHD_FINISH:
            break


def ChangeState(self, eState) -> None:
    ExitState(m_eState)

    EnterState(eState)

    m_eState = eState


def Update(self, fElapsed) -> None:
    if m_eState == EAHD_PAUSE:
        m_fCurrTime += fElapsed

        if m_fCurrTime >= m_fHitDelay:
            ChangeState(EAHD_FAST)
    elif m_eState == EAHD_FAST:
        m_fCurrTime += fElapsed

        if m_fCurrTime >= m_fHitDelay:
            ChangeState(EAHD_FINISH)

def IsFinish(self) -> "RwBool":
    if m_eState == EAHD_FINISH:
        return True

    return False

def SetAnimHitDelay(self, pActor, fDelayTime) -> None:
    m_pActor = pActor
    m_fHitDelay = fDelayTime

    ChangeState(EAHD_PAUSE)



def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FIGHTING)
        SetStateName(NTL_FSMSN_FIGHTING)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    NTL_FUNCTION("CNtlFSMCharActFightingState::Enter")

    CNtlFSMCharActStateBase.Enter()

    pNormalAttackBehavior = NTL_NEW CNtlBehaviorCharNormalAttack
    AddBehavior(pNormalAttackBehavior)

    # Turn on attack mode.
    CNtlSLEventGenerator.SobAutoAttackMode(m_pActor.GetSerialID(), True)

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

    NTL_RETURNVOID()

def Exit(self) -> None:
    NTL_FUNCTION("CNtlFSMCharActFightingState::Exit")

    # Turn off attack mode.
    CNtlSLEventGenerator.SobAutoAttackMode(m_pActor.GetSerialID(), False)

    CNtlFSMCharActStateBase.Exit()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActFightingState::HandleEvents")

    if pMsg.Id == g_EventActionMapSitAndStand:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        byBehavior = pHit.sHitStuff.uiAttr.bitBehavior
        if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
            Finish()
            SetNextStateId(NTL_FSMSID_KNOCKDOWN)
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FIGHTING_SHRINK)
        SetStateName(NTL_FSMSN_FIGHTING_SHRINK)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # time setting
    m_fTime = 0.0

    # ground fly를 위해서
    # 위치를 다시한번 셋팅한다.
    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
    vPos.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vPos)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    m_fTime += fElapsed
    if m_fTime >= 0.2:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pCtrlStuff = pBeData.GetCtrlStuff()

        pTarSobActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )
        if pTarSobActor == None:
            Finish()
            SetNextStateId(NTL_FSMSID_FIGHTING_POSE)
            return

        if pTarSobActor.IsDie():
            Finish()
            SetNextStateId(NTL_FSMSID_FIGHTING_POSE)
            return

        pBaseState = pTarSobActor.GetCurrentState()
        if pBaseState == None:
            Finish()
            SetNextStateId(NTL_FSMSID_FIGHTING_POSE)
            return

        uiStateId = pBaseState.GetStateId()
        if uiStateId == NTL_FSMSID_FAINTING or uiStateId == NTL_FSMSID_DIE:
            Finish()
            SetNextStateId(NTL_FSMSID_FIGHTING_POSE)
            return

        if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
            if not Logic_IsEnemyTargetFromActor(m_pActor, pCtrlStuff.hTargetSerialId):
                Finish()
                SetNextStateId(NTL_FSMSID_FIGHTING_POSE)
                return


        m_fTime = 0.0


    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActFightingShrinkState::HandleEvents")

    if pMsg.Id == g_EventActionMapSitAndStand:
        Finish()
        SetNextStateId(NTL_FSMSID_IDLE)
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    else:
        NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_HURT)
        SetStateName(NTL_FSMSN_HURT)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_SKIP_STANDUP)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # NPC 상점 이용중이라면 캔슬한다.
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_NPC_COMMU):
            CNtlSLEventGenerator.NPCCommuExit()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()
    if pHitStuff.uiAttr.bitResult == NTL_ATTACK_RESULT_BLOCK or pHitStuff.uiAttr.bitResult == NTL_ATTACK_RESULT_DODGE:
        uiStateFlags = GetFlags()
        uiStateFlags |= NTL_FSMSF_NOT_HURT_STATE
        SetFlags(uiStateFlags)

    byAttBehavior = pHitStuff.uiAttr.bitBehavior

    if byAttBehavior == NTL_ATTACK_NORMAL or byAttBehavior == NTL_ATTACK_PUSH:
        pBehavior = NTL_NEW CNtlBehaviorCharHurt
        AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_KNOCKDOWN)
        SetStateName(NTL_FSMSN_KNOCKDOWN)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_SKIP_SITDOWN | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_bDirectEnd = False

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # NPC 상점 이용중이라면 캔슬한다.
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_NPC_COMMU):
            CNtlSLEventGenerator.NPCCommuExit()

    pBehavior = NTL_NEW CNtlBehaviorCharKnockDown

    if not m_bDirectEnd:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pHitStuff = pBeData.GetHitStuff()
        #	DBO_WARNING_MESSAGE("set kd dir.. pHitStuff->vPushDir.x: " << pHitStuff->vPushDir.x << " pHitStuff->vPushDir.y: " << pHitStuff->vPushDir.y << " pHitStuff->vPushDir.z: " << pHitStuff->vPushDir.z);
        pBehavior.SetKnockDownDir(pHitStuff.vPushDir)
    else:
        # If you go straight to the end of the state.
        # If the state is knockdown when creating a character on the server.
        vDir = m_pActor.GetDirection()
        pBehavior.SetKnockDownDir(vDir)

    AddBehavior(pBehavior)

    if m_bDirectEnd:
        pBehavior.ChangeKnockDownState(CNtlBehaviorCharKnockDown.KD_KNOCK)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActKnockDownState::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        m_bDirectEnd = True
        NTL_RETURN( NTL_FSM_EVENTRES_PASS )
    elif pMsg.Id == g_EventSobFainting:
        # faint event일 경우에는 behavior만 event를 보낸다.
        # knockdown되어서 쓰러져 있는 상태로 죽어야 하므로...
        CNtlFSMStateBase.HandleEvents(pMsg)
        FSMEvent_CharActFainting(m_pActor, SNtlEventSobFainting( pMsg.pData ))
        SetNextStateId(NTL_FSMSID_DIE)
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )
    elif pMsg.Id == g_EventSobHit:
        # 여기는 중요한 부분.
        pHit = SNtlEventSobHit(pMsg.pData)
        FSMEvent_CharActHit(m_pActor, pHit)

        LuaExec_Hurt(pHit.sHitStuff.hAttackerSerialId, pHit.sHitStuff.hDefenderSerialId, pHit.sHitStuff)

        if pHit.sHitStuff.uiAttr.bitBehavior == NTL_ATTACK_KNOCKDOWN:
            Finish()
            SetNextStateId(NTL_FSMSID_KNOCKDOWN)
            NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
        elif pHit.sHitStuff.uiAttr.bitBehavior == NTL_ATTACK_SLIDING:
            Finish()
            SetNextStateId(NTL_FSMSID_SLIDING)
            NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)

        CNtlFSMStateBase.HandleEvents(pMsg)

        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SLIDING)
        SetStateName(NTL_FSMSN_SLIDING)

        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()

    pBehavior = NTL_NEW CNtlBehaviorCharSliding
    pBehavior.SetSlidingDir(pHitStuff.vPushDir)
    AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSlidingState::HandleEvents")

    if pMsg.Id == g_EventSobFainting:
        # faint event일 경우에는 behavior만 event를 보낸다.
        # sliding이 끝난 다음 죽어야 하므로....
        FSMEvent_CharActFainting(m_pActor, SNtlEventSobFainting( pMsg.pData ))
        SetNextStateId(NTL_FSMSID_FAINTING)
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )
    elif pMsg.Id == g_EventSobMove:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventSobFollowMove:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_STUN)
        SetStateName(NTL_FSMSN_STUN)

        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_byStunType = DBO_STUN_TYPE_INVALID
        m_fOrgAnimSpeed = 1.0
        m_bApplyStun = False

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation settig
    vPos = m_pActor.GetPosition()
    pSobProxy = m_pActor.GetSobProxy()
    fCharHeight = pSobProxy.GetPLEntityHeight()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    m_byStunType = pBeData.GetCtrlStuff().uExtra.sStun.byStunType

    if m_byStunType == DBO_STUN_TYPE_GENERAL:
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

    match m_byStunType:
        case DBO_STUN_TYPE_GENERAL:
            pSobProxy.SetBaseAnimation(BTL_DEF_STUN)

            # effect setting
            RwV3d vEffectPos, vOffset
            CNtlMath.MathRwV3dAssign(vEffectPos, vPos.x, vPos.y + fCharHeight, vPos.z)
            CNtlMath.MathRwV3dAssign(vOffset, 0.0, fCharHeight, 0.0)

            pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_STATE_STUN, vEffectPos)
            if pPLEntity:
                Helper_AttachWorldPos(pSobProxy.GetPLMainEntity(), pPLEntity, vOffset)
                AddPLEntity(pPLEntity)

        break
        case DBO_STUN_TYPE_FROZEN:  # 동작을 멈춘다.
            m_fOrgAnimSpeed = pSobProxy.GetAnimSpeed()
            pSobProxy.SetAnimSpeed(0.0)

            # 이펙트
            pEffect = pSobProxy.CreatePLEffect(NTL_VID_STATE_FREEZE, m_pActor.GetPosition())
            if pEffect:
                Helper_AttachWorldPos(pSobProxy.GetPLMainEntity(), pEffect, ZeroAxis)
                AddPLEntity(pEffect)
        break
        case DBO_STUN_TYPE_TIED:
            # 우선 IDLE 애니메이션
            uiNextAnimKey = Logic_GetIdleAnimationID(m_pActor)
            pSobProxy.SetBaseAnimation(uiNextAnimKey)
        break
        case DBO_STUN_TYPE_STONE:
            OnStone(True)
        break
        case DBO_STUN_TYPE_CANDY:
            # Candy does not handle Enter because it shoots the event.
            break

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Exit(self) -> None:
    match m_byStunType:
        case DBO_STUN_TYPE_FROZEN:
            m_pActor.GetSobProxy().SetAnimSpeed(m_fOrgAnimSpeed)
        break
        case DBO_STUN_TYPE_TIED:
            break
        case DBO_STUN_TYPE_STONE:
            OnStone(False)
        break
        case DBO_STUN_TYPE_CANDY:
            OnCandy(False)
        break

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    match m_byStunType:
        case DBO_STUN_TYPE_CANDY:
            if not m_bApplyStun:
                OnCandy(True)
                m_bApplyStun = True
        break

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActStunState::HandleEvents")

    if pMsg.Id == g_EventSobStanding:
        Finish()
    elif pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        byAttBehavior = pHit.sHitStuff.uiAttr.bitBehavior
        if byAttBehavior == NTL_ATTACK_NORMAL or byAttBehavior == NTL_ATTACK_PUSH:
            if m_byStunType == DBO_STUN_TYPE_GENERAL:
                pBehavior = NTL_NEW CNtlBehaviorCharHurt
                AddBehavior(pBehavior)

            CNtlFSMCharActStateBase.HandleEvents(pMsg)

            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

        elif byAttBehavior == NTL_ATTACK_KNOCKDOWN or byAttBehavior == NTL_ATTACK_SLIDING:
            byBehavior = pHit.sHitStuff.uiAttr.bitBehavior
            if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
                SetFlags( GetFlags() & ~(NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_STATECHANGE) )
    elif pMsg.Id == g_EventAnimEnd:
        if m_byStunType == DBO_STUN_TYPE_CANDY:
            pEvent = pMsg.pData
            if pEvent.uiBaseAnimKey == TRANS_IDLE:
                m_pActor.GetSobProxy().SetBaseAnimation(NML_IDLE_LOOP)

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

def OnStone(self, bEffect) -> None:
    pSobProxy = m_pActor.GetSobProxy()

    if bEffect:
        # 애니메이션을 멈춘다.
        m_fOrgAnimSpeed = pSobProxy.GetAnimSpeed()
        pSobProxy.SetAnimSpeed(0.0)

        pSobProxy.SetStoneMaterial(True)
    else:
        pSobProxy.SetAnimSpeed(m_fOrgAnimSpeed)
        pSobProxy.SetStoneMaterial(False)

def OnCandy(self, bEffect) -> None:
    CNtlSLEventGenerator.SobTransformCandy(m_pActor.GetSerialID(), bEffect)
    if bEffect:
        m_pActor.GetSobProxy().SetBaseAnimation(TRANS_IDLE, False)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SLEEP)
        SetStateName(NTL_FSMSN_SLEEP)

        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation settig
    vPos = m_pActor.GetPosition()
    pSobProxy = m_pActor.GetSobProxy()
    fCharHeight = pSobProxy.GetPLEntityHeight()

    pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

    # effect setting
    vEffectPos = vPos
    vEffectPos.y += fCharHeight
    pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_STATE_SLEEP, vEffectPos)
    AddPLEntity(pPLEntity)

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSleepState::HandleEvents")

    if pMsg.Id == g_EventSobStanding:
        Finish()
    elif pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        byBehavior = pHit.sHitStuff.uiAttr.bitBehavior
        if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
            if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
                SetFlags( GetFlags() & ~(NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_STATECHANGE) )

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_PARALYZE)
        SetStateName(NTL_FSMSN_PARALYZE)

        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_JUMP /*| NTL_FSMSF_NOT_SKILLUSE*/ | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ADJUSTMOVE | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_fOrigAnimSpeed = 0.

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # animation settig
    vPos = m_pActor.GetPosition()
    pSobProxy = m_pActor.GetSobProxy()

    m_fOrigAnimSpeed = pSobProxy.GetAnimSpeed()
    pSobProxy.SetAnimSpeed(0.)

    # effect setting
    vEffectPos = vPos
    vEffectPos.y += pSobProxy.GetPLEntityHeight()
    pPLEffect = pSobProxy.CreatePLEffect(NTL_VID_STATE_PARALYZE, vEffectPos)
    AddPLEntity(pPLEffect)

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Exit(self) -> None:
    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.SetAnimSpeed(m_fOrigAnimSpeed)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSleepState::HandleEvents")

    if pMsg.Id == g_EventSobStanding:
        Finish()

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SKILL_FOLLOW)
        SetStateName(NTL_FSMSN_SKILL_FOLLOW)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP)
        m_byMoveForm = NTL_MOVEFORM_GROUND

        # NTL_FSMSF_NOT_SKILLUSE

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    if CheckInFollowRange():
        return

    # char behavior data 를 얻어온다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()

    # fly move인지 ground move인지를 판단한다.
    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(pBehavior)
    else:
        pass  # TODO(snake): port the rest of this

    m_byMoveForm = pMoveStuff.byForm

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSkillFollowState::HandleEvents")

    if pMsg.Id == g_EventActionMapSkillUse:
        pSkillUse = SNtlEventActionMapSkillUse(pMsg.pData)

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pSkillStuff = pBeData.GetSkillStuff()

        if pSkillStuff.bySlotIdx == pSkillUse.bySkillSlotIdx:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
        else:
            Logic_SkillUseVisualEffect(m_pActor, pSkillUse.hSkillSerialId)
            FSMEvent_CharActActionMapSkillUse(m_pActor, pSkillUse)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    # Falling üũ
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    if pMoveStuff.byMoveResult & NTL_MOVE_RESULT_FALLING:
        Finish()
        SetNextStateId(NTL_FSMSID_FALLING)

    # 육지인지 물속인지 파악하여 행동을 변경하여 준다.
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), hStuff):
        if m_byMoveForm != NTL_MOVEFORM_SWIMMING:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharSwimmingMove()
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_SWIMMING
    else:
        if m_byMoveForm != NTL_MOVEFORM_GROUND:
            RemoveAllBehavior()
            pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
            AddBehavior(pBehavior)
            m_byMoveForm = NTL_MOVEFORM_GROUND

def CheckInFollowRange(self) -> "RwBool":
    # char behavior data 를 얻어온다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId))
    return Logic_InFollowRange(m_pActor, pTargetActor, pCtrlStuff.fFollowRange)

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SKILL_FOCUS)
        SetStateName(NTL_FSMSN_SKILL_FOCUS)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK | NTL_FSMSF_VISUAL_RPBOUNS)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # Rp Bonus Effect와 애니메이션을 재생한다.
    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.SetBaseAnimation(NML_SKILL_ABILITY)
    pSobProxy.AttachRPBonusEffect()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSkillFocusState::HandleEvents")

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SKILL_READY)
        SetStateName(NTL_FSMSN_SKILL_READY)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_ATTACK_CLICK | NTL_FSMSF_VISUAL_RPBOUNS)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    m_bSkillReq = False
    m_fTime = 0.0

def Update(self, fElapsed) -> None:
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

    if m_bSkillReq:
        m_fTime += fElapsed
        if m_fTime > 0.5:
            Finish()
            SetNextStateId(NTL_FSMSID_SKILL_FOLLOW)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobSkillCancel:
        pSobSkillCancel = SNtlEventSobSkillCancel(pMsg.pData)

        # Rp Bonus가 적용되어 있으면 이펙트를 제거한다.
        pProxy = m_pActor.GetSobProxy()
        pProxy.DetachRPBonusEffect()

        # 서브웨폰이 있으면 해제한다.
        CNtlPLEventGenerator.AnimEventSubWeaponDeActive(m_pActor.GetSerialID())

        # 여기서 이유를 밝힌다.
        if pSobSkillCancel.wReason == GAME_TARGET_TOO_FAR or pSobSkillCancel.wReason == GAME_TARGET_TOO_CLOSE:
            m_bSkillReq = True
            return NTL_FSM_EVENTRES_BLOCK
        else:
            Finish()
            return NTL_FSM_EVENTRES_CHANGE_STATE

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SKILL_CASTING)
        SetStateName(NTL_FSMSN_SKILL_CASTING)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_VISUAL_RPBOUNS)

        m_byCastingState = CASTING_STATE_START
        m_bSkillSuccess = True
        m_fOcclusionCheckTime = 0.0

def SetTrans(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pSkillStuff = pBeData.GetSkillStuff()

    if m_pActor.GetSerialID() == pSkillStuff.hTargetSerialId:
        return

    pTargetActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pSkillStuff.hTargetSerialId) )
    if pTargetActor == None:
        return

    vPos = m_pActor.GetPosition()
    vTargetPos = pTargetActor.GetPosition()

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vTargetPos, vPos)
    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    m_pActor.SetDirection(vDir)

def SetAnim(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pSkillStuff = pBeData.GetSkillStuff()

    pSkillTbl = API_GetTableContainer().GetSkillTable()
    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(pSkillStuff.uiSkillTblId) )

    pSobProxy = m_pActor.GetSobProxy()

    if m_byCastingState == CASTING_STATE_START:
        if pSkillTblData.wCasting_Animation_Start != INVALID_ANIMATIONID:
            pSobProxy.SetBaseAnimation(pSkillTblData.wCasting_Animation_Start, False)
        else:
            pSobProxy.SetBaseAnimation(pSkillTblData.wCasting_Animation_Loop, True)
            m_byCastingState = CASTING_STATE_LOOP
    else:
        pSobProxy.SetBaseAnimation(pSkillTblData.wCasting_Animation_Loop, True)

def Enter(self) -> None:
    SetTrans()
    SetAnim()

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pSkillStuff = pBeData.GetSkillStuff()

    if m_pActor.GetFlags() & SLFLAG_LUA_INTERLOCKING and m_pActor.GetClassID() == SLCLASS_AVATAR:
        LuaExec_SkillCastingEnter(m_pActor.GetSerialID(), pSkillStuff.uiSkillTblId)

    # casting gui를 위한 event를 보낸다.
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        CNtlSLEventGenerator.SobCastingDirect( m_pActor, True, True )
    elif m_pActor.GetClassID() == SLCLASS_MONSTER:
        # Show casting targets (turn off when target hits)
        if Logic_IsCastingTargetSkill( pSkillStuff.uiSkillTblId ):
            CNtlSLEventGenerator.SobTargetMarkSelect(m_pActor.GetTargetID())
        # Show Strong Casting UI
        if Logic_IsStrongCastSkill( pSkillStuff.uiSkillTblId ):
            CNtlSLEventGenerator.SobCastingDirect( m_pActor, True, True )

    #////////////////////////////////////////////////////////////////////////
    # Range Skill Effect
    pSkillTbl = API_GetTableContainer().GetSkillTable()
    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(pSkillStuff.uiSkillTblId) )

    if pSkillTblData.byApply_Range == DBO_SKILL_APPLY_RANGE_CIRCLE:
        strEffectName: "str" = None
        vPos = ZeroAxis

        #
        if Logic_IsSkillSystemEffectCode(pSkillStuff.uiSkillTblId, SKILL_ACTIVE_TYPE_DH) or Logic_IsSkillSystemEffectCode(pSkillStuff.uiSkillTblId, SKILL_ACTIVE_TYPE_HOT):
            strEffectName = NTL_VID_DECAL_SKILL_RANGE_HEAL
        else:
            strEffectName = NTL_VID_DECAL_SKILL_RANGE_DMG

        #
        if pSkillTblData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
            vPos = m_pActor.GetPosition()
        elif pSkillTblData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_TARGET:
            pSobTarget = GetNtlSobManager().GetSobObject(Logic_GetActorTargetSerialId(m_pActor))
            if pSobTarget:
                vPos = pSobTarget.GetPosition()

        # effect
        pEffectRange = GetSceneManager().CreateEntity(PLENTITY_EFFECT, strEffectName.c_str())
        pEffectRange.SetPosition(vPos)

        # skill range
        pEffectRange.SetScale(Logic_GetSkillApplyRange(m_pActor, pSkillStuff.uiSkillTblId))
        AddPLEntity(pEffectRange)

    CNtlFSMCharActStateBase.Enter()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    if pBeData:
        pSkillStuff = pBeData.GetSkillStuff()

        if m_pActor.GetFlags() & SLFLAG_LUA_INTERLOCKING and m_pActor.GetClassID() == SLCLASS_AVATAR:
            if GetNextStateId() != NTL_FSMSID_SKILL_ACTION:
                LuaExec_SkillCastingExit(m_pActor.GetSerialID(), pSkillStuff.uiSkillTblId, False)

        # 캐스팅 타겟 마크
        if m_pActor.GetTargetID() == Logic_GetTargetMarkingID():
            CNtlSLEventGenerator.SobTargetMarkRelease(Logic_GetTargetMarkingID())

        # casting gui를 위한 event를 보낸다.
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.SobCastingDirect(m_pActor, True, False)
        elif m_pActor.GetClassID() == SLCLASS_MONSTER and Logic_IsStrongCastSkill(pSkillStuff.uiSkillTblId):
            CNtlSLEventGenerator.SobCastingDirect(m_pActor, True, False)

    CNtlFSMCharActStateBase.Exit()

CASTING_CHECK_OCCLUSION = 0.5 ///< 캐스팅중에 오브젝트 오클류젼을 체크할 타임

def Update(self, fElapsed) -> None:
    m_fOcclusionCheckTime += fElapsed
    if m_pActor.GetClassID() == SLCLASS_AVATAR and m_fOcclusionCheckTime > CASTING_CHECK_OCCLUSION:
        m_fOcclusionCheckTime = 0.0

        # 캐스팅중에 오브젝트 충돌 체크를 한다.
        if Logic_isEnemyTargetOcclusion(m_pActor.GetTargetID()):
            # 서버에 캐스팅 캔슬 패킷을 보낸다.
            API_GetSLPacketGenerator().SendCharSkillCastingCanceledNfy(GAME_SKILL_CASTING_CANCELED_OBJECT_OCCLUSION)

    if m_pActor.GetClassID() == SLCLASS_AVATAR or m_pActor.GetClassID() == SLCLASS_MONSTER:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pSkillStuff = pBeData.GetSkillStuff()
        pSkillStuff.fCurrCastingTime += fElapsed
        if pSkillStuff.fCurrCastingTime >= pSkillStuff.fMaxCastingTime:
            pSkillStuff.fCurrCastingTime = pSkillStuff.fMaxCastingTime

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSkillCastingState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        m_byCastingState = CASTING_STATE_LOOP
        SetAnim()
    elif pMsg.Id == g_EventSobSkillCancel:
        Finish()

        # 서브웨폰이 있으면 해제한다.
        CNtlPLEventGenerator.AnimEventSubWeaponDeActive(m_pActor.GetSerialID())

        return NTL_FSM_EVENTRES_CHANGE_STATE


    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_SKILL_ACTION)
        SetStateName(NTL_FSMSN_SKILL_ACTION)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK | NTL_FSMSF_VISUAL_RPBOUNS)

        m_hPetSerialId = INVALID_SERIAL_ID
        m_bAnimCancelPoint = False
        m_bRightFinish = False
        m_uiSkillTblId = 0

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillTbl = API_GetTableContainer().GetSkillTable()
    m_uiSkillTblId = pSkillStuff.uiSkillTblId

    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(m_uiSkillTblId) )

    if pSkillTblData.bDash_Able:
        pMoveStuff = pBeData.GetMoveStuff()
        pMoveStuff.Reset()
        pMoveStuff.byType = NTL_MOVETARGET_DASH_ACTOR
        pMoveStuff.byForm = NTL_MOVEFORM_GROUND
        pMoveStuff.byFormFlag = NTL_MOVE_FLAG_DASH
        pMoveStuff.hFollowSerialId = pSkillStuff.hTargetSerialId
        pMoveStuff.fFollowRange = pSkillTblData.fUse_Range_Max

        pFrame = NTL_NEW CNtlBehaviorFrame
        pGroundMove = NTL_NEW CNtlBehaviorCharGroundMove
        pFrame.AddChild(pGroundMove)

        pNormalAttackBehavior = NTL_NEW CNtlBehaviorCharNormalAttack
        pFrame.AddChild(pNormalAttackBehavior)

        AddBehavior(pFrame)
    else:
        pNormalAttackBehavior = NTL_NEW CNtlBehaviorCharNormalAttack
        AddBehavior(pNormalAttackBehavior)

    #////////////////////////////////////////////////////////////////////////
    # Skill Effects related Behavior
    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        pEffectData = API_GetTableContainer().GetSystemEffectTable().FindData(pSkillTblData.skill_Effect[i])
        if not pEffectData:
            continue

        if pEffectData.effectCode == ACTIVE_WARP_BACK_ATTACK:
            pSkill = NTL_NEW CNtlBehaviorCharActiveWarpBackAttack()
            pSkill.SetFinalLoc(pSkillStuff.vFinalLoc)
            AddBehavior(pSkill)
            break
        elif pEffectData.effectCode == ACTIVE_WARP_STUN:
            pSkill = NTL_NEW CNtlBehaviorCharActiveWarp()
            pSkill.SetFinalLoc(pSkillStuff.vFinalLoc)
            AddBehavior(pSkill)
            break
        elif pEffectData.effectCode == ACTIVE_THROUGH_ATTACK:
            pSkill = NTL_NEW CNtlBehaviorCharActiveThroughAttack()
            pSkill.SetFinalLoc(pSkillStuff.vFinalLoc)
            AddBehavior(pSkill)
            break
        elif pEffectData.effectCode == ACTIVE_MONSTER_TRANSFORM:
            # Mob Transformation only
            pSkill = NTL_NEW CNtlBehaviorCharTransform()
            pSkill.SetAnimation(pSkillTblData.wAction_Animation_Index, pSkillTblData.wAction_Loop_Animation_Index)
            AddBehavior(pSkill)

            #CNtlSLEventGenerator::SobMobTransform(m_pActor->GetSerialID(), (TBLIDX)Logic_GetSkillSystemEffectValue(pSkillStuff->uiSkillTblId, ACTIVE_MONSTER_TRANSFORM));
            break
        elif pEffectData.effectCode == ACTIVE_SMOKE_MOVE:
            DBO_WARNING_MESSAGE("ACTIVE_SMOKE_MOVE TO DO")
            break
        elif pEffectData.effectCode == ACTIVE_PULL:
            # tw: the arm stretch drags the target and puts it where the server placed it
            pSkill = NTL_NEW CNtlBehaviorCharStretchAttack()
            AddBehavior(pSkill)

            break

    #////////////////////////////////////////////////////////////////////////
    # Range Skill Effect

    if pSkillTblData.byApply_Range == DBO_SKILL_APPLY_RANGE_CIRCLE:
        strEffectName: "str" = None
        vPos = ZeroAxis

        #
        if Logic_IsSkillSystemEffectCode(m_uiSkillTblId, SKILL_ACTIVE_TYPE_DH) or Logic_IsSkillSystemEffectCode(m_uiSkillTblId, SKILL_ACTIVE_TYPE_HOT):
            strEffectName = NTL_VID_DECAL_SKILL_RANGE_HEAL
        else:
            strEffectName = NTL_VID_DECAL_SKILL_RANGE_DMG

        #
        if pSkillTblData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
            vPos = m_pActor.GetPosition()
        elif pSkillTblData.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_TARGET:
            pSobTarget = GetNtlSobManager().GetSobObject(Logic_GetActorTargetSerialId(m_pActor))
            if pSobTarget:
                vPos = pSobTarget.GetPosition()

        # effect
        pEffectRange = GetSceneManager().CreateEntity(PLENTITY_EFFECT, strEffectName.c_str())
        pEffectRange.SetPosition(vPos)
        pEffectRange.SetScale(Logic_GetSkillApplyRange(m_pActor, m_uiSkillTblId))
        AddPLEntity(pEffectRange)

    #////////////////////////////////////////////////////////////////////////
    # Auto attack off check.

    if pSkillTblData.dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_STOP_AUTO_ATTACK:
        if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
            pCharActAgent = CNtlFSMCharActAgent(GetFSMAgent())
            if pCharActAgent.IsFightingMode():
                pCharActAgent.SetFightingMode(False)
                API_GetSLPacketGenerator().SendCharToggleFighting(False, m_pActor.GetServerSyncAvatarType())

    if m_pActor.GetFlags() & SLFLAG_LUA_INTERLOCKING and m_pActor.GetClassID() == SLCLASS_AVATAR:
        LuaExec_SkillActionEnter(m_pActor.GetSerialID(), m_uiSkillTblId)

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    if m_hPetSerialId != INVALID_SERIAL_ID:
        pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPetSerialId) )
        if pActor:
            uiFlags = pActor.GetFlags()
            pActor.SetFlags(uiFlags & ~SLFLAG_UPDATE_PAUSE)

            pActor.EnableVisible(True)

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    if pBeData:
        pSkillStuff = pBeData.GetSkillStuff()
        pAttackData = pBeData.GetAttackData()

        if m_pActor.GetFlags() & SLFLAG_LUA_INTERLOCKING and m_pActor.GetClassID() == SLCLASS_AVATAR:
            LuaExec_SkillActionExit(m_pActor.GetSerialID(), m_uiSkillTblId)

        CNtlSLEventGenerator.TSSkillUse_Skill(m_pActor.GetSerialID(), pSkillStuff, pAttackData)

    # Rp Bonus가 적용되어 있으면 이펙트를 제거한다.
    pProxy = m_pActor.GetSobProxy()
    pProxy.DetachRPBonusEffect()

    # If you leave the skill state, the sub-weapon is unconditionally deactivated.
    CNtlPLEventGenerator.AnimEventSubWeaponDeActive(m_pActor.GetSerialID())

    # Play all remaining events for when canceled or knocked back.
    pProxy.SetSkillCancel()

    #if(m_bAnimCancelPoint && m_bRightFinish == FALSE)
    #{
    #}

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    # It was canceled normally without being canceled.
    if m_listBehavior.size() <= 0:
        m_bRightFinish = True

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActSkillActionState::HandleEvents")

    if pMsg.Id == g_EventTerrainClick or pMsg.Id == g_EventKeyboardMove or pMsg.Id == g_EventKeyboardMoveStop or pMsg.Id == g_EventActionMapSitAndStand or pMsg.Id == g_EventSobAttackSelect:
        if not m_bAnimCancelPoint:
            NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventActionMapSkillUse:
        if not m_bAnimCancelPoint:
            pSkillUse = SNtlEventActionMapSkillUse(pMsg.pData)

            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pSkillStuff = pBeData.GetSkillStuff()

            if pSkillStuff.bySlotIdx != pSkillUse.bySkillSlotIdx:
                NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
    elif pMsg.Id == g_EventSobSummonPetSpawnSync:
        pSobSummonPetSpawnSync = SNtlEventSobSummonPetSpawnSync(pMsg.pData)
        m_hPetSerialId = pSobSummonPetSpawnSync.hPetSerialId

        pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPetSerialId) )
        if pActor:
            uiFlags = pActor.GetFlags()
            pActor.SetFlags(uiFlags | SLFLAG_UPDATE_PAUSE)

            pActor.EnableVisible(False)

        NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
    elif pMsg.Id == g_EventSummon:
        pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hPetSerialId) )
        if pActor:
            uiFlags = pActor.GetFlags()
            pActor.SetFlags(uiFlags & ~SLFLAG_UPDATE_PAUSE)

            pActor.EnableVisible(True)
            pActor.GetSobProxy().SetScale(0.01)

        m_hPetSerialId = INVALID_SERIAL_ID

        NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
    elif pMsg.Id == g_EventAnimStretch:
        pEvent = pMsg.pData
        if pEvent.uiSerialID == m_pActor.GetSerialID():
            # tw: the stretch behavior was added in Enter, it gets the event from the base handler
            SetFlags(GetFlags() | NTL_FSMSF_NOT_STATECHANGE | NTL_FSMSF_NOT_HURT_CAN)

        NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
    elif pMsg.Id == g_EventSobFollowMove:
        pEvent = pMsg.pData
        if pEvent.hSerialId == m_pActor.GetSerialID():
            SetFlags(GetFlags() & ~NTL_FSMSF_NOT_MOVE)
    elif pMsg.Id == g_EventAnimSkillCancel:
        #SetFlags(GetFlags() & ~(NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_INPUT) );

        # Idle 상태와 같은 모든 입력을 받는다.
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)
        m_bAnimCancelPoint = True

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_KEEPING_EFFECT)
        SetStateName(NTL_FSMSN_KEEPING_EFFECT)
        SetFlags(NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP)

        m_uiAnimLoopId = INVALID_ANIMATIONID
        m_uiAnimEndId = INVALID_ANIMATIONID

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillTbl = API_GetTableContainer().GetSkillTable()
    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(pSkillStuff.uiSkillTblId))
    def NTL_ASSERT(pSkillTblData, pSkillTblData):
        m_pActor.GetSobProxy().SetBaseAnimation(pSkillTblData.wAction_Animation_Index, False)
        m_uiAnimLoopId = pSkillTblData.wAction_Loop_Animation_Index
        m_uiAnimEndId = pSkillTblData.wAction_End_Animation_Index
        FSMUtil_BattleAdjustMove(m_pActor)
        } else { Finish()
        } } void CNtlFSMCharKeepingEffect.Exit( void ) { CNtlFSMCharActStateBase.Exit()
        } void CNtlFSMCharKeepingEffect.Update( RwReal fElapsed ) { } RwUInt32 CNtlFSMCharKeepingEffect.HandleEvents( RWS.CMsg pMsg ) { if(pMsg.Id == g_EventSobStanding) { if(m_uiAnimEndId != INVALID_ANIMATIONID) { m_pActor.GetSobProxy().SetBaseAnimation(m_uiAnimEndId, False)
        } else { Finish()
        } } else if(pMsg.Id == g_EventAnimEnd) { SNtlEventAnimEnd* pData = pMsg.pData
        if (pData.uiBaseAnimKey == m_uiAnimEndId) { Finish()
        } else { if(GetNextStateId() == NTL_FSMSID_INVALID) m_pActor.GetSobProxy().SetBaseAnimation(m_uiAnimLoopId, True)
        } } NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
        } DEFINITION_MEMORY_POOLCNtlFSMCharActSocialActionState.CNtlFSMCharActSocialActionState() { SetStateId(NTL_FSMSID_SOCIAL_ACTION)
        SetStateName(NTL_FSMSN_SOCIAL_ACTION)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_STANDUP)
        } void CNtlFSMCharActSocialActionState.Enter(void) { CNtlFSMCharActStateBase.Enter()
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pSkillStuff = pBeData.GetSkillStuff()
        pActionTbl = API_GetTableContainer().GetActionTable()
        pActionTblData = sACTION_TBLDAT( pActionTbl.FindData(pSkillStuff.uiSkillTblId) )
        pChatCmdTbl = API_GetTableContainer().GetChatCommandTable()
        pChatCmdTblData = sCHAT_COMMAND_TBLDAT( pChatCmdTbl.FindData(pActionTblData.chat_Command_Index) )
        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.SetBaseAnimation(pChatCmdTblData.wAction_Animation_Index, False)
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
        if(pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData)) pSobProxy.SetVisibleEquipItem(False, EQUIP_SLOT_TYPE_HAND)
        FSMUtil_BattleAdjustMove(m_pActor)
        } void CNtlFSMCharActSocialActionState.Exit(void) { CNtlSobCharProxy *pSobProxy = m_pActor.GetSobProxy()
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
        if(pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData)) pSobProxy.SetVisibleEquipItem(True, EQUIP_SLOT_TYPE_HAND)
        CNtlFSMCharActStateBase.Exit()
        } void CNtlFSMCharActSocialActionState.Update(RwReal fElapsed) { } RwUInt32 CNtlFSMCharActSocialActionState.HandleEvents(RWS.CMsg pMsg) { NTL_FUNCTION("CNtlFSMCharActSocialActionState::HandleEvents")
        /*if(pMsg.Id == g_EventTerrainClick or pMsg.Id == g_EventKeyboardMove or pMsg.Id == g_EventActionMapSitAndStand) { NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)
        } else*/ if(pMsg.Id == g_EventAnimEnd) { Finish()
        } NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
        } DEFINITION_MEMORY_POOLCNtlFSMCharActHTBFollowState.CNtlFSMCharActHTBFollowState() { SetStateId(NTL_FSMSID_HTB_FOLLOW)
        SetStateName(NTL_FSMSN_HTB_FOLLOW)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)
    if Logic_InFollowRange(m_pActor, pTargetActor, pCtrlStuff.fFollowRange):
        return

    # fly move인지 ground move인지를 판단한다.
    if pMoveStuff.byForm == NTL_MOVEFORM_GROUND:
        pBehavior = NTL_NEW CNtlBehaviorCharGroundMove
        AddBehavior(pBehavior)
    else:
        pass  # TODO(snake): port the rest of this

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()


def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActHTBFollowState::HandleEvents")

    if pMsg.Id == g_EventActionMapHTBUse:
        pHTBUse = pMsg.pData

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pSkillStuff = pBeData.GetSkillStuff()

        if pSkillStuff.bySlotIdx == pHTBUse.bySkillSlotIdx:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
        else:
            Logic_SkillUseVisualEffect(m_pActor, pHTBUse.hSkillSerialId)
            FSMEvent_CharActActionMapHTBUse(m_pActor, pHTBUse)
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_HTB_READY)
        SetStateName(NTL_FSMSN_HTB_READY)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    #
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)
    if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
        pSobProxy.SetBaseAnimation(BTL_STAFF_FP_LOOP)
    else:
        pSobProxy.SetBaseAnimation(BTL_DEF_FP_LOOP)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()


def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActHTBReadyState::HandleEvents")

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_HTB)
        SetStateName(NTL_FSMSN_HTB)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP)

        m_bSimulationMode = False
        m_byHTPStepState = EHTB_PROGRESS
        m_byHTBNextStep = 0
        m_byFirstActiveStep = 0
        m_bHTBSuccess = True
        m_uiSkillTblId = INVALID_TBLIDX
        m_bOrgAnimLOD = False
        m_byHTBSetType = HTB_SKILL_NONE

        m_pHTBElapController = None
        m_pSandbagElapController = None

def EnableSimulation(self, bEnable) -> None:
    HTB_SIMULATION_WEIGHT_ELAPSED_VALUE = 10.0

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()

    if bEnable:
        # actor의 elasped time 설정한다.
        m_pActor.EnableVisible(False)
        m_pHTBElapController = GetNtlSobElapsedControlManager().CreateController(m_pActor, 100.0, HTB_SIMULATION_WEIGHT_ELAPSED_VALUE)

        # target actor의 elasped time 설정한다.
        pSobObj = GetNtlSobManager().GetSobObject(pHTBStuff.hTargetSerialId)
        if pSobObj:
            pSobObj.EnableVisible(False)
            m_pSandbagElapController = GetNtlSobElapsedControlManager().CreateController(pSobObj, 100.0, HTB_SIMULATION_WEIGHT_ELAPSED_VALUE)
    else:
        # actor의 elasped time 설정한다.
        m_pActor.EnableVisible(True)
        if m_pHTBElapController:
            GetNtlSobElapsedControlManager().DeleteController(m_pHTBElapController)
            m_pHTBElapController = None

        # target actor의 elasped time 설정한다.
        pSobObj = GetNtlSobManager().GetSobObject(pHTBStuff.hTargetSerialId)
        if pSobObj:
            pSobObj.EnableVisible(True)
            if m_pSandbagElapController:
                GetNtlSobElapsedControlManager().DeleteController(m_pSandbagElapController)
                m_pSandbagElapController = None

    m_bSimulationMode = bEnable

def GetFirstSkillRange(self) -> "RwReal":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()
    pHTBSetTbl = API_GetTableContainer().GetHTBSetTable()
    pHTBSetTblData = sHTB_SET_TBLDAT( pHTBSetTbl.FindData(pHTBStuff.uiSkillTblId) )

    for i in range(0, pHTBSetTblData.bySetCount):
        m_uiSkillTblId = pHTBSetTblData.aHTBAction[i].skillTblidx
        if m_uiSkillTblId != INVALID_TBLIDX:
            pSkillTbl = API_GetTableContainer().GetSkillTable()
            pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(m_uiSkillTblId) )
            pResult = pHTBStuff.FindResult(i)

            byAttackResult = pResult.sSkillResult.byAttackResult
            if byAttackResult == BATTLE_ATTACK_RESULT_DODGE or byAttackResult == BATTLE_ATTACK_RESULT_RESISTED or byAttackResult == BATTLE_ATTACK_RESULT_BLOCK or byAttackResult == BATTLE_ATTACK_RESULT_SLIDING:
                m_bHTBSuccess = False

            return Logic_GetSkillUseRange(pSkillTblData)

    return 2

def NextStepProc(self) -> None:
    # 다음 HTB step을 진행한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()

    # lua 연동한다.
    if m_bHTBSuccess:
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            if m_byHTBNextStep > 0:
                LuaExec_HTBSkillStepExit(m_pActor.GetSerialID(), pHTBStuff.uiSkillTblId, m_uiSkillTblId, m_byHTBNextStep-1)

    # HTB simulation off 시킨다.
    if m_bSimulationMode and m_byHTBNextStep >= pHTBStuff.byCurrStep:
        EnableSimulation(False)

    pTargetActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pHTBStuff.hTargetSerialId) )
    if pTargetActor == None:
        m_byHTPStepState = EHTB_FINISH
        return

    # 현재 플레이 가능한 HTB step을 구한다.
    if m_byHTBNextStep >= pHTBStuff.byStepCount:
        m_byHTPStepState = EHTB_FINISH
        return

    # 서버로 HTB 진행 상황을 보낸다.
    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
        vPos = m_pActor.GetPosition()
        vDir = m_pActor.GetDirection()

        API_GetSLPacketGenerator().SendCharHTBForward(vPos, vDir)

    # skill을 사용하는 set 이면.
    pHTBSetTbl = API_GetTableContainer().GetHTBSetTable()
    pHTBSetTblData = sHTB_SET_TBLDAT( pHTBSetTbl.FindData(pHTBStuff.uiSkillTblId) )

    if m_byHTBNextStep >= NTL_HTB_MAX_SKILL_COUNT_IN_SET:
        return
    byType = pHTBSetTblData.aHTBAction[m_byHTBNextStep].bySkillType
    uiSkillTblIdx = pHTBSetTblData.aHTBAction[m_byHTBNextStep].skillTblidx

    if uiSkillTblIdx != INVALID_TBLIDX:
        pAttData = pBeData.GetAttackData()
        pAttData.Reset()
        pAttData.SetAttackStuffCount(1)
        pAttStuff = pAttData.GetAttackStuff(0)
        pResult = pHTBStuff.FindResult(m_byHTBNextStep)
        pActRes = &pResult.sSkillResult
        pActPush = &pActRes.vShift

        vPushDir: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vPushDir, pActPush.x, pActPush.y, pActPush.z)
        RwV3dNormalize(vPushDir, vPushDir)

        vFinalLoc: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vFinalLoc, pActRes.vFinalSubjectLoc.x, pActRes.vFinalSubjectLoc.y, pActRes.vFinalSubjectLoc.z)

        sDamageStuff: "SAttackDamageStuff" = None

        if pActRes.effectResult[0].eResultType == DBO_SYSTEM_EFFECT_RESULT_TYPE_GENERAL:
            sDamageStuff.iDamage = ((pActRes.effectResult[0]).fResultValue) + ((pActRes.effectResult[1]).fResultValue)
            sDamageStuff.iAbsorbedDamage = 0
            sDamageStuff.iReflectedDamage = 0
        else:
            sDamageStuff.iDamage = ((pActRes.effectResult[0]).DD_DOT_fDamage) + ((pActRes.effectResult[1]).DD_DOT_fDamage)
            sDamageStuff.iAbsorbedDamage = ((pActRes.effectResult[0]).DD_DOT_fAbsorbedDamage) + ((pActRes.effectResult[1]).DD_DOT_fAbsorbedDamage)
            sDamageStuff.iReflectedDamage = ((pActRes.effectResult[0]).DD_DOT_fReflectedDamage) + ((pActRes.effectResult[1]).DD_DOT_fReflectedDamage)

        FillAttackStuff(pAttStuff, m_pActor.GetSerialID(), pHTBStuff.hTargetSerialId, pActRes.byAttackResult, False, 0, pActRes.byBlockedAction, sDamageStuff, vPushDir, NTL_ATTACK_LOGIC_SKILL, False, uiSkillTblIdx, INVALID_SYNCEVENT_ID, vFinalLoc)

        pNormalAttackBehavior = NTL_NEW CNtlBehaviorCharNormalAttack
        AddBehavior(pNormalAttackBehavior)
    else:
        if byType == HTB_SKILL_DASH:
            pMoveStuff = pBeData.GetMoveStuff()
            pMoveStuff.Reset()

            pMoveStuff.byType = NTL_MOVETARGET_DASH_ACTOR
            pMoveStuff.byForm = NTL_MOVEFORM_FLY
            pMoveStuff.byFormFlag = NTL_MOVE_FLAG_FLY_DASH

            pMoveStuff.hFollowSerialId = pHTBStuff.hTargetSerialId
            pMoveStuff.fFollowRange = GetFirstSkillRange()

            pGroundMove = NTL_NEW CNtlBehaviorCharGroundMove
            AddBehavior(pGroundMove)
        elif byType == HTB_SKILL_HOMING_UP:
            pHomingUp = NTL_NEW CNtlBehaviorCharHomingUp
            AddBehavior(pHomingUp)

            m_byHTBSetType = HTB_SKILL_HOMING_UP
        elif byType == HTB_SKILL_HOMING_DOWN or byType == HTB_SKILL_JUMPING_DOWN:
            pHomingDown = NTL_NEW CNtlBehaviorCharHomingDown
            AddBehavior(pHomingDown)

            m_byHTBSetType = HTB_SKILL_HOMING_DOWN
        elif byType == HTB_SKILL_JUMPING_UP:
            pJumpingUp = NTL_NEW CNtlBehaviorCharJumpingUp
            AddBehavior(pJumpingUp)

            m_byHTBSetType = HTB_SKILL_JUMPING_UP
        else:
            NTL_ASSERTFAIL("CNtlFSMCharActHTBState::NextStepProc => not invalid htp skill type" << " HTB id : " << pHTBStuff.uiSkillTblId << " HTB current step : " << m_byHTBNextStep)

    # HTB camera lua script 호출.
    if m_bHTBSuccess:
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            if m_byHTBNextStep == m_byFirstActiveStep:
                GetNtlGameCameraManager().FinishLock()
                LuaExec_HTBCameraStart(pHTBStuff.hAttackSerialId, pHTBStuff.hTargetSerialId, pHTBSetTblData.tblidx)

            LuaExec_HTBSkillStepEnter(m_pActor.GetSerialID(), pHTBStuff.uiSkillTblId, uiSkillTblIdx, m_byHTBNextStep)

    m_byHTBNextStep += 1

def StepCancelProc(self) -> "RwBool":
    if m_byHTBSetType == HTB_SKILL_JUMPING_UP or m_byHTBSetType == HTB_SKILL_HOMING_UP:
        pHomingDown = NTL_NEW CNtlBehaviorCharHomingDown
        AddBehavior(pHomingDown)

        m_byHTPStepState = EHTB_CANCEL
        m_byHTBSetType = HTB_SKILL_HOMING_DOWN

        return True

    return False

def FindFirstActiveStep(self) -> "RwUInt8":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()
    pHTBSetTbl = API_GetTableContainer().GetHTBSetTable()
    pHTBSetTblData = sHTB_SET_TBLDAT( pHTBSetTbl.FindData(pHTBStuff.uiSkillTblId) )

    for i in range(0, pHTBSetTblData.bySetCount):
        uiSkillTblIdx = pHTBSetTblData.aHTBAction[i].skillTblidx
        if uiSkillTblIdx != INVALID_TBLIDX:
            return i

    return 0


def IsFinishHTBStep(self) -> "RwBool":
    return m_byHTPStepState == EHTB_FINISH ? True : False

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # 좌표 setting
    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
    vPos.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vPos)

    # simulation step으로 진행해야 하는지 판단한다.
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHTBStuff = pBeData.GetHTBStuff()
    if pHTBStuff.byCurrStep > 0:
        EnableSimulation(True)

    # 처음으로 active skill이 나오는 step
    m_byFirstActiveStep = FindFirstActiveStep()
    # next step procedure
    NextStepProc()

    # RP Stock Image 띄우기.
    Logic_ShowHTBRPSelectGui(m_pActor, pHTBStuff.hTargetSerialId)

    # tw: the htb animation is updated every frame, even off screen
    pPLCharacter = CNtlPLCharacter(m_pActor.GetSobProxy().GetPLMainEntity())
    if pPLCharacter:
        m_bOrgAnimLOD = pPLCharacter.GetAnimLOD()
        pPLCharacter.SetAnimLOD(False)

def Exit(self) -> None:
    # tw turns the anim lod on here for a character of another client, it is put back as it was
    pPLCharacter = CNtlPLCharacter(m_pActor.GetSobProxy().GetPLMainEntity())
    if pPLCharacter:
        pPLCharacter.SetAnimLOD(m_bOrgAnimLOD)

    CNtlCameraShakeController.ResetShakeFactor()

    # sub weapon이 장착되어 있으면, 장착 해제...
    CNtlPLEventGenerator.AnimEventSubWeaponDeActive(m_pActor.GetSerialID())

    # HTB camera delete
    GetNtlGameCameraManager().FinishUnLock()
    CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_DT)

    # HTB simulation off
    EnableSimulation(False)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    if pBeData:
        pHTBStuff = pBeData.GetHTBStuff()
        CNtlSLEventGenerator.TSSkillUse_HTB(m_pActor.GetSerialID(), pHTBStuff.hTargetSerialId, pHTBStuff.uiSkillTblId)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    if IsFinish():
        if m_byHTPStepState == EHTB_PROGRESS:
            NextStepProc()

            if IsFinishHTBStep():
                if StepCancelProc():
                    ResetFinish()
                else:
                    if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
                        vPos = m_pActor.GetPosition()
                        vDir = m_pActor.GetDirection()
                        API_GetSLPacketGenerator().SendCharHTBForward(vPos, vDir)

                    # HTB가 끝나고도 타겟이 살아있으면 자동 공격한다.
                    if m_pActor.GetClassID() == SLCLASS_AVATAR:
                        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                        pHTBStuff = pBeData.GetHTBStuff()
                        pActor = GetNtlSobManager().GetSobObject(pHTBStuff.hTargetSerialId)
                        if pActor and not pActor.IsDie() and not Logic_isEnemyTargetOcclusion(pActor.GetSerialID()):
                            CNtlSLEventGenerator.SobAttackSelect(pHTBStuff.hTargetSerialId)

                    Finish()
            else:
                # next step이 존재한다면. htb 상태를 finish 하지 않는다.
                ResetFinish()
        elif m_byHTPStepState == EHTB_CANCEL:
            if m_pActor.GetFlags() & SLFLAG_SERVER_SENDER:
                vPos = m_pActor.GetPosition()
                vDir = m_pActor.GetDirection()
                API_GetSLPacketGenerator().SendCharHTBForward(vPos, vDir)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActHTBState::HandleEvents")

    if pMsg.Id == g_EventWeightTime:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pHTBStuff = pBeData.GetHTBStuff()

        pSobTarObj = GetNtlSobManager().GetSobObject(pHTBStuff.hTargetSerialId)
        if pSobTarObj:
            pSobWeightTime = SNtlEventWeightTime(pMsg.pData)
            pWeightTimeData = SEventWeightTime(pSobWeightTime.pData)
            GetNtlSobElapsedControlManager().CreateController(pSobTarObj, pWeightTimeData.fLifeTime, pWeightTimeData.fWeightValue)

    elif pMsg.Id == g_EventSobTargetSelect:
        if not IsFinish():
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobAttackSelect:
        if not IsFinish():  # An automatic attack should be possible at the end.
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_HTB_SANDBAG)
        SetStateName(NTL_FSMSN_HTB_SANDBAG)
        SetFlags(NTL_FSMSF_NOT_MOVE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_CAHNGE_HEADING | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_bFinishSandbag = False
        m_bySetType = NTL_ATTACK_NORMAL
        m_bSobFaint = False

def DetermineBehavior(self, pMsg) -> None:
    iBehaviorCount = GetBehaviorCount()
    NTL_ASSERT(iBehaviorCount <= 1, "CNtlFSMCharActHTBSandbagState::DeterBehavior => behavior count is over 1")

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()

    byAttBehavior = pHitStuff.uiAttr.bitBehavior
    byAttResult = pHitStuff.uiAttr.bitResult

    if byAttBehavior == NTL_ATTACK_NORMAL or byAttBehavior == NTL_ATTACK_PUSH:
        if byAttResult == NTL_ATTACK_RESULT_BLOCK or byAttResult == NTL_ATTACK_RESULT_DODGE:
            return

        pBehaviorBase = GetBehavior(0)
        if pBehaviorBase:
            pBehaviorBase.HandleEvents(pMsg)
        else:
            pBehavior = NTL_NEW CNtlBehaviorCharHurt
            AddBehavior(pBehavior)
    elif byAttBehavior == NTL_ATTACK_KNOCKDOWN:
        BehaviorKnockDownProc()
    elif byAttBehavior == NTL_ATTACK_TOSS_UP:
        BehaviorTossUp()
    elif byAttBehavior == NTL_ATTACK_TOSS_DOWN:
        BehaviorTossDown()

def BehaviorKnockDownProc(self) -> None:
    RemoveAllBehavior()
    pBehavior = NTL_NEW CNtlBehaviorCharKnockDown

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()
    pBehavior.SetKnockDownDir(pHitStuff.vPushDir)

    AddBehavior(pBehavior)

def BehaviorTossUp(self) -> None:
    # 잠시 동안 지형 높이 check와 ground fly flag를 끈다.
    uiFlags = m_pActor.GetFlags()
    uiFlags = (uiFlags | SLFLAG_NOT_WORLD_HEIGHT_CHECK) & ~SLFLAG_CAN_GROUND_FLY
    m_pActor.SetFlags( uiFlags)

    RemoveAllBehavior()
    pBehavior = NTL_NEW CNtlBehaviorCharHurtTossUp
    AddBehavior(pBehavior)

    m_bySetType = NTL_ATTACK_TOSS_UP

def BehaviorTossDown(self) -> None:
    # 잠시 동안 지형 높이 check와 ground fly flag를 끈다.
    uiFlags = m_pActor.GetFlags()
    m_pActor.SetFlags( uiFlags & ~SLFLAG_NOT_WORLD_HEIGHT_CHECK)

    RemoveAllBehavior()
    pBehavior = NTL_NEW CNtlBehaviorCharHurtTossDown
    AddBehavior(pBehavior)

def BehaviorHomingDown(self) -> None:
    uiFlags = m_pActor.GetFlags()
    m_pActor.SetFlags( uiFlags & ~SLFLAG_NOT_WORLD_HEIGHT_CHECK)

    RemoveAllBehavior()

    pHomingDown = NTL_NEW CNtlBehaviorCharHomingDown
    AddBehavior(pHomingDown)

def Enter(self) -> None:
    # 좌표 setting
    vPos = m_pActor.GetPosition()

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
    vPos.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vPos)

    # RP Stock Image 띄우기.
    Logic_ShowSandBagRPSelectGUI(m_pActor)

    CNtlFSMCharActStateBase.Enter()

def Exit(self) -> None:
    uiFlags = m_pActor.GetFlags()
    m_pActor.SetFlags( uiFlags & ~SLFLAG_NOT_WORLD_HEIGHT_CHECK)

    # ground fly 객체이면 다시 ground fly flag를 켠다.
    if Logic_IsGroundFlyActor(m_pActor):
        m_pActor.SetFlags(m_pActor.GetFlags() | SLFLAG_CAN_GROUND_FLY)

    if m_bSobFaint:  # 몹이 이미 죽어 있는 경우
        # If you just jump to Faint, you will be able to play the Faint animation again after the knockdown, so it will not be processed with alpha. (Because he was dead anyway)
        m_pActor.GetSobProxy().AddVisualSystemEffectAlphaBlend(1.0, 0.0, 1.0, 0.0, True)
        SetNextStateId(NTL_FSMSID_FAINTING)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

    ResetFinish()

    if m_bFinishSandbag and GetBehaviorCount() == 0:
        Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActHTBSandbagState::HandleEvents")

    if pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        FSMEvent_CharActHit(m_pActor, pHit)

        LuaExec_Hurt(pHit.sHitStuff.hAttackerSerialId, pHit.sHitStuff.hDefenderSerialId, pHit.sHitStuff)

        DetermineBehavior(pMsg)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventSobStanding:
        if m_bySetType == NTL_ATTACK_TOSS_UP:
            BehaviorHomingDown()

        m_bFinishSandbag = True
        CNtlFSMCharActStateBase.HandleEvents(pMsg)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventSobTargetSelect:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    elif pMsg.Id == g_EventSobAttackSelect:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobFainting:
        # HTB 맞는중에 Faint가 들어오면 애니메이션이 멈추고 죽는 문제가 있다.
        # 그래서 HTB 중에서는 Faint 상태로 전이하지 않고 Exit에서 처리한다.
        m_bSobFaint = True
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_ITEM_READY)
        SetStateName(NTL_FSMSN_ITEM_READY)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_ATTACK_CLICK)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiIdleAnim = Logic_GetIdleAnimationID(m_pActor)
    pSobProxy.SetBaseAnimation(uiIdleAnim)

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.
    #	CNtlFSMCharActStateBase::Update(fElapsed);

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobItemCancel:
        Finish()
        return NTL_FSM_EVENTRES_CHANGE_STATE
    elif pMsg.Id == g_EventSobItemUseAction:
        Finish()
        return NTL_FSM_EVENTRES_CHANGE_STATE
    elif pMsg.Id == g_EventSobItemUseResFailed:
        Finish()
        return NTL_FSM_EVENTRES_CHANGE_STATE

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_ITEM_CASTING)
        SetStateName(NTL_FSMSN_ITEM_CASTING)
        SetFlags(NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_RUNJUMP | NTL_FSMSF_SKIP_STANDUP | NTL_FSMSF_SKIP_ATTACK_CLICK | NTL_FSMSF_NOT_HURT_STATE)

        m_pPLEntity = None
        m_tblUseItemTableIndex = INVALID_TBLIDX

def Enter(self) -> None:
    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pSkillStuff = pBeData.GetSkillStuff()

    pItemTable = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTable.FindData(pSkillStuff.uiSkillTblId) )
    NTL_ASSERT(pItemTblData, "CNtlFSMCharActItemCastingState::Enter => item table data not found" << "(" << pSkillStuff.uiSkillTblId << ")")
    if not pItemTblData:
        return

    m_tblUseItemTableIndex = pItemTblData.Use_Item_Tblidx
    pUseItemTbl = API_GetTableContainer().GetUseItemTable()
    pUseItemTblData = sUSE_ITEM_TBLDAT( pUseItemTbl.FindData(m_tblUseItemTableIndex) )
    NTL_ASSERT(pUseItemTblData, "CNtlFSMCharActItemCastingState::Enter => use item table data not found" << "(" << pItemTblData.Use_Item_Tblidx << ")")
    if not pUseItemTblData:
        return

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        # casting gui를 위한 event를 보낸다.
        if strlen(pUseItemTblData.szCasting_Effect) > 0:
            vOffset: "RwV3d" = None
            fHeight = pUseItemTblData.byCastingEffectPosition/(RwReal)100
            CNtlMath.MathRwV3dAssign(vOffset, 0.0, fHeight, 0.0)
            m_pPLEntity = m_pActor.GetSobProxy().CreatePLChildEffect(pUseItemTblData.szCasting_Effect, vOffset)

        CNtlSLEventGenerator.SobCastingDirect( m_pActor, False, True )

    # 애니메이션

    m_pActor.GetSobProxy().SetBaseAnimation(pUseItemTblData.wCasting_Animation_Start, False)

    CNtlFSMCharActStateBase.Enter()

    # tw: slide a character moved by another client to the position of its server state
    FSMUtil_BattleAdjustMove(m_pActor)

def Exit(self) -> None:
    if m_pPLEntity:
        m_pActor.GetSobProxy().DeletePLChildEffect(m_pPLEntity)
        m_pPLEntity = None

    # casting gui를 위한 event를 보낸다.
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        CNtlSLEventGenerator.SobCastingDirect( m_pActor, False, False )

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
        pSkillStuff = pBeData.GetSkillStuff()
        pSkillStuff.fCurrCastingTime += fElapsed
        if pSkillStuff.fCurrCastingTime >= pSkillStuff.fMaxCastingTime:
            pSkillStuff.fCurrCastingTime = pSkillStuff.fMaxCastingTime

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActItemCastingState::HandleEvents")

    if pMsg.Id == g_EventSobItemUseAction:
        if m_pActor and m_pActor.GetSobProxy():
            pUseItemTblData = API_GetTableContainer().GetUseItemTable().FindData(m_tblUseItemTableIndex)
            if pUseItemTblData and pUseItemTblData.wAction_Animation_Index != INVALID_ANIMATIONID:
                m_pActor.GetSobProxy().SetBaseAnimation(pUseItemTblData.wAction_Animation_Index, False)
                NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

        Finish()
        return NTL_FSM_EVENTRES_CHANGE_STATE
    elif pMsg.Id == g_EventAnimEnd:
        if m_pActor and m_pActor.GetSobProxy():
            pUseItemTblData = API_GetTableContainer().GetUseItemTable().FindData(m_tblUseItemTableIndex)
            if pUseItemTblData:
                pEventAnimEnd = pMsg.pData
                if pEventAnimEnd.uiBaseAnimKey == pUseItemTblData.wCasting_Animation_Start:
                    m_pActor.GetSobProxy().SetBaseAnimation(pUseItemTblData.wCasting_Animation_Loop)
                elif pEventAnimEnd.uiBaseAnimKey == pUseItemTblData.wAction_Animation_Index:
                    Finish()
                    return NTL_FSM_EVENTRES_CHANGE_STATE

    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_FAINTING)
        SetStateName(NTL_FSMSN_FAINTING)
        SetFlags(NTL_FSMSF_NOT_ALL & ~NTL_FSMSF_NOT_GROUNDMOVE)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # 죽을 때 animation sync를 동기시킨다.
    GetNtlSobManager().GetAnimSyncManager().RemoveAnimSyncTarget(m_pActor.GetSerialID())
    Logic_SetLp(m_pActor, 0)

    # animation setting
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pSobProxy.SetBaseAnimation(FAINTING, False)

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

    if m_pActor and SLCLASS_MONSTER == m_pActor.GetClassID():  #/ woosungs_test 20090804
        CNtlSLEventGenerator.MobDie(m_pActor.GetLastAttackerID())

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this
    # 여기에서는 behavior가 없기 때문에 굳이 state를 업데이트 할 필요가 없다.


def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActDieState::HandleEvents")

    if pMsg.Id == g_EventAnimEnd:
        Finish()
        SetNextStateId(NTL_FSMSID_DIE)
    elif pMsg.Id == g_EventSobSkillCancel or pMsg.Id == g_EventSobItemCancel:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_DIE)
        SetStateName(NTL_FSMSN_DIE)
        SetFlags(NTL_FSMSF_NOT_ALL)

        m_bDirectDie = False
        m_byDieState = DIE_FADEOUT

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # 죽을 때 animation sync를 동기시킨다.
    GetNtlSobManager().GetAnimSyncManager().RemoveAnimSyncTarget(m_pActor.GetSerialID())
    Logic_SetLp(m_pActor, 0)

    # character picking을 할 수 없게 한다.
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )

    # ground fly actor이면?
    # ground fly 기능(SLFLAG_CAN_GROUND_FLY)을 빼준다.
    if Logic_IsGroundFlyActor(m_pActor):
        uiFlags = m_pActor.GetFlags()
        uiFlags = uiFlags & ~SLFLAG_CAN_GROUND_FLY
        m_pActor.SetFlags(uiFlags)

    # 부활 가능한 캐릭터라면?
    if m_pActor.GetFlags() & SLFLAG_CAN_REVIVAL:
        m_byDieState = DIE_END

        # 공중에서 점프중에 죽는 경우도 있기 때문에, 위치는 지면으로 이동시킨다. (어색하면 나중에 변경한다)
        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
        vPos.y = sHStuff.fFinialHeight
        m_pActor.SetPosition(vPos)
    else:
        pPLCharacter.SetPicking(False)

        # 파티 공유 타겟에 포함되어 있으면 제거한다.
        nSlot = Logic_isPartyShareTarget(m_pActor.GetSerialID())
        if nSlot > -1:
            CNtlSLEventGenerator.ShareTargetRelease(m_pActor.GetSerialID())


    # animation 실행.
    if m_bDirectDie:
        pPLCharacter.SetBlend(BLEND_TWEEN, 0.0)

        pSobProxy.SetBaseAnimation(FAINTING, False, 1.0)

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Update(self, fElapsed) -> None:
    if m_byDieState == DIE_FADEOUT:
        UpdateFadeOut(fElapsed)

def UpdateFadeOut(self, fElapsed) -> None:
    DIE_FADEOUT_START_TIME = 2.0
    DIE_FADEOUT_TIME = 3.0

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    pCtrlStuff.fTime += fElapsed
    if pCtrlStuff.fTime >= DIE_FADEOUT_START_TIME:
        pSobCharProxy = CNtlSobCharProxy( m_pActor.GetSobProxy() )
        fDeltaTime = pCtrlStuff.fTime - DIE_FADEOUT_START_TIME
        byAlpha = 255 - ( 255.0/DIE_FADEOUT_TIME * fDeltaTime )
        fInkThickness = DEFAULT_INK_THICKNESS - ( DEFAULT_INK_THICKNESS/DIE_FADEOUT_TIME * fDeltaTime )
        if fInkThickness <= 0.0:
            fInkThickness = 0.0

        pSobCharProxy.SetAlpha(byAlpha)
        pSobCharProxy.SetInkThickness(fInkThickness)

    if pCtrlStuff.fTime >= DIE_FADEOUT_START_TIME + DIE_FADEOUT_TIME:
        pSobCharProxy = CNtlSobCharProxy( m_pActor.GetSobProxy() )

        pSobCharProxy.SetAlpha(1)
        pSobCharProxy.SetInkThickness(0.0)

        # 자신의 pet인 경우.
        if (m_pActor.GetFlags() & SLFLAG_SERVER_SENDER) and (m_pActor.GetClassID() == SLCLASS_PET):
            API_GetSLPacketGenerator().SendPetDismissReq(m_pActor.GetServerSyncAvatarType())

        m_byDieState = DIE_END

def Exit(self) -> None:
    pSobProxy = CNtlSobCharProxy( m_pActor.GetSobProxy() )
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pSobProxy.SetAnimBlendNoneOneTime()

    if m_pActor.GetClassID() != SLCLASS_AVATAR:
        pPLCharacter.SetPicking(True)

    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActDieState::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        m_bDirectDie = True
        m_byDieState = DIE_END
        NTL_RETURN( NTL_FSM_EVENTRES_PASS )
    elif pMsg.Id == g_EventSobSkillCancel or pMsg.Id == g_EventSobItemCancel:
        NTL_RETURN( NTL_FSM_EVENTRES_BLOCK )

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_TELEPORT)
        SetStateName(NTL_FSMSN_TELEPORT)
        SetFlags(NTL_FSMSF_NOT_ALL)

def Enter(self) -> None:
    m_pVisualSystemEffect = m_pActor.GetSobProxy().AddVisualSystemEffectAlphaBlend( 0., 10000., True )

    GetFSMAgent().RemoveAllEvents()

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        if TELEPORT_TYPE_NPC_PORTAL == pCtrlStuff.uExtra.sTeleport.byTeleportType:
            CNtlSLEventGenerator.TSTeleport()

    CNtlFSMCharActStateBase.Enter()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    if m_pVisualSystemEffect:
        m_pActor.GetSobProxy().RemoveVisualSystemEffectAlpha( m_pVisualSystemEffect )
        m_pVisualSystemEffect = None

    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActTeleportState::HandleEvents")

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

def IsActorActiveState(self) -> "RwBool":
    return False

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_PRIVATESHOP)
        SetStateName(NTL_FSMSN_PRIVATESHOP)
        SetFlags(NTL_FSMSF_NOT_ALL & ~NTL_FSMSF_NOT_HURT_CAN)

        m_bDirectShop = False
        pSystemEffect = None

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

    # animation 실행.
    if m_bDirectShop:
        pPLCharacter.SetBlend(BLEND_TWEEN, 0.0)

        if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            pSobProxy.SetBaseAnimation(NML_STAFF_SIT_IDLE, True)
        else:
            pSobProxy.SetBaseAnimation(SIT_IDLE, True)
    else:
        if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            pSobProxy.SetBaseAnimation(NML_STAFF_SIT_DOWN, False)
        else:
            pSobProxy.SetBaseAnimation(SIT_DOWN, False)

    uiFlags = m_pActor.GetFlags()
    m_pActor.SetFlags(uiFlags | SLFLAG_TARGET_NEAR_APPROACH)

    pSystemEffect = m_pActor.GetSobProxy().AddVisualSystemEffectAlphaBlend(0.0, 0.0, True)

def Exit(self) -> None:
    if pSystemEffect:
        m_pActor.GetSobProxy().RemoveVisualSystemEffectAlpha(pSystemEffect)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    if pBeData:
        pCtrlStuff = pBeData.GetCtrlStuff()

        CNtlSLEventGenerator.PrivateShopNameTag(m_pActor.GetSerialID(), pCtrlStuff.uExtra.sPrivateShop.bShopOwnerEmpty, PRIVATESHOP_STATE_NONE, pCtrlStuff.uExtra.sPrivateShop.wchShopName)

    uiFlags = m_pActor.GetFlags()
    m_pActor.SetFlags(uiFlags & (~SLFLAG_TARGET_NEAR_APPROACH) )

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActPrivateShopState::HandleEvents")

    if pMsg.Id == g_EventSobCreate:
        m_bDirectShop = True
        NTL_RETURN( NTL_FSM_EVENTRES_PASS )
    elif pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        if pAnimEnd.uiBaseAnimKey == NML_STAFF_SIT_DOWN or pAnimEnd.uiBaseAnimKey == SIT_DOWN:
            pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
            pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

            if pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
                pSobProxy.SetBaseAnimation(NML_STAFF_SIT_IDLE, True)
            else:
                pSobProxy.SetBaseAnimation(SIT_IDLE, True)
        else:
            Finish()
    elif pMsg.Id == g_EventPrivateShopState:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        byOldShopState = pCtrlStuff.uExtra.sPrivateShop.byShopState

        pPrivateShopState = SNtlEventPrivateShopState( pMsg.pData )
        FSMEvent_CharActPrivateShopState(m_pActor, pPrivateShopState)

        pPrivateShopStuff = &pCtrlStuff.uExtra.sPrivateShop

        if byOldShopState != pPrivateShopStuff.byShopState:
            CNtlSLEventGenerator.PrivateShopNameTag(m_pActor.GetSerialID(), pPrivateShopStuff.bShopOwnerEmpty, pPrivateShopStuff.byShopState, pPrivateShopStuff.wchShopName)

        NTL_RETURN( NTL_FSM_EVENTRES_PASS )
    elif pMsg.Id == g_EventSobStanding:
        Finish()

        NTL_RETURN( NTL_FSM_EVENTRES_PASS )

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_DIRECTION)
        SetStateName(NTL_FSMSN_DIRECTION)
        SetFlags(NTL_FSMSF_NOT_ALL)

        m_bTimeLoop = False
        m_fLoopTime = 0.0
        m_fCurrTime = 0.0
        m_byState = FSMDS_NORMAL_UPDATE
        m_byFuncFlag = DIRECTION_FUNC_FLAG_TIMEOUT
        m_pSpawnAlpha = None

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_bTimeLoop = pCtrlStuff.uExtra.sDirection.bTimeLoop
    m_fLoopTime = pCtrlStuff.uExtra.sDirection.fLoopTime

    # Turn animation interpolation unconditionally when playing animation play(fluorspar)
    # Ask anyone who thinks otherwise.
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    pSobProxy.SetAnimBlendNoneOneTime()

    if pCtrlStuff.uExtra.sDirection.bAnimUse:
        if m_bTimeLoop:
            pSobProxy.SetBaseAnimation(pCtrlStuff.uExtra.sDirection.uiAnimId, True)
        else:
            pSobProxy.SetBaseAnimation(pCtrlStuff.uExtra.sDirection.uiAnimId, False)
    else:
        pDirectLinkTbl = API_GetTableContainer().GetDirectionLinkTable()
        pDirectLinkTblData = sDIRECTION_LINK_TBLDAT( pDirectLinkTbl.FindData(pCtrlStuff.uExtra.sDirection.uiTblId) )

        if pDirectLinkTblData and pDirectLinkTblData.dwAnimationID != INVALID_DWORD:
            m_byFuncFlag = pDirectLinkTblData.byFuncFlag

            if pDirectLinkTblData.byFuncFlag & DIRECTION_FUNC_FLAG_LOOP:
                pSobProxy.SetBaseAnimation(pDirectLinkTblData.dwAnimationID)
            else:
                pSobProxy.SetBaseAnimation(pDirectLinkTblData.dwAnimationID, False)
        else:
            if pCtrlStuff.uExtra.sDirection.byDirectType == DIRECT_PLAY_VEHICLE:
                m_byFuncFlag = DIRECTION_FUNC_FLAG_KEEPUP
                pSobProxy.SetBaseAnimation(NML_IDLE_LOOP)

def Exit(self) -> None:
    m_pActor.GetSobProxy().SetAnimBlendNoneOneTime()

    CNtlFSMCharActStateBase.Exit()


def NormalUpdate(self, fElapsed) -> None:
    if m_bTimeLoop:
        m_fCurrTime += fElapsed

        if m_fCurrTime >= m_fLoopTime:
            SetNextStateId(NTL_FSMSID_IDLE)
            Finish()

def TMQEnterFailUpdate(self, fElapsed) -> None:
    if m_pSpawnAlpha == None:
        SetNextStateId(NTL_FSMSID_IDLE)
        Finish()
        return

    if not m_pActor.GetSobProxy().IsExitSystemEffect(m_pSpawnAlpha):
        SetNextStateId(NTL_FSMSID_IDLE)
        Finish()

def Update(self, fElapsed) -> None:
    if m_byState == FSMDS_NORMAL_UPDATE:
        NormalUpdate(fElapsed)
    elif m_byState == FSMDS_NORMAL_TMQENTER_FAIL:
        TMQEnterFailUpdate(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActDirectionState::HandleEvents")

    if pMsg.Id == g_EventSobStanding:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        match pCtrlStuff.uExtra.sDirection.byDirectType:
            case DIRECT_PLAY_TQS_START:
                pSobProxy = m_pActor.GetSobProxy()
                m_pSpawnAlpha = pSobProxy.AddVisualSystemEffectAlphaBlend(0.0, 1.0, 0.2, 0.2, False)

                # GM 이면 이펙트를 표시하지 않는다.
                if m_pActor.GetClassID() == SLCLASS_PLAYER:
                    pAgent = m_pActor.GetFSMLayer().GetFSMAgent()
                    if not pAgent.IsTransparent():
                        m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_DESPAWN, None, True)

            break

            case DIRECT_PLAY_TQS_ARRIVE:
                SetNextStateId(NTL_FSMSID_IDLE)
                Finish()
            break

            case DIRECT_PLAY_TQS_LEAVE:
                pSobProxy = m_pActor.GetSobProxy()
                m_pSpawnAlpha = pSobProxy.AddVisualSystemEffectAlphaBlend(0.0, 1.0, 0.2, 0.2, False)

                # GM 이면 이펙트를 표시하지 않는다.
                if m_pActor.GetClassID() == SLCLASS_PLAYER:
                    pAgent = m_pActor.GetFSMLayer().GetFSMAgent()
                    if not pAgent.IsTransparent():
                        m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_DESPAWN, None, True)
            break

            case DIRECT_PLAY_VEHICLE:
                SetNextStateId(NTL_FSMSID_IDLE)
                Finish()
            break

            case _:
                SetNextStateId(NTL_FSMSID_IDLE)
                Finish()
            break

    elif pMsg.Id == g_EventAnimEnd:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pCtrlStuff = pBeData.GetCtrlStuff()

        match pCtrlStuff.uExtra.sDirection.byDirectType:
            case DIRECT_PLAY_TQS_START:
                break

            case DIRECT_PLAY_TQS_ARRIVE:
                SetNextStateId(NTL_FSMSID_IDLE)
                Finish()
            break

            case DIRECT_PLAY_TQS_LEAVE:
                break

            case DIRECT_PLAY_VEHICLE:
                break

            case _:
                if not (m_byFuncFlag & DIRECTION_FUNC_FLAG_KEEPUP):
                    SetNextStateId(NTL_FSMSID_IDLE)
                    Finish()
            break

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_DESPAWN)
        SetStateName(NTL_FSMSN_DESPAWN)
        SetFlags(NTL_FSMSF_NOT_ALL)

        m_pDespawn1Alpha = None

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    pSobProxy = m_pActor.GetSobProxy()

    if Logic_IsDragonBallNPCActor(m_pActor.GetSerialID()):
        m_pDespawn1Alpha = pSobProxy.AddVisualSystemEffectAlphaBlend(1.0, 0.0, 4.5, 4.5, False)
        m_byType = EDESPAWN_DRAGONBALL_NPC
        m_byState = DESPAWN_DRAGONBALL_FADEOUT
    else:
        byTeleportType = pCtrlStuff.uExtra.sTeleport.byTeleportType
        if byTeleportType == TELEPORT_TYPE_DEFAULT or byTeleportType == TELEPORT_TYPE_GAME_IN or byTeleportType == TELEPORT_TYPE_GAME_OUT or byTeleportType == TELEPORT_TYPE_TMQ_WORLD_MOVE:
            m_byType = EDESPAWN_NONE
            m_byState = DESPAWN_NONE_START
        elif byTeleportType == TELEPORT_TYPE_NPC_PORTAL:
            m_byType = EDESPAWN_NPC_PORTAL

            if m_pActor.GetClassID() == SLCLASS_AVATAR:
                m_byState = DESPAWN_NPC_PORTAL_CAMERA_RESET

                pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.uExtra.sTeleport.hTeleportNpc) )
                if pTarActor:
                    pTarActor.GetSobProxy().SetBaseAnimation(SOC_AGREE, False)
            else:
                m_pDespawn1Alpha = pSobProxy.AddVisualSystemEffectAlphaBlend(1.0, 0.0, 0.2, 0.2, False)
                m_byState = DESPAWN_NPC_PORTAL_START

                CreateDespawnEffect(m_pActor)
        else:
            m_pDespawn1Alpha = pSobProxy.AddVisualSystemEffectAlphaBlend(1.0, 0.0, 0.2, 0.2, False)
            m_byType = EDESPAWN_DESPAWN1
            m_byState = DESPAWN1_START

    if m_byType == EDESPAWN_DESPAWN1:
        CreateDespawnEffect(m_pActor)

    CNtlFSMCharActStateBase.Enter()

def Update(self, fElapsed) -> None:
    if m_byType == EDESPAWN_NONE:
        if m_byState == DESPAWN_NONE_START:
            if m_pActor.GetClassID() == SLCLASS_AVATAR:
                API_GetSLPacketGenerator().SendCharTeleportReq()

            m_byState = DESPAWN_NONE_END

        # Finish();
    elif m_byType == EDESPAWN_DESPAWN1:
        UpdateDespawn1(fElapsed)
    elif m_byType == EDESPAWN_DRAGONBALL_NPC:
        UpdateDragonBallNpc(fElapsed)
    elif m_byType == EDESPAWN_NPC_PORTAL:
        UpdateNpcPortal(fElapsed)

def UpdateDespawn1(self, fElapsed) -> None:
    if m_byState == DESPAWN1_END:
        return

    if not m_pActor.GetSobProxy().IsExitSystemEffect(m_pDespawn1Alpha):
        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            API_GetSLPacketGenerator().SendCharTeleportReq()

        m_pDespawn1Alpha = None
        m_byState = DESPAWN1_END

def UpdateDragonBallNpc(self, fElapsed) -> None:
    if m_byState == DESPAWN_DRAGONBALL_FADEOUT:
        UpdateDragonBallNpcFadeOut(fElapsed)

def UpdateDragonBallNpcFadeOut(self, fElapsed) -> None:
    if m_byState == DESPAWN_DRAGONBALL_END:
        return

    if not m_pActor.GetSobProxy().IsExitSystemEffect(m_pDespawn1Alpha):
        OnEffectDragonDespawn()
        m_byState = DESPAWN_DRAGONBALL_END

def UpdateNpcPortal(self, fElapsed) -> None:
    if m_byState == DESPAWN_NPC_PORTAL_END:
        return

    if m_byState == DESPAWN_NPC_PORTAL_CAMERA_RESET:
        #		if(GetNtlGameCameraManager()->FindController(CAMERA_CONTROL_NPC) == NULL)
        if True:  # scoped block (python does not have those, so here is an if)
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.uExtra.sTeleport.hTeleportNpc) )
            if pTarActor:
                if pTarActor.GetSobProxy().IsBaseAnimationEnd():
                    m_pDespawn1Alpha = m_pActor.GetSobProxy().AddVisualSystemEffectAlphaBlend(1.0, 0.0, 0.3, 0.3, False)
                    pTarActor.GetSobProxy().AddVisualSystemEffectAlphaBlend(1.0, 0.0, 0.3, 10.0, False)
                    m_byState = DESPAWN_NPC_PORTAL_START

                    CreateDespawnEffect(m_pActor)
                    CreateDespawnEffect(pTarActor)
    elif m_byState == DESPAWN_NPC_PORTAL_START:
        if not m_pActor.GetSobProxy().IsExitSystemEffect(m_pDespawn1Alpha):
            if m_pActor.GetClassID() == SLCLASS_AVATAR:
                API_GetSLPacketGenerator().SendCharTeleportReq()

            m_pActor.EnableVisible(False)

            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.uExtra.sTeleport.hTeleportNpc) )
            if pTarActor:
                pTarActor.EnableVisible(False)

            m_pDespawn1Alpha = None
            m_byState = DESPAWN_NPC_PORTAL_END

def Exit(self) -> None:
    if m_byType == EDESPAWN_DRAGONBALL_NPC:
        ExitDragonBallNpc()


    CNtlFSMCharActStateBase.Exit()

def ExitDragonBallNpc(self) -> None:
    if m_byState == DESPAWN_DRAGONBALL_END:  # 아직 Alpha 연출이 끝나지 않았는데 Exit가 호출된 경우 이펙트를 보여준다.
        OnEffectDragonDespawn()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActDespawnState::HandleEvents")

    if pMsg.Id == g_EventSobAnimPlay:
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    #
    # if(pMsg.Id == g_EventSobStanding)
    # {
    # Finish();
    # SetNextStateId(NTL_FSMSID_IDLE);
    #
    # NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE);
    # }

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

def OnEffectDragonDespawn(self) -> None:
    pDBC = GetNtlWorldConcept().GetWorldConceptController(WORLD_PLAY_DRAGONBALL_COLLECT)
    if pDBC:
        pDBC.SetMyDragon(False)

    pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, "N_SHR_disappear_001", None)
    pEffect.SetPosition(m_pActor.GetPosition())

def CreateDespawnEffect(self, pActor) -> None:
    if not m_pActor:
        return

    # GM 이면 이펙트를 표시하지 않는다.
    if m_pActor.GetClassID() == SLCLASS_PLAYER:
        pAgent = m_pActor.GetFSMLayer().GetFSMAgent()
        if pAgent.IsTransparent():
            return

    m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_DESPAWN, None, True)
#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_LEAVING)
        SetStateName(NTL_FSMSN_LEAVING)
        SetFlags(NTL_FSMSF_NOT_ALL)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActLeavingState::HandleEvents")

    NTL_RETURN( CNtlFSMCharActStateBase.HandleEvents(pMsg) )

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_ONBUS)
        SetStateName(NTL_FSMSN_ONBUS)

        SetFlags(NTL_FSMSF_NOT_ALL)

        m_pTargetActor = None
        m_byRideState = BUS_RIDE_ON
        m_fFallingSpeed = 0.0

        m_pSystemEffect = None

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    GetFSMAgent().RemoveAllEvents()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    m_pTargetActor = GetNtlSobManager().GetSobObject(pCtrlStuff.sRide.hTargetSerialId)

    if m_pTargetActor:
        SetRideOn(True)

def Exit(self) -> None:
    if m_pSystemEffect:
        m_pActor.GetSobProxy().RemoveVisualSystemEffectAlpha(m_pSystemEffect)
        m_pSystemEffect = None

    pSobProxy = m_pActor.GetSobProxy()
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_BUS)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    # 버스에 탑승 중이면.
    if m_byRideState == BUS_RIDE_ON:
        if not m_pTargetActor:
            # 캐릭이 생성될때 버스보다 먼저 생성되기 때문에 여기서 처리해야 한다.
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            m_pTargetActor = GetNtlSobManager().GetSobObject(pCtrlStuff.sRide.hTargetSerialId)

            if m_pTargetActor:
                SetRideOn(True, False)
        else:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            m_pTargetActor = GetNtlSobManager().GetSobObject(pCtrlStuff.sRide.hTargetSerialId)
            NTL_ASSERT(m_pTargetActor, __FUNCTION__<<__LINE__<<"Bus Object is None!")
            if not m_pTargetActor:
                return

            m_pActor.SetPosition(m_pTargetActor.GetPosition())
            m_pActor.SetDirection(m_pTargetActor.GetDirection())
    elif m_byRideState == BUS_RIDE_OFF_FALLING:
        sWHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_vRideOffPos, sWHStuff)

        m_fFallingSpeed = m_fFallingSpeed - (11.0 * fElapsed)

        m_vRideOffPos.y += m_fFallingSpeed * fElapsed

        if m_vRideOffPos.y < sWHStuff.fFinialHeight:
            pSobProxy = m_pActor.GetSobProxy()
            pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
            pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
            pSobProxy.SetBaseAnimation(JUMP_LANDING_SHORT, False)

            m_vRideOffPos.y = sWHStuff.fFinialHeight
            m_byRideState = BUS_DIDE_OFF_LANDING

        m_pActor.SetPosition(m_vRideOffPos)

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobStanding:
        pSobStanding = SNtlEventSobStanding( pMsg.pData )
        m_pActor.SetPosition(pSobStanding.vLoc)
        m_pActor.SetDirection(pSobStanding.vDir)

        SetRideOn(False)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventAnimEnd:
        if m_byRideState == BUS_DIDE_OFF_LANDING:
            pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
            uiAnimKey = pAnimEnd.uiBaseAnimKey
            if uiAnimKey == JUMP_LANDING_SHORT:
                Finish()
                SetNextStateId(NTL_FSMSID_IDLE)
    elif pMsg.Id == g_EventSobStateTransition:
        pEvent = pMsg.pData
        if pEvent.uiTransState == NTL_FSMSID_IDLE:
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

def SetRideOn(self, bRideOn, bCreateEffect=True */) -> None:
    if bRideOn:  # 탑승 연출
        if bCreateEffect:
            # GM 이면 이펙트를 표시하지 않는다.
            if m_pActor.GetClassID() == SLCLASS_PLAYER:
                pAgent = m_pActor.GetFSMLayer().GetFSMAgent()
                if not pAgent.IsTransparent():
                    m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_DESPAWN, None, True)


        if m_pSystemEffect:
            m_pActor.GetSobProxy().RemoveVisualSystemEffectAlpha(m_pSystemEffect)
            m_pSystemEffect = None

        m_pSystemEffect = m_pActor.GetSobProxy().AddVisualSystemEffectAlphaBlend(0.0, 0.0, True)

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.CameraBus(m_pTargetActor)

        # 다른 객체에게 알려준다.
        CNtlSLEventGenerator.SobOnBus(m_pActor.GetSerialID(), bRideOn, m_pTargetActor.GetSerialID())
    else:
        m_byRideState = BUS_RIDE_OFF_FALLING

        if m_pSystemEffect:
            m_pActor.GetSobProxy().RemoveVisualSystemEffectAlpha(m_pSystemEffect)
            m_pSystemEffect = None

        if bCreateEffect:
            m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_SPAWN, m_pActor.GetPosition())

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_BUS)


        # 다른 객체에게 알려준다.
        if m_pTargetActor:
            CNtlSLEventGenerator.SobOnBus(m_pActor.GetSerialID(), bRideOn, m_pTargetActor.GetSerialID())

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pBeData.GetCtrlStuff().sRide.hTargetSerialId = INVALID_SERIAL_ID

        m_pTargetActor = None

        sWHStuff: "SWorldHeightStuff" = None
        m_vRideOffPos = m_pActor.GetPosition()

        Logic_GetWorldHeight(m_vRideOffPos, sWHStuff)

        m_vRideOffPos.y = sWHStuff.fFinialHeight
        m_vRideOffPos.y += 2.0

        m_pActor.SetPosition(m_vRideOffPos)

        # animation
        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.SetBaseAnimation(JUMP_HOVER, True)

#////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_ONVEHICLE)
        SetStateName(NTL_FSMSN_ONVEHICLE)

        SetFlags(NTL_FSMSF_NOT_ALL)

        m_pTargetActor = None
        m_byRideState = VEHICLE_RIDE_ON
        m_fFallingSpeed = 0.0

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    GetFSMAgent().RemoveAllEvents()

    m_pActor.EnableVisible(False)

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()
    m_pTargetActor = GetNtlSobManager().GetSobObject(pCtrlStuff.sRide.hTargetSerialId)

    if m_pTargetActor:
        SetRideOn(True)

def Exit(self) -> None:
    pSobProxy = m_pActor.GetSobProxy()
    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    # 버스에 탑승 중이면.
    if m_byRideState == VEHICLE_RIDE_ON:
        if not m_pTargetActor:
            # 캐릭이 생성될때 버스보다 먼저 생성되기 때문에 여기서 처리해야 한다.
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pCtrlStuff = pBeData.GetCtrlStuff()
            m_pTargetActor = GetNtlSobManager().GetSobObject(pCtrlStuff.sRide.hTargetSerialId)
        else:
            m_pActor.SetPosition(m_pTargetActor.GetPosition())
            m_pActor.SetDirection(m_pTargetActor.GetDirection())
    elif m_byRideState == VEHICLE_RIDE_OFF_FALLING:
        sWHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_vRideOffPos, sWHStuff)

        m_fFallingSpeed = m_fFallingSpeed - (11.0 * fElapsed)

        m_vRideOffPos.y += m_fFallingSpeed * fElapsed

        if m_vRideOffPos.y < sWHStuff.fFinialHeight:
            pSobProxy = m_pActor.GetSobProxy()
            pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
            pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
            pSobProxy.SetBaseAnimation(JUMP_LANDING_SHORT, False)

            m_vRideOffPos.y = sWHStuff.fFinialHeight
            m_byRideState = VEHICLE_DIDE_OFF_LANDING

        m_pActor.SetPosition(m_vRideOffPos)

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobStanding:
        pSobStanding = SNtlEventSobStanding( pMsg.pData )
        m_pActor.SetPosition(pSobStanding.vLoc)
        m_pActor.SetDirection(pSobStanding.vDir)

        SetRideOn(False)

        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey
        if uiAnimKey == JUMP_LANDING_SHORT:
            Finish()
            SetNextStateId(NTL_FSMSID_IDLE)

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

def SetRideOn(self, bRideOn, vPos=ZeroAxis */) -> None:
    if bRideOn:  # 탑승 연출
        # GM 이면 이펙트를 표시하지 않는다.
        if m_pActor.GetClassID() == SLCLASS_PLAYER:
            pAgent = m_pActor.GetFSMLayer().GetFSMAgent()
            if not pAgent.IsTransparent():
                m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_DESPAWN, None, True)

        m_pActor.EnableVisible(False)

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.CameraBus(m_pTargetActor)

        # 다른 객체에게 알려준다.
        CNtlSLEventGenerator.SobOnBus(m_pActor.GetSerialID(), bRideOn, m_pTargetActor.GetSerialID())
    else:
        # 플레이어가 생성, 버스는 아직 생성되지 않음=> 내가 로딩중 플레이어가 버스에서 내리는 경우.
        # Actor 체크를 하지 않으면 크래시가 발생한다. 그래서 체크 부분 추가 (by agebreak 09.05.21)
        if not m_pTargetActor:
            return

        m_byRideState = VEHICLE_RIDE_OFF_FALLING

        m_pActor.EnableVisible(True)

        m_pActor.GetSobProxy().CreatePLEffect(NTL_VID_TELEPORT_SPAWN, m_pActor.GetPosition())

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            CNtlSLEventGenerator.CameraControlDelete(CAMERA_CONTROL_BUS)

        # 다른 객체에게 알려준다.
        CNtlSLEventGenerator.SobOnBus(m_pActor.GetSerialID(), bRideOn, m_pTargetActor.GetSerialID())

        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pBeData.GetCtrlStuff().sRide.hTargetSerialId = INVALID_SERIAL_ID

        m_pTargetActor = None

        sWHStuff: "SWorldHeightStuff" = None
        m_vRideOffPos = m_pActor.GetPosition()

        Logic_GetWorldHeight(m_vRideOffPos, sWHStuff)

        m_vRideOffPos.y = sWHStuff.fFinialHeight
        m_vRideOffPos.y += 2.0

        m_pActor.SetPosition(m_vRideOffPos)

        # animation
        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.SetBaseAnimation(JUMP_HOVER, True)

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_TURNING)
        SetStateName(NTL_FSMSN_TURNNING)

        SetFlags(NTL_FSMSF_NOT_ALL)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    m_pActor.GetSobProxy().SetBaseAnimation(TURN_LEFT, False)

def Exit(self) -> None:
    m_pActor.GetSobProxy().SetAnimBlendNoneOneTime()

    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventAnimEnd:
        pAnimEnd = SNtlEventAnimEnd( pMsg.pData )
        uiAnimKey = pAnimEnd.uiBaseAnimKey
        if uiAnimKey == TURN_LEFT:
            vDir = m_pActor.GetDirection()
            vDir *= -1.0
            SetNextDirection(vDir)
            NTL_RETURN(NTL_FSM_EVENTRES_CHANGE_STATE)
    elif pMsg.Id == g_EventSobStanding:
        # 버그 수정(형석)
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobSecondDestMove:
        vDir = m_pActor.GetDirection()
        vDir *= -1.0
        SetNextDirection(vDir)

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

def SetNextDirection(self, vDir) -> None:
    # 버그 수정(형석)

    m_pActor.SetDirection(vDir)

    Finish()
    SetNextStateId(NTL_FSMSID_IDLE)

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):
    def __init__(self):
        SetStateId(NTL_FSMSID_SEQUELA)
        SetStateName(NTL_FSMSN_SEQUELA)

        SetFlags(NTL_FSMSF_NOT_ALL & ~NTL_FSMSF_NOT_HURT_CAN)

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    if not CheckSwimming():
        SetAnim(0)

        # 상태 chcek.
        vPos = m_pActor.GetPosition()
        sHStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(m_pActor, vPos, sHStuff)

        if vPos.y < sHStuff.fFinialHeight:
            ChangeIdleState(STATE_IDLE_LOOP)
        elif vPos.y >= sHStuff.fFinialHeight and vPos.y <= sHStuff.fFinialHeight + 0.1:
            ChangeIdleState(STATE_IDLE_SLIP)
        else:
            DBO_WARNING_MESSAGE("GO IDLE 4")
            ChangeIdleState(STATE_IDLE_TOPDOWN)

        #// If you are on a trigger object, check the height because the object may disappear.
        #if(CNtlPLGlobal::m_pWHEntity)
        #{
        #    CNtlSob* pObj = GetNtlSobManager()->GetSobObject(CNtlPLGlobal::m_pWHEntity->GetSerialID());
        #    if(pObj && pObj->GetClassID() == SLCLASS_TRIGGER_OBJECT)
        #    {
        #        m_pActor->SetActorFlags(m_pActor->GetActorFlags() | SLFLAG_ACTOR_CALC_HEIGHT);
        #    }
        #}

    # tw: slide to the position of the server state (the avatar too)
    FSMUtil_BattleAdjustMove(m_pActor, True)

def Exit(self) -> None:
    CNtlFSMCharActIdleState.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActIdleState.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    if pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        byBehavior = pHit.sHitStuff.uiAttr.bitBehavior
        if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
            Finish()
            SetNextStateId(NTL_FSMSID_KNOCKDOWN)
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

def SetAnim(self, byAnimOrder) -> None:
    m_pActor.GetSobProxy().SetBaseAnimation(NML_TRANSFORM_SEQUELA)

def ChangeIdleState(self, byState) -> None:
    CNtlFSMCharActIdleState.ChangeIdleState(byState)
    SetFlags(NTL_FSMSF_NOT_ALL)
#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):
    def __init__(self):
        SetStateId(NTL_FSMSID_SPIN_ATTACK)
        SetStateName(NTL_FSMSN_SPIN_ATTACK)
        SetFlags(NTL_FSMSF_NOT_ALL & ~NTL_FSMSF_NOT_HURT_CAN & ~NTL_FSMSF_NOT_MOVE)

        m_pMoveBehavior = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.Reset()  # Reset to remove existing movement information.

    m_pMoveBehavior = None

    # The skill action animation is the start animation, the loop starts when it ends (g_EventAnimEnd).
    # Start right away when it is not playing (ex: a player that appears while already spinning).
    pSobProxy = m_pActor.GetSobProxy()
    pSkillTblData = GetSkillTblData()
    if pSkillTblData == None or pSobProxy.GetBaseAnimationKey() != pSkillTblData.wAction_Animation_Index or pSobProxy.IsBaseAnimationEnd():
        StartLoop()

def Exit(self) -> None:
    RemoveAllBehavior()
    m_pMoveBehavior = None

    m_pActor.GetSobProxy().SetDisableAniChange(False)

    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        API_GetSLPacketGenerator().SendKeyboardMove(m_pActor.GetPosition(), m_pActor.GetDirection(), NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())

def Update(self, fElapsed) -> None:
    if m_pMoveBehavior:
        m_pMoveBehavior.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    # Because the MOVE processing is prevented, the processing according to MOVE is separately performed here.
    # The avatar can only move once the start animation is over.
    if pMsg.Id == g_EventKeyboardMove:
        if m_pMoveBehavior:
            pKeyboardMove = SNtlEventKeyboardMove(pMsg.pData)
            if pKeyboardMove.byMoveFlags == NTL_MOVE_TURN_L:
                pKeyboardMove.byMoveFlags = NTL_MOVE_F_TURN_L
            elif pKeyboardMove.byMoveFlags == NTL_MOVE_TURN_R:
                pKeyboardMove.byMoveFlags = NTL_MOVE_F_TURN_R

            FSMEvent_CharActKeyboardMove(m_pActor, pKeyboardMove)
            UpdateBehavior()

            API_GetSLPacketGenerator().SendKeyboardMove(m_pActor.GetPosition(), m_pActor.GetDirection(), pKeyboardMove.byMoveFlags, m_pActor.GetServerSyncAvatarType())
    elif pMsg.Id == g_EventKeyboardMoveStop:
        # stop moving but keep spinning
        FSMEvent_CharActKeyboardMoveStop(m_pActor)
        UpdateBehavior()

        API_GetSLPacketGenerator().SendKeyboardMove(m_pActor.GetPosition(), m_pActor.GetDirection(), NTL_MOVE_NONE, m_pActor.GetServerSyncAvatarType())
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventTerrainClick:
        if m_pMoveBehavior:
            pEvent = pMsg.pData
            FSMEvent_CharActTerrainClick(m_pActor, pEvent)
            UpdateBehavior()

            API_GetSLPacketGenerator().SendMouseMove(m_pActor.GetPosition(), pEvent.vPickPos, m_pActor.GetServerSyncAvatarType())
    elif pMsg.Id == g_EventSobMove:
        # other players move while spinning, it must not switch to the move state
        pEvent = pMsg.pData
        FSMEvent_CharActSobMove(m_pActor, pEvent)
        UpdateBehavior()
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobMoveStop:
        pEvent = pMsg.pData
        FSMEvent_CharActSobMoveStop(m_pActor, pEvent)
        UpdateBehavior()
        NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventSobHit:
        pHit = SNtlEventSobHit(pMsg.pData)
        byBehavior = pHit.sHitStuff.uiAttr.bitBehavior
        if byBehavior == NTL_ATTACK_KNOCKDOWN or byBehavior == NTL_ATTACK_SLIDING:
            Finish()
            SetNextStateId(NTL_FSMSID_KNOCKDOWN)
            NTL_RETURN(NTL_FSM_EVENTRES_BLOCK)
    elif pMsg.Id == g_EventAnimEnd:
        StartLoop()

    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

def StartLoop(self) -> None:
    if m_pMoveBehavior:
        return

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pBeData.GetMoveStuff().Reset()

    # the movement must not replace the loop animation
    pSobProxy = m_pActor.GetSobProxy()
    pSobProxy.SetDisableAniChange(True)

    m_pMoveBehavior = NTL_NEW CNtlBehaviorCharGroundMove()
    AddBehavior(m_pMoveBehavior)

    # every skill has its own loop (spinning attack, spinning flame breath, ...), TRANS_IDLE when it has none
    pSobProxy.SetBaseAnimation(TRANS_IDLE)

    pSkillTblData = GetSkillTblData()
    if pSkillTblData and pSkillTblData.wAction_Loop_Animation_Index != INVALID_ANIMATIONID:
        pSobProxy.SetBaseAnimation(pSkillTblData.wAction_Loop_Animation_Index)

def GetSkillTblData(self) -> "sSKILL_TBLDAT":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pSkillStuff = pBeData.GetSkillStuff()
    pSkillTbl = API_GetTableContainer().GetSkillTable()

    return sSKILL_TBLDAT(pSkillTbl.FindData(pSkillStuff.uiSkillTblId))

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):
    def __init__(self):
        SetStateId(NTL_FSMSID_ROLLING_ATTACK)
        SetStateName(NTL_FSMSN_ROLLING_ATTACK)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    CNtlSLEventGenerator.SobTransformRollingAttack(m_pActor.GetSerialID(), False)

    CNtlFSMCharSpinAttack.Exit()

def StartLoop(self) -> None:
    if m_pMoveBehavior:
        return

    # change into the ball before the loop animation is set
    CNtlSLEventGenerator.SobTransformRollingAttack(m_pActor.GetSerialID(), True)

    CNtlFSMCharSpinAttack.StartLoop()

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):
    def __init__(self):
        SetStateId(NTL_FSMSID_PUSHING)
        SetStateName(NTL_FSMSN_PUSHING)
        SetFlags(NTL_FSMSF_NOT_ALL)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # 데미지 동작
    pBehavior = NTL_NEW CNtlBehaviorCharHurt
    AddBehavior(pBehavior)

    # Push 동작
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pHitStuff = pBeData.GetHitStuff()
    vDir = pBeData.GetCtrlStuff().uExtra.sPushing.vDestPos - m_pActor.GetPosition()
    RwV3dNormalize(vDir, vDir)
    pHitStuff.vPushDir = vDir

    pBehavior = NTL_NEW CNtlBehaviorCharPush()
    AddBehavior(pBehavior)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    CNtlFSMCharActStateBase.Update(fElapsed)

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMCharActStateBase.HandleEvents(pMsg)

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):
    def __init__(self):
        SetStateId( NTL_FSMSID_RIDEONOFF )
        SetStateName( NTL_FSMSN_RIDEONOFF )
        SetFlags(NTL_FSMSF_NOT_ALL)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    uiClassID = m_pActor.GetClassID()
    if uiClassID != SLCLASS_AVATAR and uiClassID != SLCLASS_PLAYER:
        Finish()
        return

    pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    pSobPlayer = CNtlSobPlayer( m_pActor )
    pAspectState = pSobPlayer.GetAspectState()

    match pAspectState.sAspectStateBase.byAspectStateId:
        case ASPECTSTATE_VEHICLE:
            # Vehicle 객체를 생성한다

            pState = pSobPlayer.GetServerFullState()

            RwV3d vSpawnPos, vSpawnDir

            if pCtrlStuff.sVehicle.bCreateUpdate:
                vSpawnPos = m_pActor.GetPosition()
                vSpawnDir = m_pActor.GetDirection()
            else:
                vSpawnPos = pCtrlStuff.sVehicle.vSpawnPos
                vSpawnDir = vSpawnPos - m_pActor.GetPosition(); vSpawnDir.y = 0.

            if RwV3dNormalize( vSpawnDir, vSpawnDir ) < 0.5:
                vSpawnDir = m_pActor.GetDirection()

            tblVehicleTblIdx = pState.sCharStateBase.aspectState.sAspectStateDetail.sVehicle.idVehicleTblidx

            bOwnerAvatar = ( m_pActor.GetClassID() == SLCLASS_AVATAR ) ? True : False

            bOldScheduleLoad = CNtlPLResourceManager.GetInstance().IsLoadScheduling()
            CNtlPLResourceManager.GetInstance().SetLoadScheduling( False )

            pSobVehicle = CNtlSLEventGenerator.SobVehicleCreate( SLCLASS_VEHICLE, pState, vSpawnPos, vSpawnDir, tblVehicleTblIdx, Logic_IsChild( pSobPlayer ), bOwnerAvatar )
            CNtlPLResourceManager.GetInstance().SetLoadScheduling( bOldScheduleLoad )

            if None == pSobVehicle:
                NTL_ASSERT( pSobVehicle, "CNtlFSMCharRideOnOff::Enter => Creating the SobVehicle failed" << "(" << tblVehicleTblIdx << ")")

                SetNextStateId( NTL_FSMSID_IDLE )
                Finish()
                return

            # PC 객체와 Vehicle 객체를 연결한다

            pVehicleBeData = CNtlBeCharData( pSobVehicle.GetBehaviorData() )
            pVehicleCtrlStuff = pVehicleBeData.GetCtrlStuff()

            *pVehicleCtrlStuff = *pCtrlStuff

            pSobPlayer.SetVehicleID( pSobVehicle.GetSerialID() )
            pSobVehicle.SetOwnerID( pSobPlayer.GetSerialID() )

            if pCtrlStuff.sVehicle.bCreateUpdate:
                pSobVehicle.AttachDriver( True )
            else:
                pSobVehicle.AttachDriver( False )
                pSobVehicle.EnableVisible( False )

            # Vehicle의 상태를 변경한다

            CNtlSLEventGenerator.SobStateTransition( pSobVehicle.GetSerialID(), NTL_FSMSID_RIDEONOFF )
        break

        case ASPECTSTATE_INVALID:
            # Vehicle를 다음 틱에 제거한다

            hVehicleID = m_pActor.GetVehicleID()
            if INVALID_SERIAL_ID == hVehicleID:
                Finish()
                return

            m_pActor.SetVehicleID( INVALID_SERIAL_ID )

            vDir = m_pActor.GetDirection()
            vDir.y = 0.
            RwV3dNormalize( vDir, vDir )

            # PC의 방향을 보정한다
            (m_pActor.GetSobProxy().GetPLMainEntity()).SetDirection(vDir)

            pVehicle = GetNtlSobManager().GetSobObject( hVehicleID )
            pVehicle.AttachDriver( False )

            CNtlSLEventGenerator.SobDeletePostMsg( hVehicleID )

            GetNtlSobManager().VisibleAllObject(CNtlSobManager.E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP, m_pActor.GetClassID(), True)
        break

    Finish()

def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def HandleEvents(self, pMsg) -> "RwUInt32":
    return CNtlFSMCharActStateBase.HandleEvents( pMsg )


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetStateId(NTL_FSMSID_AIR_ACCEL)
        SetStateName(NTL_FSMSN_AIR_ACCEL)
        SetFlags(NTL_FSMSF_NOT_ATTACK_STATE | NTL_FSMSF_NOT_HURT_STATE | NTL_FSMSF_NOT_JUMP | NTL_FSMSF_NOT_SKILLUSE | NTL_FSMSF_NOT_SOCIALUSE | NTL_FSMSF_NOT_SIT | NTL_FSMSF_NOT_ATTACK_CAN | NTL_FSMSF_SKIP_ATTACK_CLICK)

        m_hFrameSkipId = INVAID_HFRAMESKIPID
        m_fUpdateElapsed = 0.0

def __del__(self):
    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        pFrameSkipScheduler.RemoveFrameSkip(m_hFrameSkipId)
        m_hFrameSkipId = INVAID_HFRAMESKIPID

def Enter(self) -> None:
    CNtlFSMCharActStateBase.Enter()

    # avatar or summon pet
    if not (m_pActor.GetFlags() & SLFLAG_SERVER_SENDER):
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        m_hFrameSkipId = pFrameSkipScheduler.AddScheduler()

    pBehavior = NTL_NEW CNtlBehaviorCharAirMove
    AddBehavior(pBehavior)

    # tw: the air dash and the air accel are TS skill uses too (tw raises them from its dash / dash accel states)
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    bAirDash = pBeData and pBeData.GetMoveStuff().byFormFlag == NTL_MOVE_FLAG_FLY_DASH
    CNtlSLEventGenerator.TSSkillUse_Type(m_pActor.GetSerialID(), bAirDash ? eEVENT_SKILL_TYPE_AIR_DASH : eEVENT_SKILL_TYPE_AIR_ACCEL)

def Exit(self) -> None:
    CNtlFSMCharActStateBase.Exit()

def Update(self, fElapsed) -> None:
    m_fUpdateElapsed += fElapsed

    if m_hFrameSkipId != INVAID_HFRAMESKIPID:
        pFrameSkipScheduler = GetNtlSobManager().GetMoveFrameSkipScheduler()
        if pFrameSkipScheduler.IsFrameSkip(m_hFrameSkipId):
            return

    fElapsed = m_fUpdateElapsed
    m_fUpdateElapsed = 0.0

    CNtlFSMCharActStateBase.Update(fElapsed)

    if not IsFinish():
        pass  # TODO(snake): port the rest of this

    else:
        pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
        pMoveStuff = pBeData.GetMoveStuff()
        if pMoveStuff.byMoveResult & NTL_MOVE_RESULT_FALLING:
            Finish()
            SetNextStateId(NTL_FSMSID_FALLING)

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlFSMCharActAirAccelState::HandleEvents")

    if pMsg.Id == g_EventActionMapItemUse:
        NTL_RETURN(NTL_FSM_EVENTRES_QUEUING)


    NTL_RETURN(CNtlFSMCharActStateBase.HandleEvents(pMsg))
