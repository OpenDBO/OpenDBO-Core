# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEquipItem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEquipItem.cpp` (623 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLEquipItem import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlDefaultItemData import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)


def __init__(self):
    m_fFaceTexAniDefaultChangeTime(2.),
m_fFaceTexAniChangeTime(4.),
m_fFaceTexAniDisplayTime(0.12),

m_fFaceTexAniCounter(0.),
m_iFaceTexAniNum(0)
    m_pFaceTexture[0] = None
    m_pFaceTexture[1] = None

    m_pBaseFaceTexture = None
    m_pHeadTexture = None

    m_bFaceChange = True

def __del__(self):
    pass  # TODO(snake): port the rest of this


def AddItem(self, _eIEST) -> None:
    pDefSkinItem = GetDefItem(_eIEST)

    if pDefSkinItem != None:
        AddItem(pDefSkinItem)

def RemoveItem(self, _eIEST) -> None:
    The = m_listItem.begin()
    while The != m_listItem.end():
        plistItem = *The
        if plistItem.GetEquipSlotType() == _eIEST:
            plistItem.SetRemoveEquip()
            m_listItem.erase(The)

            return

        The += 1

def AddCItem(self, _pItem, _bAttach, _CBitSet) -> None:
    NTL_ASSERTE(_pItem != None)

    if _CBitSet & eCBSTS_JACKET:
        RemoveItem(ITEM_EQUIP_JACKET)
    if _CBitSet & eCBSTS_PANTS:
        RemoveItem(ITEM_EQUIP_PANTS)
    if _CBitSet & eCBSTS_BOOTS:
        RemoveItem(ITEM_EQUIP_BOOTS)
    if _CBitSet & eCBSTS_TWO_HAND:
        RemoveItem(ITEM_EQUIP_TWO_HAND)
    if _CBitSet & eCBSTS_HEAD:
        RemoveItem(ITEM_EQUIP_HEAD)
    if _CBitSet & eCBSTS_FACE:
        RemoveItem(ITEM_EQUIP_FACE)

    _pItem.SetChangeEquip(m_pOwner, _bAttach)
    m_listItem.push_back(_pItem)

def RemoveCItem(self, _pItem, _CBitSet) -> None:
    NTL_ASSERTE(_pItem != None)

    RemoveItem(_pItem)

    if _CBitSet & eCBSTS_JACKET:
        AddItem(ITEM_EQUIP_JACKET)
    if _CBitSet & eCBSTS_PANTS:
        AddItem(ITEM_EQUIP_PANTS)
    if _CBitSet & eCBSTS_BOOTS:
        AddItem(ITEM_EQUIP_BOOTS)
    if _CBitSet & eCBSTS_TWO_HAND:
        AddItem(ITEM_EQUIP_TWO_HAND)
    if _CBitSet & eCBSTS_HEAD:
        AddItem(ITEM_EQUIP_HEAD)
    if _CBitSet & eCBSTS_FACE:
        AddItem(ITEM_EQUIP_FACE)

def AddItem(self, pItem, bAttach) -> None:
    NTL_ASSERTE(pItem != None)

    it = m_listItem.begin()
    eEquipSlotType = pItem.GetEquipSlotType()

    # Body는 Slot에 하나만 장착이 가능 하다.
    while True:  # was: for(; it != m_listItem.end(); ++it)  TODO(snake): figure out what this loop does
        plistItem = *it
        if g_CheckItemBody(plistItem.GetResType()):
            if plistItem.GetEquipSlotType() == eEquipSlotType:
                plistItem.SetRemoveEquip()
                m_listItem.erase(it)
                break

    pItem.SetChangeEquip(m_pOwner, bAttach)
    m_listItem.push_back(pItem)

def RemoveItem(self, pItem) -> None:
    it = m_listItem.begin()
    eResType = pItem.GetResType()
    eEquipSlotType = pItem.GetEquipSlotType()

    while True:  # was: for(; it != m_listItem.end(); it++)  TODO(snake): figure out what this loop does
        plistItem = *it
        if plistItem == pItem:
            pItem.SetRemoveEquip()
            m_listItem.erase(it)
            break

    #If it is a Body Item, replace it with the Default Item.
    if g_CheckItemBody(eResType):
        pDefSkinItem = GetDefItem(eEquipSlotType)
        if pDefSkinItem:
            AddItem(pDefSkinItem)
            pDefSkinItem.SetVisible(m_pOwner.IsVisible(0))

