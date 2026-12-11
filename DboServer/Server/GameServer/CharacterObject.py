# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterObject.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/CharacterObject.cpp` (730 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CharacterObject import *  # noqa: F403 (it is fine)
from char import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlSvrMath import *  # noqa: F403 (it is fine)
from battle import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)



def __init__(self, eObjType):
    super().__init__()  # was a C++ initializer list: CMoveableObject(eObjType)
    Init()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()



def Create(self, eAirState) -> "bool":
    if CMoveableObject.Create():
        m_pStateManager = CreateStateManager(eAirState)
        m_pSkillManager = CreateSkillManager()
        m_pBuffManager = CreateBuffManager()
        m_pCharacterAtt = CreateCharAttManager()

        return True

    return False


def Destroy(self) -> None:
    if IsInitialized():
        ERR_LOG(LOG_GENERAL, "IMPORTANT-ERROR: TRYING TO DELETE INITIALIZED CHARACTEROBJECT")

    SAFE_DELETE(m_pStateManager)
    SAFE_DELETE(m_pSkillManager)
    SAFE_DELETE(m_pBuffManager)
    SAFE_DELETE(m_pCharacterAtt)


def Init(self) -> None:
    m_byLevel = 0
    m_curAP = 0
    m_curLP = 0
    m_dwEXP = 0
    m_dwZeni = 0
    m_wCurEP = 0

    m_dwLpEpEventID = INVALID_DWORD

    m_pTbldat = None
    m_tblidx = INVALID_TBLIDX
    m_fScale = 0.0
    m_fObjectRadius = 0.0

    m_pStateManager = None
    m_pSkillManager = None
    m_pBuffManager = None
    m_pCharacterAtt = None
    m_pAniTbldat = None
    m_bFightMode = False
    m_bAttackProgress = False
    m_dwNextAttackTime = 0
    m_dwSkillBlockTime = 0
    m_bAlreadyFainted = False
    m_bNeedToIgnoreDistance = False
    m_byImmortalMode = eIMMORTAL_MODE_OFF

    m_byCurRPBall = 0
    m_byMaxRPBall = 0

    m_hTarget = INVALID_HOBJECT

    m_byChainSequence = 0

    m_fWalkSpeedBeforeBlock = 0.0
    m_fRunSpeedBeforeBlock = 0.0



def TickProcess(self, dwTickDiff, fMultiple) -> None:
    #info: if we process state before skills, then it can happen that some skills will do not have any effect when the affecting and state time is the same (example: both 1000 ms) because state will leave first
    if m_pSkillManager:
        m_pSkillManager.TickProcess(dwTickDiff)

    m_pStateManager.OnUpdate(dwTickDiff, fMultiple)

    if m_pBuffManager:
        m_pBuffManager.TickProcess(dwTickDiff)

    #if (IsNPC() || IsMonster()/*|| GetTblidx() == 4512107 || GetID() == 2020040 || IsNPC()*/)
    #{
    #	ERR_LOG(LOG_GENERAL, "Update Obj %u, ID %u, Tblidx %u, WorldID %u, WorldTblidx %u, loc %f %f %f", GetObjType(), GetID(), GetTblidx(), GetWorldID(), GetWorldTblidx(), GetCurLoc().x, GetCurLoc().y, GetCurLoc().z);
    #}

    #if (IsPC() || (IsMonster() && GetTblidx() == 3411215))
    CMoveableObject.TickProcess(dwTickDiff, fMultiple)

    if GetAttackProgress() and GetFightMode():
        AttackProgress(dwTickDiff, fMultiple)


def Reset(self, eResetType) -> None:
    ChangeTarget(INVALID_HOBJECT)
    m_bFightMode = False
    m_bAttackProgress = False
    m_bNeedToIgnoreDistance = False

    if eResetType == FAINT:
        ResetAlreadyFainted()


def ChangeFightMode(self, bFightMode) -> "bool":
    return SetFightMode(bFightMode)

def ChangeAttackProgress(self, bAttackProgress) -> "bool":
    return SetAttackProgress(bAttackProgress)

def AttackProgress(self, dwTickDiff, fMultiple) -> "bool":  #check if can attack
    app = g_pApp

    if app.GetCurTickCount() < m_dwNextAttackTime:  #check if can attack
        return False
    elif not IsStanding():
        return False
    elif GetAspectStateId() == ASPECTSTATE_SPINNING_ATTACK or GetAspectStateId() == ASPECTSTATE_VEHICLE or GetAspectStateId() == ASPECTSTATE_ROLLING_ATTACK:
        return False
    elif GetStateManager().IsCharCondition(CHARCOND_BATTLE_INABILITY):
        return False

    return True

