# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharControllerAI.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharControllerAI.cpp` (1191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlFSMCharController import *  # noqa: F403 (it is fine)

#shared
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)

#core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLPicking import *  # noqa: F403 (it is fine)

# table
from SkillTable import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)
from NtlFSMEventQueuingHelper import *  # noqa: F403 (it is fine)
from NtlPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobPet import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)
from NtlFSMUtil import *  # noqa: F403 (it is fine)

NTL_SUMMON_PET_FOLLOW_DIST = 4.0
NTL_SUMMON_PET_RESET_POSITION_DIST = 55.0

NTL_SUMMON_PET_WANDER_TIME = 20.0

def __init__(self, pActor):
    m_fThinkTime = 0.0
    m_eState = EAFS_MOVE
    m_bFinish = False
    m_pActor = pActor
    m_pAliveTarActor = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    m_fThinkTime += fElapsed

    if m_fThinkTime >= 0.3:
        if not IsAliveTarget():
            m_bFinish = True
            return

        if m_eState == EAFS_IDLE:
            UpdateIdle(fElapsed)
        else:
            UpdateMove(fElapsed)

        m_fThinkTime = 0.0

def IsFinish(self) -> "RwBool":
    return m_bFinish


def IsAliveTarget(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    m_pAliveTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId) )
    if m_pAliveTarActor == None:
        return False

    return True

def IsRoundInTarget(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    vPos = m_pActor.GetPosition()
    vTarPos = m_pAliveTarActor.GetPosition()

    vSub: "RwV3d" = None

    RwV3dSubMacro(vSub, vTarPos, vPos)

    fLen = RwV3dLength(vSub)

    if fLen > pCtrlStuff.fFollowRange *1.5:
        return False

    return True

def UpdateIdle(self, fElapsed) -> None:
    if IsRoundInTarget():
        return

    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pCtrlStuff = pBeData.GetCtrlStuff()

    vPos = m_pActor.GetPosition()
    CNtlSLEventGenerator.SobFollowMove(m_pActor.GetSerialID(), pCtrlStuff.hTargetSerialId, NTL_MOVE_FLAG_RUN, vPos, pCtrlStuff.fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, 0)

    m_eState = EAFS_MOVE

def UpdateMove(self, fElapsed) -> None:
    if FSMUtil_IsIdle(m_pActor.GetCurrentState()):
        m_eState = EAFS_IDLE

#/////////////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eState = ESPS_IDLE
    m_pController = None

    m_fStateTimer = 0.0
    m_fThinkingTimer = 0.0
    m_fPathTimer = 0.0

    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        m_fSkillTimer[i] = 0.0

    m_bCompulsoryAttack = False
    m_hBattleSerialId = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pController) -> None:
    m_pController = pController

def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this

def UpdateIdle(self, fElapsed) -> None:
    if IsThinking():
        if not GetActor().CanMove():
            ResetThinkingTimer()
            return

        fDist: "RwReal" = None
        if not IsRoundInOwner(fDist):
            if fDist >= NTL_SUMMON_PET_RESET_POSITION_DIST:
                JumpPosition()
            else:
                pActor = GetActor()
                pBeData = CNtlBeCharData(pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                if pMoveStuff.byMoveResult & NTL_MOVE_RESULT_COLLISION:
                    ChangeState(ESPS_COLLISION_AVOID)
                else:
                    ChangeState(ESPS_TARGET_FOLLOW)
        else:
            ChangeState(ESPS_POSITION_SET)

def UpdatePositionSet(self, fElapsed) -> None:
    if IsThinking():
        if not GetActor().CanMove():
            ChangeState(ESPS_IDLE)
            return

        if m_fStateTimer >= NTL_SUMMON_PET_WANDER_TIME:
            Wander()
            ResetStateTimer()
        else:
            ChangeState(ESPS_OBSERVATION)

def UpdateObservation(self, fElapsed) -> None:
    if IsThinking():
        if not GetActor().CanMove():
            ChangeState(ESPS_IDLE)
            return

        if IsOwnerFighting():
            # owner 가 target 하고 있는 객체가 적군이냐?
            m_hBattleSerialId = SearchFightingTarget()
            if m_hBattleSerialId != INVALID_SERIAL_ID:
                # target을 설정하고... 공격을 한다.
                ChangeState(ESPS_BATTLE)
            else:
                ChangeState(ESPS_IDLE)
        else:
            hFinialHurtSerialId = GetActor().GetFinialHurtSerialId()
            if hFinialHurtSerialId != INVALID_SERIAL_ID:
                pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hFinialHurtSerialId) )
                if pTarActor == None:
                    ChangeState(ESPS_IDLE)
                else:
                    if pTarActor.IsDie():
                        ChangeState(ESPS_IDLE)
                    else:
                        m_hBattleSerialId = hFinialHurtSerialId
                        ChangeState(ESPS_BATTLE)
            else:
                ChangeState(ESPS_IDLE)

