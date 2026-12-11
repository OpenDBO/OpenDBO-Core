# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobCharProxyEquip.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobCharProxyEquip.cpp` (1542 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobCharProxyEquip import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)

# shared
from ItemTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from GraphicDataTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLItem import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLRenderGroup import *  # noqa: F403 (it is fine)
from NTLPLCameraRenderTexture import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from LinkItemTrasformList import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from ntlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)



def __init__(self):
    m_pActor = None
    m_pPLCharacter = None
    m_pPLItem = None
    m_pMatSubWeaponBone = None
    m_bResLoaded = False
    m_bResLoadComplete = False
    m_bySWState = SSWS_NONE

def __del__(self):
    pass  # TODO(snake): port the rest of this


def SetData(self, pActor, pPLCharacter, pPLItem, bResLoadComplete) -> None:
    m_pActor = pActor
    m_pPLCharacter = pPLCharacter
    m_pPLItem = pPLItem

    m_bResLoadComplete = bResLoadComplete

    if not m_bResLoadComplete:
        m_pPLItem.SetVisible(False)
    else:
        m_pPLItem.SetVisible(True)

    SetState(SSWS_IDLE)

def SetChangeItem(self) -> None:
    m_pPLCharacter.SetChangeEquipItem(m_pPLItem, False)

def RemoveChangeItem(self) -> None:
    m_pPLCharacter.SetRemoveEquipItem(m_pPLItem)

def SetState(self, byState) -> None:
    if byState == SSWS_IDLE:
        m_pMatSubWeaponBone = m_pPLCharacter.GetBoneMatrix(ITEM_EQUIP_USER_MOVE1_NAME)
        m_pPLItem.SetAnimation(ITEM_IDLE)
    elif byState == SSWS_MOVE:
        pass  # TODO(snake): port the rest of this
    elif byState == SSWS_ATTACK:
        m_pPLItem.SetAnimation(ITEM_ATTACK)

    m_bySWState = byState

