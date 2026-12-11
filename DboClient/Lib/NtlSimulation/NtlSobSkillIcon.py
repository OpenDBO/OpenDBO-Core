# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobSkillIcon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobSkillIcon.cpp` (542 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)

# shared
from NtlSkill import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)


# simulation
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)



def DEFINITION_MEMORY_POOL(arg0):

    RwBool CNtlSobSkillIcon.m_bUseReq = False
RwReal CNtlSobSkillIcon.m_fUseResTimeOut = 0.0


def __init__(self):
    SetClassID(SLCLASS_SKILL_ICON)
    SetClassName(SLCLASS_NAME_SKILL_ICON)

    m_byIconState = ICON_STATE_USEABLE
    m_fCoolTime = 0.0
    m_fMaxCoolTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobItemCreate = CNtlEventSobSkillCreate(pMsg.pData)
            pSobSkill = CNtlSobSkill(m_pSobObj)
            pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
            pSkillTbl = pSobSkillAttr.GetSkillTbl()
            m_fMaxCoolTime = pSkillTbl.wCool_Time

            if pSobItemCreate.uiRemainTime > 0:
                SetSkillIconState( ICON_STATE_COOLING, INVALID_BYTE, False, (m_fMaxCoolTime - ( pSobItemCreate.uiRemainTime * 0.001) ) )

            CreateImage(pSkillTbl.szIcon_Name)

def IsDragAndDropPossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobSkillIcon::IsDragAndDropPossible")

    pSobSkill = CNtlSobSkill(m_pSobObj)
    pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
    pSkillTbl = pSobSkillAttr.GetSkillTbl()

    if pSkillTbl.bySkill_Class == NTL_SKILL_CLASS_ACTIVE:
        NTL_RETURN(True)

    NTL_RETURN(False)

def IsUsePossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobSkillIcon::IsUsePossible")

    pSobSkill = CNtlSobSkill(m_pSobObj)
    pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
    pSkillTbl = pSobSkillAttr.GetSkillTbl()

    if pSkillTbl.bySkill_Class != NTL_SKILL_CLASS_ACTIVE:
        m_wErrorMsg = GAME_SKILL_NOT_ACTIVE_TYPE
        NTL_RETURN(False)

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    pState = pAvatar.GetServerFullState()
    if not pState:
        m_wErrorMsg = GAME_SKILL_CANT_CAST_NOW
        NTL_RETURN(False)

    pBeData = CNtlBeCharData(pAvatar.GetBehaviorData())

    byCharState = pState.sCharStateBase.byStateID
    stunType = pBeData.GetCtrlStuff().uExtra.sStun.byStunType
    aspectStateID = pAvatar.GetAspectState().sAspectStateBase.byAspectStateId
    qwCurCharCondition = pState.sCharStateBase.dwConditionFlag
    bIsSwimming = False
    bIsJumping = False
    airState = pState.sCharStateBase.eAirState

    bValidState = Dbo_IsValidStateToUseSkill(pSkillTbl.dwTransform_Use_Info_Bit_Flag, byCharState, stunType, aspectStateID, qwCurCharCondition, bIsSwimming, bIsJumping, airState, m_wErrorMsg)

    if bValidState == False:
        NTL_RETURN(False)

    NTL_RETURN(True)