def UpdateCollisionAvoid(self, fElapsed) -> None:
    if IsThinking():
        if FSMUtil_IsIdle(GetActor().GetCurrentState()):
            ChangeState(ESPS_IDLE)

        ResetThinkingTimer()

def UpdateTargetFollow(self, fElapsed) -> None:
    #
    # if(IsThinking())
    # {
    # if(GetActor()->CanMove())
    # {
    # RwReal fDist;
    # RwUInt32 uiStateId = GetActorStateId();
    # if(IsRoundInOwner(fDist))
    # {
    # if(uiStateId == NTL_FSMSID_IDLE)
    # {
    # ChangeState(ESPS_POSITION_SET);
    # }
    # }
    # else
    # {
    # if(fDist >= NTL_SUMMON_PET_RESET_POSITION_DIST)
    # {
    # ClearOwnerTrace();
    # JumpPosition();
    # CNtlSLEventGenerator::SobStateTransition(GetActor()->GetSerialID(), NTL_FSMSID_IDLE);
    # ChangeState(ESPS_IDLE);
    # }
    # else
    # EventGeneratorFollowState();
    # }
    # }
    # else
    # {
    # ChangeState(ESPS_IDLE);
    # }
    #
    # ResetThinkingTimer();
    # }

    if IsThinking():
        if FSMUtil_IsIdle(GetActor().GetCurrentState()):
            ChangeState(ESPS_IDLE)

        ResetThinkingTimer()

def UpdateBattle(self, fElapsed) -> None:
    pActor = GetActor()

    if m_fThinkingTimer >= 0.1:
        if pActor.CanMove():
            # if(!IsOwnerFighting())
            # {
            if not IsKeepBattle():
                ResetThinkingTimer()
                ChangeState(ESPS_IDLE)
                return
            # }

            # owner와 position이 겹쳐 있는가? 겹쳐 있다면 BATTLE_POSITION_SET 상태를 줘서
            # 전투를 할 수 있는 곳으로 재이동 하게 한다.
            if BattleWander():
                ChangeState(ESPS_BATTLE_POSITION_SET)

        # 현재 펫이 스킬을 사용가능한 상태이면 스킬을 사용하는 AI 판단을 한다.
        if Logic_CanSkillUse(GetActor()):
            SkillAction()

        ResetThinkingTimer()

def UpdateBattlePositionSet(self, fElapsed) -> None:
    # Battle Position Set에서 현재 멈추고 있다.
    if m_fThinkingTimer >= 0.1:
        uiStateId = GetActorStateId()
        if uiStateId == NTL_FSMSID_IDLE:
            ChangeState(ESPS_IDLE)
        elif uiStateId == NTL_FSMSID_FIGHTING_POSE or uiStateId == NTL_FSMSID_FIGHTING_SHRINK or uiStateId == NTL_FSMSID_FIGHTING:
            ChangeState(ESPS_BATTLE)

        ResetThinkingTimer()