def UpdateCreate(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def UpdateIdle(self, fElapsed) -> None:
    if m_pMatSubWeaponBone == None:
        m_pMatSubWeaponBone = m_pPLCharacter.GetBoneMatrix(ITEM_EQUIP_USER_MOVE1_NAME)
        if m_pMatSubWeaponBone == None:
            return

    vPos = m_pMatSubWeaponBone.pos
    vOffset = m_pPLItem.GetSubWeaponOffset()
    vDir = m_pPLCharacter.GetDirection()

    # Reads additional offset data from the table.
    strSubWeapon = "SUB_WEAPON"
    pAttr = m_pActor.GetSobAttr()
    pGet = CLinkItemTrasformList.GetInstance().Get(strSubWeapon, CNtlDefaultItemTable.GetCharType(pAttr.GetClass(), pAttr.GetGender(), pAttr.IsAdult()))
    if pGet:
        vOffset.y += pGet._POS[1]

    vTransOffset: "RwV3d" = None
    CNtlMath.MathRwMatrixAssign(m_matWorld, CNtlPLGlobal.m_vZeroV3, vDir)
    RwV3dTransformPoints(vTransOffset, vOffset, 1, m_matWorld)

    RwV3dAdd(vPos, vPos, vTransOffset)

    # the item follows the character heading and is sized like the character model (kid and adult models have their own base scale)
    fScale = m_pPLCharacter.GetBaseScale()
    vScale = [ fScale, fScale, fScale ]

    RwMatrixSetIdentity(m_matWorld)
    RwMatrixRotate(m_matWorld, CNtlPLGlobal.m_vYAxisV3, m_pPLCharacter.GetAngleY(), rwCOMBINEREPLACE)
    RwMatrixScale(m_matWorld, vScale, rwCOMBINEPOSTCONCAT)
    RwV3dAssignMacro(m_matWorld.pos, vPos)

    m_pPLItem.SetMatrix(m_matWorld)

    m_bResLoaded = True

def UpdateMove(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this

def UpdateAttack(self, fElapsed) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if m_bySWState == SSWS_IDLE:
        UpdateIdle(fElapsed)
    elif m_bySWState == SSWS_MOVE:
        UpdateMove(fElapsed)
    elif m_bySWState == SSWS_ATTACK:
        UpdateAttack(fElapsed)

def NotifyOwnerStateEnter(self, uiStateId) -> None:
    pass  # TODO(snake): port the rest of this

def NotifyOwnerStateExit(self, uiStateId) -> None:
    pass  # TODO(snake): port the rest of this

def ResourceLoadComplete(self, bVisible) -> None:
    if m_pPLItem:
        m_pPLItem.SetVisible(bVisible)

    m_bResLoadComplete = True

def IsResourceLoaded(self) -> "RwBool":
    return m_bResLoaded


#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_bUIRender = False
    m_pSobObj = None
    m_pPLCharacter = None

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        m_arrSlotItem[i].uiItemTblId = INVALID_TBLIDX
        m_arrSlotItem[i].byGrade = 0
        m_arrSlotItem[i].pPLItem = None
        m_arrSlotItem[i].bCharacterAdd = False
        m_arrSlotItem[i].bReCreate = False

    m_bSunWeaponReCreate = False
    m_pSubWeaponController = None

    m_byStorageWeaponNum = 0

    for i in range(0, EMaxStorageWeapon):
        m_sStorageWeapon[i].bySlotIdx = 0
        m_sStorageWeapon[i].uiItemTblId = INVALID_TBLIDX
        m_sStorageWeapon[i].byGrade = 0
        m_sStorageWeapon[i].pPLItem = None

    m_bActiveSubWeapon = False

    m_bVisible = True
    m_bResLoaded = False
    m_bResLoadComplete = False
    m_byAlpha = 255
    m_byRed = 255
    m_byGreen = 255
    m_byBlue = 255

    m_pEmblemFactor = None
    m_pTexEmblem = None

CNtlSobCharEquipProxy& CNtlSobCharEquipProxy.operator = (CNtlSobCharEquipProxy& EquipProxy)
    #	DBO_WARNING_MESSAGE("CNtlSobCharEquipProxy::operator =");
    DeleteAllItem()

    bLoadScheduling = GetNtlResourceManager().IsLoadScheduling()
    GetNtlResourceManager().SetLoadScheduling(False)

    m_bActiveSubWeapon = EquipProxy.GetActiveSubWeapon()

    pEquipItem: "SEquipItem" = None

    bWearQuestItem = False
    bCostume = False
    wCostumeBitFlags = 0

    pItemTbl = API_GetTableContainer().GetItemTable()

    for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, NTL_MAX_EQUIP_ITEM_SLOT):
        pEquipItem = EquipProxy.GetEquipItem(i)
        if not pEquipItem.pPLItem:
            continue

        pItemTblData = sITEM_TBLDAT(pItemTbl.FindData(pEquipItem.uiItemTblId))
        NTL_ASSERT(pItemTblData, "CNtlSobCharEquipProxy::operator = (CNtlSobCharEquipProxy& EquipProxy)")

        bCostume = True
        wCostumeBitFlags += pItemTblData.wCostumeHideBitFlag

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        pEquipItem = EquipProxy.GetEquipItem(i)
        if pEquipItem.uiItemTblId != INVALID_TBLIDX:
            m_arrSlotItem[i].uiItemTblId = pEquipItem.uiItemTblId
            m_arrSlotItem[i].byGrade = pEquipItem.byGrade

        if not pEquipItem.pPLItem:
            continue

        if i == EQUIP_SLOT_TYPE_QUEST:
            bWearQuestItem = True

        m_arrSlotItem[i].pPLItem = CreatePLItem(i, pEquipItem.pPLItem.GetName(), m_pSobObj.GetSerialID(), pEquipItem.byGrade)
        m_arrSlotItem[i].bCharacterAdd = pEquipItem.bCharacterAdd

        if bCostume:
            if Logic_IsHideCostumeItem(wCostumeBitFlags, m_arrSlotItem[i].pPLItem):
                match i:
                    case EQUIP_SLOT_TYPE_COSTUME_SET:
                        case EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
                            case EQUIP_SLOT_TYPE_COSTUME_MASK:
                                case EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY:
                                    case EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY:
                                        break

                    case _:
                        GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                        m_arrSlotItem[i].pPLItem = None
                        continue
                    break

        if bCostume and (i == EQUIP_SLOT_TYPE_COSTUME_SET or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE or i == EQUIP_SLOT_TYPE_COSTUME_MASK or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY or i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY):
            if i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY and bWearQuestItem:
                GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                m_arrSlotItem[i].pPLItem = None
                continue

            if m_arrSlotItem[i].bCharacterAdd:
                pItemTblData = sITEM_TBLDAT(pItemTbl.FindData(pEquipItem.uiItemTblId))

                m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem, True, pItemTblData.wCostumeHideBitFlag)
                SetAnimationCostumeItem(m_arrSlotItem[i].pPLItem)

        else:
            if m_arrSlotItem[i].bCharacterAdd:
                m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem)

    pSubWeaponController = EquipProxy.GetSubWeaponController()
    if pSubWeaponController:
        m_pSubWeaponController = NTL_NEW CNtlSubWeaponController
        m_pSubWeaponController.SetData(m_pSobObj, m_pPLCharacter, m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].pPLItem, m_bResLoadComplete)
        m_pSubWeaponController.SetChangeItem()
        m_pSubWeaponController.SetState(CNtlSubWeaponController.SSWS_IDLE)

    m_byStorageWeaponNum = EquipProxy.GetStorageWeaponNum()

    pStorageEquipItem: "SStorageEquipItem" = None
    for i in range(0, m_byStorageWeaponNum):
        pStorageEquipItem = EquipProxy.GetStorageWeaponItem(i)
        m_sStorageWeapon[i].bySlotIdx = pStorageEquipItem.bySlotIdx
        m_sStorageWeapon[i].uiItemTblId = pStorageEquipItem.uiItemTblId
        m_sStorageWeapon[i].byGrade = pStorageEquipItem.byGrade
        m_sStorageWeapon[i].pPLItem = CreatePLItem(i, pStorageEquipItem.pPLItem.GetName(), m_pSobObj.GetSerialID(), pStorageEquipItem.byGrade)

    if m_bUIRender:
        SetVisible(False)

    GetNtlResourceManager().SetLoadScheduling(bLoadScheduling)

    return *self


def __del__(self):
    DeleteAllItem()

def SetData(self, pSobObj, pPLCharacter, bUIRender) -> None:
    m_bUIRender = bUIRender
    m_pSobObj = pSobObj
    m_pPLCharacter = pPLCharacter

def UpdateResourceLoadCheck(self, fElapsed) -> None:
    if m_pSubWeaponController:
        if not m_pSubWeaponController.IsResourceLoaded():
            return

    pPLItem: "CNtlPLItem" = None

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        pPLItem = m_arrSlotItem[i].pPLItem
        if pPLItem:
            if not pPLItem.GetItemScheduleResInfo().bLoadComplete:
                return

    m_bResLoaded = True