#--------------------------------------------------------------------------------------//
#		UPDATE LP
#--------------------------------------------------------------------------------------//
def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool":
    if bIncrease:
        return SetCurLP(Dbo_IncreaseDboLp(GetCurLP(), lpDiff, GetMaxLP()))
    else:
        return SetCurLP(Dbo_DecreaseDboLp(GetCurLP(), lpDiff, GetMaxLP()))

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE EP
#--------------------------------------------------------------------------------------//
def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool":
    if bIncrease:
        return SetCurEP(Dbo_IncreaseDboEp(GetCurEP(), wEpDiff, GetMaxEP()))
    else:
        return SetCurEP(Dbo_DecreaseDboEp(GetCurEP(), wEpDiff, GetMaxEP()))

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE RP
#--------------------------------------------------------------------------------------//
def UpdateCurRP(self, wRpDiff, bIncrease, bHitCharge) -> "bool":
    if bIncrease:
        byCurRpBall = GetCurRPBall()

        if byCurRpBall == GetMaxRPBall():
            return False
        else:
            #printf("wRpDiff %u GetCurRP() %u GetCharAtt()->GetMaxRP() %u\n", wRpDiff, GetCurRP(), GetCharAtt()->GetMaxRP());
            if wRpDiff + GetCurRP() < GetCharAtt().GetMaxRP():
                return SetCurRP(UnsignedSafeIncrease<WORD>(GetCurRP(), wRpDiff))
            else:
                nAddRpBall = wRpDiff / GetCharAtt().GetMaxRP()
                if nAddRpBall <= 0:
                    nAddRpBall = 1

                UpdateRpBall(nAddRpBall, True, False)  #increase rp ball

                if GetCurRPBall() == GetMaxRPBall():
                    SetCurRP(0)
                else:
                    SetCurRP((GetCurRP() + wRpDiff) - (nAddRpBall * GetCharAtt().GetMaxRP()))

                return True
    else:
        bRes = SetCurRP(UnsignedSafeDecrease<WORD>(GetCurRP(), wRpDiff))
        if bRes:
            if GetCurRP() == 0 and GetCurRPBall() > 0:
                UpdateRpBall(1, False, False)  #decrease rp ball by one
                SetCurRP(GetCharAtt().GetMaxRP())
        return bRes

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE AP
#--------------------------------------------------------------------------------------//
def UpdateCurAP(self, apDiff, bIncrease) -> "bool":
    if bIncrease:
        return SetCurAP(Dbo_IncreaseDboAp(GetCurAP(), apDiff, GetCharAtt().GetMaxAP()))
    else:
        return SetCurAP(Dbo_DecreaseDboAp(GetCurAP(), apDiff, GetCharAtt().GetMaxAP()))

    return False


#--------------------------------------------------------------------------------------//
#		UPDATE RP BALL
#--------------------------------------------------------------------------------------//
def UpdateRpBall(self, byDiff, bIncrease, bDropByTime) -> "bool":
    if byDiff > 0:
        if bIncrease:
            if m_byCurRPBall < m_byMaxRPBall:
                return SetRPBall(UnsignedSafeIncrease<BYTE>(m_byCurRPBall, byDiff))
        else:
            return SetRPBall(UnsignedSafeDecrease<BYTE>(m_byCurRPBall, byDiff))

    return False


def OnUpdateState(self) -> None:
    CNtlPacket pStatePacket(len(sGU_UPDATE_CHAR_STATE))
    res = pStatePacket.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    GetStateManager().CopyTo(res.sCharState)
    pStatePacket.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
    Broadcast(pStatePacket)

def OnUpdateAspectState(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnUpdateCondition(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_CONDITION))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_CONDITION
    res.handle = GetID()
    res.qwConditionFlag = GetStateManager().GetConditionState()
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_CONDITION))
    Broadcast(packet)



#--------------------------------------------------------------------------------------//
#		SET CUR LP
#--------------------------------------------------------------------------------------//
def SetCurLP(self, curLp) -> "bool":
    if m_curLP != curLp:
        if curLp <= 0:
            if GetImmortalMode() == eIMMORTAL_MODE_NORMAL:
                return True

        m_curLP = curLp
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET CUR EP
#--------------------------------------------------------------------------------------//
def SetCurEP(self, wEP) -> "bool":
    if m_wCurEP != wEP:
        m_wCurEP = wEP
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET CUR RP
#--------------------------------------------------------------------------------------//
def SetCurRP(self, wRP) -> "bool":
    if m_wCurRP != wRP:
        m_wCurRP = wRP
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET CUR RP
#--------------------------------------------------------------------------------------//
def SetCurAP(self, charAP) -> "bool":
    if m_curAP != charAP:
        m_curAP = charAP
        return True

    return False


