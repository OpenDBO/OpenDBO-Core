# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyTransform.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyTransform.cpp` (1289 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSobCharProxyTransform import *  # noqa: F403 (it is fine)

# core

# Share
from ItemTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

# PL
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPlEvent import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)

# SL
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSlEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSobProxySystemEffect import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSobCharProxyEquip import *  # noqa: F403 (it is fine)
from NtlSobAttr import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)

TRANSFORM_NAMEK_ATTACK_RANGE = 3.0 ///< 거대 나멕 변신후의 공격 범위
TRANSFORM_PURE_MAJIN_FACE1 = "A_P_majin_FACE01"
TRANSFORM_PURE_MAJIN_FACE2 = "A_P_majin_FACE01_1"
TRANSFORM_PURE_MAJIN_HEAD = "headShape"

CANDY_HEIGHT_BIG = 3.5
CANDY_HEIGHT_MIDDLE = 1.5
CANDY_SCALE_BIG = 3.0
CANDY_SCALE_MIDDLE = 2.0

ROLLING_ATTACK_MODEL = "N_MBB_A1"



def __init__(self, pActor, pPLCharacter):
    SetActor(pActor, pPLCharacter)

    m_bIsTransform = False
    m_bReadyTransform = False
    m_pItemTransform = None
    m_pItemTransformUI = None
    m_pFaceTransform = None
    m_pSystemEffectColor[0] = None
    m_pSystemEffectColor[1] = None
    m_pKaiOuKenColor[0] = None
    m_pKaiOuKenColor[1] = None
    m_bScheduleLoadingCheck = False
    m_pItemOrgWeapon = None
    m_pItemOrgSubWeapon = None
    m_pMajinOrgModel = None
    m_pMajinOrgModelUI = None
    m_pMajinPureModel = None
    m_pMajinPureModelUI = None
    m_pCandyOrgModel = m_pCandyOrgModelUI = m_pCandyModel = m_pCandyModelUI = None
    m_pRollingOrgModel = m_pRollingModel = None
    m_fOrgAttackRange = 3.0
    m_uiTransformId = ASPECTSTATE_INVALID
    m_pMajinPureModelUI_Dogi = None
    m_pCandyModelUI_Dogi = None
    m_pPLCharacterUI_Dogi = None

def __del__(self):
    Destory()

def SetActor(self, pActor, pPLCharacter) -> None:
    m_pActor = pActor
    m_pPLCharacter = pPLCharacter

    pProxy = m_pActor.GetSobProxy()
    if m_pActor.GetClassID() == SLCLASS_AVATAR and pProxy.GetUICharacter():
        m_pPLCharacterUI = pProxy.GetUICharacter().pPLCharacter
        m_pPLCharacterUI_Dogi = pProxy.GetUIDogiCharacter().pPLCharacter
    else:
        m_pPLCharacterUI = None
        m_pPLCharacterUI_Dogi = None

def Destory(self) -> None:
    NTL_DELETE(m_pItemOrgWeapon)
    NTL_DELETE(m_pItemOrgSubWeapon)

    if m_pItemTransform:
        GetSceneManager().DeleteEntity(m_pItemTransform)
        m_pItemTransform = None

    if m_pItemTransformUI:
        GetSceneManager().DeleteEntity(m_pItemTransformUI)
        m_pItemTransformUI = None

    if m_pFaceTransform:
        GetNtlResourceManager().UnLoadTexture(m_pFaceTransform)
        m_pFaceTransform = None

    DetachEffect()

    m_pActor.GetSobProxy().SetInkColor(0, 0, 0)

    if m_pSystemEffectColor[0]:
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pSystemEffectColor[0])
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pSystemEffectColor[1])
        m_pSystemEffectColor[0] = None
        m_pSystemEffectColor[1] = None

    if m_pMajinPureModel:
        if m_bIsTransform:  # 현재의 모델은 SobProxy에서 지워준다, 쓰지 않는 모델을 삭제한다.
            if m_pMajinOrgModel:
                GetSceneManager().DeleteEntity(m_pMajinOrgModel)
                m_pMajinOrgModel = None

            if m_pMajinOrgModelUI:
                GetSceneManager().DeleteEntity(m_pMajinOrgModelUI)
                m_pMajinOrgModelUI = None
        else:
            if m_pMajinPureModel:
                GetSceneManager().DeleteEntity(m_pMajinPureModel)
                m_pMajinPureModel = None

            if m_pMajinPureModelUI:
                GetSceneManager().DeleteEntity(m_pMajinPureModelUI)
                m_pMajinPureModelUI = None


    if m_pCandyModel:
        if m_bIsTransform:
            if m_pCandyOrgModel:
                GetSceneManager().DeleteEntity(m_pCandyOrgModel)
                m_pCandyOrgModel = None

            if m_pCandyOrgModelUI:
                GetSceneManager().DeleteEntity(m_pCandyOrgModelUI)
                m_pCandyOrgModelUI = None
        else:
            if m_pCandyModel:
                GetSceneManager().DeleteEntity(m_pCandyModel)
                m_pCandyModel = None

            if m_pCandyModelUI:
                GetSceneManager().DeleteEntity(m_pCandyModelUI)
                m_pCandyModelUI = None


    # the SobProxy deletes the model in use, delete the other one
    if m_pRollingOrgModel:
        GetSceneManager().DeleteEntity(m_pRollingOrgModel)
        m_pRollingOrgModel = None
        m_pRollingModel = None
    elif m_pRollingModel:
        GetSceneManager().DeleteEntity(m_pRollingModel)
        m_pRollingModel = None