def Update(self, fElapsed) -> None:
    if m_pSubWeaponController:
        m_pSubWeaponController.Update(fElapsed)

    if m_bResLoaded:
        return

    UpdateResourceLoadCheck(fElapsed)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobCreate:
        SobEquipCreateEventHandler(pMsg)
    elif pMsg.Id == g_EventSobEquipChange:
        bScheduling = GetNtlResourceManager().IsLoadScheduling()
        GetNtlResourceManager().SetLoadScheduling(False)

        SobEquipChangeEventHandler(pMsg)

        GetNtlResourceManager().SetLoadScheduling(bScheduling)
    elif pMsg.Id == g_EventSubWeaponActive:
        bScheduling = GetNtlResourceManager().IsLoadScheduling()
        GetNtlResourceManager().SetLoadScheduling(False)

        SobSubWeaponActiveEventHandler(pMsg)

        GetNtlResourceManager().SetLoadScheduling(bScheduling)
    elif pMsg.Id == g_EventSubWeaponDeActive:
        bScheduling = GetNtlResourceManager().IsLoadScheduling()
        GetNtlResourceManager().SetLoadScheduling(False)

        SobSubWeaponDeActiveEventHandler(pMsg)

        GetNtlResourceManager().SetLoadScheduling(bScheduling)

    if m_bUIRender:
        SetVisible(False)


def NotifyOwnerStateEnter(self, uiStateId) -> None:
    pass  # TODO(snake): port the rest of this


def NotifyOwnerStateExit(self, uiOldState, uiNewState) -> None:
    # 스킬 캐스팅상태에서는 무기를 자동으로 제거하지 않는다.
    if (uiOldState == NTL_FSMSID_SKILL_READY and uiNewState == NTL_FSMSID_SKILL_CASTING) or (uiOldState == NTL_FSMSID_SKILL_CASTING and uiNewState == NTL_FSMSID_SKILL_ACTION):
        pass  # TODO(snake): port the rest of this

    else:
        msg: "RWS.CMsg" = None
        SobSubWeaponDeActiveEventHandler(msg)

def CreatePLItem(self, bySlotIdx, pModelName, uiSerialId, byUpgrade) -> "CNtlPLItem":
    CreateParam: "SPLItemCreateParam" = None
    CreateParam.byUpgrade = byUpgrade

    pPLItem = CNtlPLItem(GetSceneManager().CreateEntity(PLENTITY_ITEM, pModelName, CreateParam))
    NTL_ASSERT(pPLItem, "PLItem is Create Fail! - " << pModelName)

    pPLItem.SetSerialID(uiSerialId)

    if bySlotIdx == EQUIP_SLOT_TYPE_SUB_WEAPON:
        pPLItem.SetEnableTrace(False)

    # Item is not created yet.
    #pPLItem->SetUpgradeEffect((ENtlPLItemGrade)byUpgrade);

    pPLItem.SetAlpha(m_byAlpha)
    pPLItem.SetColor(m_byRed, m_byGreen, m_byBlue)

    if m_bResLoadComplete:
        pPLItem.SetVisible(m_bVisible)
    else:
        pPLItem.SetVisible(False)

    return pPLItem

def DeleteAllItem(self) -> None:
    if m_pSubWeaponController:
        NTL_DELETE(m_pSubWeaponController)

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
            m_arrSlotItem[i].uiItemTblId = INVALID_TBLIDX
            m_arrSlotItem[i].pPLItem = None

    if m_pEmblemFactor:
        NTL_DELETE(m_pEmblemFactor)
        m_pEmblemFactor = None

    if m_pTexEmblem:
        GetEmblemMaker().DestoyEmblem( m_pTexEmblem )
        m_pTexEmblem = None