def ConsiderLPLow(self, fLowLPFactor) -> "bool":
    return GetCurLP() <= GetMaxLP() * fLowLPFactor / 100.0


def ConsiderEPLow(self, fLowLPFactor) -> "bool":
    return GetCurEP() <= GetMaxEP() * fLowLPFactor / 100.0


#--------------------------------------------------------------------------------------//
#		Update movement speed
#--------------------------------------------------------------------------------------//
def UpdateMoveSpeed(self, fWalkSpeed, fRunSpeed) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_SPEED))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_SPEED
    res.handle = GetID()
    res.fLastWalkingSpeed = fWalkSpeed
    res.fLastRunningSpeed = fRunSpeed
    res.fLastFlyingSpeed = GetFlySpeed()
    res.fLastFlyingDashSpeed = GetFlyDashSpeed()
    res.fLastFlyingAccelSpeed = GetFlyAccelSpeed()
    Broadcast(packet)

    SetRunSpeed(res.fLastRunningSpeed)
#--------------------------------------------------------------------------------------//
#		UPDATE CHARACTER ATTACK SPEED
#--------------------------------------------------------------------------------------//
def UpdateAttackSpeed(self, wAttackSpeed) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_ATTACK_SPEEDRATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_ATTACK_SPEEDRATE
    res.handle = self.GetID()
    res.wAttackSpeedRate = wAttackSpeed
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_ATTACK_SPEEDRATE))
    Broadcast(packet)

    SetAttackSpeedRate(res.wAttackSpeedRate)

def BlockMovementSpeed(self) -> None:
    m_fWalkSpeedBeforeBlock = GetWalkingSpeed()
    m_fRunSpeedBeforeBlock = GetRunSpeed()

    CNtlPacket packet(len(sGU_UPDATE_CHAR_SPEED))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_SPEED
    res.handle = GetID()
    res.fLastWalkingSpeed = 0.0
    res.fLastRunningSpeed = 0.0
    res.fLastFlyingSpeed = GetFlySpeed()
    res.fLastFlyingDashSpeed = GetFlyDashSpeed()
    res.fLastFlyingAccelSpeed = GetFlyAccelSpeed()
    SendPacket(packet)

    SetRunSpeed(0)

def UndoMovementBlock(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_SPEED))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_SPEED
    res.handle = GetID()
    res.fLastWalkingSpeed = m_fWalkSpeedBeforeBlock
    res.fLastRunningSpeed = m_fRunSpeedBeforeBlock
    res.fLastFlyingSpeed = GetFlySpeed()
    res.fLastFlyingDashSpeed = GetFlyDashSpeed()
    res.fLastFlyingAccelSpeed = GetFlyAccelSpeed()
    SendPacket(packet)

    SetRunSpeed(m_fRunSpeedBeforeBlock)


#--------------------------------------------------------------------------------------//
#		UPDATE SCALE
#--------------------------------------------------------------------------------------//
def ChangeScale(self, fScale) -> "bool":
    fBackUpScale = m_fScale
    m_fScale = fScale

    if RefreshObjectRadius():
        return True

    m_fScale = fBackUpScale

    return False


#--------------------------------------------------------------------------------------//
#		set rp ball
#--------------------------------------------------------------------------------------//
def SetRPBall(self, byNewRPBall) -> "bool":
    if m_byCurRPBall == byNewRPBall:
        return False

    if byNewRPBall >= m_byMaxRPBall:
        m_byCurRPBall = m_byMaxRPBall
        return True
    else:
        if byNewRPBall < 0:
            ERR_LOG(LOG_SYSTEM, "Invalid RP Ball Value")
            return False

    m_byCurRPBall = byNewRPBall
    return True


#--------------------------------------------------------------------------------------//
#	CHECK IF TARGET VALID
#--------------------------------------------------------------------------------------//
def IsValidTarget(self, dwNoCheckStateFlag) -> "bool":
    if m_pStateManager.IsValidTarget(dwNoCheckStateFlag):
        return not m_pStateManager.IsCharCondition(CHARCOND_INVISIBLE) and not m_pStateManager.IsCharCondition(CHARCOND_TRANSPARENT) and not m_pStateManager.IsCharCondition(CHARCOND_CANT_BE_TARGETTED)

    return False