def UpdateDie(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    if m_eState == ESPS_IDLE:
        UpdateIdle(fElapsed)
    elif m_eState == ESPS_POSITION_SET:
        UpdatePositionSet(fElapsed)
    elif m_eState == ESPS_OBSERVATION:
        UpdateObservation(fElapsed)
    elif m_eState == ESPS_COLLISION_AVOID:
        UpdateCollisionAvoid(fElapsed)
    elif m_eState == ESPS_TARGET_FOLLOW:
        UpdateTargetFollow(fElapsed)
    elif m_eState == ESPS_BATTLE:
        UpdateBattle(fElapsed)

    elif m_eState == ESPS_BATTLE_POSITION_SET:
        UpdateBattlePositionSet(fElapsed)
    elif m_eState == ESPS_DIE:
        UpdateDie(fElapsed)

    m_fStateTimer += fElapsed
    m_fThinkingTimer += fElapsed
    m_fPathTimer += fElapsed

    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        m_fSkillTimer[i] += fElapsed


    # Skill Timer를 증가시킨다.


    #	CalcOwnerTrace();

def EnterState(self, eState) -> None:
    if m_eState == ESPS_IDLE:
        m_hBattleSerialId = INVALID_SERIAL_ID
    elif m_eState == ESPS_POSITION_SET:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_OBSERVATION:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_COLLISION_AVOID:
        EventGeneratorCollisionAvoid()
    elif m_eState == ESPS_TARGET_FOLLOW:
        EventGeneratorFollowState()
    elif m_eState == ESPS_BATTLE:
        # BAttle에 들어가면 초기화한다.
        for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
            m_fSkillTimer[i] = 0.0

        EventGeneratorAttackFollowState()
    elif m_eState == ESPS_BATTLE_POSITION_SET:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_DIE:
        pass  # TODO(snake): port the rest of this

def ExitState(self, eState) -> None:
    if m_eState == ESPS_IDLE:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_POSITION_SET:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_OBSERVATION:
        pass  # TODO(snake): port the rest of this
    elif m_eState == ESPS_TARGET_FOLLOW:
        ResetStateTimer()
    elif m_eState == ESPS_BATTLE:
        ResetStateTimer()
    elif m_eState == ESPS_BATTLE_POSITION_SET:
        pActor = GetActor()
        pSobTar = GetNtlSobManager().GetSobObject(m_hBattleSerialId)
        if pSobTar:
            vPos = pActor.GetPosition()
            vTarPos = pSobTar.GetPosition()
            vTarDir: "RwV3d" = None
            RwV3dSubMacro(vTarDir, vTarPos, vPos)
            vTarDir.y = 0.0
            pActor.SetDirection(vTarDir)
    elif m_eState == ESPS_DIE:
        ResetStateTimer()

def ChangeState(self, eState, bEqualStateChange=False*/) -> None:
    if not bEqualStateChange:
        if m_eState == eState:
            ResetThinkingTimer()
            return

    ExitState(m_eState)
    m_eState = eState
    EnterState(m_eState)

    ResetThinkingTimer()

def GetActor(self) -> "CNtlSobActor":
    return m_pController.GetActor()

def ResetStateTimer(self) -> None:
    m_fStateTimer = 0.0

def ResetThinkingTimer(self) -> None:
    m_fThinkingTimer = 0.0

def ResetPathTimer(self) -> None:
    m_fPathTimer = 0.0

def ResetSkillTimer(self, iSlotIdx) -> None:
    NTL_ASSERT( iSlotIdx >= 0 and iSlotIdx < NTL_MAX_NPC_HAVE_SKILL , "CNtlSummonPetAI::ResetSkillTimer ---- index over" )

    m_fSkillTimer[ iSlotIdx ] = 0.0

def IsThinking(self) -> "RwBool":
    # 생각하는 타임이 너무 짧아서 공격을 하지 못한다.
    if m_fThinkingTimer > 0.2:
        return True

    return False

def GetActorState(self) -> "CNtlFSMStateBase":
    pActor = GetActor()
    return pActor.GetCurrentState()


def GetActorStateId(self) -> "RwUInt32":
    pActor = GetActor()
    return Logic_GetActorStateId(pActor)

def GetOwnerActorState(self) -> "CNtlFSMStateBase":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return None

    return pOwnerActor.GetCurrentState()

def GetOwnerActorStateId(self) -> "RwUInt32":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return NTL_FSMSID_INVALID

    return Logic_GetActorStateId(pOwnerActor)

def GetOwnerTargetSerial(self) -> "SERIAL_HANDLE":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return INVALID_SERIAL_ID

    return Logic_GetActorTargetSerialId(pOwnerActor)

def IsRoundInOwner(self, fDist) -> "RwBool":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        fDist = 0.0
        return True

    vActorPos = pActor.GetPosition()
    vOwnerPos = pOwnerActor.GetPosition()

    # 타겟이 수영하는 액터인 경우에는 y무시
    hStuff: "SWorldHeightStuff" = None
    if Logic_IsSwimmingActor(pOwnerActor, pOwnerActor.GetPosition(), hStuff):
        vActorPos.y = vOwnerPos.y = 0.0

    fDist = CNtlMath.GetLength(vOwnerPos, vActorPos)

    fActorRadius = Logic_GetRadius(pActor)
    fOwnerRadius = Logic_GetRadius(pOwnerActor)

    if fDist < NTL_SUMMON_PET_FOLLOW_DIST+fActorRadius+fOwnerRadius:
        return True

    return False

def GetDistanceOwner(self) -> "RwReal":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return 0.0

    vActorPos = pActor.GetPosition()
    vOwnerPos = pOwnerActor.GetPosition()

    vDelta: "RwV3d" = None
    RwV3dSubMacro(vDelta, vOwnerPos, vActorPos)
    fDist = RwV3dLength(vDelta)

    fActorRadius = Logic_GetRadius(pActor)
    fOwnerRadius = Logic_GetRadius(pOwnerActor)

    return fDist-fActorRadius-fOwnerRadius

def IsOwnerFighting(self) -> "RwBool":
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return False

    return Logic_IsActorBattleMode(pOwnerActor)



def Wander(self) -> None:
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return

    vOwnerPos = pOwnerActor.GetPosition()
    fRadius = Logic_GetRadius(pOwnerActor)
    fRandValueX = NtlRandomNumber(0.2, 0.5)
    fRandValueZ = NtlRandomNumber(0.2, 0.5)

    if rand()%2:
        vOwnerPos.x += fRadius+NTL_SUMMON_PET_FOLLOW_DIST*fRandValueX
    else:
        vOwnerPos.x -= fRadius+NTL_SUMMON_PET_FOLLOW_DIST*fRandValueX

    if rand()%2:
        vOwnerPos.z += fRadius+NTL_SUMMON_PET_FOLLOW_DIST*fRandValueZ
    else:
        vOwnerPos.z -= fRadius+NTL_SUMMON_PET_FOLLOW_DIST*fRandValueZ

    vPos = pActor.GetPosition()

    CNtlSLEventGenerator.SobDestMove(pActor.GetSerialID(), NTL_MOVEFORM_GROUND, vPos, vOwnerPos, 0)
    API_GetSLPacketGenerator().SendMouseMove(pActor.GetPosition(), vOwnerPos, pActor.GetServerSyncAvatarType())


def BattleWander(self) -> "RwBool":
    uiStateId = GetActorStateId()
    if uiStateId != NTL_FSMSID_FIGHTING_POSE:
        return False

    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return False

    pBeData = CNtlBeCharData( pActor.GetBehaviorData() )
    pCtrlStuff = pBeData.GetCtrlStuff()

    pSobTar = GetNtlSobManager().GetSobObject(pCtrlStuff.hTargetSerialId)
    if pSobTar == None:
        return False

    vPos = pActor.GetPosition()
    vOwnerPos = pOwnerActor.GetPosition()
    vTarPos = pSobTar.GetPosition()

    vDestPos = vPos

    RwV3d vOwnerDir, vTarDir
    RwV3dSubMacro(vOwnerDir, vOwnerPos, vPos)
    RwV3dSubMacro(vTarDir, vTarPos, vPos)

    vOwnerDir.y = 0.0
    vTarDir.y = 0.0

    fOwnerDist = RwV3dLength(vOwnerDir)

    RwV3dNormalize(vOwnerDir, vOwnerDir)
    RwV3dNormalize(vTarDir, vTarDir)

    fAttackRange = Logic_GetAttackRange(pActor, pSobTar.GetSerialID())

    fActorRadius = Logic_GetRadius(pActor)
    fOwnerRadius = Logic_GetRadius(pOwnerActor)
    fSumRadius = fActorRadius + fOwnerRadius

    if fOwnerDist < 0.5 or fOwnerDist < fSumRadius*0.8:
        mat: "RwMatrix" = None
        CNtlMath.MathRwMatrixAssign(mat, CNtlPLGlobal.m_vZeroV3, vTarDir)
        fRandWeight = NtlRandomNumber(0.1, 0.5)
        fRandDist = NtlRandomNumber(fAttackRange, fAttackRange*1.5)

        if rand()%2:
            vDestPos.x += vTarDir.x*fRandDist*fRandWeight + mat.right.x*fRandDist*(1.0-fRandWeight)
            vDestPos.z += vTarDir.z*fRandDist*fRandWeight + mat.right.z*fRandDist*(1.0-fRandWeight)
        else:
            vDestPos.x += vTarDir.x*fRandDist*fRandWeight - mat.right.x*fRandDist*(1.0-fRandWeight)
            vDestPos.z += vTarDir.z*fRandDist*fRandWeight - mat.right.z*fRandDist*(1.0-fRandWeight)

        CNtlSLEventGenerator.SobDestMove(pActor.GetSerialID(), NTL_MOVEFORM_GROUND, vPos, vDestPos, 0)
        API_GetSLPacketGenerator().SendMouseMove(pActor.GetPosition(), vPos, pActor.GetServerSyncAvatarType())

        return True

    return False

#
# \brief 스킬을 사용할지 안할지 판단하여 스킬을 사용한다.
# \return 스킬 성공, 실패 여부
def SkillAction(self) -> "RwBool":
    # 펫은 세가지의 스킬을 가지고 있다.
    # CNtlSobPet *pSobPet = reinterpret_cast<CNtlSobPet*>( GetActor() );

    # 스킬 마다 사용 여부를 판단하여 스킬을 사용하려고 마음 먹은 것이 여러개라면
    # 그 중에서 하나를 랜덤으로 사용한다. ( 우선 순위 같은 건 없다. )
    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        if IsThinkingUseSkill( i ):
            # 사용 여부 판단
            m_vecUseSlotIdx.push_back( i )

    # 하나도 선택 안했다는 판단
    if m_vecUseSlotIdx.empty():
        return False

    # 아니라면 선택을 했다는 것이므로 랜덤으로 선택해준다.
    iSize = m_vecUseSlotIdx.size()
    iUseSlotIdx = m_vecUseSlotIdx[rand()%iSize]

    # 선택된 스킬들을 지워준다.
    m_vecUseSlotIdx.clear()

    return SkillAction( iUseSlotIdx )

#
# Use \ brief Skill.
# \ param iSlotIdx (RwInt32) Skill's Slot Index
# \ return success, failure
def SkillAction(self, iSlotIdx) -> "RwBool":
    # Use of skills
    pSobPet = CNtlSobPet( GetActor() )
    pSkillContainer = pSobPet.GetSkillContainer()

    pSobSkill = CNtlSobSkill( pSkillContainer.GetSkill( iSlotIdx ) )
    if not pSobSkill:
        return False

    pSobSkillIcon = CNtlSobSkillIcon( pSobSkill.GetIcon() )

    if not pSobSkillIcon.IsUsePossible():
        return False

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    pTable = pSobSkillAttr.GetSkillTbl()

    # Put the appropriate target according to the type to be applied.
    hTarget: "SERIAL_HANDLE" = None
    if pTable.byApply_Target == DBO_SKILL_APPLY_TARGET_SELF:
        hTarget = pSobPet.GetSerialID()
    elif pTable.byApply_Target == DBO_SKILL_APPLY_TARGET_ENEMY:
        hTarget = m_hBattleSerialId
    elif pTable.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE:
        hTarget = pSobPet.GetOwnerID()
    elif pTable.byApply_Target == DBO_SKILL_APPLY_TARGET_PARTY:  # Party
        hTarget = pSobPet.GetSerialID()
    else:
        DBO_WARNING_MESSAGE("Unknown apply target type: " << pTable.byApply_Target)

    return pSobSkillIcon.Use( hTarget, INVALID_BYTE )


#
# \brief SkillContainer의 iSlotIdx번째 위치한 스킬이 AI의 판단 조건이 되는지 확인한다.
# \param iSlotIdx	(RwInt32) 스킬 슬롯
# \return TRUE: 사용한다. FALSE: 사용하지 않는다.
def IsThinkingUseSkill(self, iSlotIdx) -> "RwBool":
    if iSlotIdx >= NTL_MAX_NPC_HAVE_SKILL:
        return False

    pSobPet = CNtlSobPet( GetActor() )
    pSkillContainer = pSobPet.GetSkillContainer()

    # 스킬 컨테이너에 스킬이 없다면 사용한다고 판단을 내릴 수 없다.
    if pSkillContainer.GetSkillCount() < iSlotIdx:
        return False

    # Skill 의 AI Basis Time 을 확인하여 아직 판단할 타임이 아니라면 스킬을 사용하지 않는다.
    if m_fSkillTimer[iSlotIdx] < pSkillContainer.GetSkillUseTime( iSlotIdx ):
        return False

    # 타임 초기화
    ResetSkillTimer( iSlotIdx )

    # Basis 확인
    byUseBasis = pSkillContainer.GetSkillUseBasis( iSlotIdx )

    # enum eSKILLPRIORITY ( NtlSkill.h )
    match byUseBasis:
        case SKILLPRIORITY_CALL:
            case SKILLPRIORITY_START:
                case SKILLPRIORITY_FAINTING:  # CALL, START, FAINTING 사용안함
                    return False

        case SKILLPRIORITY_LP:  # 자기 자신의 LP 의 조건과 일치한다면 무조건 사용
            wUseLp = pSkillContainer.GetSkillUseLp( iSlotIdx )

            pAttr = CNtlSobPetAttr( pSobPet.GetSobAttr() )

            # 현재 펫의 LP 정보
            fLpRate = ( pAttr.GetLp() / pAttr.GetMaxLp()) * 100.0

            # 현재 펫의 LP보다 사용 조건이 맞지 않는다면 사용하지 않는다.
            if wUseLp < fLpRate:
                return False
        break

        case SKILLPRIORITY_GIVE:  # 주인의 LP 수치가 조건을 만족한다면 무조건 사용
            wUseLp = pSkillContainer.GetSkillUseLp( iSlotIdx )

            pSobPlayer = CNtlSobPlayer(GetNtlSobManager().GetSobObject(pSobPet.GetOwnerID()))
            pSobPlayerAttr = CNtlSobPlayerAttr(pSobPlayer.GetSobAttr())

            # 현재 주인의 LP 정보
            fLpRate = ( pSobPlayerAttr.GetLp() / pSobPlayerAttr.GetMaxLp() ) * 100.0

            if wUseLp < fLpRate:
                return False
        break

        case SKILLPRIORITY_TIME:
            wUseTime = pSkillContainer.GetSkillUseLp( iSlotIdx )

            iRate = rand()%100

            # 확률 발동
            if iRate > wUseTime:
                return False

        break
        case _:  # Table Data의 이상
            return False

    # 스킬의 AI 조건은 만족했으니 스킬을 사용할 수 있는 상태인지 아닌지 확인한다.
    pSobSkill = pSkillContainer.GetSkill( iSlotIdx )
    pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
    pSkillTbl = pSobSkillAttr.GetSkillTbl()

    # 사용 가능한 EP가 안됨
    if Logic_GetEp( pSobPet ) < pSkillTbl.wRequire_EP:
        return False

    pSobSkillIcon = CNtlSobSkillIcon(pSobSkill.GetIcon())

    # 쿨타임 중
    if pSobSkillIcon.GetIconState() != CNtlSobSkillIcon.ICON_STATE_USEABLE:
        return False

    return True

def JumpPosition(self) -> None:
    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return

    vActorPos = pActor.GetPosition()
    vOwnerPos = pOwnerActor.GetPosition()

    vActorPos = vOwnerPos

    vOwnerDir = pOwnerActor.GetDirection()
    RwV3dScale(vOwnerDir, vOwnerDir, -1.0)

    fRadius = Logic_GetRadius(pOwnerActor)

    vActorPos.x += vOwnerDir.x * NtlRandomNumber(fRadius+2.0, fRadius+4.0)
    vActorPos.y = vOwnerPos.y
    vActorPos.z += vOwnerDir.z * NtlRandomNumber(fRadius+2.0, fRadius+4.0)

    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(pActor, vActorPos, sHStuff)
    vActorPos.y = sHStuff.fFinialHeight

    pActor.SetPosition(vActorPos)

    #	ClearOwnerTrace();

def SearchFightingTarget(self) -> "SERIAL_HANDLE":
    # 1. owner를 가장 최근에 공격한 target을 찾는다.
    # 2. owner의 target을 찾는다.
    # 3. 없으면 공격하지 않는다.

    pActor = GetActor()
    pOwnerActor = CNtlSobActor( GetNtlSobManager().GetSobObject(pActor.GetOwnerID()) )
    if pOwnerActor == None:
        return INVALID_SERIAL_ID

    hTargetSerialId = Logic_GetActorTargetSerialId(pOwnerActor)
    hHurtSerialId = pOwnerActor.GetFinialHurtSerialId()

    if hHurtSerialId != INVALID_SERIAL_ID:
        pAttackActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hHurtSerialId) )
        if pAttackActor:
            if Logic_IsEnemyTagetFromPetActor(pActor, hHurtSerialId):
                return hHurtSerialId

    if hTargetSerialId != INVALID_SERIAL_ID:
        if Logic_IsEnemyTagetFromPetActor(pActor, hTargetSerialId):
            return hTargetSerialId

    return INVALID_SERIAL_ID