def SobEquipCreateEventHandler(self, pMsg) -> None:
    #	DBO_WARNING_MESSAGE("SobEquipCreateEventHandler: " << m_pSobObj->GetClassID());
    if m_pSobObj.GetClassID() == SLCLASS_AVATAR:
        bWearQuestItem = False
        bCostume = False
        wCostumeBitFlags = 0

        strModelName: "str" = None
        hSerial: "SERIAL_HANDLE" = None
        pSobAvatar = CNtlSobAvatar( m_pSobObj )
        pInventory = pSobAvatar.GetInventory()

        for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, NTL_MAX_EQUIP_ITEM_SLOT):
            hSerial = pInventory.GetEquipItem(i)
            if hSerial == INVALID_SERIAL_ID:
                continue

            pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
            pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
            pItemTblData = pSobItemAttr.GetItemTbl()
            NTL_ASSERT( pItemTblData, "CNtlSobCharProxy::CreateEquipPLItem : pItemTblData Must be Present!" )

            bCostume = True
            wCostumeBitFlags += pItemTblData.wCostumeHideBitFlag

        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            hSerial = pInventory.GetEquipItem(i)
            if hSerial == INVALID_SERIAL_ID:
                continue

            pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hSerial) )
            pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
            pItemTblData = pSobItemAttr.GetItemTbl()
            NTL_ASSERT( pItemTblData, "CNtlSobCharProxy::SobEquipCreateEventHandler : pItemTblData Must be Present!" )

            m_arrSlotItem[i].uiItemTblId = pItemTblData.tblidx
            m_arrSlotItem[i].byGrade = pSobItemAttr.GetGrade()

            if EQUIP_TYPE_ACCESSORY == pItemTblData.byEquip_Type:
                continue

            if i == EQUIP_SLOT_TYPE_QUEST:
                bWearQuestItem = True


            strModelName = pItemTblData.szModel
            if strModelName.size() != 0:
                MakeItemModelName(strModelName, pItemTblData.byModel_Type, i)
                m_arrSlotItem[i].pPLItem = CreatePLItem(i, strModelName.c_str(), m_pSobObj.GetSerialID(), pSobItemAttr.GetGrade())

            if bCostume:
                if Logic_IsHideCostumeItem(wCostumeBitFlags, m_arrSlotItem[i].pPLItem):
                    match i:
                        case EQUIP_SLOT_TYPE_QUEST:
                            case EQUIP_SLOT_TYPE_COSTUME_SET:
                                case EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
                                    case EQUIP_SLOT_TYPE_COSTUME_MASK:
                                        case EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY:
                                            case EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY:
                                                break

                        case _:
                            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                            m_arrSlotItem[i].pPLItem = None
                            continue
                        break

            # sub weapon 중에서 gem과 같이 움직일 수 있는 종류라면...
            if Logic_IsMoveableSubWeapon(pItemTblData):
                m_pSubWeaponController = NTL_NEW CNtlSubWeaponController
                m_pSubWeaponController.SetData(m_pSobObj, m_pPLCharacter, m_arrSlotItem[i].pPLItem, m_bResLoadComplete)
                m_pSubWeaponController.SetChangeItem()
                m_arrSlotItem[i].bCharacterAdd = False
            else:
                if m_arrSlotItem[i].pPLItem:
                    if bCostume and (i == EQUIP_SLOT_TYPE_COSTUME_SET or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE or i == EQUIP_SLOT_TYPE_COSTUME_MASK or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY or i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY):
                        if i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY and bWearQuestItem:
                            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                            m_arrSlotItem[i].pPLItem = None
                            continue

                        #	SetEmblemFactor(2, 0, 3, 1, 2, 2);
                        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem, True, pItemTblData.wCostumeHideBitFlag)
                        SetAnimationCostumeItem(m_arrSlotItem[i].pPLItem)
                        #	m_arrSlotItem[i].pPLItem->AttachDogiEmblem(m_pTexEmblem);
                        #	RwRGBA rgba;
                        #	rgba.alpha	= 255;
                        #	rgba.red	= rand()%256;
                        #	rgba.green	= rand()%256;
                        #	rgba.blue	= rand()%256;
                        #	m_arrSlotItem[i].pPLItem->SetDogiBeltColor(rgba);
                    else:
                        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem)

                    m_arrSlotItem[i].bCharacterAdd = True
    elif m_pSobObj.GetClassID() == SLCLASS_PLAYER:
        bWearQuestItem = False
        bCostume = False
        wCostumeBitFlags = 0

        pSobPlayerCreate = SNtlEventSobPlayerCreate(pMsg.pData)
        pItemBrief = pSobPlayerCreate.pPcBrief.sItemBrief

        strModelName: "str" = None
        pItemTbl = API_GetTableContainer().GetItemTable()

        for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, NTL_MAX_EQUIP_ITEM_SLOT):
            if pItemBrief[i].tblidx == INVALID_TBLIDX:
                continue

            pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(pItemBrief[i].tblidx) )
            NTL_ASSERT( pItemTblData, "CNtlSobCharProxy::SobEquipCreateEventHandler : pItemTblData Must be Present!" )

            bCostume = True
            wCostumeBitFlags += pItemTblData.wCostumeHideBitFlag

        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            if pItemBrief[i].tblidx == INVALID_TBLIDX:
                continue

            pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(pItemBrief[i].tblidx) )

            m_arrSlotItem[i].uiItemTblId = pItemBrief[i].tblidx
            m_arrSlotItem[i].byGrade = pItemBrief[i].byGrade

            strModelName = pItemTblData.szModel
            if strModelName.size() > 0:
                MakeItemModelName(strModelName, pItemTblData.byModel_Type, i)
                m_arrSlotItem[i].pPLItem = CreatePLItem(i, strModelName.c_str(), m_pSobObj.GetSerialID(), pItemBrief[i].byGrade)

            if i == EQUIP_SLOT_TYPE_QUEST:
                bWearQuestItem = True

            if bCostume:
                if Logic_IsHideCostumeItem(wCostumeBitFlags, m_arrSlotItem[i].pPLItem):
                    match i:
                        case EQUIP_SLOT_TYPE_COSTUME_SET:
                            case EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
                                case EQUIP_SLOT_TYPE_COSTUME_MASK:
                                    case EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY:
                                        case EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY:
                                            break

                        case _:
                            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                            m_arrSlotItem[i].pPLItem = None
                            continue
                        break

            # sub weapon 중에서 gem과 같이 움직일 수 있는 종류라면...
            if Logic_IsMoveableSubWeapon(pItemTblData):
                m_pSubWeaponController = NTL_NEW CNtlSubWeaponController
                m_pSubWeaponController.SetData(m_pSobObj, m_pPLCharacter, m_arrSlotItem[i].pPLItem, m_bResLoadComplete)
                m_pSubWeaponController.SetChangeItem()
                m_arrSlotItem[i].bCharacterAdd = False
            else:
                if m_arrSlotItem[i].pPLItem:
                    if bCostume and (i == EQUIP_SLOT_TYPE_COSTUME_SET or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE or i == EQUIP_SLOT_TYPE_COSTUME_MASK or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY or i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY):
                        if i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY and bWearQuestItem:
                            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                            m_arrSlotItem[i].pPLItem = None
                            continue

                        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem, True, pItemTblData.wCostumeHideBitFlag)
                        SetAnimationCostumeItem(m_arrSlotItem[i].pPLItem)
                    else:
                        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem)

                    m_arrSlotItem[i].bCharacterAdd = True



