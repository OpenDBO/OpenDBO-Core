# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSkillContainer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSkillContainer.cpp` (889 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)

# shared
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from ActionTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobSkill import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobHTBSkill import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobHTBSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobActionSkill import *  # noqa: F403 (it is fine)
from NtlSobActionSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobActionSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)


def __init__(self):
    i: "RwInt32" = None

    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        m_hSerial[i] = INVALID_SERIAL_ID
    for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
        m_hHTBSerial[i] = INVALID_SERIAL_ID
    for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
        m_hActionSerial[i] = INVALID_SERIAL_ID

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSkillContainer::Create")

    NTL_RETURN(True)


def Destroy(self) -> None:
    NTL_FUNCTION("CNtlSkillContainer::Destroy")

    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobDelete(m_hSerial[i])
            m_hSerial[i] = INVALID_SERIAL_ID
    for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
        if m_hHTBSerial[i] != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobDelete(m_hHTBSerial[i])
            m_hHTBSerial[i] = INVALID_SERIAL_ID

    for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
        if m_hActionSerial[i] != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobDelete(m_hActionSerial[i])
            m_hActionSerial[i] = INVALID_SERIAL_ID

    NTL_RETURNVOID()

def SetSkillSerial(self, iSlotIdx, hSerial) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_PC_HAVE_SKILL, "CNtlSkillContainer::SetSkillSerial => slot id is invalid")

    m_hSerial[iSlotIdx] = hSerial

def SetHTBSkillSerial(self, iSlotIdx, hSerial) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_HTB_MAX_PC_HAVE_HTB_SKILL, "CNtlSkillContainer::SetHTBSkillSerial => slot id is invalid")

    m_hHTBSerial[iSlotIdx] = hSerial

def SetActionSkillSerial(self, iSlotIdx, hSerial) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_PC_HAVE_ACTION_SKILL, "CNtlSkillContainer::SetActionSkillSerial => slot id is invalid")

    m_hActionSerial[iSlotIdx] = hSerial

def GetSkillCount(self) -> "RwInt32":
    return NTL_MAX_PC_HAVE_SKILL

def GetSkill(self, iSlotIdx) -> "CNtlSobSkill":
    if iSlotIdx < 0 and iSlotIdx >= NTL_MAX_PC_HAVE_SKILL:
        return None

    return CNtlSobSkill( GetNtlSobManager().GetSobObject(m_hSerial[iSlotIdx]) )

def GetSkillFromTableId(self, uiTblId) -> "CNtlSobSkill":
    pSobObj: "CNtlSob" = None
    pSobSkillAttr: "CNtlSobSkillAttr" = None
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hSerial[i])
        pSobSkillAttr = CNtlSobSkillAttr( pSobObj.GetSobAttr() )
        pSkillTblData = pSobSkillAttr.GetSkillTbl()
        if pSkillTblData.tblidx == uiTblId:
            return CNtlSobSkill( pSobObj )

    return None

def GetSameKindSkillFromTableId(self, uiTblId) -> "CNtlSobSkill":
    pSobObj: "CNtlSob" = None
    pSobSkillAttr: "CNtlSobSkillAttr" = None
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hSerial[i])
        pSobSkillAttr = CNtlSobSkillAttr( pSobObj.GetSobAttr() )
        pSkillTblData = pSobSkillAttr.GetSkillTbl()
        if pSkillTblData.tblidx / 10 == uiTblId / 10:
            return CNtlSobSkill( pSobObj )

    return None

def GetSkillFromTable(self, iSlotIdx) -> "sSKILL_TBLDAT":
    pSobSkill = GetSkill(iSlotIdx)
    if pSobSkill == None:
        return None

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    return pSobSkillAttr.GetSkillTbl()