def IsKeepBattle(self) -> "RwBool":
    fDist = GetDistanceOwner()
    if fDist >= NTL_SUMMON_PET_RESET_POSITION_DIST*0.9:
        m_bCompulsoryAttack = False
        return False

    if m_bCompulsoryAttack:
        pTarActor = CNtlSobActor( GetNtlSobManager().GetSobObject(m_hBattleSerialId) )
        if pTarActor == None:
            m_bCompulsoryAttack = False
            return False

        if pTarActor.IsDie():
            m_bCompulsoryAttack = False
            return False

        return True

    pCharActAgent = CNtlFSMCharActAgent( m_pController.GetAgent() )
    if not pCharActAgent.IsFightingMode():
        return False

    uiStateId = GetActorStateId()
    if uiStateId == NTL_FSMSID_IDLE:
        return False

    return True

def IsPathCollision(self, vStart, vDir, fLen) -> "RwBool":
    line: "RwLine" = None
    line.start = vStart
    line.start.y += 0.5

    line.end.x = vStart.x + vDir.x * fLen
    line.end.y = vStart.y + 0.5
    line.end.z = vStart.z + vDir.z * fLen

    sPickInfo: "SWorldPickInfo" = None

    sPickInfo.pPLEntity = None
    sPickInfo.pAtomic = None
    sPickInfo.fMinDist = RwRealMAXVAL

    return Collision_WorldIntersectionObject(line, sPickInfo)