def Update(self, fElapsed) -> None:
    if m_bScheduleLoadingCheck:
        if m_pPLCharacter.IsSchedulingLoadingComplete():
            EventSobTransform(m_transFormData)

            m_bScheduleLoadingCheck = False

    if m_uiTransformId == ASPECTSTATE_PURE_MAJIN:
        if m_bIsTransform:
            m_pMajinOrgModel.SetVisible(False)
        else:
            m_pMajinPureModel.SetVisible(False)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventTransform:
        data = pMsg.pData
        if data.hSerialId != m_pActor.GetSerialID():
            return

        m_transFormData = *data

        if m_pPLCharacter.IsSchedulingLoadingComplete():
            EventSobTransform(data)
        else:
            # Processes the event after the schedule loading finishes.
            m_bScheduleLoadingCheck = True
    elif pMsg.Id == g_EventSobSkillAction:  # When using Skill
        EventSobSkillAction(pMsg)
    elif pMsg.Id == g_EventAnimHit:  # Hit 이벤트가 변신 타이밍이다.
        if m_bReadyTransform:
            pBeData = CNtlBeCharData( m_pActor.GetBehaviorData() )
            pSkillStuff = pBeData.GetSkillStuff()
            uiTransCode = Logic_IsTransformSkill(pSkillStuff.uiSkillTblId)
            if uiTransCode > 0:
                match uiTransCode:
                    case ACTIVE_SUPER_SAIYAN:
                        uiTransCode = ASPECTSTATE_SUPER_SAIYAN
                        break
                    case ACTIVE_GREAT_NAMEK:
                        uiTransCode = ASPECTSTATE_GREAT_NAMEK
                        break
                    case ACTIVE_PURE_MAJIN:
                        uiTransCode = ASPECTSTATE_PURE_MAJIN
                        break
                    case ACTIVE_KAIOKEN:
                        uiTransCode = ASPECTSTATE_KAIOKEN
                        break

                pPlayer = m_pActor
                pPlayer.GetAspectState().sAspectStateBase.byAspectStateId = uiTransCode

                CNtlSLEventGenerator.SobTransform(m_pActor.GetSerialID(), *pPlayer.GetAspectState())

            m_bReadyTransform = False
    elif pMsg.Id == g_EventSobEquipChange:
        ChangeWeapon(pMsg)
    elif pMsg.Id == g_EventMobTransform:
        pData = pMsg.pData
        OnTransform_Mob(pData.tblTransformMobID)
    elif pMsg.Id == g_EventTransformCandy:
        pData = pMsg.pData
        OnTransform_Candy(pData.bTransform)
    elif pMsg.Id == g_EventTransformRollingAttack:
        pData = pMsg.pData
        OnTransform_RollingAttack(pData.bTransform)
    elif pMsg.Id == g_EventSobChangeAdult:
        EventSobChangeAdult(pMsg)
    elif pMsg.Id == g_EventCinematicScale:
        pData = pMsg.pData

        if pData.hSerialId != m_pActor.GetSerialID():
            return

        OnTransform_CinematicScale(pData.fScale, pData.fTime)

def EventSobTransform(self, pData) -> None:
    if m_pActor.GetSerialID() != pData.hSerialId:
        return

    if m_pCandyOrgModel and m_pCandyOrgModel.IsVisible():
        return

    bTransform = pData.sApsectState.sAspectStateBase.byAspectStateId == ASPECTSTATE_INVALID ? False : True

    if not bTransform:
        # An avatar is transformed from a hit event, but before the event occurs, the released packet may come first.
        m_bReadyTransform = False

    if m_bIsTransform == bTransform:
        return

    m_bIsTransform = bTransform

    match pData.sApsectState.sAspectStateBase.byAspectStateId:
        case ASPECTSTATE_SUPER_SAIYAN:
            OnTransform_SuperSaiyan(bTransform)
        break
        case ASPECTSTATE_GREAT_NAMEK:
            OnTransform_BigNamek(bTransform)
        break
        case ASPECTSTATE_PURE_MAJIN:
            OnTransform_PureMajin(bTransform)
        break
        case ASPECTSTATE_KAIOKEN:
            OnTransform_KaiOuKen(bTransform, pData.sApsectState.sAspectStateDetail.sKaioken.bySourceGrade)
        break
        case ASPECTSTATE_INVALID:
            match m_uiTransformId:
                case ASPECTSTATE_SUPER_SAIYAN:
                    OnTransform_SuperSaiyan(False)
                    break
                case ASPECTSTATE_GREAT_NAMEK:
                    OnTransform_BigNamek(False)
                    break
                case ASPECTSTATE_PURE_MAJIN:
                    OnTransform_PureMajin(False)
                    break
                case ASPECTSTATE_KAIOKEN:
                    OnTransform_KaiOuKen(False, 0)
                    break
        break

    m_uiTransformId = pData.sApsectState.sAspectStateBase.byAspectStateId

def EventSobSkillAction(self, pMsg) -> None:
    # After confirming the transformation skill, apply it.
    pData = pMsg.pData
    if pData.hSerialId != m_pActor.GetSerialID():
        return

    m_byTransformLevel = Logic_IsTransformSkill(pData.uiSkillTblId)
    if m_byTransformLevel > 0:
        m_bReadyTransform = True
    else:
        m_bReadyTransform = False