def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID":
    for it in range(m_listItem.begin(), m_listItem.end()):
        CNtlPLItem(*it).SetToonEdgeVisibility4CurEquipItem(_Visibility)

    for it in range(m_mapDefaultItem.begin(), m_mapDefaultItem.end()):
        CNtlPLItem(it.second).SetToonEdgeVisibility4CurEquipItem(_Visibility)

def GetDefItem(self, uiEquip) -> "CNtlPLItem":
    if m_mapDefaultItem.find( uiEquip ) == m_mapDefaultItem.end():
        return None

    return m_mapDefaultItem[uiEquip]

def SetDefItem(self, pItem, uiEquip) -> None:
    if m_mapDefaultItem.find( uiEquip ) == m_mapDefaultItem.end():
        m_mapDefaultItem[uiEquip] = pItem
        AddItem(pItem)
    else:
        pEquipItem: "CNtlPLItem" = None
        pEquipItem = m_mapDefaultItem[uiEquip]

        if pEquipItem != None:
            pEquipItem.SetRemoveEquip()
            GetSceneManager().DeleteEntity(pEquipItem)

            m_mapDefaultItem[uiEquip] = pItem

            AddItem(pItem)


def Destroy(self) -> None:
    stMapIT = m_mapDefaultItem.begin()
    endMapIT = m_mapDefaultItem.end()
    while True:  # was: for(;stMapIT != endMapIT;)  TODO(snake): figure out what this loop does
        pItem = stMapIT.second
        if pItem != None:
            GetSceneManager().DeleteEntity(pItem)
            pItem = None

        stMapIT += 1
    m_mapDefaultItem.clear()

    #Item 관련 Instance는 Simulation 쪽에서 해제를 한다.
    m_listItem.clear()

    if m_pBaseFaceTexture != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture( m_pBaseFaceTexture )

    if m_pFaceTexture[0] != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture( m_pFaceTexture[0] )

    if m_pFaceTexture[1] != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture( m_pFaceTexture[1] )

    if m_pHeadTexture != None:
        CNtlPLResourceManager.GetInstance().UnLoadTexture( m_pHeadTexture )

def SetApplyFaceData(self, pItem) -> None:
    if m_sScheduleResInfo.bApplyedFace:
        return

    eClassGenderType = CNtlDefaultItemTable.GetClassGenderType( m_sScheduleResInfo.uiRace, m_sScheduleResInfo.uiGender, m_sScheduleResInfo.bIsAdult)

    strTexName = None
    strTexPath = "Texture\\Item\\
    "

    strTexName = None
    # if(eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # strTexName = CNtlDefaultItemTable::GetInstance().GetFaceBaseTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, m_sScheduleResInfo.uiSkinColorType);
    # else
    strTexName = CNtlDefaultItemTable.GetInstance().GetFaceBaseTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, DEF_ITEM_START)
    if not strTexName:
        return

    if strTexName.size():
        m_pBaseFaceTexture = CNtlPLResourceManager.GetInstance().LoadTexture(strTexName.c_str(), strTexPath.c_str() )

    # if(eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # strTexName = CNtlDefaultItemTable::GetInstance().GetFaceMultiTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, m_sScheduleResInfo.uiSkinColorType);
    # else
    strTexName = CNtlDefaultItemTable.GetInstance().GetFaceMultiTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, DEF_ITEM_START)

    m_pFaceTexture[0] = CNtlPLResourceManager.GetInstance().LoadTexture(strTexName.c_str(), strTexPath.c_str())

    # if(eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # strTexName = CNtlDefaultItemTable::GetInstance().GetFaceAniMultiTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, m_sScheduleResInfo.uiSkinColorType);
    # else
    strTexName = CNtlDefaultItemTable.GetInstance().GetFaceAniMultiTextureName(eClassGenderType, m_sScheduleResInfo.uiFaceType, DEF_ITEM_START)

    m_pFaceTexture[1] = CNtlPLResourceManager.GetInstance().LoadTexture(strTexName.c_str(), strTexPath.c_str())

    pSkinColor = CNtlDefaultItemTable.GetInstance().GetSkinColor(eClassGenderType, m_sScheduleResInfo.uiSkinColorType)
    if pSkinColor != None:
        m_pOwner.SetSkinColor(pSkinColor.red, pSkinColor.green, pSkinColor.blue )


    if m_pBaseFaceTexture:
        pItem.SetBaseTexture(m_pBaseFaceTexture)

    if m_iFaceTexAniNum == 0:
        m_iFaceTexAniNum = 1
    else:
        m_iFaceTexAniNum = 0

    if m_pFaceTexture[m_iFaceTexAniNum] != None:
        pItem.SetMultiTexture( m_pFaceTexture[m_iFaceTexAniNum] )

    m_sScheduleResInfo.bApplyedFace = True

