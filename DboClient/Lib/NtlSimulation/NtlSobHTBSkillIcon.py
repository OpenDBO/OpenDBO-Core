# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobHTBSkillIcon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobHTBSkillIcon.cpp` (250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillIcon import *  # noqa: F403 (it is fine)

# shared
from NtlSkill import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)


def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetClassID(SLCLASS_HTBSKILL_ICON)
        SetClassName(SLCLASS_NAME_HTBSKILL_ICON)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobHTBSkillCreate( pMsg.pData )

        pSobHTBSkill = CNtlSobHTBSkill(m_pSobObj)
        pSobHTBSkillAttr = CNtlSobHTBSkillAttr(pSobHTBSkill.GetSobAttr())
        pHTBSkillTbl = pSobHTBSkillAttr.GetHTBSkillTbl()
        m_fMaxCoolTime = pHTBSkillTbl.wCool_Time

        if pSobCreate.uiRemainTime > 0:
            SetIconState( ICON_STATE_COOLING, m_fMaxCoolTime - ( pSobCreate.uiRemainTime / 1000.0 ) )

        CreateImage(pHTBSkillTbl.szIcon_Name)

def IsDragAndDropPossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobHTBSkillIcon::IsDragAndDropPossible")

    NTL_RETURN(True)

def IsUsePossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobHTBSkillIcon::IsUsePossible")

    pHTBSkill = CNtlSobHTBSkill( GetSobObj() )
    pHTBSkillAttr = CNtlSobHTBSkillAttr( pHTBSkill.GetSobAttr() )
    pSkillTable = API_GetTableContainer().GetSkillTable()
    pSkillData = None

    for k in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
        if pHTBSkillAttr.GetHTBSkillTbl().aHTBAction[k].skillTblidx != INVALID_TBLIDX:
            pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pHTBSkillAttr.GetHTBSkillTbl().aHTBAction[k].skillTblidx ) )
            break

    # 비히클, 스피닝어택중일때는 HTB스킬은 사용하지 못한다
    if Logic_IsTransform(GetNtlSLGlobal().GetSobAvatar()):
        flag = pSkillData.dwTransform_Use_Info_Bit_Flag
        byAspectStateID = GetNtlSLGlobal().GetSobAvatar().GetAspectState().sAspectStateBase.byAspectStateId
        match byAspectStateID:
            case ASPECTSTATE_SUPER_SAIYAN:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SUPER_SAIYAN):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_SUPER_SAIYAN
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_PURE_MAJIN:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_PURE_MAJIN):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_PURE_MAJIN
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_GREAT_NAMEK:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_GREAT_NAMEK):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_GREAT_NAMEK
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_KAIOKEN:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_KAIOKEN):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_KAIOKEN
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_SPINNING_ATTACK:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_SPINNING_ATTACK):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_SPINNING_ATTACK
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_VEHICLE:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_VEHICLE):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_VEHICLE
                    NTL_RETURN(False)
            break
            case ASPECTSTATE_ROLLING_ATTACK:
                if not (flag & SKILL_TRANSFORM_USE_INFO_FLAG_ABLE_WHEN_ROLLING_ATTACK):
                    m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_ROLLING_ATTACK
                    NTL_RETURN(False)
            break

    NTL_RETURN(True)

def Use(self, hTargetSerialId, uiRPBonusType=0xFF*/, hTarget=INVALID_SERIAL_ID*/, pStatus=False*/) -> "RwBool":
    NTL_FUNCTION("CNtlSobHTBSkillIcon::Use")

    if not IsUsePossible():
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), Logic_GetResultCodeString(m_wErrorMsg, "").c_str())
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # casting 검사.

    if m_byIconState == ICON_STATE_COOLING:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_READY_TO_BE_CAST")
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # target 유효 검사.

    # 자기 자신을 click하고 사용했을 경우.
    if m_pSobObj.GetOwnerID() == hTargetSerialId:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_INVALID_TARGET_APPOINTED")
        NTL_RETURN(False)

    pSobObj = GetNtlSobManager().GetSobObject(hTargetSerialId)
    if pSobObj == None:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NO_TARGET_APPOINTED")
        NTL_RETURN(False)

    if not pSobObj.CanHurted():
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")
        NTL_RETURN(False)



    pSobHTBSkill = CNtlSobHTBSkill(m_pSobObj)
    pSobHTBSkillAttr = CNtlSobHTBSkillAttr(pSobHTBSkill.GetSobAttr())
    pHTBSkillTbl = pSobHTBSkillAttr.GetHTBSkillTbl()

    NTL_ASSERT(pHTBSkillTbl != None, "CNtlSobHTBSkillIcon::Use => HTB skill table pointer is null !!!")


    # -----------------------------------------------------------------
    # EP/RP check.
    pOwnerSobObj = GetNtlSobManager().GetSobObject(m_pSobObj.GetOwnerID())
    uiCurrEp = Logic_GetEp(pOwnerSobObj)
    uiCurrRpStock = Logic_GetRpStock(pOwnerSobObj)

    if uiCurrEp < pHTBSkillTbl.wNeed_EP:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_ENOUGH_EP")
        NTL_RETURN(False)

    if uiCurrRpStock < DBO_HTB_PREREQUISITE_RP_BALL:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_ENOUGH_RP_BALL")
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # follow range check.

    fSkillRange = 0
    for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
        if pHTBSkillTbl.aHTBAction[i].skillTblidx != INVALID_TBLIDX:
            pSkillTbl = API_GetTableContainer().GetSkillTable()
            pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(pHTBSkillTbl.aHTBAction[i].skillTblidx) )
            fSkillRange = Logic_GetSkillUseRange(pSkillTblData)
            break

    #-----------------------------------------------------------------
    # event 보내기.

    CNtlSLEventGenerator.ActionMapHTBUse(pSobHTBSkill.GetOwnerID(), hTargetSerialId, pSobHTBSkill.GetSerialID(), fSkillRange, pSobHTBSkill.GetSlotIdx())

    NTL_RETURN(True)

def SetIconState(self, byIconState, fCoolTIme=0.0 */) -> None:
    pHTBAttr = CNtlSobHTBSkillAttr( m_pSobObj.GetSobAttr() )
    pHTBData = pHTBAttr.GetHTBSkillTbl()

    m_fMaxCoolTime = pHTBData.wCool_Time

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject( m_pSobObj.GetOwnerID() ) )
    m_fMaxCoolTime *= Logic_GetCoolingTimeFactor( pActor )

    CNtlSobIcon.SetIconState( byIconState, fCoolTIme )