def OnTransform_SuperSaiyan(self, bTransform) -> None:
    if bTransform:
        # Item
        if not m_pItemTransform:
            m_pItemTransform = GetTransformItem()

        m_pItemTransform.SetVisible(True)
        m_pPLCharacter.SetChangeEquipItem(m_pItemTransform)

        if m_pPLCharacterUI:
            m_pItemTransformUI = GetTransformItem()
            m_pPLCharacterUI.SetChangeEquipItem(m_pItemTransformUI)

        if m_pPLCharacterUI_Dogi:
            m_pItemTransformUI_Dogi = GetTransformItem()
            m_pPLCharacterUI_Dogi.SetChangeEquipItem(m_pItemTransformUI_Dogi)

        # Face Texture
        if m_pFaceTransform:
            GetNtlResourceManager().UnLoadTexture(m_pFaceTransform)
            m_pFaceTransform = None
        pInfo = m_pPLCharacter.GetCharScheduleResInfo()
        eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(pInfo.uiRace, pInfo.uiGender, pInfo.bIsAdult)
        strTexName = CNtlDefaultItemTable.GetInstance().GetSuperSaiyanFaceMultiTextureName(eClassGenderType, pInfo.uiFaceType, DEF_ITEM_START)
        m_pFaceTransform = CNtlPLResourceManager.GetInstance().LoadTexture(strTexName.c_str(), "Texture\\Item\\;")

        pFaceItem = m_pPLCharacter.GetEquipItem().GetDefItem(ITEM_EQUIP_FACE)
        m_pPLCharacter.GetEquipItem().SetApplyFaceData(pFaceItem)  # 변신 상태에서 성인 상태로 변경될떄 얼굴 페이스를 바꾸기위해서 한번 적용해야 한다.
        pFaceItem.SetMultiTexture(m_pFaceTransform)
        m_pPLCharacter.GetEquipItem().SetChangeFaceEnable(False)

        if m_pPLCharacterUI:
            pFaceItem = m_pPLCharacterUI.GetEquipItem().GetDefItem(ITEM_EQUIP_FACE)
            m_pPLCharacterUI.GetEquipItem().SetApplyFaceData(pFaceItem)
            pFaceItem.SetMultiTexture(m_pFaceTransform)
            m_pPLCharacterUI.GetEquipItem().SetChangeFaceEnable(False)

        if m_pPLCharacterUI_Dogi:
            pFaceItem = m_pPLCharacterUI_Dogi.GetEquipItem().GetDefItem(ITEM_EQUIP_FACE)
            m_pPLCharacterUI_Dogi.GetEquipItem().SetApplyFaceData(pFaceItem)
            pFaceItem.SetMultiTexture(m_pFaceTransform)
            m_pPLCharacterUI_Dogi.GetEquipItem().SetChangeFaceEnable(False)

        # Effect
        AttachEffectSuperSaiyan(m_pPLCharacter)

        # color
        m_pActor.GetSobProxy().SetInkColor(255, 255, 255)
        m_pSystemEffectColor[0] = m_pActor.GetSobProxy().AddVisualSystemEffectColor(255, 255, 120)
        m_pSystemEffectColor[1] = m_pActor.GetSobProxy().AddVisualSystemEffectColor(20, 20, 20, True)
    else:
        if m_pItemTransform:
            if m_pPLCharacterUI:
                m_pPLCharacterUI.SetRemoveEquipItem(m_pItemTransformUI)
                m_pPLCharacterUI.GetEquipItem().SetChangeFaceEnable(True)

            if m_pPLCharacterUI_Dogi:
                m_pPLCharacterUI_Dogi.SetRemoveEquipItem(m_pItemTransformUI_Dogi)
                m_pPLCharacterUI_Dogi.GetEquipItem().SetChangeFaceEnable(True)

            m_pPLCharacter.SetRemoveEquipItem(m_pItemTransform)
            m_pPLCharacter.GetEquipItem().SetChangeFaceEnable(True)

        DetachEffect()

        m_pActor.GetSobProxy().SetInkColor(0, 0, 0)
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pSystemEffectColor[0])
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pSystemEffectColor[1])
        m_pSystemEffectColor[0] = None
        m_pSystemEffectColor[1] = None


def OnTransform_KaiOuKen(self, bTransform, byLevel) -> None:
    if bTransform:
        AttachEffectKaiouKen(m_pPLCharacter, byLevel)

        # color
        m_pActor.GetSobProxy().SetInkColor(211, 170, 187)
        m_pKaiOuKenColor[0] = m_pActor.GetSobProxy().AddVisualSystemEffectColor(242, 181, 140)
        m_pKaiOuKenColor[1] = m_pActor.GetSobProxy().AddVisualSystemEffectColor(160, 7, 12, True)
    else:
        DetachEffect()

        m_pActor.GetSobProxy().SetInkColor(0, 0, 0)
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pKaiOuKenColor[0])
        m_pActor.GetSobProxy().RemoveVisualSystemEffectColor(m_pKaiOuKenColor[1])
        m_pKaiOuKenColor[0] = None
        m_pKaiOuKenColor[1] = None