def GetSkillSlotIdx(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if hSerial == m_hSerial[i]:
            return i

    return -1

def SkillExists(self, minIdx, maxIdx) -> "RwBool":
    if minIdx == INVALID_TBLIDX or maxIdx == INVALID_TBLIDX:
        return False

    pSobObj: "CNtlSob" = None
    pSobSkillAttr: "CNtlSobSkillAttr" = None
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject( m_hSerial[i] )
        pSobSkillAttr = CNtlSobSkillAttr( pSobObj.GetSobAttr() )
        pSkillTblData = pSobSkillAttr.GetSkillTbl()

        if pSkillTblData.tblidx >= minIdx and pSkillTblData.tblidx <= maxIdx:
            return True

    return False

def IsNeedSkillPre(self, curIdx) -> "RwBool":
    if curIdx == INVALID_TBLIDX:
        return False

    pSobObj: "CNtlSob" = None
    pSobSkillAttr: "CNtlSobSkillAttr" = None
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hSerial[i])
        pSobSkillAttr = CNtlSobSkillAttr(pSobObj.GetSobAttr())
        pSkillTblData = pSobSkillAttr.GetSkillTbl()

        if pSkillTblData.uiRequire_Skill_Tblidx_Min_1 == curIdx or pSkillTblData.uiRequire_Skill_Tblidx_Min_2 == curIdx:
            return True

    return False

def GetHTBSkillCount(self) -> "RwInt32":
    return NTL_HTB_MAX_PC_HAVE_HTB_SKILL

def GetHTBSkill(self, iSlotIdx) -> "CNtlSobHTBSkill":
    if iSlotIdx < 0 and iSlotIdx >= NTL_HTB_MAX_PC_HAVE_HTB_SKILL:
        return None

    return CNtlSobHTBSkill( GetNtlSobManager().GetSobObject(m_hHTBSerial[iSlotIdx]) )

def GetHTBSkillFromTableId(self, uiTblId) -> "CNtlSobHTBSkill":
    pSobObj: "CNtlSob" = None
    pSobHTBSkillAttr: "CNtlSobHTBSkillAttr" = None
    for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
        if m_hHTBSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hHTBSerial[i])
        pSobHTBSkillAttr = CNtlSobHTBSkillAttr( pSobObj.GetSobAttr() )
        pHTBSkillTblData = pSobHTBSkillAttr.GetHTBSkillTbl()
        if pHTBSkillTblData.tblidx == uiTblId:
            return CNtlSobHTBSkill( pSobObj )

    return None

def GetHTBSkillFromTable(self, iSlotIdx) -> "sHTB_SET_TBLDAT":
    pSobHTBSkill = GetHTBSkill(iSlotIdx)
    if pSobHTBSkill == None:
        return None

    pSobHTBSkillAttr = CNtlSobHTBSkillAttr( pSobHTBSkill.GetSobAttr() )
    return pSobHTBSkillAttr.GetHTBSkillTbl()

def GetHTBSkillSlotIDx(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_HTB_MAX_PC_HAVE_HTB_SKILL):
        if hSerial == m_hHTBSerial[i]:
            return i

    return -1

def GetActionSkillCount(self) -> "RwInt32":
    return NTL_MAX_PC_HAVE_ACTION_SKILL

def GetActionSkill(self, iSlotIdx) -> "CNtlSobActionSkill":
    if iSlotIdx < 0 or iSlotIdx >= NTL_MAX_PC_HAVE_ACTION_SKILL:
        return None

    return CNtlSobActionSkill( GetNtlSobManager().GetSobObject(m_hActionSerial[iSlotIdx]) )

def GetActionSkillFromTableId(self, uiTblId) -> "CNtlSobActionSkill":
    pSobObj: "CNtlSob" = None
    pSobActionSkillAttr: "CNtlSobActionSkillAttr" = None
    for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
        if m_hActionSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hActionSerial[i])
        pSobActionSkillAttr = CNtlSobActionSkillAttr( pSobObj.GetSobAttr() )
        pActionSkillTblData = pSobActionSkillAttr.GetActionSkillTbl()
        if pActionSkillTblData.tblidx == uiTblId:
            return CNtlSobActionSkill( pSobObj )

    return None

def GetActionSkillFromTable(self, iSlotIdx) -> "sACTION_TBLDAT":
    pSobActionSkill = GetActionSkill(iSlotIdx)
    if pSobActionSkill == None:
        return None

    pSobActionSkillAttr = CNtlSobActionSkillAttr( pSobActionSkill.GetSobAttr() )
    return pSobActionSkillAttr.GetActionSkillTbl()

