# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActionSkillIcon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActionSkillIcon.cpp` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobActionSkillIcon import *  # noqa: F403 (it is fine)

# shared
from NtlSkill import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)


# peessitemp : table data로 바뀔 예정.
MAX_ACTION_COOLTIME = 3.0

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetClassID(SLCLASS_ACTIONSKILL_ICON)
        SetClassName(SLCLASS_NAME_ACTIONSKILL_ICON)

        m_byIconState = ICON_STATE_USEABLE
        m_fCoolTime = 0.0
        m_fMaxCoolTime = 0.0

def __del__(self):
    pass  # TODO(snake): port the rest of this


def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobActionSkill = CNtlSobActionSkill(m_pSobObj)
        pSobActionSkillAttr = CNtlSobActionSkillAttr(pSobActionSkill.GetSobAttr())
        pActionSkillTbl = pSobActionSkillAttr.GetActionSkillTbl()
        m_fMaxCoolTime = MAX_ACTION_COOLTIME
        CreateImage(pActionSkillTbl.szIcon_Name)

def IsDragAndDropPossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobActionSkillIcon::IsDragAndDropPossible")

    NTL_RETURN(True)

def IsUsePossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobActionSkillIcon::IsUsePossible")

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    # 비히클, 스피닝어택중일때는 액션스킬은 사용하지 못한다
    if Logic_IsTransform(pAvatar):
        byAspectStateID = pAvatar.GetAspectState().sAspectStateBase.byAspectStateId
        match byAspectStateID:
            case ASPECTSTATE_SPINNING_ATTACK:
                m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_SPINNING_ATTACK
                NTL_RETURN(False)
            break
            case ASPECTSTATE_VEHICLE:
                m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_VEHICLE
                NTL_RETURN(False)
            break
            case ASPECTSTATE_ROLLING_ATTACK:
                m_wErrorMsg = GAME_SKILL_CANT_USE_SKILL_WHEN_ROLLING_ATTACK
                NTL_RETURN(False)
            break

    NTL_RETURN(True)

def Use(self, hTargetSerialId, uiRPBonusType=0xFF*/, hTarget=INVALID_SERIAL_ID*/, pStatus=False*/) -> "RwBool":
    NTL_FUNCTION("CNtlSobActionSkillIcon::Use")

    pSobAction = CNtlSobActionSkill( m_pSobObj )
    pSobActionAttr = CNtlSobActionSkillAttr( pSobAction.GetSobAttr() )
    pActionTblData = pSobActionAttr.GetActionSkillTbl()

    NTL_ASSERT(pActionTblData, "CNtlSobActionSkillIcon::Use => table data is not exist")

    # 쿨타임 검사.
    if m_byIconState == ICON_STATE_COOLING:
        CNtlSLEventGenerator.SysMsg( m_pSobObj.GetOwnerID(), "GAME_SKILL_NOT_READY_TO_BE_CAST" )
        NTL_RETURN( False )

    if not IsUsePossible():
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), Logic_GetResultCodeString(m_wErrorMsg, "").c_str())
        NTL_RETURN(False)

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    if pActionTblData.byETC_Action_Type != ACTION_FUNC_TYPE_NORMAL_DICE_OPEN:
        if pAvatar.IsAirMode():
            CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_CHAR_IS_WRONG_STATE")
            NTL_RETURN(False)

    if pActionTblData.byAction_Type == ACTION_TYPE_SOCIAL_ACTION:
        CNtlSLEventGenerator.ActionMapSocialUse(pActionTblData.tblidx)
    else:
        match pActionTblData.byETC_Action_Type:
            case ACTION_FUNC_TYPE_PC_SHOP_OPEN:
                # 10M 이내에 개인상점이 있는지 물어보고 있다면 개인상점을 열지 못하게 한다.
                if Logic_IsCanCreatePrivateShop():
                    CNtlSLEventGenerator.ActionMapPrivateShopOpen()
            break
            case ACTION_FUNC_TYPE_SCOUTER_USE:
                pass  # TODO(snake): port the rest of this
                # do nothing, we will remove the scouter action skill
            break
            case ACTION_FUNC_TYPE_NORMAL_DICE_OPEN:
                CNtlSLEventGenerator.ActionMapDice()
            break
            case ACTION_FUNC_TYPE_BASIC_ATTACK:
                CNtlSLEventGenerator.ActionFuncBasicAttack()
            break
            case ACTION_FUNC_TYPE_ASSIST:
                CNtlSLEventGenerator.ActionFuncAssist()
            break
            case ACTION_FUNC_TYPE_GET_ITEM:
                CNtlSLEventGenerator.ActionFuncGetItem()
            break
            case ACTION_FUNC_TYPE_RELAX_ACTION:
                CNtlSLEventGenerator.ActionFuncSitAndStand()
            break
            case _:
                NTL_ASSERTFAIL( "CNtlSobActionSkillIcon::Use : Invalid ActionTblData->byETC_Action_Type" )
            break

    NTL_RETURN(True)