def OnTransform_BigNamek(self, bTransform) -> None:
    if bTransform:
        # 크기 변경
        m_pActor.GetSobProxy().AddVisualSystemEffectScale(Dbo_GetTransformScale(ASPECTSTATE_GREAT_NAMEK, 1), 2.5)

        # 무기 제거
        DetachWeapon()

        # 공격 범위 설정
        pSobBattleAttr = CNtlSobBattleAttr(m_pActor.GetSobAttr())
        m_fOrgAttackRange = pSobBattleAttr.GetAttackRange()
        pSobBattleAttr.SetAttackRange(TRANSFORM_NAMEK_ATTACK_RANGE)
    else:
        # 크기 변경
        m_pActor.GetSobProxy().AddVisualSystemEffectScale(1.0, 2.5)

        # 무기 장착
        AttachWeapon()

        # 공격 범위 설정
        pSobBattleAttr = CNtlSobBattleAttr(m_pActor.GetSobAttr())
        pSobBattleAttr.SetAttackRange(m_fOrgAttackRange)

        # Idle 상태라면 애니메이션 변경
        if Logic_GetActorStateId(m_pActor) == NTL_FSMSID_IDLE or Logic_GetActorStateId(m_pActor) == NTL_FSMSID_FIGHTING_POSE:
            m_pActor.GetSobProxy().SetBaseAnimation(Logic_GetIdleAnimationID(m_pActor))

def AttachEffectSuperSaiyan(self, pPLCharacter) -> None:
    if not m_vecEffect.empty():
        return

    # This list will have effects
    strBoneList1 = [None] * 7  # was str[7]
    strBoneList2: "str" = None
    strBoneList1[0] = "Bip01 Head"
    strBoneList1[1] = "Bip01 L Calf"
    strBoneList1[2] = "Bip01 R Calf"
    strBoneList1[3] = "Bip01 L Forearm"
    strBoneList1[4] = "Bip01 R Forearm"
    strBoneList1[5] = "Bip01 L Foot"
    strBoneList1[6] = "Bip01 R Foot"
    strBoneList2 = "Bip01 Pelvis"

    pEffect: "CNtlInstanceEffect" = None
    for i in range(0, 7):  # Small effect
        if pPLCharacter.GetBoneByName(strBoneList1[i].c_str()):
            pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_SUPER_SAIYAN_SMALL)
            if pEffect:
                pPLCharacter.AttachBone(pEffect, strBoneList1[i].c_str())
                m_vecEffect.push_back(pEffect)

    if pPLCharacter.GetBoneByName(strBoneList2.c_str()):  # Large effect
        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_SUPER_SAIYAN_BIG)
        if pEffect:
            pPLCharacter.AttachBone(pEffect, strBoneList2.c_str())
            m_vecEffect.push_back(pEffect)


def AttachEffectKaiouKen(self, pPLCharacter, byLevel) -> None:
    if not m_vecEffect.empty():
        return

    # This list will have effects
    strBoneList1 = [None] * 7  # was str[7]
    strBoneList1[0] = "Bip01 L Foot"
    strBoneList1[1] = "Bip01 R Foot"
    strBoneList1[2] = "Bip01 L Calf"
    strBoneList1[3] = "Bip01 R Calf"
    strBoneList1[4] = "Bip01 L Forearm"
    strBoneList1[5] = "Bip01 R Forearm"
    strBoneList1[6] = "Bip01 Head"

    strBoneList2 = "Bip01 Pelvis"

    pEffect: "CNtlInstanceEffect" = None
    for i in range(0, 7):  # Small effect
        if pPLCharacter.GetBoneByName(strBoneList1[i].c_str()):
            pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_KAIOUKEN_SMALL)
            if pEffect:
                pPLCharacter.AttachBone(pEffect, strBoneList1[i].c_str())
                m_vecEffect.push_back(pEffect)

    if pPLCharacter.GetBoneByName(strBoneList2.c_str()):  # Large effect
        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_KAIOUKEN_BIG)
        if pEffect:
            pPLCharacter.AttachBone(pEffect, strBoneList2.c_str())
            m_vecEffect.push_back(pEffect)

def DetachEffect(self) -> None:
    if m_vecEffect.empty():
        return

    for each(CNtlInstanceEffect* pEffect in m_vecEffect)
        pEffect.Finish()

    m_vecEffect.clear()

def OnTransform_CinematicScale(self, fScale, fTime) -> None:
    m_pActor.GetSobProxy().AddVisualSystemEffectScale(fScale, fTime)

def GetTransformItem(self) -> "CNtlPLItem":
    pInfo = m_pPLCharacter.GetCharScheduleResInfo()

    bLoadScheduling = GetNtlResourceManager().IsLoadScheduling()

    if m_pPLCharacter.IsSchedulingLoadingComplete():
        GetNtlResourceManager().SetLoadScheduling(False)
    else:  # 아직 스케쥴 로딩이 끝나지 않았을때
        GetNtlResourceManager().SetLoadScheduling(True)
        m_bScheduleLoadingCheck = True

    pTransformItem = None
    eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(pInfo.uiRace, pInfo.uiGender, pInfo.bIsAdult)

    pstrHeadKeyName = CNtlDefaultItemTable.GetInstance().GetSuperSaiyanHeadKeyName(eClassGenderType, pInfo.uiHeadType)
    if pstrHeadKeyName:
        pTransformItem = GetSceneManager().CreateEntity(PLENTITY_ITEM, pstrHeadKeyName.c_str())
        if not pTransformItem:
            NTL_ASSERTFAIL("Not Exist Transform Item")

        pTransformItem.SetFlags(pTransformItem.GetFlags() & ~NTL_PLEFLAG_PICKING)

        if m_pPLCharacter.IsSchedulingLoadingComplete():
            pTransformItem.SetVisible(m_pActor.IsVisible())
        else:
            pTransformItem.SetVisible(False)

    GetNtlResourceManager().SetLoadScheduling(bLoadScheduling)

    return pTransformItem