def GetActionSkillSlotIDx(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
        if hSerial == m_hActionSerial[i]:
            return i

    return -1
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_bDashPossible = False
    m_bChargingPossible = False
    m_bBlockingPossible = False
    m_bAirPossible = False

def CreateEventHandler(self, pMsg) -> None:
    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    pSobSkill: "CNtlSobSkill" = None
    for i in range(0, pAvatarInfo.bySkillCount):
        pSobSkill = CNtlSobSkill( CNtlSLEventGenerator.SobSkillCreate( pSobAvatar.GetSerialID(), SLCLASS_SKILL, INVALID_SERIAL_ID, pAvatarInfo.sSkillPf[i].tblidx, pAvatarInfo.sSkillPf[i].skillIndex, pAvatarInfo.sSkillPf[i].byRpBonusType, pAvatarInfo.sSkillPf[i].bIsRpBonusAuto, pAvatarInfo.sSkillPf[i].nExp, pAvatarInfo.sSkillPf[i].dwTimeRemaining) )

        SetSkillSerial(pAvatarInfo.sSkillPf[i].skillIndex, pSobSkill.GetSerialID())

        # passsive skill detecting
        PassiveSkillDetecting(pAvatarInfo.sSkillPf[i].tblidx)
    # HTB Create
    pSobHTBSkill: "CNtlSobHTBSkill" = None
    for i in range(0, pAvatarInfo.byHTBCount):
        pSobHTBSkill = CNtlSobHTBSkill( CNtlSLEventGenerator.SobHTBSkillCreate(pSobAvatar.GetSerialID(), SLCLASS_HTBSKILL, INVALID_SERIAL_ID, pAvatarInfo.sHTBPf[i].skillId, pAvatarInfo.sHTBPf[i].bySlotId, pAvatarInfo.sHTBPf[i].dwTimeRemaining) )
        SetHTBSkillSerial(pAvatarInfo.sHTBPf[i].bySlotId, pSobHTBSkill.GetSerialID())

    # sActionSkill Create
    pSobActionSkill: "CNtlSobActionSkill" = None
    pActionTable = API_GetTableContainer().GetActionTable()

    it: "CActionTable.TABLEIT" = None
    i = 0
    while True:  # was: for(i = 0 , it = pActionTable->Begin() ; it != pActionTable->End() ; ++it, ++i)  TODO(snake): figure out what this loop does
        pActionTableData = sACTION_TBLDAT( (*it).second )
        pSobActionSkill = CNtlSobActionSkill( CNtlSLEventGenerator.SobActionSkillCreate(SLCLASS_ACTIONSKILL, INVALID_SERIAL_ID, pActionTableData.tblidx, i) )
        pSobActionSkill.SetOwnerID(pSobAvatar.GetSerialID())
        SetActionSkillSerial(i, pSobActionSkill.GetSerialID())

    listPassiveSkillEffect = GetNtlSLGlobal().GetPassiveSkillEffectInfo()
    iter: "LIST_PASSIVE_SKILL_EFFECT_ITER" = None
    for iter in range(listPassiveSkillEffect.begin(), listPassiveSkillEffect.end()):
        pPassiveEffectData = &(*iter)

        pSobSkillAttr = CNtlSobSkillAttr( GetSkill( pPassiveEffectData.bySlotidx ).GetSobAttr() )
        pSobSkillAttr.UpdatePassiveEffect( pPassiveEffectData.sUpdatedSkillData )
    listPassiveSkillEffect.clear()

def AddEventHandler(self, pMsg) -> None:
    pSkillAdd = SNtlEventSobSkillAdd(pMsg.pData)

    NTL_ASSERT(pSkillAdd.bySkillSlotIdx >= 0 and pSkillAdd.bySkillSlotIdx < NTL_MAX_PC_HAVE_SKILL, "CNtlAvatarSkillContainer::AddEventHandler => slot id( " << pSkillAdd.bySkillSlotIdx << " ) is range out")

    NTL_ASSERT(m_hSerial[pSkillAdd.bySkillSlotIdx] == INVALID_SERIAL_ID, "CNtlAvatarSkillContainer::AddEventHandler => slot id( " << pSkillAdd.bySkillSlotIdx << " ) is valid skill exist")

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobSkill = CNtlSobSkill( CNtlSLEventGenerator.SobSkillCreate(pSobAvatar.GetSerialID(), SLCLASS_SKILL, INVALID_SERIAL_ID, pSkillAdd.uiSkillTblId, pSkillAdd.bySkillSlotIdx, DBO_RP_BONUS_TYPE_INVALID, False, 0) )

    SetSkillSerial(pSkillAdd.bySkillSlotIdx, pSobSkill.GetSerialID())

    # passive skill detecting
    PassiveSkillDetecting(pSkillAdd.uiSkillTblId)

def UpgradeEventHandler(self, pMsg) -> None:
    pSkillUpgrade = SNtlEventSobSkillUpgrade(pMsg.pData)

    NTL_ASSERT(pSkillUpgrade.bySkillSlotIdx >= 0 and pSkillUpgrade.bySkillSlotIdx < NTL_MAX_PC_HAVE_SKILL, "CNtlAvatarSkillContainer::UpgradeEventHandler => slot id( " << pSkillUpgrade.bySkillSlotIdx << " ) is range out")

    NTL_ASSERT(m_hSerial[pSkillUpgrade.bySkillSlotIdx] != INVALID_SERIAL_ID, "CNtlAvatarSkillContainer::UpgradeEventHandler => slot id( " << pSkillUpgrade.bySkillSlotIdx << " ) is not exist")

    pSobSkill = CNtlSobSkill( GetNtlSobManager().GetSobObject(m_hSerial[pSkillUpgrade.bySkillSlotIdx]) )

    NTL_ASSERT(pSobSkill, "CNtlAvatarSkillContainer::UpgradeEventHandler => skill object not exist")
    pSobSkill.HandleEvents(pMsg)

def ResetOneEventHandler(self, pMsg) -> None:
    pSkillResetOne = SNtlEventSobSkillResetOne(pMsg.pData)

    Skill = GetSkill(pSkillResetOne.skillIndex)
    if Skill:
        pSobSkillAttr = CNtlSobSkillAttr(Skill.GetSobAttr())

        NTL_ASSERT(pSkillResetOne.skillIndex >= 0 and pSkillResetOne.skillIndex < NTL_MAX_PC_HAVE_SKILL, "CNtlAvatarSkillContainer::UpgradeEventHandler => slot id( " << pSkillResetOne.skillIndex << " ) is range out")

        NTL_ASSERT(m_hSerial[pSkillResetOne.skillIndex] != INVALID_SERIAL_ID, "CNtlAvatarSkillContainer::UpgradeEventHandler => slot id( " << pSkillResetOne.skillIndex << " ) is not exist")

        if pSobSkillAttr.GetSkillTbl().bySkill_Grade != 1:
            Skill.HandleEvents(pMsg)

def SkillAction(self, pMsg) -> None:
    pSkillAction = SNtlEventSobSkillAction( pMsg.pData )
    pSobSkill = GetSkillFromTableId(pSkillAction.uiSkillTblId)
    if pSobSkill == None:
        NTL_ASSERTFAIL( "Skill TBLID " << pSkillAction.uiSkillTblId << " is Invalid" )
        return

    # RpBonusType에 따른 쿨타임 감소효과가 추가되었기 때문에 스킬아이콘 쿨타임은 밑의 함수를 이용해야 한다.
    pSobSkillIcon = CNtlSobSkillIcon( pSobSkill.GetIcon() )
    pSobSkillIcon.SetSkillIconState( CNtlSobSkillIcon.ICON_STATE_COOLING, pSkillAction.byRpBonusType, True )

def AddHTBEventHandler(self, msg) -> None:
    pHTBSkillAdd = SNtlEventSobHTBSkillAdd(msg.pData)

    NTL_ASSERT(pHTBSkillAdd.byHTBSkillSlotIdx >= 0 and pHTBSkillAdd.byHTBSkillSlotIdx < NTL_HTB_MAX_PC_HAVE_HTB_SKILL, "CNtlAvatarSkillContainer::AddEventHandler => slot id( " << pHTBSkillAdd.byHTBSkillSlotIdx << " ) is range out")

    NTL_ASSERT(m_hHTBSerial[pHTBSkillAdd.byHTBSkillSlotIdx] == INVALID_SERIAL_ID, "CNtlAvatarSkillContainer::AddEventHandler => slot id( " << pHTBSkillAdd.byHTBSkillSlotIdx << " ) is valid skill exist")

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSobHTBSkill = CNtlSobHTBSkill( CNtlSLEventGenerator.SobHTBSkillCreate(pSobAvatar.GetSerialID(), SLCLASS_HTBSKILL, INVALID_SERIAL_ID, pHTBSkillAdd.uiHTBSkillTblId, pHTBSkillAdd.byHTBSkillSlotIdx) )

    SetHTBSkillSerial(pHTBSkillAdd.byHTBSkillSlotIdx, pSobHTBSkill.GetSerialID())

def HTBSkillAction(self, msg) -> None:
    pHTBSkillAction = SNtlEventSobHTBSkillAction(msg.pData)
    pHTB = &pHTBSkillAction.pCharState.sCharStateDetail.sCharStateHTB

    pSobHTBSkill = GetHTBSkillFromTableId( pHTB.HTBId )
    if pSobHTBSkill == None:
        return

    pSobIcon = pSobHTBSkill.GetIcon()
    pSobIcon.SetIconState(CNtlSobIcon.ICON_STATE_COOLING)

def SocialActionCooling(self, msg) -> None:
    pSocialActionCooling = SNtlEventSobSocialActionCooling(msg.pData)
    pSelectedActionSkill = GetActionSkillFromTableId( pSocialActionCooling.uiTblIdx )
    if pSelectedActionSkill == None:
        NTL_ASSERTFAIL( "SocialAction TBLID " << pSocialActionCooling.uiTblIdx << " is Invalid" )
        return

    for i in range(0, NTL_MAX_PC_HAVE_ACTION_SKILL):
        if m_hActionSerial[i] == INVALID_SERIAL_ID:
            continue

        pActionSkill = CNtlSobActionSkill( GetNtlSobManager().GetSobObject( m_hActionSerial[i] ) )
        if pActionSkill == None:
            NTL_ASSERTFAIL( "ActionSkill Slot " << i << " has invalid serial" )
            return

        pActionSkill.GetIcon().SetIconState( CNtlSobIcon.ICON_STATE_COOLING )

def RPBonusSetupHandler(self, msg) -> None:
    pData = SNtlEventRpBonusSetupRes( msg.pData )

    pSobSkill = None
    pSobSkill = CNtlSobSkill( GetNtlSobManager().GetSobObject( m_hSerial[pData.bySlotIndex] ) )
    pSobSkill.GetSobAttr().HandleEvents( msg )

def SkillInitHandler(self, msg) -> None:
    i = 0

    # Initialize skill information. Do not initialize a guy whose NeedSp is 0.
    for i in range(0, NTL_MAX_PC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        #CNtlSobSkillAttr* pSobSkillAttr = reinterpret_cast<CNtlSobSkillAttr*>( GetSkill( i )->GetSobAttr() );
        #if( pSobSkillAttr->GetSkillTbl()->wRequireSP > 0 && pSobSkillAttr->GetSkillTbl()->wRequireSP != INVALID_WORD )
        if True:  # scoped block (python does not have those, so here is an if)
            CNtlSLEventGenerator.SobDelete( m_hSerial[i] )
            m_hSerial[i] = INVALID_SERIAL_ID

    # by daneos
    # we do not init HTB skills

    #for( i = 0 ; i < NTL_HTB_MAX_PC_HAVE_HTB_SKILL ; ++i )
    #{
    #	if( m_hHTBSerial[i] == INVALID_SERIAL_ID )
    #		continue;

    #	//CNtlSobHTBSkillAttr* pSobHTBSkillAttr = reinterpret_cast<CNtlSobHTBSkillAttr*>( GetSkill( i )->GetSobAttr() );
    #	//if( pSobHTBSkillAttr->GetHTBSkillTbl()->wRequireSP > 0 && pSobHTBSkillAttr->GetHTBSkillTbl()->wRequireSP != INVALID_WORD )
    #	{
    #		CNtlSLEventGenerator::SobDelete( m_hHTBSerial[i] );
    #		m_hHTBSerial[i] = INVALID_SERIAL_ID;
    #	}
    #}

def PassiveSkillEffectHandler(self, msg) -> None:
    pPassiveEffect = SNtlEventSetSkillPassiveEffect( msg.pData )

    pSobSkillAttr = CNtlSobSkillAttr( GetSkill( pPassiveEffect.bySkillSlotIdx ).GetSobAttr() )
    pSobSkillAttr.UpdatePassiveEffect( pPassiveEffect.pPassiveEffectData )

def PassiveSkillDetecting(self, uiTblId) -> None:
    pSkillTbl = API_GetTableContainer().GetSkillTable()
    pEffectTbl = API_GetTableContainer().GetSystemEffectTable()

    pSkillTblData = sSKILL_TBLDAT( pSkillTbl.FindData(uiTblId) )
    if not pSkillTblData:
        return

    for i in range(0, NTL_MAX_EFFECT_IN_SKILL):
        if pSkillTblData.skill_Effect[i] == INVALID_TBLIDX:
            continue

        pEffectTblData = sSYSTEM_EFFECT_TBLDAT( pEffectTbl.FindData(pSkillTblData.skill_Effect[i]) )
        if pEffectTblData.effectCode == PASSIVE_DASH:
            m_dwDashReqLP = pSkillTblData.dwRequire_LP
            m_wDashReqEP = pSkillTblData.wRequire_EP
            m_wDashReqRP = pSkillTblData.byRequire_RP_Ball
            m_bDashPossible = True
        elif pEffectTblData.effectCode == PASSIVE_CHARGE:
            m_bChargingPossible = True
        elif pEffectTblData.effectCode == PASSIVE_BLOCK_MODE:
            m_bBlockingPossible = True
        elif pEffectTblData.effectCode == PASSIVE_AIR_MASTERY:
            if m_bAirPossible == False:
                m_bAirPossible = True

                CNtlSLEventGenerator.EnableAir(True)
            m_bAirPossible = True

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        CreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobSkillAdd:
        AddEventHandler(pMsg)
    elif pMsg.Id == g_EventSobSkillUpgrade:
        UpgradeEventHandler(pMsg)
    elif pMsg.Id == g_EventSobSkillResetOne:
        ResetOneEventHandler(pMsg)
    elif pMsg.Id == g_EventSobSkillAction:
        SkillAction(pMsg)
    elif pMsg.Id == g_EventSobHTBSkillAdd:
        AddHTBEventHandler(pMsg)
    elif pMsg.Id == g_EventSobHTBSkillAction:
        HTBSkillAction(pMsg)
    elif pMsg.Id == g_EventSobSocialActionCooling:
        SocialActionCooling(pMsg)
    elif pMsg.Id == g_EventRpBonusSetupRes:
        RPBonusSetupHandler(pMsg)
    elif pMsg.Id == g_EventSkillInit:
        SkillInitHandler( pMsg )
    elif pMsg.Id == g_EventSetSkillPassiveEffect:
        PassiveSkillEffectHandler( pMsg )

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        m_hSerial[i] = INVALID_SERIAL_ID
        m_byUseBasis[i] = INVALID_BYTE
        m_wUseLp[i] = INVALID_WORD
        m_wUseTime[i] = INVALID_WORD

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPetSkillContainer::Destroy")

    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        if m_hSerial[i] != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobDelete(m_hSerial[i])

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pPetCreate = SNtlEventSobPetCreate( pMsg.pData )

        # Skill의 AI 조건을 읽기 위해 NPC 테이블을 읽어놓는다.
        pNpcTblData: "sNPC_TBLDAT" = None
        pNpcTable = API_GetTableContainer().GetNpcTable()

        if pPetCreate.bOwnerAvatar:
            pNpcTblData = sNPC_TBLDAT( pNpcTable.FindData(pPetCreate.uPetBrief.pPetProfile.npcTblidx) )
        else:
            pNpcTblData = sNPC_TBLDAT( pNpcTable.FindData(pPetCreate.uPetBrief.pPetBrief.npcTblidx) )

        pSummonPetSkillInfo = GetNtlSLGlobal().GetAvatarSummonPetSkillInfo()
        pSobObj = CNtlSob( pPetCreate.pSobObj )
        pSobSkill: "CNtlSobSkill" = None

        for i in range(0, pSummonPetSkillInfo.bySkillCount):
            pSobSkill = CNtlSobSkill( CNtlSLEventGenerator.SobSkillCreate( pSobObj.GetSerialID(), SLCLASS_SKILL, INVALID_SERIAL_ID, pSummonPetSkillInfo.aSkillInfo[i].tblidx, pSummonPetSkillInfo.aSkillInfo[i].skillIndex, DBO_RP_BONUS_TYPE_INVALID, False, 0) )

            SetSkillSerial(pSummonPetSkillInfo.aSkillInfo[i].skillIndex, pSobSkill.GetSerialID())

            # Table Index와 매칭되는 AI 데이타를 읽어서 Skill에 세팅한다.
            for j in range(0, NTL_MAX_NPC_HAVE_SKILL):
                if pSummonPetSkillInfo.aSkillInfo[i].tblidx == pNpcTblData.use_Skill_Tblidx[j]:
                    # AI 세팅
                    SetSkillUseBasis( pSummonPetSkillInfo.aSkillInfo[i].skillIndex, pNpcTblData.byUse_Skill_Basis[j] )
                    SetSkillUseLp( pSummonPetSkillInfo.aSkillInfo[i].skillIndex, pNpcTblData.wUse_Skill_LP[j] )
                    SetSkillUseTime( pSummonPetSkillInfo.aSkillInfo[i].skillIndex, pNpcTblData.wUse_Skill_Time[j] )
    elif pMsg.Id == g_EventSobSkillAction:
        pSkillAction = SNtlEventSobSkillAction( pMsg.pData )
        pSobSkill = GetSkillFromTableId(pSkillAction.uiSkillTblId)
        if pSobSkill == None:
            return

        pSobSkillIcon = CNtlSobSkillIcon( pSobSkill.GetIcon() )
        # Skill Icon 의 쿨링 타임
        pSobSkillIcon.SetSkillIconState( CNtlSobSkillIcon.ICON_STATE_COOLING, INVALID_BYTE, True )

def SetSkillSerial(self, iSlotIdx, hSerial) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_NPC_HAVE_SKILL, "CNtlPetSkillContainer::SetSkillSerial => slot id is invalid")

    m_hSerial[iSlotIdx] = hSerial

def SetSkillUseBasis(self, iSlotIdx, byUseBasis) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_NPC_HAVE_SKILL, "CNtlPetSkillContainer::SetSkillUseBasis => slot id is invalid")

    m_byUseBasis[iSlotIdx] = byUseBasis