#--------------------------------------------------------------------------------------//
#	CHECK IF TARGET ATTACK ABLE
#--------------------------------------------------------------------------------------//
def IsAttackable(self, pTarget) -> "bool":
    if pTarget and pTarget.IsInitialized():
        if self != pTarget:
            if pTarget.IsFainting() or pTarget.IsDespawning():
                return False

            if pTarget.IsValidTarget(0):  #not sure
                if pTarget.GetCharStateID() != CHARSTATE_SLIDING and pTarget.GetCharStateID() != CHARSTATE_HTB and pTarget.GetCharStateID() != CHARSTATE_SANDBAG and pTarget.GetCharStateID() != CHARSTATE_DIRECT_PLAY and pTarget.GetCharStateID() != CHARSTATE_TURNING:
                    if not pTarget.GetStateManager().IsCharCondition(CHARCOND_ATTACK_DISALLOW):
                        if pTarget.GetAirState() == AIR_STATE_ON:
                            if pTarget.GetCurLoc().y - GetCurLoc().y > GetAttackRange():
                                return False

                        return True

    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetAttackRange(self) -> "float":
    return GetCharAtt().GetAttackRange()


#--------------------------------------------------------------------------------------//
#	SET TARGET ID
#--------------------------------------------------------------------------------------//
def SetTargetHandle(self, hHandle) -> "bool":
    if m_hTarget == hHandle:
        return False

    m_hTarget = hHandle
    return True


#--------------------------------------------------------------------------------------//
#	SELECT TARGET
#--------------------------------------------------------------------------------------//
def ChangeTarget(self, hTarget) -> "bool":
    hOldTarget = m_hTarget

    if SetTargetHandle(hTarget):
        OnTargetChanged(hOldTarget)
        return True

    return False


#--------------------------------------------------------------------------------------//
#	Check if object can faint / Set faint state
#--------------------------------------------------------------------------------------//
def IsJustFainting(self, bNeedToCheckLp) -> "bool":
    if IsAlreadyFainted():
        return False
    elif m_pStateManager.IsCharState(CHARSTATE_FAINTING):
        return False
    elif bNeedToCheckLp and GetCurLP() > 0:
        return False
    else:
        m_bAlreadyFainted = True

    return True

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def Faint(self, pkKiller, byReason) -> "bool":
    #if (IsJustFainting(false) == false)
    #	return false;
    if IsFainting():
        return False

    return True


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SetFightMode(self, bFlag) -> "bool":
    if m_bFightMode != bFlag:
        m_byChainSequence = 0  #reset chain attack

        m_bFightMode = bFlag
        return True

    return False


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SetAttackProgress(self, bFlag) -> "bool":
    if m_bAttackProgress != bFlag:
        m_bAttackProgress = bFlag
        return True

    return False


def AcquireLpEpEventID(self) -> "DWORD":
    m_dwLpEpEventID = g_pObjectManager.AcquireLpEpEventID()

    return m_dwLpEpEventID

#--------------------------------------------------------------------------------------//
#		REFRESH OBJECT RADIUS
#--------------------------------------------------------------------------------------//
def RefreshObjectRadius(self) -> "bool":
    if m_pTbldat:
        if m_pAniTbldat:

            m_fObjectRadius = CNtlSvrMath.CalculateObjectRadius(m_pAniTbldat.m_vMax, m_pAniTbldat.m_vMin, m_pAniTbldat.m_fScale, GetScale())

            #	printf("m_pAniTbldat->m_vMax = %f, m_pAniTbldat->m_vMin = %f, m_pAniTbldat->m_fScale = %f, GetScale() = %f \n", m_pAniTbldat->m_vMax.x, m_pAniTbldat->m_vMin.x, m_pAniTbldat->m_fScale, GetScale());

            #
            # if(IsPC())
            # printf("m_fObjectRadius %f m_pAniTbldat->m_fScale %f GetScale %f max x%f z%f min x%f z %f\n", m_fObjectRadius, m_pAniTbldat->m_fScale, GetScale(), m_pAniTbldat->m_vMax.x, m_pAniTbldat->m_vMax.z, m_pAniTbldat->m_vMin.x, m_pAniTbldat->m_vMin.z);

            return True
        else:
            ERR_LOG(LOG_USER, "Animation table data is not prepared.(NULL == m_pAniTbldat), GetObjType() = %u, m_pTbldat->tblidx = %u", GetObjType(), m_pTbldat.tblidx)
    else:
        ERR_LOG(LOG_USER, "Character table data is not prepared.(NULL == m_pTbldat), GetObjType() = %u. Tblidx %u", GetObjType(), GetTblidx())

    return False