def DetachWeapon(self) -> None:
    if not m_pItemOrgWeapon:
        m_pItemOrgWeapon = NTL_NEW SEquipItem()

    if not m_pItemOrgSubWeapon:
        m_pItemOrgSubWeapon = NTL_NEW SEquipItem()


    pCharProxy = m_pActor.GetSobProxy()

    memcpy(m_pItemOrgWeapon, pCharProxy.GetEquipItem(EQUIP_SLOT_TYPE_HAND), len(SEquipItem))
    memcpy(m_pItemOrgSubWeapon, pCharProxy.GetEquipItem(EQUIP_SLOT_TYPE_SUB_WEAPON), len(SEquipItem))

    pCharProxy.DeleteEquipItem(EQUIP_SLOT_TYPE_HAND)
    pCharProxy.DeleteEquipItem(EQUIP_SLOT_TYPE_SUB_WEAPON)

def AttachWeapon(self) -> None:
    if not m_pItemOrgWeapon or not m_pItemOrgSubWeapon:
        return

    if m_pItemOrgWeapon.uiItemTblId != INVALID_TBLIDX:
        pData = API_GetTableContainer().GetItemTable().FindData(m_pItemOrgWeapon.uiItemTblId)
        CNtlSLEventGenerator.SobEquipModelChange(m_pActor.GetSerialID(), EQUIP_SLOT_TYPE_HAND, m_pItemOrgWeapon.uiItemTblId, m_pItemOrgWeapon.byGrade, pData.byBattle_Attribute)

    if m_pItemOrgSubWeapon.uiItemTblId != INVALID_TBLIDX:
        pData = API_GetTableContainer().GetItemTable().FindData(m_pItemOrgSubWeapon.uiItemTblId)
        CNtlSLEventGenerator.SobEquipModelChange(m_pActor.GetSerialID(), EQUIP_SLOT_TYPE_SUB_WEAPON, m_pItemOrgSubWeapon.uiItemTblId, m_pItemOrgSubWeapon.byGrade, pData.byBattle_Attribute)

def ChangeWeapon(self, pMsg) -> None:
    pEquipChange = SNtlEventSobEquipChange( pMsg.pData )
    if m_pActor.GetSerialID() != pEquipChange.hSerialId:
        return

    if not m_bIsTransform:
        return

    if not m_pItemOrgWeapon:
        m_pItemOrgWeapon = NTL_NEW SEquipItem()

    if not m_pItemOrgSubWeapon:
        m_pItemOrgSubWeapon = NTL_NEW SEquipItem()

    match pEquipChange.bySlotIdx:
        case EQUIP_SLOT_TYPE_HAND:
            m_pItemOrgWeapon.uiItemTblId = pEquipChange.uiTblId
        m_pItemOrgWeapon.byGrade = pEquipChange.byGrade
        break
        case EQUIP_SLOT_TYPE_SUB_WEAPON:
            m_pItemOrgSubWeapon.uiItemTblId = pEquipChange.uiTblId
        m_pItemOrgSubWeapon.byGrade = pEquipChange.byGrade
        break

def AddWorld(self) -> None:
    # 초사이어인
    if m_bIsTransform:
        if m_pItemTransform:
            m_pItemTransform.AddWorld()
        if m_pItemTransformUI:
            m_pItemTransformUI.AddWorld()


    # 순수 마인 (비 변신상태라도 모델을 생성했으면 월드에 추가해야만 한다)
    if m_pMajinOrgModel:
        m_pMajinOrgModel.AddWorld()
    if m_pMajinPureModel:
        m_pMajinPureModel.AddWorld()
    if m_pMajinOrgModelUI:
        m_pMajinOrgModelUI.AddWorld()
    if m_pMajinPureModelUI:
        m_pMajinPureModelUI.AddWorld()

    # 캔디
    if m_pCandyOrgModel:
        m_pCandyOrgModel.AddWorld()
    if m_pCandyOrgModelUI:
        m_pCandyOrgModelUI.AddWorld()
    if m_pCandyModel:
        m_pCandyModel.AddWorld()
    if m_pCandyModelUI:
        m_pCandyModelUI.AddWorld()

    # rolling attack
    if m_pRollingOrgModel:
        m_pRollingOrgModel.AddWorld()
    if m_pRollingModel:
        m_pRollingModel.AddWorld()

