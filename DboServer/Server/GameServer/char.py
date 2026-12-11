# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/char.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/char.cpp` (2157 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from calcs import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from battle import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

from GameMain import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ModelToolCharDataTable import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)

from RangeCheck import *  # noqa: F403 (it is fine)



def __init__(self, eObjType):
    super().__init__()  # was a C++ initializer list: CCharacterObject(eObjType)
    self.Initialize()

def __del__(self):
    if not m_bIsDeleted:
        self.Destroy()


#--------------------------------------------------------------------------------------//
#		CREATE
#--------------------------------------------------------------------------------------//
def Create(self, sCharState) -> "bool":
    if CCharacterObject.Create(sCharState.sCharStateBase.eAirState):
        m_pStateManager.CopyFrom(sCharState)

        m_pTargetListManager = CreateTargetListManager()
        if m_pTargetListManager:
            if m_cBotBreakUp.Create(self):
                if m_cMeHaterManager.Create(self):
                    SetMoveDirection(NTL_MOVE_NONE)
                    SetMoveFlag(NTL_MOVE_FLAG_INVALID)

                    return True

    return False

#--------------------------------------------------------------------------------------//
#		DESTROY CHAR
#--------------------------------------------------------------------------------------//
def Destroy(self) -> None:
    g_pEventMgr.RemoveEvents(self)

    m_ScriptMap.clear()  #clear scripts

    SAFE_DELETE(m_pTargetListManager)

    m_cMeHaterManager.Destroy()
    m_cBotBreakUp.Destroy()


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def TickProcess(self, dwTickDiff, fMultiple) -> None:
    CCharacterObject.TickProcess(dwTickDiff, fMultiple)

    Recover(dwTickDiff)

    m_pTargetListManager.TickProcess(dwTickDiff, fMultiple)

def LeaveGame(self) -> None:
    GetBuffManager().LeaveGame()

    SetInitialized(False)


#--------------------------------------------------------------------------------------//
#		INITIALIZE CHAR (Called on ccharacter constructor)
#--------------------------------------------------------------------------------------//
def Initialize(self) -> None:
    m_vTeleportLoc.Reset()
    m_vTeleportDir.Reset()
    m_uiTeleportWorldID = INVALID_WORLDID
    m_byTeleportType = TELEPORT_TYPE_INVALID

    m_vBeforeTeleportLoc.Reset()
    m_uiBeforeTeleportWorldID = INVALID_WORLDID

    m_partyId = INVALID_PARTYID

    m_pTargetListManager = None

    m_bySizeRate = 10
    m_hMeAttackBot = INVALID_HOBJECT
    InitKnockDown()
    m_hTargetInConfusion = INVALID_HOBJECT
    m_bCheckTargetInConfusion = False

    m_ScriptMap.clear()

    m_dwRecoverTick = 3000

    m_pTimeQuestDungeon = None

    m_specialSkillTblidx = INVALID_TBLIDX

    m_hHtbSkillCaster = INVALID_HOBJECT


def GetAttackRange(self, pTarget) -> "float":
    fRange = 0.0

    if pTarget:
        fRange = pTarget.GetObjectRadius()

    return fRange

#--------------------------------------------------------------------------------------//
#		GET CURRENT MOVEMENT SPEED
#--------------------------------------------------------------------------------------//
def GetCurSpeed(self) -> "float":
    fSpeed = 0.0

    match GetMoveFlag():
        case NTL_MOVE_FLAG_RUN:
            fSpeed = GetRunSpeed()
            break
        case NTL_MOVE_FLAG_FLY:
            fSpeed = GetFlySpeed()
            break
        case NTL_MOVE_FLAG_FLY_DASH:
            fSpeed = GetFlyDashSpeed()
            break
        case NTL_MOVE_FLAG_FLY_ACCEL:
            fSpeed = GetFlyAccelSpeed()
            break
        case NTL_MOVE_FLAG_FLY_QUICK_DOWN:
            fSpeed = GetFlyAccelSpeed() * 1.35
            break
        case NTL_MOVE_FLAG_JUMP:
            fSpeed = GetRunSpeed()
            break
        case NTL_MOVE_FLAG_DASH:
            if GetCharStateID() == CHARSTATE_SKILL_AFFECTING:
                return NTL_ACTIVE_DASH_SPEED

            fSpeed = Dbo_GetDashSpeed(GetWalkingSpeed(), GetRunSpeed())
        break
        case NTL_MOVE_FLAG_FALLING:
            fSpeed = DBO_FALLING_SPEED
            break

        case _:
            fSpeed = GetWalkingSpeed()
            break

    return fSpeed


#--------------------------------------------------------------------------------------//
#	IS CHAR STATE MOVING (not used for PC)
#--------------------------------------------------------------------------------------//
def IsBotStateMovingMode(self) -> "bool":
    return GetCharStateID() >= CHARSTATE_MOVING and GetCharStateID() <= CHARSTATE_FOLLOWING

#--------------------------------------------------------------------------------------//
#	FOLLOW UPDATE FOR STATE
#--------------------------------------------------------------------------------------//
def UpdateFollow(self, dwTickDiff, fMultiple) -> "bool":
    if GetCurWorld() == None:
        return False

    pTarget = g_pObjectManager.GetChar(GetFollowTarget())
    if pTarget and pTarget.IsInitialized():
        SetDestLoc(pTarget.GetCurLoc())
        return CMoveableObject.UpdateFollow(dwTickDiff, fMultiple)

    #if bot target not found then check if we actually follow(move to) an object.
    pObject = GetCurWorld().FindStaticObject(GetFollowTarget())
    if pObject:
        return CMoveableObject.UpdateFollow(dwTickDiff, fMultiple)


    pDrop = g_pItemManager.FindDrop(GetFollowTarget())
    if pDrop:
        return CMoveableObject.UpdateFollow(dwTickDiff, fMultiple)

    return False


#--------------------------------------------------------------------------------------//
#		UPDATE LP
#--------------------------------------------------------------------------------------//
def UpdateCurLP(self, lpDiff, bIncrease, bAutoRecover, rLpTraceData) -> "bool":
    if CCharacterObject.UpdateCurLP(lpDiff, bIncrease, bAutoRecover):
        CNtlPacket packet(len(sGU_UPDATE_CHAR_LP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_LP
        res.handle = GetID()
        res.dwLpEpEventId = GetLpEpEventID()
        res.curLp = GetCurLP()
        res.maxLp = GetMaxLP()
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP))
        Broadcast(packet)

        #	printf("Cur LP %u Max Lp %u\n", res->curLp, res->maxLp);

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE EP
#--------------------------------------------------------------------------------------//
def UpdateCurEP(self, wEpDiff, bIncrease, bAutoRecover) -> "bool":
    if CCharacterObject.UpdateCurEP(wEpDiff, bIncrease, bAutoRecover):
        CNtlPacket packet(len(sGU_UPDATE_CHAR_EP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_EP
        res.handle = self.GetID()
        res.dwLpEpEventId = GetLpEpEventID()
        res.wCurEP = GetCurEP()
        res.wMaxEP = GetMaxEP()
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_EP))
        Broadcast(packet)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		UPDATE LP & EP