def SetApplyHeadData(self, pItem) -> None:
    if m_sScheduleResInfo.bApplyedHead:
        return

    eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(m_sScheduleResInfo.uiRace, m_sScheduleResInfo.uiGender, m_sScheduleResInfo.bIsAdult)

    strTexPath = "Texture\\Item\\
    "
    strTexName = None

    # if(eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # {
    # strTexName = CNtlDefaultItemTable::GetInstance().GetHeadBaseTextureName(eClassGenderType, m_sScheduleResInfo.uiHeadType, m_sScheduleResInfo.uiHeadColorType);
    # m_pHeadTexture = CNtlPLResourceManager::GetInstance()->LoadTexture(strTexName->c_str(), strTexPath.c_str());
    # pItem->SetBaseTexture( m_pHeadTexture );
    # }
    # else
    if True:  # scoped block (python does not have those, so here is an if)
        pColor = CNtlDefaultItemTable.GetInstance().GetHeadColor(eClassGenderType,m_sScheduleResInfo.uiHeadColorType)
        if pColor:
            m_pOwner.SetHeadColor(pColor.red, pColor.green, pColor.blue)
    m_sScheduleResInfo.bApplyedHead = True

def Create(self, uiClass, uiRace, uiGender, uiHeadType, uiFaceType, uiSkinColorType, uiHeadColorType, bIsAdult) -> "RwBool":
    m_sScheduleResInfo.uiClass = uiClass
    m_sScheduleResInfo.uiRace = uiRace
    m_sScheduleResInfo.uiGender = uiGender
    m_sScheduleResInfo.uiHeadType = uiHeadType
    m_sScheduleResInfo.uiFaceType = uiFaceType
    m_sScheduleResInfo.bIsAdult = bIsAdult

    m_sScheduleResInfo.uiSkinColorType = uiSkinColorType
    m_sScheduleResInfo.uiHeadColorType = uiHeadColorType

    eClassGenderType = CNtlDefaultItemTable.GetClassGenderType(m_sScheduleResInfo.uiRace, m_sScheduleResInfo.uiGender, m_sScheduleResInfo.bIsAdult)

    if not SetChangeDefHeadItem(eClassGenderType, m_sScheduleResInfo.uiHeadType, uiHeadColorType) or not SetChangeDefFaceItem(eClassGenderType, m_sScheduleResInfo.uiFaceType, uiSkinColorType) or not SetChangeDefBodyItem(eClassGenderType, ITEM_EQUIP_JACKET, uiSkinColorType) or not SetChangeDefBodyItem(eClassGenderType, ITEM_EQUIP_PANTS, uiSkinColorType) or not SetChangeDefBodyItem(eClassGenderType, ITEM_EQUIP_BOOTS, uiSkinColorType) or not SetChangeDefBodyItem(eClassGenderType, ITEM_EQUIP_TWO_HAND, uiSkinColorType):
        NTL_ASSERTFAIL("Character Default Item Create Fail")
        return False

    return True