def RemoveWorld(self) -> None:
    match m_uiTransformId:
        case ASPECTSTATE_SUPER_SAIYAN:
            if m_bIsTransform:
                if m_pItemTransform:
                    m_pItemTransform.RemoveWorld()
                if m_pItemTransformUI:
                    m_pItemTransformUI.RemoveWorld()
        break
        case ASPECTSTATE_GREAT_NAMEK:
            break
        case ASPECTSTATE_PURE_MAJIN:
            break

    # 순수 마인 (비 변신상태라도 모델을 생성했으면 월드에 추가해야만 한다)
    if m_pMajinOrgModel:
        m_pMajinOrgModel.RemoveWorld()
    if m_pMajinPureModel:
        m_pMajinPureModel.RemoveWorld()
    if m_pMajinOrgModelUI:
        m_pMajinOrgModelUI.RemoveWorld()
    if m_pMajinPureModelUI:
        m_pMajinPureModelUI.RemoveWorld()

    # 캔디
    if m_pCandyOrgModel:
        m_pCandyOrgModel.RemoveWorld()
    if m_pCandyOrgModelUI:
        m_pCandyOrgModelUI.RemoveWorld()
    if m_pCandyModel:
        m_pCandyModel.RemoveWorld()
    if m_pCandyModelUI:
        m_pCandyModelUI.RemoveWorld()

    # rolling attack
    if m_pRollingOrgModel:
        m_pRollingOrgModel.RemoveWorld()
    if m_pRollingModel:
        m_pRollingModel.RemoveWorld()

# 마진은 컨버트 클래스처럼 모델을 직접 변경한다
def OnTransform_PureMajin(self, bTransform) -> None:
    if bTransform:
        m_pMajinOrgModel = m_pPLCharacter
        m_pMajinOrgModelUI = m_pPLCharacterUI
        m_pMajinOrgModelUI_Dogi = m_pPLCharacterUI_Dogi

        m_pPLCharacter = CreatePureMajinModel()
        if not m_pPLCharacter:
            m_pPLCharacter = m_pMajinOrgModel
            return
        else:
            m_pMajinOrgModel.SetVisible(False)
            m_pMajinOrgModel.RemoveWorld()

            m_pPLCharacter.SetVisible(True)
            m_pPLCharacter.AddWorld()

            pSobProxy = m_pActor.GetSobProxy()
            pSobProxy.ChangeModel(m_pPLCharacter, False)
            pSobProxy.GetDecorationProxy().SetVisible(True)

            if m_pActor.GetClassID() == SLCLASS_AVATAR:
                pSobProxy.ChangeUIModel(m_pMajinPureModelUI)
                m_pPLCharacterUI = m_pMajinPureModelUI

                pSobProxy.ChangeUIModel(m_pMajinPureModelUI_Dogi)
                m_pPLCharacterUI_Dogi = m_pMajinPureModelUI_Dogi


            m_pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
            m_pPLCharacter.SetBaseAnimation(SKILL_ANIMATION_START, 0.35, False)
            m_pPLCharacter.Update(0.0)
    else:
        if m_pMajinOrgModel:
            m_pPLCharacter.SetVisible(False)
            m_pPLCharacter.RemoveWorld()

            m_pMajinOrgModel.SetVisible(True)
            m_pMajinOrgModel.AddWorld()

            m_pPLCharacter = m_pMajinOrgModel

        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.ChangeModel(m_pMajinOrgModel, False)

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            pSobProxy.ChangeUIModel(m_pMajinOrgModelUI)
            m_pPLCharacterUI = m_pMajinOrgModelUI

            pSobProxy.ChangeUIModel(m_pMajinOrgModelUI_Dogi)
            m_pPLCharacterUI_Dogi = m_pMajinOrgModelUI_Dogi

        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_PURE_MAJIN_CHANGE_ORG, None)
        pEffect.SetPosition(m_pActor.GetPosition())


def CreatePureMajinModel(self) -> "CNtlPLCharacter":
    if m_pMajinPureModel:
        return m_pMajinPureModel

    # 스케쥴 로딩을 끈다.
    GetNtlResourceManager().SetLoadScheduling(False)

    strModelName = "A_PURE_MAJIN"
    sParam: "SPLCharacterCreateParam" = None
    ZeroMemory(sParam, len(sParam))
    sParam.pPos = m_pActor.GetPosition()
    sParam.uiSerialId = m_pActor.GetSerialID()
    sParam.bPcFlag = False
    sParam.bNotShadingFlag = False

    m_pMajinPureModel = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, strModelName.c_str(), sParam)
    NTL_ASSERT(m_pMajinPureModel, "Can't Create Pure Majin Model : " << strModelName.c_str())

    m_pMajinPureModel.SetSerialID(m_pActor.GetSerialID())


    # 스킨 칼라 적용
    pInfo = m_pPLCharacter.GetCharScheduleResInfo()
    eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(pInfo.uiRace, pInfo.uiGender, pInfo.bIsAdult)
    pSkinColor = CNtlDefaultItemTable.GetInstance().GetSkinColor(eClassGenderType, m_pPLCharacter.GetCharScheduleResInfo().uiSkinColorType)
    m_pMajinPureModel.UpdateMaterialSkinInfo()
    m_pMajinPureModel.SetSkinColor(pSkinColor.red, pSkinColor.green, pSkinColor.blue)

    # UI용 순수 마인 모델
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        m_pMajinPureModelUI = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, strModelName.c_str(), sParam)
        m_pMajinPureModelUI.SetBaseAnimation(NML_IDLE_LOOP)
        m_pMajinPureModelUI.SetFlags(m_pMajinPureModelUI.GetFlags() | NTL_PLEFLAG_DUMMY)
        m_pMajinPureModelUI.SetVisible(False)
        m_pMajinPureModelUI.UpdateMaterialSkinInfo()
        m_pMajinPureModelUI.SetSkinColor(pSkinColor.red, pSkinColor.green, pSkinColor.blue)

    GetNtlResourceManager().SetLoadScheduling(True)


    return m_pMajinPureModel