def GetPathFinding(self) -> "RwV3d":
    PET_AI_PATHFIND_DIST = 7.0

    pActor = GetActor()
    vDir = pActor.GetDirection()

    mat: "RwMatrix" = None
    CNtlMath.MathRwMatrixAssign(mat, CNtlPLGlobal.m_vZeroV3, vDir)

    RwV3dScale(vDir, vDir, -1.0)

    vPos = pActor.GetPosition()

    RwV3d vStart1, vStart2
    RwV3dAssignMacro(vStart1, vPos)
    RwV3dAssignMacro(vStart2, vPos)

    vStart1.x += vDir.x * 0.5
    vStart1.z += vDir.z * 0.5

    vStart2.x += vDir.x * 1.5
    vStart2.z += vDir.z * 1.5

    RwV3d vLineDir, vSearchDestPos1, vSearchDestPos2

    if rand() % 2:
        RwV3dAssignMacro(vLineDir, mat.right)

        vSearchDestPos1.x = vStart1.x + mat.right.x * PET_AI_PATHFIND_DIST
        vSearchDestPos1.y = vStart1.y
        vSearchDestPos1.z = vStart1.z + mat.right.z * PET_AI_PATHFIND_DIST

        vSearchDestPos2.x = vStart1.x - mat.right.x * PET_AI_PATHFIND_DIST
        vSearchDestPos2.y = vStart1.y
        vSearchDestPos2.z = vStart1.z - mat.right.z * PET_AI_PATHFIND_DIST
    else:
        RwV3dScale(vLineDir, mat.right, -1.0)

        vSearchDestPos1.x = vStart1.x - mat.right.x * PET_AI_PATHFIND_DIST
        vSearchDestPos1.y = vStart1.y
        vSearchDestPos1.z = vStart1.z - mat.right.z * PET_AI_PATHFIND_DIST

        vSearchDestPos2.x = vStart1.x + mat.right.x * PET_AI_PATHFIND_DIST
        vSearchDestPos2.y = vStart1.y
        vSearchDestPos2.z = vStart1.z + mat.right.z * PET_AI_PATHFIND_DIST

    bCollision1 = IsPathCollision(vStart1, vLineDir, PET_AI_PATHFIND_DIST)
    bCollision2 = IsPathCollision(vStart2, vLineDir, PET_AI_PATHFIND_DIST)

    if not bCollision1 and not bCollision2:
        return vSearchDestPos1

    return vSearchDestPos2

