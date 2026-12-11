# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CharacterObject.h` (299 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_CHARACTER_OBJECT_H__  (preprocessor? i barely know her)
__INC_DBOG_CHARACTER_OBJECT_H__ = True

from MoveableObject import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from BotStateManager import *  # noqa: F403 (it is fine)
from SkillManager import *  # noqa: F403 (it is fine)
from BuffManager import *  # noqa: F403 (it is fine)
from ModelToolCharDataTable import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from CharacterAtt import *  # noqa: F403 (it is fine)


#====================================================================
#  CCharacterObject
#  Everything about character as example stats (life points, energy), target, modell data)
#====================================================================
class CCharacterObject(CMoveableObject):
    # public:  (we are all consenting adults here)

    class eRESETTYPE(IntEnum):
        NONE = 0x0
        FAINT = 0x1
        INIT_SPAWN = 0x2
        INVALID = 0x3

    @dataclass  # was a struct
    class sCHAR_STUN:
        def __init__(self):
            Init()

        def Init(self) -> None:
            hCaster = INVALID_HOBJECT
            eStunType = DBO_STUN_TYPE_INVALID
            bCheckCaster = False

        self.hCaster: "HOBJECT" = None
        self.eStunType: "eDBO_STUN_TYPE" = None
        self.bCheckCaster: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eObjType): ...
    def __del__(self): ...


    def Create(self, eAirState) -> "bool": ...
    def Destroy(self) -> None: ...

    def Init(self) -> None: ...

    def CreateStateManager(self, eAirState) -> "CStateManager":
        return None
    def CreateSkillManager(self) -> "CSkillManager":
        return None
    def CreateBuffManager(self) -> "CBuffManager":
        return None
    def CreateCharAttManager(self) -> "CCharacterAtt":
        return None

    # public:  (we are all consenting adults here)
    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def Reset(self, eResetType) -> None: ...

    def ChangeFightMode(self, bFightMode) -> "bool": ...
    def ChangeAttackProgress(self, bAttackProgress) -> "bool": ...

    def AttackProgress(self, dwTickDiff, fMultiple) -> "bool": ...

    def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool": ...
    def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool": ...
    def UpdateCurRP(self, wRpDiff, bIncrease, bHitCharge) -> "bool": ...
    def UpdateCurAP(self, apDiff, bIncrease) -> "bool": ...
    def UpdateRpBall(self, byDiff, bIncrease, bDropByTime) -> "bool": ...

    def GetStateManager(self) -> "CStateManager":
        return m_pStateManager
    def GetSkillManager(self) -> "CSkillManager":
        return m_pSkillManager
    def GetBuffManager(self) -> "CBuffManager":
        return m_pBuffManager
    def GetCharAtt(self) -> "CCharacterAtt":
        return m_pCharacterAtt

    def GetAniTbldat(self) -> "sMODELTOOL_CHAR_TBLDAT":
        return m_pAniTbldat

    def OnUpdateState(self) -> None: ...
    def OnUpdateAspectState(self) -> None: ...
    def OnUpdateCondition(self) -> None: ...

    def SetTblidx(self, id) -> None:
        m_tblidx = id
    def GetTblidx(self) -> "TBLIDX":
        return m_tblidx

    def IsDespawning(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_DESPAWNING)
    def IsSpawning(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_SPAWNING)
    def IsLeaving(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_LEAVING)
    def IsSleeping(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_SLEEPING)
    def IsStunned(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_STUNNED)
    def IsParalyzed(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_PARALYZED)
    def IsCharging(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_CHARGING)
    def IsSitting(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_SITTING)
    def IsStanding(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_STANDING)
    def IsMoving(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_MOVING)
    def IsDestMoving(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_DESTMOVE)
    def IsFollowing(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_FOLLOWING)
    def IsCastingSkill(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_CASTING)
    def IsSkillAffecting(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_SKILL_AFFECTING)
    def IsKeepingEffect(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_KEEPING_EFFECT)
    def IsKnockedDown(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_KNOCKDOWN)
    def IsFocusing(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_FOCUSING)
    def IsUsingHtb(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_HTB)
    def IsSandbag(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_SANDBAG)
    def IsPrivateShop(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_PRIVATESHOP)
    def IsDirectPlay(self) -> "bool":
        return GetStateManager().IsCharState(CHARSTATE_DIRECT_PLAY)

    #stats

    def SetLevel(self, lv) -> None:
        m_byLevel = lv
    def GetLevel(self) -> "BYTE":
        return m_byLevel

    def SetCurLP(self, curLp) -> "bool": ...
    def GetCurLP(self) -> "int":
        return m_curLP
    def SetCurEP(self, wEP) -> "bool": ...
    def GetCurEP(self) -> "WORD":
        return m_wCurEP
    def SetCurRP(self, wRP) -> "bool": ...
    def GetCurRP(self) -> "WORD":
        return m_wCurRP
    def SetCurAP(self, charAP) -> "bool": ...
    def GetCurAP(self) -> "int":
        return m_curAP

    def ConsiderLPLow(self, fLowLPFactor) -> "bool": ...
    def ConsiderEPLow(self, fLowLPFactor) -> "bool": ...

    def SetMaxLP(self, nMaxLp) -> None:
        GetCharAtt().SetMaxLP(nMaxLp)
    def GetMaxLP(self) -> "int":
        return GetCharAtt().GetMaxLP()
    def SetMaxEP(self, wMaxEP) -> None:
        GetCharAtt().SetMaxEP(wMaxEP)
    def GetMaxEP(self) -> "WORD":
        return GetCharAtt().GetMaxEP()

    def GetCurLpInPercent(self) -> "float":
        return (m_curLP / GetCharAtt().GetMaxLP()) * 100.0
    def GetCurEpInPercent(self) -> "float":
        return (m_wCurEP / GetCharAtt().GetMaxEP()) * 100.0
    def GetCurApInPercent(self) -> "float":
        return (m_curAP / GetCharAtt().GetMaxAP()) * 100.0

    def GetWalkingSpeed(self) -> "float":
        return GetCharAtt().GetWalkSpeed()
    def SetRunSpeed(self, speed) -> None:
        GetCharAtt().SetRunSpeed(speed)
    def GetRunSpeed(self) -> "float":
        return GetCharAtt().GetRunSpeed()
    def SetFlySpeed(self, speed) -> None:
        GetCharAtt().SetFlySpeed(speed)
    def GetFlySpeed(self) -> "float":
        return GetCharAtt().GetRunSpeed()
    def SetFlyDashSpeed(self, speed) -> None:
        GetCharAtt().SetFlyDashSpeed(speed)
    def GetFlyDashSpeed(self) -> "float":
        return GetCharAtt().GetFlyDashSpeed()
    def SetFlyAccelSpeed(self, speed) -> None:
        GetCharAtt().SetFlyAccelSpeed(speed)
    def GetFlyAccelSpeed(self) -> "float":
        return GetCharAtt().GetFlyAccelSpeed()

    def SetAttackSpeedRate(self, speed) -> None:
        GetCharAtt().SetAttackSpeedRate(speed)
    def GetAttackSpeedRate(self) -> "WORD":
        return GetCharAtt().GetAttackSpeedRate()

    def SetSkillAnimationSpeedModifier(self, speed) -> None:
        GetCharAtt().SetSkillAnimationSpeedModifier(speed)
    def GetSkillAnimationSpeedModifier(self) -> "float":
        return GetCharAtt().GetSkillAnimationSpeedModifier()

    def SetAirState(self, byState) -> None:
        m_pStateManager.SetAirState(byState)
    def GetAirState(self) -> "BYTE":
        return m_pStateManager.GetAirState()

    def GetCharStateID(self) -> "BYTE":
        return m_pStateManager.GetCharStateID()
    def GetAspectStateId(self) -> "BYTE":
        return m_pStateManager.GetAspectStateID()

    def GetConditionState(self) -> "QWORD":
        return m_pStateManager.GetConditionState()

    def UpdateMoveSpeed(self, fWalkSpeed, fRunSpeed) -> None: ...
    def UpdateAttackSpeed(self, wAttackSpeed) -> None: ...

    def BlockMovementSpeed(self) -> None: ...  #sets movement speed to 0
    def UndoMovementBlock(self) -> None: ...  # removes movement speed block


    def GetExp(self) -> "DWORD":
        return m_dwEXP
    def SetExp(self, exp) -> None:
        m_dwEXP = exp

    def GetZeni(self) -> "DWORD":
        return m_dwZeni
    def SetZeni(self, zeni) -> None:
        m_dwZeni = zeni

    def GetScale(self) -> "float":
        return m_fScale
    def GetObjectRadius(self) -> "float":
        return m_fObjectRadius

    def ChangeScale(self, fScale) -> "bool": ...

    def GetTbldat(self) -> "sCHAR_TBLDAT":
        return m_pTbldat

    def SetRPBall(self, byNewRPBall) -> "bool": ...
    def GetCurRPBall(self) -> "BYTE":
        return m_byCurRPBall
    def SetMaxRPBall(self, ball) -> None:
        m_byMaxRPBall = ball
    def GetMaxRPBall(self) -> "BYTE":
        return m_byMaxRPBall

    def StartIncreaseRP(self) -> None:
        pass
    def StopIncreaseRP(self) -> None:
        pass

    def SetImmortalMode(self, byImmortalMode) -> None:
        m_byImmortalMode = byImmortalMode
    def GetImmortalMode(self) -> "BYTE":
        return m_byImmortalMode

    def IsValidTarget(self, dwNoCheckStateFlag) -> "bool": ...  #check if Im a valid target
    def IsAttackable(self, pTarget) -> "bool": ...  #check if target is attack able

    def IsAttackTarget(self, pTarget) -> "bool":
        return False
    def CanApplyAttackAction(self, dwAttackActionFlag) -> "bool":  #eATTACK_ACTION_FLAG
        return True

    def GetAttackRange(self) -> "float": ...

    def SetTargetHandle(self, hHandle) -> "bool": ...
    def GetTargetHandle(self) -> "HOBJECT":
        return m_hTarget
    def ChangeTarget(self, hTarget) -> "bool": ...

    def ResetAlreadyFainted(self) -> None:
        m_bAlreadyFainted = False
    def IsAlreadyFainted(self) -> "bool":
        return m_bAlreadyFainted
    def IsJustFainting(self, bNeedToCheckLp) -> "bool": ...
    def IsFainting(self) -> "bool":
        return m_pStateManager.GetCharStateID() == CHARSTATE_FAINTING
    def Faint(self, pkKiller, byReason=FAINT_REASON_HIT) -> "bool": ...

    def GetFightMode(self) -> "bool":
        return m_bFightMode
    def SetFightMode(self, bFlag) -> "bool": ...
    def GetAttackProgress(self) -> "bool":
        return m_bAttackProgress
    def SetAttackProgress(self, bFlag) -> "bool": ...

    def NeedToIgnoreDistance(self) -> "bool":
        return m_bNeedToIgnoreDistance
    def SetNeedToIgnoreDistance(self, bFlag) -> None:
        m_bNeedToIgnoreDistance = bFlag

    def GetMaxChainAttack(self) -> "BYTE":
        return NTL_BATTLE_MAX_CHAIN_ATTACK_COUNT_PLAYER
    def GetStartChainIndex(self) -> "BYTE":
        return NTL_BATTLE_CHAIN_ATTACK_START_PLAYER

    def SetLastAttackTime(self, dwTime) -> None:
        m_dwNextAttackTime = dwTime

    def AcquireLpEpEventID(self) -> "DWORD": ...
    def GetLpEpEventID(self) -> "DWORD":
        return m_dwLpEpEventID
    def SetLpEpEventID(self, dwID) -> None:
        m_dwLpEpEventID = dwID

    def GetCharStun(self) -> "sCHAR_STUN":
        return m_sCharStun

    # protected:  (we are all consenting adults here)

    def RefreshObjectRadius(self) -> "bool": ...

    @abstractmethod
    def OnTargetChanged(self, hOldTarget) -> None: ...

    # protected:  (we are all consenting adults here)

    self.m_pStateManager: "CStateManager" = None
    self.m_pSkillManager: "CSkillManager" = None
    self.m_pBuffManager: "CBuffManager" = None
    self.m_pCharacterAtt: "CCharacterAtt" = None

    self.m_pAniTbldat: "sMODELTOOL_CHAR_TBLDAT" = None

    # protected:  (we are all consenting adults here)

    self.m_fObjectRadius: "float" = None

    self.m_tblidx: "TBLIDX" = None  # TABLE TBLIDX

    self.m_byCurRPBall: "BYTE" = None
    self.m_byMaxRPBall: "BYTE" = None

    self.m_byLevel: "BYTE" = None
    self.m_dwEXP: "DWORD" = None
    self.m_dwZeni: "DWORD" = None

    self.m_curLP: "int" = None
    self.m_wCurEP: "WORD" = None
    self.m_wCurRP: "WORD" = None
    self.m_curAP: "int" = None

    self.m_dwLpEpEventID: "DWORD" = None

    self.m_hTarget: "HOBJECT" = None

    self.m_bAlreadyFainted: "bool" = None

    self.m_bAttackProgress: "bool" = None
    self.m_bFightMode: "bool" = None

    self.m_bNeedToIgnoreDistance: "bool" = None

    self.m_fWalkSpeedBeforeBlock: "float" = None
    self.m_fRunSpeedBeforeBlock: "float" = None

    # protected:  (we are all consenting adults here)

    self.m_dwNextAttackTime: "DWORD" = None
    self.m_dwSkillBlockTime: "DWORD" = None  #time until when skill usage is blocked (GetTickCount() + skill animation time)
    self.m_byChainSequence: "BYTE" = None
    self.m_byStartAnimationIndex: "BYTE" = None

    self.m_fScale: "float" = None

    self.m_byImmortalMode: "BYTE" = None
    self.m_sCharStun: "sCHAR_STUN" = None

    self.m_pTbldat: "sCHAR_TBLDAT" = None


# #endif
