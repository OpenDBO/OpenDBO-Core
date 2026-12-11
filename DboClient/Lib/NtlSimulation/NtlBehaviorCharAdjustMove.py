# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharAdjustMove.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharAdjustMove.cpp` (376 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlBehaviorCharAdjustMove import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# simulation
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlFSMLayer import *  # noqa: F403 (it is fine)
from NtlFSMCharActAgent import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_CHAR_GROUNDADJUSTMOVE)
        SetBehaviorName(NTL_BENAME_CHAR_GROUNDADJUSTMOVE)

        m_bSlidingAdjust = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    if IsNotAdjustMove():
        Finish()
        return

    memcpy(m_MoveStuff, pMoveStuff, len(SMoveStuff))

    m_vAdjustDir = m_MoveStuff.vDest - m_pActor.GetPosition()
    m_vAdjustDir.y = 0.0
    fLen = RwV3dLength(m_vAdjustDir)

    fSpeed = Logic_GetFrontRunSpeed(m_pActor)

    # Interpolates only when the difference is smaller than twice the run speed, and jumps when the difference is exceeded.
    if fLen < fSpeed * 2.0:
        RwV3dNormalize(m_vAdjustDir, m_vAdjustDir)
        m_pActor.SetDirection(m_MoveStuff.vDir)
        m_bSlidingAdjust = True

    SetAnim()

    # 나중에 base class enter를 호출한다.
    CNtlBehaviorBase.Enter()


def Exit(self) -> None:
    if not IsFinish():
        pass  # TODO(snake): port the rest of this
        #Behavior_AdjustPositionJumping(m_pActor, &m_MoveStuff.vDest);

    CNtlBehaviorBase.Exit()

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    if m_bSlidingAdjust:
        vNewPos = m_pActor.GetPosition()
        vSub = m_MoveStuff.vDest - m_pActor.GetPosition()
        vSub.y = 0.0

        fCurrLen = RwV3dLength(vSub)
        fSpeed = (m_MoveStuff.byMoveFlags == NTL_MOVE_B) ? Logic_GetBackSpeed(m_pActor) : Logic_GetFrontRunSpeed(m_pActor)

        vDelta = m_vAdjustDir * fSpeed * fElapsed
        fDeltaLen = RwV3dLength(vDelta)

        if fDeltaLen < fCurrLen:
            vNewPos += vDelta

            Logic_GetWorldHeight(m_pActor, vNewPos, m_sHStuff)
            vNewPos.y = m_sHStuff.fFinialHeight
            m_pActor.SetPosition(vNewPos)
        else:
            vNewPos = m_MoveStuff.vDest
            Logic_GetWorldHeight(m_pActor, vNewPos, m_sHStuff)
            vNewPos.y = m_sHStuff.fFinialHeight
            m_pActor.SetPosition(vNewPos)

            Finish()
    else:
        Behavior_AdjustPositionJumping(m_pActor, m_MoveStuff.vDest)
        m_pActor.SetDirection(m_MoveStuff.vDir)

        Finish()

def UpdateData(self) -> None:
    CNtlBehaviorBase.UpdateData()

def SetAnim(self) -> None:
    if m_MoveStuff.byMoveFlags == NTL_MOVE_NONE:
        return

    pSobProxy = CNtlSobCharProxy(m_pActor.GetSobProxy())
    uiCurrAnimKey = pSobProxy.GetBaseAnimationKey()
    uiNextAnimKey = 0
    sHStuff: "SWorldHeightStuff" = None

    pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

    if m_MoveStuff.byMoveFlags == NTL_MOVE_F or m_MoveStuff.byMoveFlags == NTL_MOVE_F_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_F_TURN_R:
        if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), sHStuff):
            uiNextAnimKey = SWIM_FRONT
        elif Logic_IsTransformGreatNamek(m_pActor):  # 변신시
            uiNextAnimKey = TRANS_RUN_FRONT
        elif Logic_IsTransformSpinAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif Logic_IsTransformRollingAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            uiNextAnimKey = NML_STAFF_FRONT_RUN
        else:
            uiNextAnimKey = RUN_FRONT

    elif m_MoveStuff.byMoveFlags == NTL_MOVE_B or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_B_TURN_R:
        if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), sHStuff):
            uiNextAnimKey = SWIM_BACK
        elif Logic_IsTransformGreatNamek(m_pActor):  # 변신시
            uiNextAnimKey = TRANS_RUN_BACK
        elif Logic_IsTransformSpinAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif Logic_IsTransformRollingAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif pItemTblData and Logic_IsEquipedStaffWeapon(pItemTblData):
            uiNextAnimKey = NML_STAFF_BACK_RUN
        else:
            uiNextAnimKey = RUN_BACK
    elif m_MoveStuff.byMoveFlags == NTL_MOVE_L or m_MoveStuff.byMoveFlags == NTL_MOVE_L_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_L_TURN_R:
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

        if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), sHStuff):
            uiNextAnimKey = SWIM_FRONT
        elif Logic_IsTransformGreatNamek(m_pActor):  # 변신시
            uiNextAnimKey = TRANS_RUN_FRONT
        elif Logic_IsTransformSpinAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif Logic_IsTransformRollingAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        else:
            uiNextAnimKey = NML_MOVE_LEFT
    elif m_MoveStuff.byMoveFlags == NTL_MOVE_R or m_MoveStuff.byMoveFlags == NTL_MOVE_R_TURN_L or m_MoveStuff.byMoveFlags == NTL_MOVE_R_TURN_R:
        pItemTblData = Logic_GetEquipedWeaponItemTableData(m_pActor)

        if Logic_IsSwimmingActor(m_pActor, m_pActor.GetPosition(), sHStuff):
            uiNextAnimKey = SWIM_FRONT
        elif Logic_IsTransformGreatNamek(m_pActor):  # 변신시
            uiNextAnimKey = TRANS_RUN_FRONT
        elif Logic_IsTransformSpinAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        elif Logic_IsTransformRollingAttack(m_pActor):
            uiNextAnimKey = TRANS_IDLE
        else:
            uiNextAnimKey = NML_MOVE_RIGHT

    #DBO_WARNING_MESSAGE("m_MoveStuff.byMoveFlags: " << m_MoveStuff.byMoveFlags << " animKey: " << uiNextAnimKey);

    if uiNextAnimKey > 0 and uiCurrAnimKey != uiNextAnimKey:
        pSobProxy.SetBaseAnimation(uiNextAnimKey)