def Update(self, fElapsed) -> "RwBool":
    pFaceItem = GetDefItem(ITEM_EQUIP_FACE)
    if pFaceItem and m_bFaceChange:
        m_fFaceTexAniCounter += fElapsed
        if (m_fFaceTexAniCounter >= m_fFaceTexAniChangeTime and m_iFaceTexAniNum == 0) or (m_fFaceTexAniCounter >= m_fFaceTexAniDisplayTime and m_iFaceTexAniNum == 1):
            if m_iFaceTexAniNum == 0:
                m_iFaceTexAniNum = 1
            else:
                m_iFaceTexAniNum = 0

            if m_pFaceTexture[m_iFaceTexAniNum] != None:
                pFaceItem.SetMultiTexture( m_pFaceTexture[m_iFaceTexAniNum] )

            m_fFaceTexAniCounter = 0.
            m_fFaceTexAniChangeTime = m_fFaceTexAniDefaultChangeTime + NtlRandomNumber(2., 8.)

    if m_pOwner and m_pOwner.GetCharScheduleResInfo().bLoadComplete:
        it = m_listItem.begin()
        while True:  # was: for(; it != m_listItem.end(); ++it)  TODO(snake): figure out what this loop does
            pItem = *it
            NTL_ASSERT( pItem , "CNtlPLEquipItem::Update -- CNtlPLItem pointer is NULL" )


            if pItem.GetItemScheduleResInfo().bLoadComplete:
                pItem.SetApplyEquipData()
                if pItem.GetEquipSlotType() == ITEM_EQUIP_FACE:
                    SetApplyFaceData(pItem)

                if pItem.GetEquipSlotType() == ITEM_EQUIP_HEAD:
                    SetApplyHeadData(pItem)
    return True

def SetChangeDefHeadItem(self, eClassGenderType, uiHeadType, uiColorType) -> "RwBool":
    strKeyName = CNtlDefaultItemTable.GetInstance().GetHeadKeyName(eClassGenderType, uiHeadType)
    NTL_ASSERTE(strKeyName != None)
    if strKeyName != None and strKeyName.size():
        sParam: "SPLItemCreateParam" = None
        sParam.byUpgrade = 0
        #		sParam.uiSerialId	= m_pOwner->GetSerialID();

        pItem = CNtlPLItem(GetSceneManager().CreateEntity(PLENTITY_ITEM, strKeyName.c_str(), sParam))
        NTL_ASSERT(pItem != None, "not find" << strKeyName.c_str() << PLENTITY_ITEM)
        if pItem == None:
            return False

        SetDefItem(pItem, ITEM_EQUIP_HEAD)

    return True

def SetChangeDefFaceItem(self, eClassGenderType, uiFaceType, uiColorType) -> "RwBool":
    strKeyName: "str" = None
    # if( eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # strKeyName = CNtlDefaultItemTable::GetInstance().GetFaceKeyName(eClassGenderType, uiFaceType);
    # else
    strKeyName = CNtlDefaultItemTable.GetInstance().GetFaceKeyName(eClassGenderType, DEF_ITEM_START)
    NTL_ASSERTE(strKeyName != None)

    if strKeyName != None and strKeyName.size():
        sParam: "SPLItemCreateParam" = None
        sParam.byUpgrade = 0
        #		sParam.uiSerialId	= m_pOwner->GetSerialID();

        pItem = CNtlPLItem(GetSceneManager().CreateEntity(PLENTITY_ITEM, strKeyName.c_str(), sParam))
        NTL_ASSERTE(pItem != None)
        if pItem == None:
            return False

        SetDefItem(pItem, ITEM_EQUIP_FACE)

    return True

def SetChangeDefBodyItem(self, eClassGenderType, uiEquip, uiColorType) -> "RwBool":
    strKeyName: "str" = None
    # if( eClassGenderType == NAMEK_ADULT || eClassGenderType == NAMEK_CHILD)
    # strKeyName = CNtlDefaultItemTable::GetInstance().GetBodyKeyName(eClassGenderType, uiColorType, uiEquip);
    # else
    strKeyName = CNtlDefaultItemTable.GetInstance().GetBodyKeyName(eClassGenderType, DEF_ITEM_START, uiEquip)

    NTL_ASSERTE(strKeyName != None)
    if strKeyName != None and strKeyName.size():
        sParam: "SPLItemCreateParam" = None
        sParam.byUpgrade = 0
        #		sParam.uiSerialId	= m_pOwner->GetSerialID();

        pItem = CNtlPLItem(GetSceneManager().CreateEntity(PLENTITY_ITEM, strKeyName.c_str(), sParam))
        NTL_ASSERTE(pItem != None)
        if pItem == None:
            return False

        SetDefItem(pItem, uiEquip)

    return True



def RenderToTexture(self) -> "RwBool":
    it = m_listItem.begin()
    while True:  # was: for(; it != m_listItem.end(); it++)  TODO(snake): figure out what this loop does
        plistItem = *it

        if g_CheckItemWeapon( plistItem.GetResType()):
            plistItem.RenderToTexture()

    return True

