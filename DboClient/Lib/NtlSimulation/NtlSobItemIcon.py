# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItemIcon.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItemIcon.cpp` (473 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from NtlMovement import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDef import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)



def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        SetClassID(SLCLASS_ITEM_ICON)
        SetClassName(SLCLASS_NAME_ITEM_ICON)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Destroy(self) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if Logic_IsCoolTimeUpdate( CNtlSobActor( GetNtlSLGlobal().GetSobAvatar() ) ):
        if m_byIconState == ICON_STATE_COOLING:
            m_fCoolTime += fElapsed*m_fCollingUpdateFactor

            if m_fCoolTime >= m_fMaxCoolTime:
                m_fCoolTime = m_fMaxCoolTime
                SetIconState( ICON_STATE_USEABLE )

                pSobItemAttr = CNtlSobItemAttr( m_pSobObj.GetSobAttr() )
                if not pSobItemAttr.GetDurationType():
                    GetNtlSobManager().RemoveUpdateQueue( m_pSobObj )

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        pSobItemCreate = SNtlEventSobItemCreate(pMsg.pData)
            pSobItem = CNtlSobItem(m_pSobObj)
            pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

            if pSobItemCreate.bNeedToIdentify:
                CreateImage( UNIDENTIFIED_ICON_NAME )
            else:
                pItemTbl = pSobItemAttr.GetItemTbl()

                if pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
                    CreateImage(SEALED_ICON_NAME)
                else:
                    CreateImage(pItemTbl.szIcon_Name)

                if pItemTbl.Use_Item_Tblidx == INVALID_TBLIDX:
                    return

                pUseItemTbl = API_GetTableContainer().GetUseItemTable()
                pUseItemTblData = sUSE_ITEM_TBLDAT(pUseItemTbl.FindData(pItemTbl.Use_Item_Tblidx))
                if pUseItemTblData:
                    NTL_ASSERT(GetNtlSLGlobal().GetSobAvatar(), "Not exist sob avatar instance")

                    pCooltimeData = GetNtlSLGlobal().GetSobAvatar().GetInventory().GetFirstItemCooltimeInfo(pUseItemTblData.dwCool_Time_Bit_Flag)

                    if pCooltimeData:
                        if pCooltimeData.fCoolTime != 0.0:
                            SetIconState(CNtlSobIcon.ICON_STATE_COOLING, pCooltimeData.fCoolTime, pCooltimeData.fCurrentTime)
    elif pMsg.Id == g_EventSobItemUpdate:
        pSobItemUpdate = SNtlEventSobItemUpdate(pMsg.pData)

        # 이때는 Attr보다 먼저 Update 됨.
        pSobItem = CNtlSobItem(m_pSobObj)
        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

        # 이전엔 ItemUnIdentified였다가 풀렸을때.
        if pSobItemAttr.IsNeedToIdentify() and not pSobItemUpdate.bNeedToIdentify:
            pItemData = sITEM_TBLDAT( API_GetTableContainer().GetItemTable().FindData( pSobItemUpdate.uiItemTblId ) )
            CreateImage(pItemData.szIcon_Name)
    elif pMsg.Id == g_EventSobWarehouseItemMove or pMsg.Id == g_EventSobWarehouseItemStackMove:
        pSobItem = CNtlSobItem( m_pSobObj )
        if pSobItem.GetItemPosition() != CNtlSobItem.SIP_BAG_CHILD:
            CNtlSLEventGenerator.SobDeleteQuickSlotIcon( m_pSobObj.GetSerialID() )
    elif pMsg.Id == g_EventSobItemRestrictionUpdate:
        pAvatar = GetNtlSLGlobal().GetSobAvatar()

        pSobItemUpdate = SNtlEventSobItemRestrictionUpdate(pMsg.pData)

        pSobItem = CNtlSobItem(m_pSobObj)
        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

        # if item get sealed update texture
        if pSobItemUpdate.byRestrictState == ITEM_RESTRICT_STATE_TYPE_SEAL:
            CreateImage(SEALED_ICON_NAME)
        #if item get unsealed, update texture
        elif pSobItemUpdate.byRestrictState != ITEM_RESTRICT_STATE_TYPE_SEAL and pSobItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
            pItemTbl = pSobItemAttr.GetItemTbl()

            CreateImage(pItemTbl.szIcon_Name)
        else:
            DBO_WARNING_MESSAGE("unknown..")

def IsDragAndDropPossible(self) -> "RwBool":
    return True

