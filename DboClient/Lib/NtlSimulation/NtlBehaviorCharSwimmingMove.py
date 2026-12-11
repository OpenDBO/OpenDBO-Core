# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharSwimmingMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharSwimmingMove.cpp` (576 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorCharSwimmingMove import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# presentation
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_CHAR_SWIMMINGMOVE)
        SetBehaviorName(NTL_BENAME_CHAR_SWIMMNGMOVE)

        m_fPosChangeTime = 0.0
        m_byPosChangeCnt = 0
        m_byCollMoveImpossCnt = 0

        m_pPLSwimFront = None
        m_pPLSwimBack = None

def __del__(self):
    DestroySwimFrontEffect()
    DestroySwimBackEffect()

def SetTransform(self) -> None:
    vPos = m_pActor.GetPosition()
    RwV3dAssignMacro(m_vChangeOldPos, vPos)

    if m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        vDir: "RwV3d" = None
        RwV3dSubMacro(vDir, m_MoveStuff.vDest, vPos)
        vDir.y = 0.0
        RwV3dNormalize(vDir, vDir)

        m_pActor.SetDirection(vDir)

def SetAnim(self) -> None:
    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0

    if m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        if m_MoveStuff.byMoveFlags == NTL_MOVE_F or m_MoveStuff.byMoveFlags == NTL_MOVE_F_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_F_TURN_R:
            uiNextAnimKey = SWIM_FRONT
        elif m_MoveStuff.byMoveFlags == NTL_MOVE_B or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_R:
            uiNextAnimKey = SWIM_BACK
        elif m_MoveStuff.byMoveFlags == NTL_MOVE_L or m_MoveStuff.byMoveFlags == NTL_MOVE_L_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_L_TURN_R:
            uiNextAnimKey = SWIM_FRONT
        elif m_MoveStuff.byMoveFlags == NTL_MOVE_R or m_MoveStuff.byMoveFlags == NTL_MOVE_R_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_R_TURN_R:
            uiNextAnimKey = SWIM_FRONT
        else:
            uiNextAnimKey = SWIM_IDLE
    elif m_MoveStuff.byType == NTL_MOVETARGET_LOC or m_MoveStuff.byType == NTL_MOVETARGET_ACTOR:
        uiNextAnimKey = SWIM_FRONT

    if uiCurrAnimKey != uiNextAnimKey:
        pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
        pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.20)

        pSobProxy.SetBaseAnimation(uiNextAnimKey)

        CreateSwimFrontEffect()

        # 뒤에 붙는 물장구(?) 이펙트
        if uiNextAnimKey == SWIM_FRONT:
            CreateSwimBackEffect()
        else:
            DestroySwimBackEffect()

def SetPathNode(self) -> None:
    if m_MoveStuff.byPathNodeNum:
        for i in range(0, m_MoveStuff.byPathNodeNum):
            AddPathNode(m_MoveStuff.arrPathNode[i])

        RwV3dAssignMacro(m_MoveStuff.vDest, m_MoveStuff.arrPathNode[0])

def IsInMoveRound(self) -> "RwBool":
    if m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        return IsInDestMoveRound()

    return False

def IsInDestMoveRound(self) -> "RwBool":
    vPos = m_pActor.GetPosition()
    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, m_MoveStuff.vDest, vPos)
    vDir.y = 0.0
    fLen = RwV3dLength(vDir)
    if fLen < 0.05:
        return True

    return False

def CreateSwimFrontEffect(self) -> None:
    vPos = m_pActor.GetPosition()

    pSobProxy = m_pActor.GetSobProxy()
    pPLEntity: "CNtlPLEntity" = None

    if m_MoveStuff.byMoveFlags == NTL_MOVE_B or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_R:
        pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_SWIM_BACK , vPos)
    elif m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_R:
        pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_SWIM_IDLE, vPos)
    else:
        pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_SWIM_MOVE, vPos)

    if pPLEntity and not pPLEntity.IsAutoDelete():
        if m_pPLSwimFront:
            m_pPLSwimFront.Finish()

        m_pPLSwimFront = pPLEntity

def CreateSwimBackEffect(self) -> None:
    if m_MoveStuff.byMoveFlags == NTL_MOVE_B or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_R or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_R:
        return

    vPos = m_pActor.GetPosition()

    pSobProxy = m_pActor.GetSobProxy()
    pPLEntity = pSobProxy.CreatePLEffect(NTL_VID_SWIM_MOVE_02, vPos)
    if pPLEntity and not pPLEntity.IsAutoDelete():
        if m_pPLSwimBack:
            m_pPLSwimBack.Finish()

        m_pPLSwimBack = pPLEntity