def CreateEquipItem(self, uiTblId, bySlotIdx, byGrade) -> None:
    #	DBO_WARNING_MESSAGE("CNtlSobCharEquipProxy::CreateEquipItem");
    if uiTblId == INVALID_TBLIDX:
        return

    bCostume = [None] * EQUIP_SLOT_TYPE_COUNT  # was RwBool[EQUIP_SLOT_TYPE_COUNT]
    memset(bCostume, False, len(bCostume))

    for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, EQUIP_SLOT_TYPE_COUNT):
        bCostume[i] = False

        if m_arrSlotItem[i].uiItemTblId != INVALID_TBLIDX:
            bCostume[i] = True

    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(uiTblId) )

    # Check if new item is costume and hide others
    if Logic_IsCostumeItem(pItemTblData):
        for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
            if m_arrSlotItem[i].pPLItem == None:
                continue

            if Logic_IsHideCostumeItem(pItemTblData.wCostumeHideBitFlag, m_arrSlotItem[i].pPLItem) == False:
                continue

            if m_arrSlotItem[i].bCharacterAdd:
                m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[i].pPLItem)

            if i == EQUIP_SLOT_TYPE_SUB_WEAPON:
                if m_pSubWeaponController:
                    m_pSubWeaponController.RemoveChangeItem()
                    NTL_DELETE(m_pSubWeaponController)

            GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)

            m_arrSlotItem[i].pPLItem = None
            m_arrSlotItem[i].bCharacterAdd = False
    elif bySlotIdx == EQUIP_SLOT_TYPE_QUEST:  # if we equip quest item, then remove back accessory
        if m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].pPLItem:
            if m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].bCharacterAdd:
                m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].pPLItem)

            GetSceneManager().DeleteEntity(m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].pPLItem)

            m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].pPLItem = None
            m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].bCharacterAdd = False

    # Mount new items.

    m_arrSlotItem[bySlotIdx].uiItemTblId = uiTblId
    m_arrSlotItem[bySlotIdx].byGrade = byGrade

    if bySlotIdx == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY and m_arrSlotItem[EQUIP_SLOT_TYPE_QUEST].pPLItem:  # if we equip back accessory, but have quest item, then return.
        m_arrSlotItem[bySlotIdx].pPLItem = None
        m_arrSlotItem[bySlotIdx].bCharacterAdd = False
        return

    strModelName = pItemTblData.szModel

    if strModelName.size() != 0:
        MakeItemModelName(strModelName, pItemTblData.byModel_Type, bySlotIdx)
        m_arrSlotItem[bySlotIdx].pPLItem = CreatePLItem(bySlotIdx, strModelName.c_str(), m_pSobObj.GetSerialID(), byGrade)

    # check current items and hide new item if required
    for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, EQUIP_SLOT_TYPE_COUNT):
        if bCostume[i]:
            pCostumeItemTblData = sITEM_TBLDAT(pItemTbl.FindData(m_arrSlotItem[i].uiItemTblId))
            if pCostumeItemTblData:
                if Logic_IsHideCostumeItem(pCostumeItemTblData.wCostumeHideBitFlag, m_arrSlotItem[bySlotIdx].pPLItem):
                    GetSceneManager().DeleteEntity(m_arrSlotItem[bySlotIdx].pPLItem)
                    m_arrSlotItem[bySlotIdx].pPLItem = None
                    return

    #
    # If it's a kind of sub weapon that can move like a gem ...
    if Logic_IsMoveableSubWeapon(pItemTblData):
        m_pSubWeaponController = NTL_NEW CNtlSubWeaponController
        m_pSubWeaponController.SetData(m_pSobObj, m_pPLCharacter, m_arrSlotItem[bySlotIdx].pPLItem, m_bResLoadComplete)
        m_pSubWeaponController.SetChangeItem()
        m_arrSlotItem[bySlotIdx].bCharacterAdd = False
    else:
        if m_arrSlotItem[bySlotIdx].pPLItem:
            if Logic_IsCostumeItem(pItemTblData):
                m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[bySlotIdx].pPLItem, True, pItemTblData.wCostumeHideBitFlag)
                SetAnimationCostumeItem(m_arrSlotItem[bySlotIdx].pPLItem)
            else:
                m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)

            m_arrSlotItem[bySlotIdx].bCharacterAdd = True

    if m_arrSlotItem[bySlotIdx].pPLItem:
        # picking flag check
        if m_pPLCharacter.GetFlags() & NTL_PLEFLAG_PICKING:
            m_arrSlotItem[bySlotIdx].pPLItem.SetPicking(True)
        else:
            m_arrSlotItem[bySlotIdx].pPLItem.SetPicking(False)

def DeleteEquipItem(self, bySlotIdx) -> None:
    # Delete existing items.
    if m_arrSlotItem[bySlotIdx].pPLItem:
        pDelPLItem = m_arrSlotItem[bySlotIdx].pPLItem

        pItemTbl = API_GetTableContainer().GetItemTable()
        pOldItemTblData = sITEM_TBLDAT( pItemTbl.FindData(m_arrSlotItem[bySlotIdx].uiItemTblId) )
        if Logic_IsCostumeItem(pOldItemTblData):
            if m_arrSlotItem[bySlotIdx].bCharacterAdd:
                m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[bySlotIdx].pPLItem, pOldItemTblData.wCostumeHideBitFlag)

            m_arrSlotItem[bySlotIdx].uiItemTblId = INVALID_TBLIDX
            m_arrSlotItem[bySlotIdx].byGrade = 0
            m_arrSlotItem[bySlotIdx].pPLItem = None
            m_arrSlotItem[bySlotIdx].bCharacterAdd = False

            for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
                if m_arrSlotItem[i].pPLItem:
                    continue

                if i == bySlotIdx:
                    continue

                if m_arrSlotItem[i].uiItemTblId == INVALID_TBLIDX:
                    continue

                CreateEquipItem(m_arrSlotItem[i].uiItemTblId, i, m_arrSlotItem[i].byGrade)
        else:
            if m_arrSlotItem[bySlotIdx].bCharacterAdd:
                m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)

            if bySlotIdx == EQUIP_SLOT_TYPE_SUB_WEAPON:
                if m_pSubWeaponController:
                    m_pSubWeaponController.RemoveChangeItem()
                    NTL_DELETE(m_pSubWeaponController)

        GetSceneManager().DeleteEntity(pDelPLItem)

    m_arrSlotItem[bySlotIdx].uiItemTblId = INVALID_TBLIDX
    m_arrSlotItem[bySlotIdx].byGrade = 0
    m_arrSlotItem[bySlotIdx].pPLItem = None
    m_arrSlotItem[bySlotIdx].bCharacterAdd = False

    # if we remove quest item, check if we have to add back accessory
    if bySlotIdx == EQUIP_SLOT_TYPE_QUEST:
        if m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].pPLItem == None:
            if m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].uiItemTblId != INVALID_TBLIDX:
                CreateEquipItem(m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].uiItemTblId, EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY, m_arrSlotItem[EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY].byGrade)