def IsUsePossible(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobItemIcon::IsUsePossible")

    pSobItem = CNtlSobItem(m_pSobObj)
    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    pItemTbl = pSobItemAttr.GetItemTbl()

    if pItemTbl == None:
        NTL_RETURN( False )

    if pItemTbl.Use_Item_Tblidx == INVALID_TBLIDX:
        NTL_RETURN(False)

    pUseItemTblData = sUSE_ITEM_TBLDAT(API_GetTableContainer().GetUseItemTable().FindData(pItemTbl.Use_Item_Tblidx))
    if not pUseItemTblData:
        NTL_RETURN(False)

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    pState = pAvatar.GetServerFullState()
    if not pState:
        m_wErrorMsg = GAME_ITEM_CANT_USE_NOW
        NTL_RETURN(False)

    pBeData = CNtlBeCharData(pAvatar.GetBehaviorData())

    byCharState = pState.sCharStateBase.byStateID
    aspectStateID = pAvatar.GetAspectState().sAspectStateBase.byAspectStateId
    qwCurCharCondition = pState.sCharStateBase.dwConditionFlag
    bIsSwimming = pBeData.GetMoveStuff().byFormFlag == NTL_MOVE_FLAG_SWIM
    bIsJumping = pBeData.GetJumpStuff().eState != JUMPSTATE_NONE
    airState = pState.sCharStateBase.eAirState

    bValidState = IsValidStateToUseItem(pItemTbl.tblidx, pUseItemTblData.wNeed_State_Bit_Flag, byCharState, aspectStateID, qwCurCharCondition, bIsSwimming, bIsJumping, airState)

    if bValidState == False:
        m_wErrorMsg = GAME_ITEM_CANT_USE_NOW
        NTL_RETURN(False)

    NTL_RETURN(True)

def IsStackable(self) -> "RwBool":
    pAttr = CNtlSobItemAttr( m_pSobObj.GetSobAttr() )
    pData = pAttr.GetItemTbl()

    if pData == None:
        return False

    if pData.byMax_Stack <= 1:
        return False

    return True

def Use(self, hTargetSerialId, param1=0xFF*/, param2=INVALID_SERIAL_ID*/, pStatus=False*/) -> "RwBool":
    NTL_FUNCTION("CNtlSobItemIcon::Use")

    if not IsUsePossible():
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_ITEM_NOT_FOR_USE")
        NTL_RETURN(False)

    if not Logic_CanRideOnVehicle( m_pSobObj.GetOwnerID(), CNtlSobItem(m_pSobObj) ):
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_VEHICLE_END_BY_FORBIDDEN_ZONE")
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # casting 검사.

    if m_byIconState == ICON_STATE_COOLING:
        CNtlSLEventGenerator.SysMsg(m_pSobObj.GetOwnerID(), "GAME_ITEM_NOT_READY_TO_BE_USED")
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # target 유효 검사.
    pSobItem = CNtlSobItem(m_pSobObj)
    pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
    pItemTbl = pSobItemAttr.GetItemTbl()
    NTL_ASSERT(pItemTbl != None, "CNtlSobItemIcon::Use => item table pointer is null !!!")

    pUseItemTbl = API_GetTableContainer().GetUseItemTable()
    NTL_ASSERT(pUseItemTbl != None, "CNtlSobItemIcon::Use => use item table pointer is null !!!")

    pUseItemTblData = sUSE_ITEM_TBLDAT( pUseItemTbl.FindData(pItemTbl.Use_Item_Tblidx) )
    if not pUseItemTblData:
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # appoint target 유효 검사.
    #-----------------------------------------------------------------
    # self
    byAppointTarget = pUseItemTblData.byAppoint_Target
    if byAppointTarget == DBO_SKILL_APPOINT_TARGET_SELF:
        if m_pSobObj.GetOwnerID() != hTargetSerialId:
            hTargetSerialId = m_pSobObj.GetOwnerID()
    # target
    elif byAppointTarget == DBO_SKILL_APPOINT_TARGET_TARGET:
        if hTargetSerialId == INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SysMsg( m_pSobObj.GetOwnerID(), "DST_ITEM_NO_TARGET_APPOINTED", False )
            NTL_RETURN(False)
    # point
    else:
        NTL_RETURN(False)

    #-----------------------------------------------------------------
    # Apply target scan. (I do not test at all yet)
    #-----------------------------------------------------------------

    byApplyTarget = pUseItemTblData.byApply_Target
    # self
    if byApplyTarget == DBO_SKILL_APPLY_TARGET_SELF:
        pass  # TODO(snake): port the rest of this
        # check 안함.
    # enemy
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ENEMY:
        pass  # TODO(snake): port the rest of this
        # check 안함.
    # alliance
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_ALLIANCE:
        pass  # TODO(snake): port the rest of this
        # check 안함.
    # party
    elif byApplyTarget == DBO_SKILL_APPLY_TARGET_PARTY:
        pass  # TODO(snake): port the rest of this
    else:
        DBO_WARNING_MESSAGE("Unknown apply target type: " << byApplyTarget)

    #-----------------------------------------------------------------
    # Lp, Ep, Rp Max 검사.
    #-----------------------------------------------------------------
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarAttr = CNtlSobAvatarAttr( pAvatar.GetSobAttr() )
    pSystemEffectTbl = API_GetTableContainer().GetSystemEffectTable()

    NTL_ASSERT(pSystemEffectTbl != None, "CNtlSobItemIcon::Use => system effect table pointer is null !!!")

    @dataclass  # was a struct
    class sEFFECT_RESULT:
        def __init__(self, arg1):
            bResult = False
            uiSystemEffect = INVALID_DWORD

        self.bResult: "RwBool" = None
        self.uiSystemEffect: "RwUInt32" = None

    sResult = [None] * NTL_MAX_EFFECT_IN_ITEM  # was sEFFECT_RESULT[NTL_MAX_EFFECT_IN_ITEM]
    bLPEPRPUseCheck = False

    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
        pSystemEffectData = sSYSTEM_EFFECT_TBLDAT( pSystemEffectTbl.FindData( pUseItemTblData.aSystem_Effect[i] ) )

        if not pSystemEffectData:
            sResult[i].bResult = False
            sResult[i].uiSystemEffect = INVALID_DWORD
            continue

        if pSystemEffectData.effectCode == ACTIVE_DIRECT_HEAL:
            sResult[i].uiSystemEffect = ACTIVE_DIRECT_HEAL

            if pAvatarAttr.GetLp() >= pAvatarAttr.GetMaxLp():
                sResult[i].bResult = False
            else:
                sResult[i].bResult = True
                bLPEPRPUseCheck = True
        elif pSystemEffectData.effectCode == ACTIVE_EP_UP:
            sResult[i].uiSystemEffect = ACTIVE_EP_UP

            if pAvatarAttr.GetEp() >= pAvatarAttr.GetMaxEp():
                sResult[i].bResult = False
            else:
                sResult[i].bResult = True
                bLPEPRPUseCheck = True
        elif pSystemEffectData.effectCode == ACTIVE_RP_UP:
            sResult[i].uiSystemEffect = ACTIVE_RP_UP
            pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

            if pAvatarInfo.sCharPf.byCurRPBall >= pAvatarInfo.byMaxRpStock:
                sResult[i].bResult = False
            else:
                sResult[i].bResult = True
                bLPEPRPUseCheck = True
        else:  # 그외의 Effect가 있는 경우 무조건 사용 가능.
            bLPEPRPUseCheck = True
            sResult[i].bResult = True
            sResult[i].uiSystemEffect = pSystemEffectData.effectCode

    if not bLPEPRPUseCheck:
        for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
            if not sResult[i].bResult and sResult[i].uiSystemEffect != INVALID_DWORD:
                match sResult[i].uiSystemEffect:
                    case ACTIVE_DIRECT_HEAL:
                        CNtlSLEventGenerator.SysMsg( m_pSobObj.GetOwnerID(), "DST_ITEM_CAN_NOT_USE_MAX_LP", False )
                        break
                    case ACTIVE_EP_UP:
                        CNtlSLEventGenerator.SysMsg( m_pSobObj.GetOwnerID(), "DST_ITEM_CAN_NOT_USE_MAX_EP", False )
                        break
                    case ACTIVE_RP_UP:
                        CNtlSLEventGenerator.SysMsg( m_pSobObj.GetOwnerID(), "DST_ITEM_CAN_NOT_USE_MAX_RP_BALL", False )
                        break

        NTL_RETURN( False )

    pParentSobItem = pSobItem.GetParentItem()
    NTL_ASSERT(pParentSobItem, "CNtlSobItemIcon::Use => item parent is null")

    CNtlSLEventGenerator.ActionMapItemUse(pSobItem.GetOwnerID(), hTargetSerialId, (pParentSobItem.GetItemSlotIdx() + CONTAINER_TYPE_BAG1), pSobItem.GetItemSlotIdx(), (pUseItemTblData.fCasting_Time), INVALID_HOBJECT, INVALID_BYTE, INVALID_BYTE)

    NTL_RETURN(True)

def SetIconState(self, byIconState, fCoolTIme) -> None:
    if byIconState == ICON_STATE_USEABLE:
        if m_byIconState == ICON_STATE_COOLING:
            CNtlSLEventGenerator.SobCooling( GetSobObj().GetSerialID(), False )
    elif byIconState == ICON_STATE_COOLING:
        m_fCoolTime = fCoolTIme

        pSobItemAttr = CNtlSobItemAttr( m_pSobObj.GetSobAttr() )
        if not pSobItemAttr.GetDurationType():
            GetNtlSobManager().AddUpdate( m_pSobObj )

        CNtlSLEventGenerator.SobCooling( GetSobObj().GetSerialID(), True )

    m_byIconState = byIconState

def SetIconState(self, byIconState, fMaxCoolTime, fCoolTime) -> None:
    CNtlSobIcon.SetIconState( byIconState, fMaxCoolTime, fCoolTime )