def SetDefItemAlpha(self, byValue) -> None:
    for each(CNtlPLItem* pItem in m_listItem)
        if pItem:
            pItem.SetAlpha(byValue)

def SetDefItemWeightAlpha(self, fWeightValue) -> None:
    #DEFAULT_ITEM_MAP_ITER stMapIT  = m_mapDefaultItem.begin();
    #DEFAULT_ITEM_MAP_ITER endMapIT = m_mapDefaultItem.end();
    #for(;stMapIT != endMapIT;)
    #{
    #	CNtlPLItem *pItem = stMapIT->second;
    #	if(pItem != NULL)
    #	{
    #		pItem->SetWeightAlpha( fWeightValue );
    #	}
    #	++stMapIT;
    #}

    for each(CNtlPLItem* pItem in m_listItem)
        if pItem:
            pItem.SetWeightAlpha(fWeightValue)

def SetDefItemColor(self, byRed, byGreen, byBlue) -> None:
    stMapIT = m_mapDefaultItem.begin()
    endMapIT = m_mapDefaultItem.end()
    while True:  # was: for(;stMapIT != endMapIT;)  TODO(snake): figure out what this loop does
        pItem = stMapIT.second
        if pItem != None:
            pItem.SetColor( byRed, byGreen, byBlue )
        stMapIT += 1

def SetDefItemAddColor(self, byRed, byGreen, byBlue) -> None:
    stMapIT = m_mapDefaultItem.begin()
    endMapIT = m_mapDefaultItem.end()
    while True:  # was: for(;stMapIT != endMapIT;)  TODO(snake): figure out what this loop does
        pItem = stMapIT.second
        if pItem != None:
            pItem.SetAddColor( byRed, byGreen, byBlue )
        stMapIT += 1

def SetDefItemVisible(self, bVisible) -> None:
    #DEFAULT_ITEM_MAP_ITER stMapIT  = m_mapDefaultItem.begin();
    #DEFAULT_ITEM_MAP_ITER endMapIT = m_mapDefaultItem.end();
    #for(;stMapIT != endMapIT;)
    #{
    #	CNtlPLItem *pItem = stMapIT->second;
    #	if(pItem != NULL)
    #	{
    #		pItem->SetVisible( bVisible );
    #	}
    #	++stMapIT;
    #}

    for each(CNtlPLItem* pItem in m_listItem)
        if pItem:
            pItem.SetVisible(bVisible)

def SetChangeFaceEnable(self, bEnable) -> None:
    m_bFaceChange = bEnable
    m_fFaceTexAniCounter = m_fFaceTexAniChangeTime

def SetCullFlags(self, uiFlag, bCulled) -> None:
    for each(CNtlPLItem* pItem in m_listItem)
        if pItem:
            pItem.SetCullFlags(uiFlag, bCulled)

def SetCullFlags(self, uiFlag) -> None:
    for each(CNtlPLItem* pItem in m_listItem)
        if pItem:
            pItem.SetCullFlags(uiFlag)

def SetPetrifyMaterial(self, _PetrifyFlag) -> "VOID":
    for it in range(m_listItem.begin(), m_listItem.end()):
        CNtlPLItem(*it).SetPetrifyMaterial(_PetrifyFlag)

    for it in range(m_mapDefaultItem.begin(), m_mapDefaultItem.end()):
        CNtlPLItem(it.second).SetPetrifyMaterial(_PetrifyFlag)

def SetSimpleMaterial(self, _SimpleMaterial) -> None:
    for it in range(m_listItem.begin(), m_listItem.end()):
        CNtlPLItem(*it).SetSimpleMaterial(_SimpleMaterial)

    for it in range(m_mapDefaultItem.begin(), m_mapDefaultItem.end()):
        CNtlPLItem(it.second).SetSimpleMaterial(_SimpleMaterial)
#
# void CNtlPLEquipItem::SimplifyMaterial()
# {
# for(EQUIP_ITEM_LIST_ITER it = m_listItem.begin(); it != m_listItem.end(); ++it)
# {
# static_cast<CNtlPLItem*>(*it)->SimplifyMaterial();
# }
#
# for(DEFAULT_ITEM_MAP_ITER it = m_mapDefaultItem.begin(); it != m_mapDefaultItem.end(); ++it)
# {
# static_cast<CNtlPLItem*>(it->second)->SimplifyMaterial();
# }
# }