def SobEquipChangeEventHandler(self, pMsg) -> None:
    pEquipChange = SNtlEventSobEquipChange( pMsg.pData )

    DeleteEquipItem(pEquipChange.bySlotIdx)
    CreateEquipItem(pEquipChange.uiTblId, pEquipChange.bySlotIdx, pEquipChange.byGrade)

def AddWorld(self) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.AddWorld()

def RemoveWorld(self) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.RemoveWorld()

def MakeItemModelName(self, strModelName, byModeNameRule, slotId) -> None:
    pPlayerAttr = CNtlSobPlayerAttr(m_pSobObj.GetSobAttr())
    byRace = pPlayerAttr.GetRace()
    byGender = pPlayerAttr.GetGender()
    bySkinColor = pPlayerAttr.GetSkinColor()
    isAdult = pPlayerAttr.IsAdult()

    MakeItemModelName(strModelName, byRace, byGender, bySkinColor, isAdult, byModeNameRule, slotId)

def MakeItemModelName(self, strModelName, byRace, byGender, bySkinColor, isAdult, byModeNameRule, slotId) -> None:
    if byModeNameRule == ITEM_MODEL_TYPE_NONE:
        return

    if not isAdult:
        if slotId == EQUIP_SLOT_TYPE_COSTUME_MASK or slotId == EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
            strModelName += "_CH"

    # 종족
    if byRace == RACE_HUMAN:
        strModelName += "_H"
    elif byRace == RACE_NAMEK:
        strModelName += "_N"
    else:
        strModelName += "_M"

    # 성별
    if byGender == GENDER_MALE:
        strModelName += "_M"
    elif byGender == GENDER_FEMALE:
        strModelName += "_F"
    else:
        strModelName += "_O"

    # by daneos: disabled the following because we no longer use textures as skin color
    #// skin color
    if byRace == RACE_NAMEK:
        #	RwChar chBuff[10];
        #	if(byModeNameRule == ITEM_MODEL_TYPE_RACE_GENDER_SKIN)
        #	{
        #		sprintf_s(chBuff, 10, "_S%d", bySkinColor);
        #		strModelName += chBuff;
        #	}
        #	else
        #	{
        #		sprintf_s(chBuff, 10, "_S%d", 1);
        #		strModelName += chBuff;
        #	}

        strModelName += "_S1"


def StorageMainWeapon(self) -> None:
    # main weapon을 change 해야 하는 sub weapon이면?
    if m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].pPLItem:
        if Logic_IsWeaponChangeSubWeapon(m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].uiItemTblId):
            NTL_ASSERT(m_byStorageWeaponNum >= 0 and m_byStorageWeaponNum < EMaxStorageWeapon, "CNtlSobCharEquipProxy::StorageMainWeapon => storage buffer overflow !!!")

            m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].pPLItem)

            m_sStorageWeapon[m_byStorageWeaponNum].bySlotIdx = EQUIP_SLOT_TYPE_HAND
            m_sStorageWeapon[m_byStorageWeaponNum].uiItemTblId = m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].uiItemTblId
            m_sStorageWeapon[m_byStorageWeaponNum].byGrade = m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].byGrade
            m_sStorageWeapon[m_byStorageWeaponNum].pPLItem = m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].pPLItem

            m_byStorageWeaponNum += 1

def RestoreMainWeapon(self) -> None:
    for i in range(0, m_byStorageWeaponNum):
        bySlotIdx = m_sStorageWeapon[i].bySlotIdx

        m_arrSlotItem[bySlotIdx].uiItemTblId = m_sStorageWeapon[i].uiItemTblId
        m_arrSlotItem[bySlotIdx].byGrade = m_sStorageWeapon[i].byGrade
        m_arrSlotItem[bySlotIdx].pPLItem = m_sStorageWeapon[i].pPLItem
        m_arrSlotItem[bySlotIdx].bCharacterAdd = True

        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)

        m_sStorageWeapon[i].bySlotIdx = 0
        m_sStorageWeapon[i].uiItemTblId = INVALID_TBLIDX
        m_sStorageWeapon[i].bySlotIdx = 0
        m_sStorageWeapon[i].pPLItem = None

    m_byStorageWeaponNum = 0

def ProcNotAttachSubWeapon(self, pPLItem) -> None:
    mat: "RwMatrix" = None
    pMatBone = m_pPLCharacter.GetBoneMatrix(ITEM_EQUIP_USER_MOVE1_NAME)

    vPos = pMatBone.pos
    vOffset = pPLItem.GetSubWeaponOffset()
    vDir = m_pPLCharacter.GetDirection()

    # Reads additional offset data from the table.
    strSubWeapon = "SUB_WEAPON"
    pAttr = m_pSobObj.GetSobAttr()
    pGet = CLinkItemTrasformList.GetInstance().Get(strSubWeapon, CNtlDefaultItemTable.GetCharType(pAttr.GetClass(), pAttr.GetGender(), pAttr.IsAdult()))
    vOffset.y += pGet._POS[1]

    vTransOffset: "RwV3d" = None
    CNtlMath.MathRwMatrixAssign(mat, CNtlPLGlobal.m_vZeroV3, vDir)
    RwV3dTransformPoints(vTransOffset, vOffset, 1, mat)

    RwV3dAdd(vPos, vPos, vTransOffset)
    RwV3dAssignMacro(mat.pos, vPos)

    pPLItem.SetMatrix(mat)
    #	pPLItem->SetAnimation(SUBWEAPON_ATTACK);
    pPLItem.SetVisible(True)