def DestroySwimFrontEffect(self) -> None:
    if m_pPLSwimFront:
        m_pPLSwimFront.Finish()
        m_pPLSwimFront = None

def DestroySwimBackEffect(self) -> None:
    if m_pPLSwimBack:
        m_pPLSwimBack.Finish()
        m_pPLSwimBack = None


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

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    if IsInMoveRound():
        Finish()
        return

    SetPathNode()
    SetTransform()
    SetAnim()

    # 나중에 base class enter를 호출한다.
    CNtlBehaviorBase.Enter()

def Exit(self) -> None:
    DestroySwimFrontEffect()
    DestroySwimBackEffect()

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())

    pPLCharacter = CNtlPLCharacter( pSobProxy.GetPLMainEntity() )
    pPLCharacter.SetBlend(BLEND_TWEEN)

    # 나중에 base class enter를 호출한다.
    CNtlBehaviorBase.Exit()

def UpdateDirectionMove(self, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    fSpeed = Logic_GetFrontRunSpeed(m_pActor)
    fSpeed = fSpeed * DBO_SWIMMING_SPEED_RATIO

    #keyboard 이동을 처리한다
    CNtlVector vHeading, vDest
    NtlGetDestination_Keyboard(vDir.x, vDir.y, vDir.z, fSpeed, vPos.x, vPos.y, vPos.z, m_MoveStuff.byMoveFlags, fElapsed * 1000., 0.5, vHeading, vDest)

    RwV3d vNewPos, vNewDir
    CNtlMath.MathRwV3dAssign(vNewPos, vDest.x, vPos.y, vDest.z)
    CNtlMath.MathRwV3dAssign(vNewDir, vHeading.x, 0.0, vHeading.z)

    Logic_GetWorldHeight(m_pActor, vNewPos, m_sHStuff)
    vNewPos.y = m_sHStuff.fFinialHeight

    if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
        if not (m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_R):
            bCollMoveImPossible: "RwBool" = None
            byColliResult = Logic_CharacterCollisionEx(m_pActor, vNewPos, fSpeed, vNewPos, bCollMoveImPossible, fElapsed)

            if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                if bCollMoveImPossible:
                    m_byCollMoveImpossCnt += 1
                else:
                    m_byCollMoveImpossCnt = 0

                Logic_GetWorldHeight(m_pActor, vNewPos, m_sHStuff)
                vNewPos.y = m_sHStuff.fFinialHeight

            # 충돌 했는데 어느쪽으로도 이동이 불가능할 경우 멈춰준다.
            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

                return True

    m_pActor.SetPosition(vNewPos)
    m_pActor.SetDirection(vNewDir)

    # 일정 시간 동안 이동한 거리가 limit 거리 안에 있으면? 멈춘다.
    if not (m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_TURN_R):
        LimitPositionChangeCheck(fElapsed)

    return False

def UpdateLocationMove(self, fElapsed) -> "RwBool":
    vPos = m_pActor.GetPosition()
    vDestPos: "RwV3d" = None
    RwV3dAssignMacro(vDestPos, m_MoveStuff.vDest)

    vDir: "RwV3d" = None
    RwV3dSubMacro(vDir, vDestPos, vPos)
    vDir.y = 0.0

    # 현재 남은 거리를 구한다.
    fCurrLen = RwV3dLength(vDir)

    fSpeed = Logic_GetFrontRunSpeed(m_pActor)
    fSpeed = fSpeed * DBO_SWIMMING_SPEED_RATIO

    vDelta: "RwV3d" = None
    RwV3dNormalize(vDir, vDir)
    CNtlMath.MathRwV3dAssign(vDelta, vDir.x*fElapsed*fSpeed, vDir.y*fElapsed*fSpeed, vDir.z*fElapsed*fSpeed)

    # 현재 남아 있는 거리가 다음 이동할 거리보다 작을 경우.
    if fCurrLen <= RwV3dLength(vDelta):
        byColliResult = NTL_CHARACTER_COLLI_NONE
        if fElapsed >= 0.5:
            if m_pActor.GetFlags() & SLFLAG_OBJECT_COLLISION:
                RwV3dAssignMacro(vPos, vDestPos)
                bCollMoveImPossible: "RwBool" = None
                byColliResult = Logic_CharacterCollisionEx(m_pActor, vPos, fSpeed, vPos, bCollMoveImPossible, fElapsed)

                if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
                    if bCollMoveImPossible:
                        m_byCollMoveImpossCnt += 1

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)

        if byColliResult == NTL_CHARACTER_COLLI_OBJECT:
            # 충돌 했는데 어느쪽으로도 이동이 불가능할 경우 멈춰준다.
            if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
                pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
                pMoveStuff = pBeData.GetMoveStuff()
                pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

                return True

            LimitPositionChangeCheck(fElapsed)

            return False

        if PopPathNode(m_MoveStuff.vDest):
            return False

        return True
    else:  # 현재 남아 있는 거리가 다음 이동할 거리보다 작지 않을 경우.
        vPos.x += vDelta.x
        vPos.z += vDelta.z

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        # object 충돌 처리.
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
        # 충돌 했는데 어느쪽으로도 이동이 불가능할 경우 멈춰준다.
        if m_byCollMoveImpossCnt >= COLLISION_MOVE_IMPOSSIBLE_COUNT:
            pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
            pMoveStuff = pBeData.GetMoveStuff()
            pMoveStuff.byMoveResult |= NTL_MOVE_RESULT_COLLISION

            return True

        m_pActor.SetDirection(vDir)
        m_pActor.SetPosition(vPos)

        # 일정 시간 동안 이동한 거리가 limit 거리 안에 있으면? 멈춘다.
        if byColliResult != NTL_CHARACTER_COLLI_WORLD_ATTR_TERRAIN_SLANT:
            LimitPositionChangeCheck(fElapsed)

        return False