def EventGeneratorCollisionAvoid(self) -> None:
    pActor = GetActor()
    pBeData = CNtlBeCharData(pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pMoveStuff.byMoveResult = 0

    vPos = pActor.GetPosition()
    vDestPos = GetPathFinding()

    CNtlSLEventGenerator.SobDestMove(pActor.GetSerialID(), NTL_MOVEFORM_GROUND, vPos, vDestPos, 0)
    API_GetSLPacketGenerator().SendMouseMove(vPos, vDestPos, pActor.GetServerSyncAvatarType())

def EventGeneratorFollowState(self) -> None:
    pActor = GetActor()
    fFollowRange = Logic_GetAttackRange(pActor, m_hBattleSerialId)

    vPos = pActor.GetPosition()
    CNtlSLEventGenerator.SobFollowMove(GetActor().GetSerialID(), pActor.GetOwnerID(), NTL_MOVE_FLAG_RUN, vPos, fFollowRange, DBO_MOVE_FOLLOW_FRIENDLY, 0)


def EventGeneratorAttackFollowState(self) -> None:
    pActor = GetActor()
    fFollowRange = Logic_GetAttackRange(pActor, m_hBattleSerialId)

    pPlayerController = CNtlFSMPlayerController( m_pController )
    pSyncMsgAttackBegin = pPlayerController.GetFSMSyncMsgAttackBegin()
    pSyncMsgAttackBegin.SetTargetSerialId(m_hBattleSerialId)

    # Battle Mode
    m_bCompulsoryAttack = True

    vPos = pActor.GetPosition()
    CNtlSLEventGenerator.SobFollowMove(GetActor().GetSerialID(), m_hBattleSerialId, NTL_MOVE_FLAG_RUN, vPos, fFollowRange, DBO_MOVE_FOLLOW_AUTO_ATTACK, 0)


def UserCommandAttack(self, hTargetSerialId) -> None:
    if m_hBattleSerialId == hTargetSerialId:
        return

    m_hBattleSerialId = hTargetSerialId

    ChangeState(ESPS_BATTLE, True)