def Use(self, hTargetSerialId, uiRPBonusType=0xFF*/, hTarget=INVALID_SERIAL_ID*/, pStatus=False*/) -> "RwBool":
    pAvatar = CNtlSLGlobal.GetInstance().GetSobAvatar()
    NTL_ASSERT(pAvatar, "CNtlSobSkillIcon::Use => pAvatar is null !!!")

    # Code to prevent the use of skills in tutorials
    if m_pSobObj.GetOwnerID() == pAvatar.GetSerialID():
        if not Logic_CanAttack_in_Tutorial( ETL_ATTACK_TYPE_SKILL_ATTACK ):
            NTL_RETURN(False)

    if not IsUsePossible():
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), Logic_GetResultCodeString(m_wErrorMsg, "").c_str())
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # casting test.

    if m_byIconState == ICON_STATE_COOLING:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_READY_TO_BE_CAST")
        NTL_RETURN(False)

    pSobSkill = CNtlSobSkill(m_pSobObj)
    pSobSkillAttr = CNtlSobSkillAttr(pSobSkill.GetSobAttr())
    pSkillTbl = pSobSkillAttr.GetSkillTbl()

    NTL_ASSERT(pSkillTbl != None, "CNtlSobSkillIcon::Use => skill table pointer is null !!!")

    # -----------------------------------------------------------------
    # LP/EP/RP check.
    uiCurrLp = 0
    uiCurrEp = 0
    byCurrRpStock = 0
    fRunSpeed = 0.0

    pOwnerSobObj = GetNtlSobManager().GetSobObject(m_pSobObj.GetOwnerID())
    if pOwnerSobObj:
        pSobActor = CNtlSobActor(pOwnerSobObj)

        if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_LIFE:
            pSobLifeAttr = CNtlSobLifeAttr(pSobActor.GetSobAttr())
            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

            uiCurrLp = pSobLifeAttr.GetLp()
            uiCurrEp = pSobLifeAttr.GetEp()
            byCurrRpStock = pAvatarInfo.sCharPf.byCurRPBall

        if pSobActor.GetActorFlags() & SLFLAG_ACTOR_HAVE_MOVEABLE:
            pMoveableAttr = CNtlSobMoveableAttr(pSobActor.GetSobAttr())
            fRunSpeed = pMoveableAttr.GetRunSpeed()

    if uiCurrLp < pSkillTbl.dwRequire_LP:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_ENOUGH_LP")
        NTL_RETURN(False)

    if uiCurrEp < pSkillTbl.wRequire_EP:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_ENOUGH_EP")
        NTL_RETURN(False)

    # Rp 검사 ( wRequire_RP 는 이제 일반스킬도 존재한다. )
    if byCurrRpStock < pSkillTbl.byRequire_RP_Ball and uiRPBonusType != 0xFF:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_ENOUGH_RP_BALL")
        NTL_RETURN(False)


    # -----------------------------------------------------------------
    # check if sub weapon required.
    if pSkillTbl.byRequire_Epuip_Slot_Type == EQUIP_SLOT_TYPE_SUB_WEAPON:
        hSubWeaponSerialId = Logic_GetEquipedSubWeaponItemSerial(pOwnerSobObj)
        if hSubWeaponSerialId == INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NO_REQUIRED_ITEM")
            NTL_RETURN(False)

    #-----------------------------------------------------------------
    hNewTargetSerialId = hTargetSerialId
    byRes = AppointTargetCheck(pSkillTbl, hTargetSerialId, hNewTargetSerialId)
    DBO_WARNING_MESSAGE("AppointTargetCheck: " << byRes)
    match byRes:
        case 0:
            NTL_RETURN(False)
        break

        case 1:
            # dash able skill
            if pSkillTbl.bDash_Able and fRunSpeed <= 0.:
                pTargetActor = GetNtlSobManager().GetSobObject(hNewTargetSerialId)
                if not pTargetActor:
                    CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
                    NTL_RETURN(False)

                fRange = Logic_GetRange(pOwnerSobObj.GetPosition(), pTargetActor.GetPosition())
                if fRange > pSkillTbl.fUse_Range_Max:
                    CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_CANT_CAST_NOW")
                    CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
                    NTL_RETURN(False)

            uiResultCode: "RwUInt32" = None
            if not GetNtlWorldConcept().CanUseSkill(hNewTargetSerialId, uiResultCode):
                CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), Logic_GetResultCodeString(uiResultCode, "").c_str())  # not sure
                NTL_RETURN(False)

            fSkillRange = Logic_GetSkillUseRange(pSkillTbl)

            CNtlSLEventGenerator.ActionMapSkillUse(pSobSkill.GetOwnerID(), True, hNewTargetSerialId, m_pSobObj.GetSerialID(), fSkillRange, pSobSkill.GetSlotIdx(), uiRPBonusType, pSkillTbl.tblidx)
        break

        case 2:
            if pStatus:
                CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_CANT_DO_THAT_TO_FREE_PVP_ZONE_TARGET")
                CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
                NTL_RETURN(False)

            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "DST_SKILL_PLEASE_SELECT_TARGET", False)
            StartSkillSelectMode()
            NTL_RETURN(False)
        break

        case 3:
            if pStatus == False:
                CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "DST_SKILL_PLEASE_SELECT_TARGET", False)
                StartSkillSelectMode()
                NTL_RETURN(False)

            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_INVALID_TARGET_APPOINTED")
            CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
            NTL_RETURN(False)
        break

        case 4:
            if pStatus:
                CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "DST_SKILL_OCCLUSION_CHECK", False)
                CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
                NTL_RETURN(False)

            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "DST_SKILL_PLEASE_SELECT_TARGET", False)
            StartSkillSelectMode()
            NTL_RETURN(False)
        break

        case 5:
            if pStatus:
                NTL_RETURN(False)

            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "DST_SKILL_PLEASE_SELECT_TARGET", False)
            StartSkillSelectMode()
            NTL_RETURN(False)
        break

    NTL_RETURN(True)