def CreateCandyModel(self) -> "CNtlPLCharacter":
    if m_pCandyModel:
        return m_pCandyModel

    GetNtlResourceManager().SetLoadScheduling(False)

    sParam: "SPLCharacterCreateParam" = None
    ZeroMemory(sParam, len(sParam))
    sParam.pPos = m_pActor.GetPosition()
    sParam.uiSerialId = m_pActor.GetSerialID()
    sParam.bPcFlag = False
    sParam.bNotShadingFlag = False

    strModelName: "str" = None

    if m_pActor.GetClassID() == SLCLASS_MONSTER:
        strModelName = "A_MON_CANDY"
    else:
        match Logic_GetPlayerRace(m_pActor):
            case RACE_HUMAN:
                strModelName = "A_HUM_CANDY"
            break
            case RACE_NAMEK:
                strModelName = "A_NAM_CANDY"
            break
            case RACE_MAJIN:
                strModelName = "A_MAJ_CANDY"
            break

    m_pCandyModel = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, strModelName.c_str(), sParam)
    NTL_ASSERT(m_pCandyModel, "Can't Create Candy Model : " << strModelName.c_str())
    m_pCandyModel.SetSerialID(m_pActor.GetSerialID())

    # 사이즈에 맞는 크기를 적용한다.
    if m_pActor.GetClassID() == SLCLASS_MONSTER:
        fHeight = m_pPLCharacter.GetHeight()
        if fHeight >= CANDY_HEIGHT_BIG:
            m_pCandyModel.SetScale(CANDY_SCALE_BIG)
        elif fHeight >= CANDY_HEIGHT_MIDDLE:
            m_pCandyModel.SetScale(CANDY_SCALE_MIDDLE)

    # UI용 모델
    if m_pActor.GetClassID() == SLCLASS_AVATAR:
        m_pCandyModelUI = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, strModelName.c_str(), sParam)
        m_pCandyModelUI.SetBaseAnimation(NML_IDLE_LOOP)
        m_pCandyModelUI.SetFlags(m_pCandyModelUI.GetFlags() | NTL_PLEFLAG_DUMMY)
        m_pCandyModelUI.SetVisible(False)

        # by daneos: Disable to avoid client crash when relog while in candy mode
        # m_pCandyModelUI_Dogi = (CNtlPLCharacter*)GetSceneManager()->CreateEntity(PLENTITY_CHARACTER, strModelName.c_str(), &sParam);
        # m_pCandyModelUI_Dogi->SetBaseAnimation(NML_IDLE_LOOP);
        # m_pCandyModelUI_Dogi->SetFlags(m_pCandyModelUI->GetFlags() | NTL_PLEFLAG_DUMMY);
        # m_pCandyModelUI_Dogi->SetVisible(FALSE);

    GetNtlResourceManager().SetLoadScheduling(True)

    return m_pCandyModel

def OnTransform_Candy(self, bTransform) -> None:
    if not m_pPLCharacter:
        return

    if m_bIsTransform == bTransform:
        return

    m_bIsTransform = bTransform

    if bTransform:
        m_pCandyOrgModel = m_pPLCharacter
        m_pCandyOrgModelUI = m_pPLCharacterUI
        m_pCandyOrgModelUI_Dogi = m_pPLCharacterUI_Dogi

        m_pPLCharacter = CreateCandyModel()
        if not m_pPLCharacter:
            m_pPLCharacter = m_pCandyOrgModel
            return
        else:
            m_pCandyOrgModel.SetVisible(False)
            m_pPLCharacter.SetVisible(True)

            pSobProxy = m_pActor.GetSobProxy()
            pSobProxy.ChangeModel(m_pPLCharacter, False)
            pSobProxy.GetDecorationProxy().SetVisible(True)

            if m_pActor.GetClassID() == SLCLASS_AVATAR:
                pSobProxy.ChangeUIModel(m_pCandyModelUI)
                m_pPLCharacterUI = m_pCandyModelUI

                pSobProxy.ChangeUIModel_Dogi(m_pCandyModelUI_Dogi)
                m_pPLCharacterUI_Dogi = m_pCandyModelUI_Dogi

            m_pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
            m_pPLCharacter.SetBaseAnimation(TRANS_IDLE, 0.0, False)
            m_pPLCharacter.Update(0.0)
    else:
        if not m_pCandyOrgModel:
            return

        m_pPLCharacter.SetVisible(False)
        m_pCandyOrgModel.SetVisible(True)
        m_pPLCharacter = m_pCandyOrgModel

        pSobProxy = m_pActor.GetSobProxy()
        pSobProxy.ChangeModel(m_pCandyOrgModel, False)

        if m_pActor.GetClassID() == SLCLASS_AVATAR:
            pSobProxy.ChangeUIModel(m_pCandyOrgModelUI)
            m_pPLCharacterUI = m_pCandyOrgModelUI

            pSobProxy.ChangeUIModel_Dogi(m_pCandyOrgModelUI_Dogi)
            m_pPLCharacterUI_Dogi = m_pCandyOrgModelUI_Dogi

        pEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_CANDY_CHANGE_ORG, None)
        pEffect.SetPosition(m_pActor.GetPosition())

        # 이펙트 크기 조절
        if m_pCandyModel.GetHeight() >= CANDY_HEIGHT_BIG:
            pEffect.SetScale(CANDY_SCALE_BIG)
        elif m_pCandyModel.GetHeight() >= CANDY_HEIGHT_MIDDLE:
            pEffect.SetScale(CANDY_SCALE_MIDDLE)