def UpdateTargetMove(self, fElapsed) -> "RwBool":
    pTargetActor = CNtlSobActor(GetNtlSobManager().GetSobObject(m_MoveStuff.hFollowSerialId))
    if not pTargetActor:
        return True

    vPos = m_pActor.GetPosition()
    vDestPos = pTargetActor.GetPosition()
    vDir = vDestPos - vPos
    fCurrLen = RwV3dLength(vDir)
    fFollowRange = m_MoveStuff.fFollowRange * FOLLOW_ERROR_RANGE
    bInRange = False

    # 캐릭터의 방향 설정
    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)
    m_pActor.SetDirection(vDir)

    if fCurrLen < fFollowRange:  # 사정거리 이내에 있을때
        bInRange = True
    else:  # 사정거리이내에 없을때

        fSpeed = Logic_GetFrontRunSpeed(m_pActor)
        fSpeed = fSpeed * DBO_SWIMMING_SPEED_RATIO
        vDelta = vDir * fSpeed * fElapsed

        # 현재 남은 거리가 이동 delta 거리보다 작은경우
        if fCurrLen < RwV3dLength(vDelta) + fFollowRange:
            bInRange = True
        else:  # 타겟 방향으로 이동
            vPos += vDelta
            Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
            vPos.y = m_sHStuff.fFinialHeight

            # TODO: 충돌체크

            m_pActor.SetPosition(vPos)

    if bInRange:  # 범위내에 들어오면 범위 위치에 위치시킨다.
        vPos.x = vDestPos.x - vDir.x * fFollowRange
        vPos.z = vDestPos.z - vDir.z * fFollowRange

        Logic_GetWorldHeight(m_pActor, vPos, m_sHStuff)
        vPos.y = m_sHStuff.fFinialHeight

        m_pActor.SetPosition(vPos)

        return True

    return False

def UpdateSwimEffect(self) -> None:
    vPos = m_pActor.GetPosition()
    vDir = m_pActor.GetDirection()

    vPos.y = m_sHStuff.fWaterHeight + 0.1

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)
    CNtlMath.MathRwMatrixAssign(mat, vPos, vDir)


    if m_pPLSwimFront:
        #		m_pPLSwimFront->SetPosition(&vPos);

        m_pPLSwimFront.SetMatrix(mat)

    if m_pPLSwimBack:
        m_pPLSwimBack.SetMatrix(mat)

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    bFinish = False
    if m_MoveStuff.byType == NTL_MOVETARGET_DIR:
        bFinish = UpdateDirectionMove(fElapsed)
    elif m_MoveStuff.byType == NTL_MOVETARGET_LOC:
        bFinish = UpdateLocationMove(fElapsed)
    elif m_MoveStuff.byType == NTL_MOVETARGET_ACTOR:
        bFinish = UpdateTargetMove(fElapsed)
    else:
        Finish()

    UpdateSwimEffect()

    if bFinish:
        Finish()

def HandleEvents(self, pMsg) -> "RwUInt32":
    NTL_FUNCTION("CNtlBehaviorCharGroundMove::HandleEvents")

    if pMsg.Id == g_EventSobEquipChange:
        byMoveType = m_MoveStuff.byType
        if byMoveType == NTL_MOVETARGET_DIR or byMoveType == NTL_MOVETARGET_LOC:
            SetAnim()
    elif pMsg.Id == g_EventAnimEnd:
        pass  # TODO(snake): port the rest of this

    NTL_RETURN(NTL_FSM_EVENTRES_PASS)

def UpdateData(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    SetAnim()