def SobSubWeaponActiveEventHandler(self, pMsg) -> None:
    m_bActiveSubWeapon = True

    bySlotIdx = EQUIP_SLOT_TYPE_SUB_WEAPON
    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(m_arrSlotItem[bySlotIdx].uiItemTblId) )

    if pItemTblData == None:
        return

    if Logic_IsMoveableSubWeapon(m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].uiItemTblId):
        if m_pSubWeaponController:
            m_pSubWeaponController.SetState(CNtlSubWeaponController.SSWS_ATTACK)

        return

    # Remove the existing sub weapon.

    if m_arrSlotItem[bySlotIdx].pPLItem:
        if m_arrSlotItem[bySlotIdx].bCharacterAdd:
            m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)

        GetSceneManager().DeleteEntity(m_arrSlotItem[bySlotIdx].pPLItem)

        m_arrSlotItem[bySlotIdx].pPLItem = None
        m_arrSlotItem[bySlotIdx].bCharacterAdd = False

    #What is a sub weapon to change the main weapon?
    StorageMainWeapon()

    strModelName = pItemTblData.szSub_Weapon_Act_Model
    if strModelName.size() != 0:
        MakeItemModelName(strModelName, pItemTblData.byModel_Type, bySlotIdx)
        m_arrSlotItem[bySlotIdx].pPLItem = CreatePLItem(bySlotIdx, strModelName.c_str(), m_pSobObj.GetSerialID(), m_arrSlotItem[bySlotIdx].byGrade)

    # It is a moving sub weapon or is not attached in active state.
    bIsMoveableSubWeapon = Logic_IsMoveableSubWeapon(m_arrSlotItem[bySlotIdx].uiItemTblId)
    bIsNotAttachSubWeapon = Logic_IsActiveNotAttachSubWeapon(m_arrSlotItem[bySlotIdx].uiItemTblId)

    if bIsMoveableSubWeapon or bIsNotAttachSubWeapon:
        if bIsNotAttachSubWeapon:
            ProcNotAttachSubWeapon(m_arrSlotItem[bySlotIdx].pPLItem)

        m_arrSlotItem[bySlotIdx].bCharacterAdd = False
    else:
        if m_arrSlotItem[bySlotIdx].pPLItem:
            m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)
            m_arrSlotItem[bySlotIdx].bCharacterAdd = True

    # Set the sub weapon trace.
    if m_arrSlotItem[bySlotIdx].pPLItem:
        m_arrSlotItem[bySlotIdx].pPLItem.SetEnableTrace(True)



def SobSubWeaponDeActiveEventHandler(self, pMsg) -> None:
    if not m_bActiveSubWeapon:
        return

    m_bActiveSubWeapon = False

    bySlotIdx = EQUIP_SLOT_TYPE_SUB_WEAPON
    pItemTbl = API_GetTableContainer().GetItemTable()
    pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(m_arrSlotItem[bySlotIdx].uiItemTblId) )

    if pItemTblData == None:
        return

    if Logic_IsMoveableSubWeapon(m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].uiItemTblId):
        if m_pSubWeaponController:
            m_pSubWeaponController.SetState(CNtlSubWeaponController.SSWS_IDLE)
        return

    # Removes the sub weapon you are attaching.

    if m_arrSlotItem[bySlotIdx].pPLItem:
        if m_arrSlotItem[bySlotIdx].bCharacterAdd:
            m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)

        GetSceneManager().DeleteEntity(m_arrSlotItem[bySlotIdx].pPLItem)

        m_arrSlotItem[bySlotIdx].pPLItem = None
        m_arrSlotItem[bySlotIdx].bCharacterAdd = False

    # main weapon restore
    RestoreMainWeapon()

    strModelName = pItemTblData.szModel

    if strModelName.size() != 0:
        MakeItemModelName(strModelName, pItemTblData.byModel_Type, bySlotIdx)
        m_arrSlotItem[bySlotIdx].pPLItem = CreatePLItem(bySlotIdx, strModelName.c_str(), m_pSobObj.GetSerialID(), m_arrSlotItem[bySlotIdx].byGrade)
        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[bySlotIdx].pPLItem)
        m_arrSlotItem[bySlotIdx].bCharacterAdd = True


def SetVisible(self, bVisible) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.SetVisible(bVisible)

    m_bVisible = bVisible

def SetVisible(self, bVisible, bySlotIdx) -> None:
    if m_arrSlotItem[bySlotIdx].pPLItem:
        m_arrSlotItem[bySlotIdx].pPLItem.SetVisible(bVisible)

def SetAlpha(self, byAlpha) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.SetAlpha(byAlpha)

    m_byAlpha = byAlpha

def SetColor(self, byRed, byGreen, byBlue) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.SetColor(byRed, byGreen, byBlue)

    m_byRed = byRed
    m_byGreen = byGreen
    m_byBlue = byBlue

def SetPicking(self, bPicking) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            m_arrSlotItem[i].pPLItem.SetPicking(bPicking)

def GetWeaponBonePosition(self, pBoneName) -> "RwV3d":
    if m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].pPLItem == None:
        return m_pSobObj.GetPosition()

    pMat = m_arrSlotItem[EQUIP_SLOT_TYPE_HAND].pPLItem.GetBoneMatrix(pBoneName)
    if pMat == None:
        return m_pSobObj.GetPosition()

    return pMat.pos

def GetSubWeaponBonePosition(self, pBoneName) -> "RwV3d":
    if m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].pPLItem == None:
        return m_pSobObj.GetPosition()

    pMat = m_arrSlotItem[EQUIP_SLOT_TYPE_SUB_WEAPON].pPLItem.GetBoneMatrix(pBoneName)
    if pMat == None:
        return m_pSobObj.GetPosition()

    return pMat.pos

def DetachConvertClassEquipItem(self) -> None:
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].pPLItem:
            if m_arrSlotItem[i].bCharacterAdd:
                m_pPLCharacter.SetRemoveEquipItem(m_arrSlotItem[i].pPLItem)

            if m_arrSlotItem[i].pPLItem:
                GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                m_arrSlotItem[i].pPLItem = None