def SetSkillUseLp(self, iSlotIdx, wUseLp) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_NPC_HAVE_SKILL, "CNtlPetSkillContainer::SetSkillUseLp => slot id is invalid")

    m_wUseLp[iSlotIdx] = wUseLp

def SetSkillUseTime(self, iSlotIdx, wUseTime) -> None:
    NTL_ASSERT(iSlotIdx >= 0 and iSlotIdx < NTL_MAX_NPC_HAVE_SKILL, "CNtlPetSkillContainer::SetSkillUseTime => slot id is invalid")

    m_wUseTime[iSlotIdx] = wUseTime

def GetSkillCount(self) -> "RwInt32":
    return NTL_MAX_NPC_HAVE_SKILL

def GetSkill(self, iSlotIdx) -> "CNtlSobSkill":
    if iSlotIdx < 0 and iSlotIdx >= NTL_MAX_NPC_HAVE_SKILL:
        return None

    return CNtlSobSkill( GetNtlSobManager().GetSobObject(m_hSerial[iSlotIdx]) )

def GetSkillFromTableId(self, uiTblId) -> "CNtlSobSkill":
    pSobObj: "CNtlSob" = None
    pSobSkillAttr: "CNtlSobSkillAttr" = None
    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        if m_hSerial[i] == INVALID_SERIAL_ID:
            continue

        pSobObj = GetNtlSobManager().GetSobObject(m_hSerial[i])
        pSobSkillAttr = CNtlSobSkillAttr( pSobObj.GetSobAttr() )
        pSkillTblData = pSobSkillAttr.GetSkillTbl()
        if pSkillTblData.tblidx == uiTblId:
            return CNtlSobSkill( pSobObj )

    return None