#--------------------------------------------------------------------------------------//
def UpdateCurLpEp(self, nLpDiff, wEpDiff, bIncrease, bAutoRecover) -> "bool":
    bUpdateEP = CCharacterObject.UpdateCurEP(wEpDiff, bIncrease, bAutoRecover)
    bUpdateLP = CCharacterObject.UpdateCurLP(nLpDiff, bIncrease, bAutoRecover)

    if bUpdateEP or bUpdateLP:
        CNtlPacket packet(len(sGU_UPDATE_CHAR_LP_EP))
        res = packet.GetPacketData()
        res.wOpCode = GU_UPDATE_CHAR_LP_EP
        res.handle = self.GetID()
        res.dwLpEpEventId = GetLpEpEventID()
        res.curLp = GetCurLP()
        res.maxLp = GetMaxLP()
        res.wCurEP = GetCurEP()
        res.wMaxEP = GetMaxEP()
        packet.SetPacketLen(len(sGU_UPDATE_CHAR_LP_EP))
        Broadcast(packet)

        return True

    return False


#--------------------------------------------------------------------------------------//
#		CHANGE MODEL DATA
#--------------------------------------------------------------------------------------//
def ChangeModelData(self, pszModelDataResourceName) -> "bool":
    if not pszModelDataResourceName:
        return False

    pNewAniTbldat = g_pTableContainer.GetModelToolCharDataTable().FindData(pszModelDataResourceName)
    if not pNewAniTbldat:
        ERR_LOG(LOG_GENERAL, "ERROR Can not find model %s. GetObjType() = %u", pszModelDataResourceName, GetObjType())
        return False

    m_pAniTbldat = pNewAniTbldat

    return RefreshObjectRadius()


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def StartDirectPlay(self, byDirectionType, directTblidx, bSynchronize, bCanSkip, byPlayMode, bSendDirectPlay=True*/) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_DIRECT_PLAY
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateDirectPlay.byDirectPlayType = byDirectionType
    res.sCharState.sCharStateDetail.sCharStateDirectPlay.directTblidx = directTblidx
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
    Broadcast(packet)

    GetStateManager().CopyFrom(res.sCharState)

    if bSendDirectPlay:
        CNtlPacket packetPlay(len(sGU_CHAR_DIRECT_PLAY))
        resPlay = packetPlay.GetPacketData()
        resPlay.wOpCode = GU_CHAR_DIRECT_PLAY
        resPlay.hSubject = GetID()
        resPlay.byPlayMode = byPlayMode
        resPlay.directTblidx = directTblidx
        resPlay.bCanSkip = bCanSkip
        resPlay.bSynchronize = bSynchronize
        packetPlay.SetPacketLen(len(sGU_CHAR_DIRECT_PLAY))
        SendPacket(packetPlay)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def EndDirectPlay(self) -> None:
    if GetStateManager().GetCharStateID() == CHARSTATE_DIRECT_PLAY or GetStateManager().IsCharCondition(CHARCOND_DIRECT_PLAY):
        GetStateManager().RemoveConditionState(CHARCOND_DIRECT_PLAY, None, False)
        SendCharStateStanding()