def IsNotAdjustMove(self) -> "RwBool":
    pBeData = CNtlBeCharData(m_pActor.GetBehaviorData())
    pMoveStuff = pBeData.GetMoveStuff()
    pJumpStuff = pBeData.GetJumpStuff()

    if pMoveStuff.byMoveFlags == NTL_MOVE_NONE or pMoveStuff.byMoveFlags == NTL_MOVE_TURN_L or pMoveStuff.byMoveFlags == NTL_MOVE_TURN_R or (pMoveStuff.byMoveFlags >= NTL_MOVE_L_TURN_L_JUMP and pMoveStuff.byMoveFlags <= NTL_MOVE_B_TURN_R_JUMP):
        return True
    elif pJumpStuff.eState != JUMPSTATE_NONE:  #/< Do not adjust after jumping.
        pJumpStuff.eState = JUMPSTATE_NONE
        return True

    return False

#////////////////////////////////////////////////////////////////////////
def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetBehaviorId(NTL_BEID_CHAR_BATTLE_ADJUST_MOVE)
        SetBehaviorName(NTL_BENAME_BATTLE_ADJUST_MOVE)

        m_vDest = ZeroAxis
        m_byAdjustState = ADJUST_STATE_SLIDE

        # idle until a state starts it
        Finish()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    if not m_pActor:
        Finish()
        return

    uiClassId = m_pActor.GetClassID()
    if uiClassId != SLCLASS_PLAYER and uiClassId != SLCLASS_AVATAR and uiClassId != SLCLASS_PET:
        Finish()
        return

    pFSMLayer = m_pActor.GetFSMLayer()
    pCharActAgent = pFSMLayer ? CNtlFSMCharActAgent(pFSMLayer.GetFSMAgent()) : None
    if not pCharActAgent:
        Finish()
        return

    m_vDest = pCharActAgent.GetServerPosition()

    vSub = m_vDest - m_pActor.GetPosition()
    fLen = RwV3dLength(vSub)

    # slide when it is less than two seconds of running away, otherwise jump there
    if Logic_GetFrontRunSpeed(m_pActor) * 2.0 >= fLen:
        m_byAdjustState = ADJUST_STATE_SLIDE
    else:
        m_byAdjustState = ADJUST_STATE_WAIT

    m_bFinish = False

def Exit(self) -> None:
    CNtlBehaviorBase.Exit()

    Finish()

def Update(self, fElapsed) -> None:
    if IsFinish():
        return

    if m_byAdjustState == ADJUST_STATE_WAIT:
        m_byAdjustState = ADJUST_STATE_JUMP
        return

    if m_byAdjustState == ADJUST_STATE_JUMP:
        SetAdjustPosition(m_vDest)
        Finish()
        return

    vPos = m_pActor.GetPosition()
    vDir = m_vDest - vPos
    vDir.y = 0.0
    fLen = RwV3dLength(vDir)
    if fLen > 0.0:
        RwV3dScale(vDir, vDir, 1.0 / fLen)

    vDelta = vDir * (Logic_GetFrontRunSpeed(m_pActor) * fElapsed)
    fDeltaLen = RwV3dLength(vDelta)

    if fLen <= 0.01 or fDeltaLen >= fLen:
        Finish()
        SetAdjustPosition(m_vDest)
        return

    vPos += vDelta
    SetAdjustPosition(vPos)

def SetAdjustPosition(self, vPos) -> None:
    sHStuff: "SWorldHeightStuff" = None
    Logic_GetWorldHeight(m_pActor, vPos, sHStuff)
    vPos.y = sHStuff.fFinialHeight

    m_pActor.SetPosition(vPos)