def CreateRollingAttackModel(self) -> "CNtlPLCharacter":
    if m_pRollingModel:
        return m_pRollingModel

    bLoadScheduling = GetNtlResourceManager().IsLoadScheduling()
    GetNtlResourceManager().SetLoadScheduling(False)

    vPos = m_pActor.GetPosition()

    sParam: "SPLCharacterCreateParam" = None
    ZeroMemory(sParam, len(sParam))
    sParam.pPos = vPos
    sParam.uiSerialId = m_pActor.GetSerialID()
    sParam.bPcFlag = False
    sParam.bNotShadingFlag = False

    m_pRollingModel = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, ROLLING_ATTACK_MODEL, sParam)
    NTL_ASSERT(m_pRollingModel, "Can't Create Rolling Attack Model : " << ROLLING_ATTACK_MODEL)

    if m_pRollingModel:
        m_pRollingModel.SetSerialID(m_pActor.GetSerialID())

        # the ball keeps the skin color of the character
        pInfo = m_pPLCharacter.GetCharScheduleResInfo()
        if pInfo:
            eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(pInfo.uiRace, pInfo.uiGender, pInfo.bIsAdult)
            pSkinColor = CNtlDefaultItemTable.GetInstance().GetSkinColor(eClassGenderType, pInfo.uiSkinColorType)
            m_pRollingModel.UpdateMaterialSkinInfo()
            if pSkinColor:
                m_pRollingModel.SetSkinColor(pSkinColor.red, pSkinColor.green, pSkinColor.blue)

    GetNtlResourceManager().SetLoadScheduling(bLoadScheduling)

    return m_pRollingModel

def OnTransform_RollingAttack(self, bTransform) -> None:
    if not m_pPLCharacter:
        return

    pSobProxy = m_pActor.GetSobProxy()

    if bTransform:
        if m_pRollingOrgModel:  # already a ball
            return

        m_pRollingOrgModel = m_pPLCharacter

        m_pPLCharacter = CreateRollingAttackModel()
        if not m_pPLCharacter:
            m_pPLCharacter = m_pRollingOrgModel
            m_pRollingOrgModel = None
            return

        m_pRollingOrgModel.SetVisible(False)
        m_pPLCharacter.SetVisible(True)

        pSobProxy.ChangeModel(m_pPLCharacter, False)
        pSobProxy.GetDecorationProxy().SetVisible(True)

        m_pPLCharacter.SetBlend(BLEND_TWEEN, 0.0, 0.0)
        m_pPLCharacter.SetBaseAnimation(TRANS_IDLE, 0.0, False)
        m_pPLCharacter.Update(0.0)
    else:
        if not m_pRollingOrgModel:
            return

        m_pPLCharacter.SetVisible(False)
        m_pRollingOrgModel.SetVisible(True)
        m_pPLCharacter = m_pRollingOrgModel
        m_pRollingOrgModel = None

        pSobProxy.ChangeModel(m_pPLCharacter, False)

def OnTransform_Mob(self, tblIdx) -> None:
    if not m_pPLCharacter:
        return

    pTblData = API_GetTableContainer().GetMobTable().FindData(tblIdx)
    if not pTblData:
        return

    # 스케쥴 로딩을 끈다.
    GetNtlResourceManager().SetLoadScheduling(False)

    sParam: "SPLCharacterCreateParam" = None
    ZeroMemory(sParam, len(sParam))
    sParam.pPos = m_pActor.GetPosition()
    sParam.uiSerialId = m_pActor.GetSerialID()
    sParam.bPcFlag = False
    sParam.bNotShadingFlag = False

    pSobProxy = m_pActor.GetSobProxy()
    pNewMob = GetSceneManager().CreateEntity(PLENTITY_CHARACTER, pTblData.szModel, sParam)
    if not pNewMob:
        return

    pSobProxy.ChangeModel(pNewMob, False, True)
    m_pPLCharacter = pNewMob

    pSobProxy.SetBaseAnimation(TRANS_SPAWN, False)

    # 몹이름 변경
    pMonsterAttr = CNtlSobMonsterAttr( m_pActor.GetSobAttr() )

    pTextTable = API_GetTableContainer().GetTextAllTable().GetMobTbl()
    pTextTblData = sTEXT_TBLDAT(pTextTable.FindData(pTblData.Name))
    if pTextTblData:
        pMonsterAttr.SetName(pTextTblData.wstrText.c_str())

    Logic_SetHeadNameColor(m_pActor)

    m_bIsTransform = True

    GetNtlResourceManager().SetLoadScheduling(True)

def EventSobChangeAdult(self, pMsg) -> None:
    if not IsTransform():
        return

    # 어른으로 바뀌면 변신 상태를 해제한다.
    match m_uiTransformId:
        case ASPECTSTATE_SUPER_SAIYAN:
            OnTransform_SuperSaiyan(False)
            break
        case ASPECTSTATE_GREAT_NAMEK:
            OnTransform_BigNamek(False)
            break
        case ASPECTSTATE_PURE_MAJIN:
            OnTransform_PureMajin(False)
            break
        case ASPECTSTATE_KAIOKEN:
            OnTransform_KaiOuKen(False, 0)
            break

def PostChangeAdult(self) -> None:
    # If you change from an adult to a child, you can cancel the transformation and change it again.
    if IsTransform():
        m_bIsTransform = False
        EventSobTransform(m_transFormData)