def UpdateSizeRate(self, bySizeRate) -> None:
    SetSizeRate(bySizeRate)

    CNtlPacket packet(len(sGU_CHANGED_CHAR_SIZE_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHANGED_CHAR_SIZE_NFY
    res.hSubject = GetID()
    res.bySizeRate = bySizeRate
    packet.SetPacketLen(len(sGU_CHANGED_CHAR_SIZE_NFY))
    Broadcast(packet)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Recover(self, dwTickDiff) -> "bool":
    if IsFainting() or IsTeleporting() or IsDespawning():
        return False

    m_dwRecoverTick = UnsignedSafeDecrease<DWORD>(m_dwRecoverTick, dwTickDiff)

    if m_dwRecoverTick == 0:
        m_dwRecoverTick = 2000
        return True

    return False

def StartInvincibleEvent(self) -> None:
    if GetCurWorld() == None:
        return
    elif GetCurWorld().GetRuleType() == GAMERULE_RANKBATTLE:
        return

    if g_pEventMgr.HasEvent(self, EVENT_INVINCIBLE):
        return

    if GetStateManager().AddConditionFlags(MAKE_BIT_FLAG(CHARCOND_ATTACK_DISALLOW) | MAKE_BIT_FLAG(CHARCOND_CANT_BE_TARGETTED), True):
        g_pEventMgr.AddEvent(self, CCharacter.OnInvincibleEvent, EVENT_INVINCIBLE, NTL_INVINCIBLE_EVENT_TIME, 1, 0)

def OnInvincibleEvent(self) -> None:
    if IsInitialized() == False:
        return

    GetStateManager().RemoveConditionFlags(MAKE_BIT_FLAG(CHARCOND_ATTACK_DISALLOW) | MAKE_BIT_FLAG(CHARCOND_CANT_BE_TARGETTED), True)

def EnterConfusedState(self, hCaster) -> None:
    hTarget = hCaster

    if GetCurWorldCell():
        CRangeCheck pRangeCheck(self, CRangeCheck.eSINGLENESS)

        nLoopCount = 0
        nLoopCount2 = 0

        page = GetCurWorldCell().GetCellQuadPage(GetCurLoc())
        for dir in range(CWorldCell.QUADDIR_SELF, CWorldCell.QUADDIR_VERTICAL + 1):
            pWorldCellSibling = GetCurWorldCell().GetQuadSibling(page, (CWorldCell.QUADDIR)dir)
            if pWorldCellSibling:
                pTarget = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_PC)
                while pTarget and pTarget.IsInitialized():
                    nLoopCount += 1
                    if nLoopCount > 5000:
                        ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                    if IsInRange(pTarget, DBO_CONFUSE_SCAN_DISTANCE_PC):
                        if IsAttackable(pTarget):
                            pRangeCheck.AddBot(pTarget)

                    pTarget = pWorldCellSibling.GetObjectList().GetNext(pTarget.GetWorldCellObjectLinker())

                pMob = pWorldCellSibling.GetObjectList().GetFirst(OBJTYPE_MOB)
                while pMob and pMob.IsInitialized():
                    nLoopCount2 += 1
                    if nLoopCount2 > 5000:
                        ERR_LOG(LOG_GENERAL, "INFINITE LOOP FOUND")

                    if IsInRange(pMob, DBO_CONFUSE_SCAN_DISTANCE_PC):
                        if IsAttackable(pMob):
                            pRangeCheck.AddBot(pMob)

                    pMob = pWorldCellSibling.GetObjectList().GetNext(pMob.GetWorldCellObjectLinker())

        pResult = pRangeCheck.ResultSinglenessBot()
        if pResult and pResult.GetID() != GetID():
            hTarget = pResult.GetID()

    SetTargetInConfusion(hTarget)
    GetStateManager().AddConditionState(CHARCOND_CONFUSED, None, True)

    # -- Check if we already attack the target.. If we do, then skip the last step
    if IsPC():
        pPlayer = self
        if pPlayer.GetAttackTarget() == hTarget:
            return
    else:
        if GetTargetHandle() == hTarget:
            return
    # ---- End


    if CannotMoveByBuff():
        return


    pTarget = g_pObjectManager.GetChar(hTarget)
    if pTarget:
        vDestLoc: "sVECTOR3" = None
        pTarget.GetCurLoc().CopyTo(vDestLoc)

        if SendCharStateFollowing(hTarget, GetAttackRange(pTarget), DBO_MOVE_FOLLOW_AUTO_ATTACK, vDestLoc, True) == False:
            return

        CNtlPacket packet(len(sGU_SKILL_CONFUSE_TARGET_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_SKILL_CONFUSE_TARGET_NFY
        res.hSubject = GetID()
        res.hTarget = hTarget
        packet.SetPacketLen(len(sGU_SKILL_CONFUSE_TARGET_NFY))
        Broadcast(packet)

def EnterTerrorState(self, hCaster) -> None:
    GetStateManager().AddConditionState(CHARCOND_TERROR, None, True)

    pCaster = g_pObjectManager.GetChar(hCaster)
    if pCaster:
        if CannotMoveByBuff():
            return

        CNtlVector vDestDir(GetCurLoc() - pCaster.GetCurLoc())
        vDestDir.y = 0.0
        if vDestDir.SafeNormalize():
            #printf("TargetDir: %f %f %f | DestDir: %f %f %f | CasterDir: %f %f %f \n", GetCurDir().x, GetCurDir().y, GetCurDir().z, vDestDir.x, vDestDir.y, vDestDir.z, pCaster->GetCurDir().x, pCaster->GetCurDir().y, pCaster->GetCurDir().z);
            SetCurDir(vDestDir)

        if SendCharStateMoving(NTL_MOVE_F, NTL_MOVE_FLAG_RUN, True) == False:
            return

        CNtlPacket packet(len(sGU_SKILL_TERROR_COURSE_CHANGE_NFY))
        res = packet.GetPacketData()
        res.wOpCode = GU_SKILL_TERROR_COURSE_CHANGE_NFY
        res.hSubject = GetID()
        res.hAttacker = hCaster
        packet.SetPacketLen(len(sGU_SKILL_TERROR_COURSE_CHANGE_NFY))
        Broadcast(packet)

def InsertKeepEffectTarget(self, hObj, byBuffIndex) -> None:
    m_mapKeepEffectTargets.insert(std.make_pair(hObj, byBuffIndex))

def EraseKeepEffectTarget(self, hObj) -> None:
    std.multimap<HOBJECT, BYTE>.iterator it = m_mapKeepEffectTargets.find(hObj)
    if it != m_mapKeepEffectTargets.end():
        m_mapKeepEffectTargets.erase(it)  # erasing by iterator (1 element)

def ClearKeepEffectMap(self) -> None:
    m_mapKeepEffectTargets.clear()

def RemoveKeepEffectTargets(self) -> None:
    for d in :map<HOBJECT, BYTE>.iterator it = m_mapKeepEffectTargets.begin(); it != m_mapKeepEffectTargets.end();:
        hId = it.first
        byBuffIndex = it.second

        it = m_mapKeepEffectTargets.erase(it)

        pChar = g_pObjectManager.GetChar(hId)
        if pChar and pChar.IsInitialized():
            pChar.GetBuffManager().EndBuff(byBuffIndex, CBuff.BUFF_REMOVAL_REASON_BY_ITSELF)  # if we do this, then we crash client if 2 chars use skill like "Electrical Discharge" and then 1 leaves.

    m_mapKeepEffectTargets.clear()

def GetCrowdControlReduction(self, hTarget, skillIdx) -> "float":
    dict.iterator it = m_mapCrowdcontrolReduction.find(skillIdx)
    if it == m_mapCrowdcontrolReduction.end():
        m_mapCrowdcontrolReduction.insert(
        return 0

    it.second += 20.0

    if it.second >= 100.0:
        it.second = 80.0

        return 99.

    return it.second

def ClearCrowdControlReduction(self) -> None:
    m_mapCrowdcontrolReduction.clear()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	: return true on death
#-----------------------------------------------------------------------------------
def OnAttackAction(self, pAttacker, nDmg, byAttackResult, eReason=FAINT_REASON_HIT*/) -> "bool":
    if IsFainting():
        return False

    if pAttacker:  #pAttacker can be NULL if reflectdmg is true.
        dwAggro = (nDmg * CFormulaTable.m_afRate[8001][1] * max((pAttacker.GetLevel() - GetLevel()), 10) / 100.)
        ChangeAggro(pAttacker.GetID(), DBO_AGGRO_CHANGE_TYPE_INCREASE, dwAggro + pAttacker.GetTbldat().wBasic_Aggro_Point)

    if GetCharStateID() == CHARSTATE_SLEEPING and byAttackResult != BATTLE_ATTACK_RESULT_REFLECTED_DAMAGE:
        m_pBuffManager.EndBuff(ACTIVE_SLEEP)
    elif GetCharStateID() == CHARSTATE_KEEPING_EFFECT:  #cancel keeping effect skill when getting attacked
        SendCharStateStanding()

    if nDmg > 0:
        #shield/barrier check
        if GetStateManager().IsCharCondition(CHARCOND_BARRIER):
            if CBuff* buffShield = GetBuffManager().FindAnyBuff(ACTIVE_BARRIER):
                nShield = buffShield.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue

                if nDmg >= nShield:

                    if buffShield.GetBuffInfo().aBuffParameter[1].buffParameter.fParameter == 0.0:
                        buffShield.GetBuffInfo().dwTimeRemaining = 0

                    nDmg -= nShield
                else:
                    buffShield.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue -= nDmg
                    nDmg = 0

    #check again if dmg is over 0. It could be set to 0 because of barrier
    if nDmg <= 0:
        return False

    if byAttackResult == BATTLE_ATTACK_RESULT_REFLECTED_DAMAGE and GetCurLP() > 1:
        nCurLp = GetCurLP()

        if nCurLp < nDmg:
            nDmg = nCurLp - 1
        if nCurLp > 1:
            UpdateCurLP(nDmg, False, False)
    else:
        UpdateCurLP(nDmg, False, False)  #do not do "if(UpdateCurLP)". Because if cur lp is 0 then the function return false and player will not get into faint (becomes immortal)

        if GetCurLP() <= 0:
            return Faint(pAttacker, eReason)

    return False


def OnSkillAction(self, pAttacker, nDmg, dwAggroPoint, byAttackResult, bWakeUpTarget) -> "bool":
    if IsFainting():
        return False

    if GetCharStateID() == CHARSTATE_KEEPING_EFFECT:  #cancel keeping effect skill when getting attacked
        SendCharStateStanding()

    if nDmg > 0:
        if GetCharStateID() == CHARSTATE_SLEEPING and bWakeUpTarget:
            m_pBuffManager.EndBuff(ACTIVE_SLEEP)

        #shield/barrier check
        if GetStateManager().IsCharCondition(CHARCOND_BARRIER):
            if CBuff* buffShield = GetBuffManager().FindAnyBuff(ACTIVE_BARRIER):
                nShield = buffShield.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue

                if nDmg >= nShield:
                    buffShield.GetBuffInfo().dwTimeRemaining = 0
                    nDmg -= nShield
                else:
                    buffShield.GetBuffInfo().aBuffParameter[0].buffParameter.dwRemainValue -= nDmg
                    nDmg = 0

    #check again if dmg is over 0. It could be set to 0 because of barrier
    if nDmg <= 0:
        return False


    UpdateCurLP(nDmg, False, False)  #do not do "if(UpdateCurLP)". Because if cur lp is 0 then the function return false and player will not get into faint (becomes immortal)

    if GetCurLP() <= 0:
        return Faint(pAttacker, FAINT_REASON_SKILL)

    return False


def ChangeFightMode(self, bFightMode) -> "bool":
    if CCharacterObject.ChangeFightMode(bFightMode):
        CNtlPacket packet(len(sGU_CHAR_FIGHTMODE))
        res = packet.GetPacketData()
        res.wOpCode = GU_CHAR_FIGHTMODE
        res.handle = GetID()
        res.bFightMode = bFightMode
        packet.SetPacketLen(len(sGU_CHAR_FIGHTMODE))
        Broadcast(packet)

        return True
    return False

def ChangeAttackProgress(self, bAttackProgress) -> "bool":
    if CCharacterObject.ChangeAttackProgress(bAttackProgress):
        return True
    return False

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def SetTauntTarget(self, hTarget) -> None:
    if hTarget != INVALID_HOBJECT:
        ChangeTarget(hTarget)
        m_pTargetListManager.SetTauntTarget(hTarget)

        GetStateManager().AddConditionState(CHARCOND_TAUNT, None, True)
    else:
        m_pTargetListManager.SetTauntTarget(INVALID_HOBJECT)
        GetStateManager().RemoveConditionState(CHARCOND_TAUNT, None, True)

#--------------------------------------------------------------------------------------//
#		CREATE TARGET LIST MANAGER
#--------------------------------------------------------------------------------------//
def CreateTargetListManager(self) -> "CTargetListManager":
    pManager = CTargetListManager

    if not pManager.Create(self):
        ERR_LOG(LOG_SYSTEM, "CTargetListManager Create Fail")
        return None

    return pManager

def ChangeAggro(self, hProvoker, byAggroChangeType, dwValue) -> None:
    GetTargetListManager().ChangeAggroDirectly(hProvoker, byAggroChangeType, dwValue)


def GetAttackType(self) -> "BYTE":
    return GetTbldat().byAttack_Type

def Faint(self, pkKiller, byReason) -> "bool":
    #remove all buffs except from items
    GetBuffManager().RemoveAllBuff()

    ClearCrowdControlReduction()

    SendCharStateFaint(byReason)  #this must be below removeallbuff or there will be issues with states

    #remove mark from all partys which marked me
    g_pPartyManager.CleanMark(m_setMarkedByEnemyParty, GetID())

    return True

def GetAttackFollowRange(self) -> "float":
    fRange = 0.0

    pTarget = g_pObjectManager.GetChar(GetTargetHandle())
    if pTarget:
        fRange = GetAttackRange(pTarget)

    return fRange


#-------------------------------------------------------------------//
#	CHECK IF TARGET IS ATTACK ABLE
#-------------------------------------------------------------------//
def IsTargetAttackble(self, pTarget, wRange) -> "bool":
    if not IsAttackable(pTarget):
        return False

    if pTarget.GetStateManager().IsCharCondition(CHARCOND_FAKE_DEATH):
        return False
    elif pTarget.GetStateManager().IsCharCondition(CHARCOND_ATTACK_DISALLOW):
        return False

    fAdjustedScanRange = wRange
    fHeightDistance = wRange

    if pTarget.GetStateManager().IsCharCondition(CHARCOND_HIDING_KI):
        fAdjustedScanRange /= 2.0
        fHeightDistance /= 2.0

    if pTarget.GetAirState() == AIR_STATE_ON:
        # maybe update this ?

        if not IsInRange3(pTarget, fHeightDistance):
            return False

        if pTarget.GetCurLoc().y - GetCurLoc().y > CCharacterObject.GetAttackRange():
            return False
    elif not IsInRange(pTarget, fAdjustedScanRange):
        return False

    return True

def IsTargetAttackble(self, hTarget, wRange) -> "bool":
    pTarget = g_pObjectManager.GetChar(hTarget)
    if pTarget and pTarget.IsInitialized():
        return IsTargetAttackble(pTarget, wRange)

    return False


#--------------------------------------------------------------------------------------//
#	ON TARGET CHANGED
#--------------------------------------------------------------------------------------//
def OnTargetChanged(self, hOldTarget) -> None:
    if hOldTarget != INVALID_HOBJECT:
        pOldTarget = g_pObjectManager.GetChar(hOldTarget)
        if pOldTarget and pOldTarget.IsInitialized():
            pOldTarget.GetTargetListManager().OnTargetReleased(GetID())

    if GetTargetHandle() != INVALID_HOBJECT:
        pTarget = g_pObjectManager.GetChar(GetTargetHandle())
        if pTarget and pTarget.IsInitialized():
            pTarget.GetTargetListManager().OnTargeted(GetID(), GetObjType())

    #send my target to everyone who target me
    CNtlPacket packet(len(sGU_CHAR_TARGET_CHANGED))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_TARGET_CHANGED
    res.hTarget = GetTargetHandle()
    res.hObject = GetID()
    packet.SetPacketLen(len(sGU_CHAR_TARGET_CHANGED))
    GetTargetListManager().BroadcastTargetPacket(packet)


#-------------------------------------------------------------------//
#	CHECK IF CAN GO TO TARGET
#-------------------------------------------------------------------//
def IsReachable(self, pTarget, rlistCollisionPos) -> "bool":
    app = g_pApp

    if rlistCollisionPos.size() > 0:
        rlistCollisionPos.clear()

    if pTarget and pTarget.IsInitialized():
        if app.m_config.m_bEnableNavigator:
            if GetCurWorld():
                if GetNaviEngine().IsPathDataLoaded(GetCurWorld().GetTbldat().dwWorldResourceID):
                    fSubjectAgentRadius = Dbo_ConvertToAgentRadius(GetObjectRadius())

                    sNAVI_POS src(GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
                    sNAVI_POS dest(pTarget.GetCurLoc().x, pTarget.GetCurLoc().y, pTarget.GetCurLoc().z)

                    eResult = GetNaviEngine().CollisionTest(GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, dest, PATH_HORIZ_RANGE)
                    match eResult:
                        case eCOL_TEST_RESULT_INVALID_DEST_POS:
                            sFirstCollisionPos: "sNAVI_POS" = None
                            if GetNaviEngine().FirstCollisionTest(GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, dest, sFirstCollisionPos) == eCOL_TEST_RESULT_COL:
                                rlistCollisionPos.push_back(CNtlVector(sFirstCollisionPos.x, sFirstCollisionPos.y, sFirstCollisionPos.z))
                        break

                        case eCOL_TEST_RESULT_COL:
                            sFirstCollisionPos: "sNAVI_POS" = None
                            if GetNaviEngine().FirstCollisionTest(GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, dest, sFirstCollisionPos) == eCOL_TEST_RESULT_COL:
                                rlistCollisionPos.push_back(CNtlVector(sFirstCollisionPos.x, sFirstCollisionPos.y, sFirstCollisionPos.z))
                            vTempVector: "list" = None

                            return GetNaviEngine().FindPath(GetCurWorld().GetNaviInstanceHandle(), fSubjectAgentRadius, src, dest, vTempVector)
                        break

                        case eCOL_TEST_RESULT_NO_COL:
                            return True
                        break

                        case _:
                            return False
                            break
                else:
                    return True
        else:
            return True

    return False

def IsReachable(self, hTarget, rlistCollisionPos) -> "bool":
    if rlistCollisionPos.size() > 0:
        rlistCollisionPos.clear()

    pTarget = g_pObjectManager.GetChar(hTarget)
    if pTarget and pTarget.IsInitialized():
        return IsReachable(pTarget, rlistCollisionPos)

    return False


def ApplyPush(self, rvShift) -> "bool":
    app = g_pApp

    pWorld = GetCurWorld()
    if pWorld:
        rLoc: "CNtlVector" = None
        rDir: "CNtlVector" = None

        if app.GetGameMain().GetWorldManager().GetDestLocAfterCollision(pWorld, self, rvShift, rLoc, rDir):
            SetCurLoc(rLoc, pWorld)
            SetCurDir(rDir)

            return True
        else:
            ERR_LOG(LOG_GENERAL, "GetDestLocAfterCollision() failed., pWorld->GetID() = %u, GetCurLoc() = (%f, %f, %f)", pWorld.GetID(), GetCurLoc().x, GetCurLoc().y, GetCurLoc().z)
    else:
        ERR_LOG(LOG_GENERAL, "The bot doesn't belong to any world.(NULL == pWorld)., GetID() = %u", GetID())

    return False


#--------------------------------------------------------------------------------------//
#		SEND EFFECT AFFECTED
#--------------------------------------------------------------------------------------//
def SendEffectAffected(self, EffectTblidx, bySrcType, SrcTblidx, fArgument1, fArgument2, hCaster) -> None:
    CNtlPacket packet(len(sGU_EFFECT_AFFECTED))
    res = packet.GetPacketData()
    res.wOpCode = GU_EFFECT_AFFECTED
    res.handle = GetID()
    res.bySourceType = bySrcType
    res.effectTblidx = EffectTblidx
    res.fActualArgument1 = fArgument1
    res.fActualArgument2 = fArgument2
    res.hCaster = hCaster
    res.sourceTblidx = SrcTblidx
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_EFFECT_AFFECTED))
    self.Broadcast(packet)


#--------------------------------------------------------------------------------------//
#		SEND AUTO RECOVER EFFECT
#--------------------------------------------------------------------------------------//
def SendAutoRecoverNfy(self, Tblidx, buffIndex, bySrcType, commonConfigTblidx, dwRemainTime, dwRemainValue, recoverValue) -> None:
    CNtlPacket packet(len(sGU_AUTO_RECOVER_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_AUTO_RECOVER_NFY
    res.hHandle = GetID()
    res.buffIndex = buffIndex
    res.bySourceType = bySrcType
    res.commonConfigTblidx = commonConfigTblidx
    res.dwRemainTime = dwRemainTime
    res.dwRemainValue = dwRemainValue
    res.recoverValue = recoverValue
    res.tblidx = Tblidx
    packet.SetPacketLen(len(sGU_AUTO_RECOVER_NFY))
    self.Broadcast(packet)


def LpEpRecoverOnHit(self, hCaster, fDmg) -> None:
    CNtlPacket packet(len(sGU_CHAR_LP_EP_RECOVERED))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_LP_EP_RECOVERED
    res.hCaster = hCaster
    res.hSubject = GetID()

    res.lpEpRecovered.Reset()

    #check lp
    res.lpEpRecovered.targetLpRecoveredWhenHit = (GetCharAtt().GetLpRecoveryWhenHit() + (fDmg * GetCharAtt().GetLpRecoveryWhenHitInPercent() / 100.0))
    if res.lpEpRecovered.targetLpRecoveredWhenHit > 0:
        res.lpEpRecovered.bIsLpRecoveredWhenHit = True
    #check ep
    res.lpEpRecovered.dwTargetEpRecoveredWhenHit = (GetCharAtt().GetEpRecoveryWhenHit() + (fDmg * GetCharAtt().GetEpRecoveryWhenHitInPercent() / 100.0))
    if res.lpEpRecovered.dwTargetEpRecoveredWhenHit > 0:
        res.lpEpRecovered.bIsEpRecoveredWhenHit = True
    #check if lp or ep is being recovered
    if res.lpEpRecovered.bIsLpRecoveredWhenHit or res.lpEpRecovered.bIsEpRecoveredWhenHit:
        #broadcast packet
        Broadcast(packet)

        #update LP
        if res.lpEpRecovered.bIsLpRecoveredWhenHit:
            UpdateCurLP(res.lpEpRecovered.targetLpRecoveredWhenHit, True, False)

        #update EP
        if res.lpEpRecovered.bIsEpRecoveredWhenHit:
            UpdateCurEP(res.lpEpRecovered.dwTargetEpRecoveredWhenHit, True, False)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def CannotMoveByBuff(self) -> "bool":
    if GetCharStateID() == CHARSTATE_STUNNED:
        return True
    elif GetCharStateID() == CHARSTATE_SLEEPING:
        return True
    elif GetCharStateID() == CHARSTATE_PARALYZED:
        return True
    elif GetCharStateID() == CHARSTATE_KNOCKDOWN:
        return True

    return False


#--------------------------------------------------------------------------------------//
#		return true on death
#--------------------------------------------------------------------------------------//
def OnBuffDamage(self, hCaster, fValue) -> "bool":
    if fValue > 0.0:
        pCaster = None

        if hCaster != GetID():
            pCaster = g_pObjectManager.GetChar(hCaster)
            if pCaster:
                ChangeAggro(hCaster, DBO_AGGRO_CHANGE_TYPE_INCREASE, fValue / 2)

        UpdateCurLP(fValue, False, False)  #do not do "if(UpdateCurLP)". Because if cur lp is 0 then the function return false and player will not get into faint (becomes immortal)

        if GetCurLP() <= 0:
            return Faint(pCaster, FAINT_REASON_BUFF)

    return False


def StartTeleport(self, destLoc, destDir, worldid, byTeleType, directPlayIdx, bSyncDirectPlay, bTeleportAnotherServer) -> None:
    SetTeleportLoc(destLoc)
    SetTeleportDir(destDir)
    SetTeleportWorldID(worldid)
    SetTeleportType(byTeleType)

    # Cache previous teleport locations only if the worlds are different or if the cache is not initialized.
    if GetWorldID() != worldid or GetBeforeTeleportWorldID() == INVALID_WORLDID:
        SetBeforeTeleportLoc(GetCurLoc())
        SetBeforeTeleportWorldID(GetWorldID())

    SendCharStateDespawning(byTeleType)


#--------------------------------------------------------------------------------------//
#		SET CHARACTER STATE SLEEPING
#--------------------------------------------------------------------------------------//
def SendCharStateSleeping(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SLEEPING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = self.GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen( len(sGU_UPDATE_CHAR_STATE) )

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET CHARACTER STATE PARALYZED
#--------------------------------------------------------------------------------------//
def SendCharStateParalyzed(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_PARALYZED
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = self.GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen( len(sGU_UPDATE_CHAR_STATE) )

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET CHARACTER STATE STUNNED
#--------------------------------------------------------------------------------------//
def SendCharStateStunned(self, eStunType=DBO_STUN_TYPE_GENERAL*/, hCaster=INVALID_HOBJECT*/, bCheckCaster=False*/) -> None:
    if GetStateManager().CanCharStateTransition(CHARSTATE_STUNNED) == False:
        return

    m_sCharStun.eStunType = eStunType
    m_sCharStun.hCaster = hCaster
    m_sCharStun.bCheckCaster = bCheckCaster

    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_STUNNED
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateStunned.byStunType = eStunType
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):
        Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		SANDBAG
#--------------------------------------------------------------------------------------//
def SendCharStateSandbag(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SANDBAG
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
    GetStateManager().CopyFrom(res.sCharState)
    Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		Knockdown
#--------------------------------------------------------------------------------------//
def SendCharStateKnockdown(self, rShift) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_KNOCKDOWN
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = self.GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateKnockdown.vShift.x = rShift.x
    res.sCharState.sCharStateDetail.sCharStateKnockdown.vShift.y = rShift.y
    res.sCharState.sCharStateDetail.sCharStateKnockdown.vShift.z = rShift.z
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		Sliding
#--------------------------------------------------------------------------------------//
def SendCharStateSliding(self, rShift) -> None:
    # TODO: Is this correct?
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SLIDING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = self.GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateSliding.vShift.x = rShift.x
    res.sCharState.sCharStateDetail.sCharStateSliding.vShift.y = rShift.y
    res.sCharState.sCharStateDetail.sCharStateSliding.vShift.z = rShift.z

    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET STANDING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateStanding(self, bCheckState=True*/) -> None:
    if bCheckState and GetCharStateID() == CHARSTATE_STANDING:
        # if (IsPC())
        # printf("pc handle %u already in standing state \n", GetID());
        return

    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_STANDING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		SET PC CASTING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateCasting(self, castingtime, timeremaining, skillid, target) -> "bool":
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_CASTING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = self.GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateCasting.dwCastingTime = castingtime
    res.sCharState.sCharStateDetail.sCharStateCasting.dwCastingTimeRemaining = timeremaining
    res.sCharState.sCharStateDetail.sCharStateCasting.skillId = skillid
    res.sCharState.sCharStateDetail.sCharStateCasting.hTarget = target
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET PC ITEM CASTING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateItemCasting(self, castingtime, timeremaining, itemid, target) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_CASTING_ITEM
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateCastingItem.dwCastingTime = castingtime
    res.sCharState.sCharStateDetail.sCharStateCastingItem.dwCastingTimeRemaining = timeremaining
    res.sCharState.sCharStateDetail.sCharStateCastingItem.itemTblidx = itemid
    res.sCharState.sCharStateDetail.sCharStateCastingItem.hTarget = target
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET SKILL AFFECTING (state while skill usage)
#--------------------------------------------------------------------------------------//
def SendCharStateSkillAffecting(self, skillid, hTarget) -> "bool":
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SKILL_AFFECTING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateSkillAffecting.skillId = skillid
    res.sCharState.sCharStateDetail.sCharStateSkillAffecting.hTarget = hTarget
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET PC IDLE STATE
#--------------------------------------------------------------------------------------//
def SendCharStateIdle(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_CAMPING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET PC KEEPING EFFECT STATE
#--------------------------------------------------------------------------------------//
def SendCharStateKeepingEffect(self, skillTblidx) -> "bool":
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_KEEPING_EFFECT
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateKeepingEffect.skillId = skillTblidx
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET PC SPAWNING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateSpawning(self, byType, bSpawnDirection=True*/, bIsFaint=False*/) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_SPAWNING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateSpawning.byTeleportType = byType
    res.sCharState.sCharStateDetail.sCharStateSpawning.bSpawnDirection = bSpawnDirection
    res.sCharState.sCharStateDetail.sCharStateSpawning.bIsFaint = bIsFaint
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET FALLING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateFalling(self, byMoveDirection) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_FALLING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.vCurDir.y = 0.0  # y always 0.0f when falling !
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateFalling.byMoveFlag = NTL_MOVE_FLAG_FALLING
    res.sCharState.sCharStateDetail.sCharStateFalling.byMoveDirection = byMoveDirection
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET DESPAWNING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateDespawning(self, byTeleportType) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_DESPAWNING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateDespawning.byTeleportType = byTeleportType
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET OPERATING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateOperating(self, directTblidx, dwOperateTime, hTarget) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_OPERATING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateOperating.directTblidx = directTblidx
    res.sCharState.sCharStateDetail.sCharStateOperating.dwOperateTime = dwOperateTime
    res.sCharState.sCharStateDetail.sCharStateOperating.hTargetObject = hTarget
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		SET FOLLOWING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateFollowing(self, hTarget, fDistance, byMoveReason, vDestLoc, bRunMode, bBroadCast=True*/) -> "bool":
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_FOLLOWING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0

    if GetAirState() == AIR_STATE_ON:
        res.sCharState.sCharStateDetail.sCharStateFollwing.byMoveFlag = GetMoveFlag()
    else:
        if bRunMode:
            res.sCharState.sCharStateDetail.sCharStateFollwing.byMoveFlag = NTL_MOVE_FLAG_RUN  # to do: check if swimming
        else:
            res.sCharState.sCharStateDetail.sCharStateFollwing.byMoveFlag = NTL_MOVE_FLAG_WALK

    res.sCharState.sCharStateDetail.sCharStateFollwing.byMovementReason = byMoveReason
    res.sCharState.sCharStateDetail.sCharStateFollwing.fDistance = fDistance
    res.sCharState.sCharStateDetail.sCharStateFollwing.hTarget = hTarget
    res.sCharState.sCharStateDetail.sCharStateFollwing.vDestLoc.x = vDestLoc.x
    res.sCharState.sCharStateDetail.sCharStateFollwing.vDestLoc.y = vDestLoc.y
    res.sCharState.sCharStateDetail.sCharStateFollwing.vDestLoc.z = vDestLoc.z
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        if bBroadCast:
            Broadcast(packet)

        return True

    return False
#--------------------------------------------------------------------------------------//
#		SET TELEPORTING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateTeleporting(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_TELEPORTING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateTeleporting.byTeleportType = GetTeleportType()
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)


#--------------------------------------------------------------------------------------//
#		SET FOCUSING STATE | CALLED WHEN USING RP BALL
#--------------------------------------------------------------------------------------//
def SendCharStateFocusing(self) -> "bool":
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_FOCUSING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = True
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
        return True

    return False


def SendCharStateLeaving(self, eCharLeaveType, bSendPacket) -> None:
    if GetCharStateID() == CHARSTATE_LEAVING:
        return

    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_LEAVING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateLeaving.byLeavingType = eCharLeaveType
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState) and bSendPacket:  #if change state success then broadcast
        Broadcast(packet)

def SendCharStateDash(self, destLoc) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_DASH_PASSIVE
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateDashPassive.byMoveDirection = NTL_MOVE_F
    destLoc.CopyTo(res.sCharState.sCharStateDetail.sCharStateDashPassive.vDestLoc)
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
    GetStateManager().CopyFrom(res.sCharState)

    Broadcast(packet, self)  #send packet no matter what. Dont need to send to myself otherwise there will be issues when getting kd'ed while dashing

#--------------------------------------------------------------------------------------//
#		SET RIDING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateRiding(self, hBusId) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_RIDEON
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = AIR_STATE_OFF
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateRideOn.hTarget = hBusId
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		SET FAINT STATE
#--------------------------------------------------------------------------------------//
def SendCharStateFaint(self, byReason) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = self.GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_FAINTING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateFainting.byReason = byReason
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET PRIVATE SHOP STATE
#--------------------------------------------------------------------------------------//
def SendCharStatePrivateShop(self, bIsOwnerEmpty, byShopState, wcPrivateShopName) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_PRIVATESHOP
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.bIsOwnerEmpty = bIsOwnerEmpty
    res.sCharState.sCharStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.byShopState = byShopState
    wcscpy_s(res.sCharState.sCharStateDetail.sCharStatePrivateShop.sSummaryPrivateShopData.wcPrivateShopName, NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1, wcPrivateShopName)
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

#--------------------------------------------------------------------------------------//
#		SET AIR DASH ACCEL STATE
#--------------------------------------------------------------------------------------//
def SendCharStateAirDashAccel(self, byMoveDir, byMoveFlag) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_AIR_DASH_ACCEL
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = False
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateAirAccel.byMoveFlag = byMoveFlag
    res.sCharState.sCharStateDetail.sCharStateAirAccel.byMoveDirection = byMoveDir
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)
#--------------------------------------------------------------------------------------//
#		SET MOVING STATE
#--------------------------------------------------------------------------------------//
def SendCharStateMoving(self, byMoveDir, byFlag, bBroadCast) -> "bool":
    app = g_pApp

    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_MOVING
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.eAirState = GetAirState()
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateMoving.byMoveFlag = byFlag
    res.sCharState.sCharStateDetail.sCharStateMoving.byMoveDirection = byMoveDir

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        if bBroadCast:
            packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))
            Broadcast(packet)

        return True

    return False

#--------------------------------------------------------------------------------------//
#		SET DEST MOVE STATE
#--------------------------------------------------------------------------------------//
def SendCharStateDestMove(self, bHaveSecondDestLoc, rSecondDestLoc, actionPatternIndex, byDestLocCount, pavDestLoc, bRunMode) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_STATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_UPDATE_CHAR_STATE
    res.handle = GetID()
    res.sCharState.sCharStateBase.byStateID = CHARSTATE_DESTMOVE
    GetStateManager().CopyAspectTo(res.sCharState.sCharStateBase.aspectState)
    GetCurLoc().CopyTo(res.sCharState.sCharStateBase.vCurLoc)
    GetCurDir().CopyTo(res.sCharState.sCharStateBase.vCurDir)
    res.sCharState.sCharStateBase.bFightMode = GetFightMode()
    res.sCharState.sCharStateBase.dwConditionFlag = GetConditionState()
    res.sCharState.sCharStateBase.dwStateTime = 0
    res.sCharState.sCharStateDetail.sCharStateDestMove.actionPatternIndex = actionPatternIndex

    for i in range(0, byDestLocCount):
        res.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[i].x = pavDestLoc[i].x
        res.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[i].y = pavDestLoc[i].y
        res.sCharState.sCharStateDetail.sCharStateDestMove.avDestLoc[i].z = pavDestLoc[i].z

    if bRunMode:
        res.sCharState.sCharStateDetail.sCharStateDestMove.byMoveFlag = NTL_MOVE_FLAG_RUN  # to do: check if swimming
    else:
        res.sCharState.sCharStateDetail.sCharStateDestMove.byMoveFlag = NTL_MOVE_FLAG_WALK

    res.sCharState.sCharStateDetail.sCharStateDestMove.bHaveSecondDestLoc = bHaveSecondDestLoc
    res.sCharState.sCharStateDetail.sCharStateDestMove.byDestLocCount = byDestLocCount

    res.sCharState.sCharStateBase.eAirState = GetAirState()
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_STATE))

    if GetStateManager().CopyFrom(res.sCharState):  #if change state success then broadcast
        Broadcast(packet)

def StandUpIfPossible(self, byEndState, wEffectCodeEnd=INVALID_WORD*/) -> None:
    #
    # Checks if object can stand up. Used when buff effect ends.
    #
    # -- Rules for char being able to stand up
    # 1. The char state must be the same as the effect state which is being removed
    # 2. if user has the same state as the end state then check if other stuns still exist and apply them

    if GetCharStateID() == CHARSTATE_FAINTING or GetCharStateID() == CHARSTATE_KNOCKDOWN or GetCharStateID() == CHARSTATE_SANDBAG or GetCharStateID() == CHARSTATE_GUARD or GetCharStateID() == CHARSTATE_PRIVATESHOP:
        return

    if GetCharStateID() == byEndState:  #check if the last registered stun ends
        if GetBuffManager().CheckAndApplyOtherStun(byEndState, wEffectCodeEnd) == False:  #check if any previous stuns exist. If yes, then apply them and return true. Otherwise return false.
            SendCharStateStanding()

def StartCandy(self) -> None:
    SendCharStateStunned(DBO_STUN_TYPE_CANDY)

def EndCandy(self) -> None:
    if GetCharStateID() == CHARSTATE_STUNNED:
        SendCharStateStanding()



#--------------------------------------------------------------------------------------//
#		SET SPINNING ATTACK ASPECT STATE
#--------------------------------------------------------------------------------------//
def SendAspectStateSpinningAttack(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_ASPECT_STATE
    res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_SPINNING_ATTACK
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    self.Broadcast(packet)

    GetStateManager().CopyAspectFrom(res.aspectState)

#--------------------------------------------------------------------------------------//
#		SET INVALID ASPECT STATE
#--------------------------------------------------------------------------------------//
def SendAspectStateInvalid(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    res = packet.GetPacketData()
    res.handle = GetID()
    res.wOpCode = GU_UPDATE_CHAR_ASPECT_STATE
    res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_INVALID
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    Broadcast(packet)

    GetStateManager().CopyAspectFrom(res.aspectState)

#--------------------------------------------------------------------------------------//
#		SET ROLLING ATTACK ASPECT STATE
#--------------------------------------------------------------------------------------//
def SendAspectStateRollingAttack(self) -> None:
    CNtlPacket packet(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    res = packet.GetPacketData()
    res.handle = self.GetID()
    res.wOpCode = GU_UPDATE_CHAR_ASPECT_STATE
    res.aspectState.sAspectStateBase.byAspectStateId = ASPECTSTATE_ROLLING_ATTACK
    packet.SetPacketLen(len(sGU_UPDATE_CHAR_ASPECT_STATE))
    Broadcast(packet)

    GetStateManager().CopyAspectFrom(res.aspectState)


def Send_BotNonBattleActionPatternSet_UnitIdx(self, actionpatternIdx) -> None:
    CNtlPacket packet(len(sGU_CHAR_NONBATTLEACTIONPATTERNSET_UNITIDX_NFY))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_NONBATTLEACTIONPATTERNSET_UNITIDX_NFY
    res.hBotHandle = GetID()
    res.unitIdx = actionpatternIdx
    packet.SetPacketLen(len(sGU_CHAR_NONBATTLEACTIONPATTERNSET_UNITIDX_NFY))
    Broadcast(packet)


#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def AddScript(self, pScript) -> "bool":
    if pScript == None:
        return False

    if pScript.IsStopped():
        ERR_LOG(LOG_GENERAL, "Can not add script to player because script is stopped.")
        return False

    if m_ScriptMap.find(pScript.GetScriptID()) != m_ScriptMap.end():
        return False

    m_ScriptMap.insert(std.make_pair(pScript.GetScriptID(), pScript))

    return True

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RemScript(self, dwScriptID) -> None:
    m_ScriptMap.erase(dwScriptID)

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def GetScript(self, dwScriptID) -> "CScriptAlgoObject":
    dict.iterator it = m_ScriptMap.find(dwScriptID)
    if it != m_ScriptMap.end():
        return it.second

    return None

def GetScriptCount(self) -> "int":
    return m_ScriptMap.size()

#--------------------------------------------------------------------------------------//
#
#--------------------------------------------------------------------------------------//
def RemAllScript(self) -> None:
    if m_ScriptMap.size() > 0:
        for d in :map<DWORD, CScriptAlgoObject*>.iterator it = m_ScriptMap.begin(); it != m_ScriptMap.end(); it += 1:
            pScript = it.second
            if pScript:
                if IsPC():
                    pScript.NotifyPlayerLeave(GetID(), False)  #remove player from script. false is needed so we dont remove script from m_ScriptMap inside the function
                else:
                    if IsNPC():
                        pScript.RemoveNpc(GetTblidx())  #remove npc from script
                    elif IsMonster():
                        pScript.RemoveMob(self)  #remove mob from script

        m_ScriptMap.clear()

def ClearScripts(self) -> None:
    m_ScriptMap.clear()

def GetFirstScript(self, scripType) -> "CScriptAlgoObject":
    for d in :map<DWORD, CScriptAlgoObject*>.iterator it = m_ScriptMap.begin(); it != m_ScriptMap.end(); it += 1:
        pScript = it.second
        if pScript:
            if pScript.GetScriptType() == scripType:
                return pScript

    return None