def GetSkillFromTable(self, iSlotIdx) -> "sSKILL_TBLDAT":
    pSobSkill = GetSkill(iSlotIdx)
    if pSobSkill == None:
        return None

    pSobSkillAttr = CNtlSobSkillAttr( pSobSkill.GetSobAttr() )
    return pSobSkillAttr.GetSkillTbl()

def GetSkillSlotIdx(self, hSerial) -> "RwInt32":
    for i in range(0, NTL_MAX_NPC_HAVE_SKILL):
        if hSerial == m_hSerial[i]:
            return i

    return -1

def GetSkillUseBasis(self, iSlotIdx) -> "RwUInt8":
    if iSlotIdx < 0 and iSlotIdx >= NTL_MAX_NPC_HAVE_SKILL:
        return 0

    return m_byUseBasis[iSlotIdx]

def GetSkillUseLp(self, iSlotIdx) -> "RwUInt16":
    if iSlotIdx < 0 and iSlotIdx >= NTL_MAX_NPC_HAVE_SKILL:
        return 0

    return m_wUseLp[iSlotIdx]

def GetSkillUseTime(self, iSlotIdx) -> "RwUInt16":
    if iSlotIdx < 0 and iSlotIdx >= NTL_MAX_NPC_HAVE_SKILL:
        return 0

    return m_wUseTime[iSlotIdx]