def AttachConvertClassEquipItem(self, pPLCharacter) -> None:
    #DBO_WARNING_MESSAGE("CNtlSobCharEquipProxy::AttachConvertClassEquipItem");
    m_pPLCharacter = pPLCharacter

    bWearQuestItem = False
    bCostume = False
    wCostumeBitFlags = 0

    for i in range(EQUIP_SLOT_TYPE_COSTUME_SET, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].uiItemTblId == INVALID_TBLIDX:
            continue

        pItemTbl = API_GetTableContainer().GetItemTable()
        pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(m_arrSlotItem[i].uiItemTblId) )

        NTL_ASSERT( pItemTblData, "CNtlSobCharEquipProxy::AttachConvertClassEquipItem : pItemTblData Must be Present!" )

        bCostume = True
        wCostumeBitFlags += pItemTblData.wCostumeHideBitFlag

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        if m_arrSlotItem[i].uiItemTblId != INVALID_TBLIDX:
            pItemTbl = API_GetTableContainer().GetItemTable()
            pItemTblData = sITEM_TBLDAT( pItemTbl.FindData(m_arrSlotItem[i].uiItemTblId) )
            strModelName = pItemTblData.szModel

            if strModelName.size() != 0:
                MakeItemModelName(strModelName, pItemTblData.byModel_Type, i)
                m_arrSlotItem[i].pPLItem = CreatePLItem(i, strModelName.c_str(), m_pSobObj.GetSerialID(), m_arrSlotItem[i].byGrade)

                if bCostume:
                    if Logic_IsHideCostumeItem(wCostumeBitFlags, m_arrSlotItem[i].pPLItem):
                        match i:
                            case EQUIP_SLOT_TYPE_COSTUME_SET:
                                case EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE:
                                    case EQUIP_SLOT_TYPE_COSTUME_MASK:
                                        case EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY:
                                            case EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY:
                                                break

                            case _:
                                GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                                m_arrSlotItem[i].pPLItem = None
                                continue
                            break

                if bCostume and (i == EQUIP_SLOT_TYPE_COSTUME_SET or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE or i == EQUIP_SLOT_TYPE_COSTUME_MASK or i == EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY or i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY):
                    if i == EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY and bWearQuestItem:
                        GetSceneManager().DeleteEntity(m_arrSlotItem[i].pPLItem)
                        m_arrSlotItem[i].pPLItem = None
                        continue

                    m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem, True, pItemTblData.wCostumeHideBitFlag)
                    SetAnimationCostumeItem(m_arrSlotItem[i].pPLItem)
                else:
                    if m_arrSlotItem[i].bCharacterAdd:
                        m_pPLCharacter.SetChangeEquipItem(m_arrSlotItem[i].pPLItem)
                    elif Logic_IsMoveableSubWeapon(pItemTblData):
                        m_pSubWeaponController.SetData(m_pSobObj, m_pPLCharacter, m_arrSlotItem[i].pPLItem, m_bResLoadComplete)
                        m_pSubWeaponController.SetChangeItem()

def SetEmblemFactor(self, byTypeA, byTypeAColor, byTypeB, byTypeBColor, byTypeC, byTypeCColor) -> None:
    if byTypeA == dPLEMBLEM_INVALID_FACTOR or byTypeB == dPLEMBLEM_INVALID_FACTOR or byTypeC == dPLEMBLEM_INVALID_FACTOR:
        NTL_DELETE(m_pEmblemFactor)
        m_pEmblemFactor = None

        if m_pTexEmblem:
            GetEmblemMaker().DestoyEmblem( m_pTexEmblem )
            m_pTexEmblem = None
    else:
        if m_pEmblemFactor == None:
            m_pEmblemFactor = NTL_NEW sEmblemFactor

        m_pEmblemFactor.byTypeA = byTypeA
        m_pEmblemFactor.byTypeB = byTypeB
        m_pEmblemFactor.byTypeC = byTypeC
        m_pEmblemFactor.byTypeAColor = byTypeAColor
        m_pEmblemFactor.byTypeBColor = byTypeBColor
        m_pEmblemFactor.byTypeCColor = byTypeCColor

        if m_pTexEmblem:
            GetEmblemMaker().DestoyEmblem( m_pTexEmblem )
            m_pTexEmblem = None

        m_pTexEmblem = GetEmblemMaker().CreateEmblem( m_pEmblemFactor )


def ResourceLoadComplete(self, bVisible) -> None:
    pPLItem: "CNtlPLItem" = None

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        pPLItem = m_arrSlotItem[i].pPLItem

        if pPLItem:
            pPLItem.SetVisible(bVisible)

    m_bResLoadComplete = True

def GetEquipItem(self, iSlotIdx) -> "SEquipItem":
    if iSlotIdx < 0 or iSlotIdx >= NTL_MAX_EQUIP_ITEM_SLOT:
        return None

    return &m_arrSlotItem[iSlotIdx]

def GetSubWeaponController(self) -> "CNtlSubWeaponController":
    return m_pSubWeaponController

def GetStorageWeaponNum(self) -> "RwUInt8":
    return m_byStorageWeaponNum

def GetStorageWeaponItem(self, iSlotIdx) -> "CNtlSobCharEquipProxy.SStorageEquipItem":
    return &m_sStorageWeapon[iSlotIdx]

def GetActiveSubWeapon(self) -> "RwBool":
    return m_bActiveSubWeapon

def IsResourceLoadComplete(self) -> "RwBool":
    return m_bResLoaded

def IsResourceLoaded(self) -> "RwBool":
    return m_bResLoaded

def SetAnimationCostumeItem(self, pItem) -> None:
    if not pItem:
        return

    if pItem.GetEquipSlotType() == ITEM_EQUIP_BACK and pItem.IsHaveAnimData():
        pItem.SetAnimation(ITEM_IDLE)