def AppointTargetCheck(self, pSkillTbldat, hTargetSerialId, rhTargetSerialId) -> "BYTE":
    NTL_ASSERT(pSkillTbldat, "CNtlSobSkillIcon::AppointTargetCheck => pSkillTbldat is null !!!")

    pAvatar = CNtlSLGlobal.GetInstance().GetSobAvatar()

    NTL_ASSERT(pAvatar, "CNtlSobSkillIcon::AppointTargetCheck => pAvatar is null !!!")
    DBO_WARNING_MESSAGE("pSkillTbldat->byAppoint_Target: " << pSkillTbldat.byAppoint_Target)
    rhTargetSerialId = hTargetSerialId
    if pSkillTbldat.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
        if hTargetSerialId != pAvatar.GetSerialID():
            rhTargetSerialId = pAvatar.GetSerialID()
    else:
        if pSkillTbldat.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_UNKNOWN:
            return 0

        pTargetActor = GetNtlSobManager().GetSobObject(hTargetSerialId)
        if pTargetActor:
            if pTargetActor.GetClassID() == SLCLASS_PLAYER:
                pTargetPlayerAttr = CNtlSobPlayerAttr(pTargetActor.GetSobAttr())

                if pTargetPlayerAttr.GetIsInFreePvpZone():
                    pPlayerAttr = CNtlSobPlayerAttr(pAvatar.GetSobAttr())

                    if pPlayerAttr.GetIsInFreePvpZone() == False:
                        return 2

        if Dbo_IsHarmfulEffectType(pSkillTbldat.bySkill_Active_Type):
            if hTargetSerialId == INVALID_SERIAL_ID:
                return 5

            if not ApplyTargetCheck(pSkillTbldat, hTargetSerialId):
                return 3

            if Logic_isEnemyTargetOcclusion(hTargetSerialId):
                return 4

            if pTargetActor == None:
                return 3

            #	if (!sub_4556C0(v31)) // to do
            #		return 3;

            if pTargetActor.GetClassID() == SLCLASS_TRIGGER_OBJECT or pTargetActor.GetClassID() == SLCLASS_EVENT_OBJECT or pTargetActor.GetClassID() == SLCLASS_DYNAMIC_OBJECT:  # not sure
                return 3
        elif not Logic_IsSkillSystemEffectCode(pSkillTbldat.tblidx, ACTIVE_WARP_STUN) and not Logic_IsSkillSystemEffectCode(pSkillTbldat.tblidx, ACTIVE_RESCUE) and not ApplyTargetCheck(pSkillTbldat, hTargetSerialId):
            return 3

    return 1

def SetSkillIconState(self, byIconState, byRpBonusType, bSpecialCoolTimeCheck=False */, fCoolTime=0.0 */) -> None:
    pSkillAttr = CNtlSobSkillAttr( m_pSobObj.GetSobAttr() )
    pSkillData = pSkillAttr.GetSkillTbl()

    # 스킬 쿨타임을 서버가 직접 제어하는 경우. 서버에서 새로 패킷이 날라오게 되어 있다.
    if bSpecialCoolTimeCheck and pSkillData.dwFunction_Bit_Flag & SKILL_FUNCTION_FLAG_SPECIAL_COOL_TIME_RULE:
        return

    m_fMaxCoolTime = pSkillData.wCool_Time

    if pSkillData.bySkill_Class == NTL_SKILL_CLASS_ACTIVE:
        pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( m_pSobObj.GetOwnerID() ) )
        m_fMaxCoolTime *= Logic_GetCoolingTimeFactor( pActor )

    if byRpBonusType == DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
        for i in range(0, DBO_MAX_RP_BONUS_COUNT_PER_SKILL):
            if pSkillData.abyRpEffect[i] == DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
                m_fMaxCoolTime = m_fMaxCoolTime - pSkillData.afRpEffectValue[i]
                if m_fMaxCoolTime <= 0.0:
                    m_fMaxCoolTime = 0.0
                break

    CNtlSobIcon.SetIconState( byIconState, fCoolTime )

def ApplyTargetCheck(self, pData, hTargetSerial) -> "RwBool":
    if hTargetSerial == INVALID_SERIAL_ID:
        return False
    else:
        pSobObj = GetNtlSobManager().GetSobObject( hTargetSerial )

        if not pSobObj:
            return False

        if pData.byApply_Range == DBO_SKILL_APPLY_RANGE_SINGLE:
            if pSobObj.GetClassID() == SLCLASS_AVATAR:
                if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_SELF or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_PARTY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                    return True
                else:
                    return False
            elif pSobObj.GetClassID() == SLCLASS_NPC:
                if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_NPC or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                    return True
                else:
                    return False
            elif pSobObj.GetClassID() == SLCLASS_MONSTER:
                if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ENEMY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY_MOB:
                    return True
                else:
                    return False
            elif pSobObj.GetClassID() == SLCLASS_PLAYER or pSobObj.GetClassID() == SLCLASS_PET:
                if GetNtlWorldConcept().IsEnemyTargetFromAvatarActor( None, hTargetSerial ):
                    if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ENEMY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY:
                        return True
                    else:
                        return False
                else:
                    if pSobObj.GetClassID() == SLCLASS_PET:
                        if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY:
                            return True
                        else:
                            return False
                    else:
                        if Logic_IsMyPartyMember( hTargetSerial ):
                            if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_PARTY or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY:
                                return True
                            else:
                                return False
                        else:
                            if pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ALLIANCE or pData.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY:
                                return True
                            else:
                                return False
        else:
            return True

    return False

def StartSkillSelectMode(self) -> None:
    if CNtlSLGlobal.m_bSelectSkillMode:
        CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)

    CNtlSLEventGenerator.ActionSkillSelectMode(True, m_pSobObj.GetSerialID())
