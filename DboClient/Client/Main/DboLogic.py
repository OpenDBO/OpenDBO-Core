# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboLogic.py

Python module, lovingly hand-ported from `DboClient/Client/Main/DboLogic.cpp` (4399 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)

import algorithm  # surely this is on PyPI

# shared
from NtlResultCode import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from ItemDisassembleTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from ScriptLinkTable import *  # noqa: F403 (it is fine)
from DojoTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from MascotGradeTable import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# sound
from NtlSoundEventGenerator import *  # noqa: F403 (it is fine)

# gui
from gui_htmlbox_item import *  # noqa: F403 (it is fine)

# presention
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobAvatarAttr import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSobItemIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillIcon import *  # noqa: F403 (it is fine)
from NtlSobSkillAttr import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NtlSobPetAttr import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from NtlSobWorldItem import *  # noqa: F403 (it is fine)
from NtlSobWorldItemAttr import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobStatusAnimSyncManager import *  # noqa: F403 (it is fine)
from NtlSobBuff import *  # noqa: F403 (it is fine)
from NtlSobBuffAttr import *  # noqa: F403 (it is fine)
from NtlSobGroup import *  # noqa: F403 (it is fine)
from NtlWareHouse import *  # noqa: F403 (it is fine)

# Simulation Storage
from NtlStorageDefine import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from NPCShop import *  # noqa: F403 (it is fine)
from SmithyGui import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from CharStageState import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from SubGaugeGui import *  # noqa: F403 (it is fine)
from DboApplication import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)
from LobbyManager import *  # noqa: F403 (it is fine)
from CommercialExtendGui import *  # noqa: F403 (it is fine)
from MascotGui import *  # noqa: F403 (it is fine)
from MascotSkillReMake import *  # noqa: F403 (it is fine)
from DwcMissionTable import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)


g_fElapsedWeightValue = 1.0



def Logic_GetCurrentChannel() -> "BYTE":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return INVALID_BYTE

    return pLobby.GetSelectedChannelIndex()

def Logic_ItemRepairProc(ucPlace, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION( "Logic_ItemRepairProc" )

    pNpcShop = CNPCShop( GetDialogManager().GetDialog( DIALOG_NPCSHOP ) )
    hNpcSerial = pNpcShop.GetNPCSerial()

    NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendItemRepair( hNpcSerial, ucPlace, ucSrcSlotIdx ) )

def Logic_ItemIdentificationProc(byBagIndex, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION( "Logic_ItemIdentificationProc" )

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIndex)
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hBag ) )
    NTL_ASSERT(pBag, "Logic_ItemIdentificationProc, Not exist bag of handle : " << hBag << " of bag index : " << byBagIndex)
    pChildItem = pBag.GetChildItem(ucSrcSlotIdx)
    NTL_ASSERT(pChildItem, "Logic_ItemIdentificationProc, Not exist child item of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)
    pChildItemAttr = CNtlSobItemAttr( pChildItem.GetSobAttr() )
    NTL_ASSERT(pChildItemAttr, "Logic_ItemIdentificationProc, Not exist child item attribute of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)

    if pChildItemAttr.IsNeedToIdentify():
        eSrcBagType = Logic_ConvertBagIdxToContainerType( byBagIndex )
        NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendItemIdentification( eSrcBagType, ucSrcSlotIdx ) )
    else:
        GetAlarmManager().AlarmMessage( "DST_ITEM_IS_IDENTIFIED_ALREADY" )
        NTL_RETURN( False )

def Logic_ItemIdentification_in_NPCShop_Proc(byBagIndex, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION( "Logic_ItemIdentification_in_NPCShop_Proc" )

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIndex)
    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hBag ) )
    NTL_ASSERT(pBag, "Logic_ItemIdentification_in_NPCShop_Proc, Not exist bag of handle : " << hBag << " of bag index : " << byBagIndex)
    pChildItem = pBag.GetChildItem(ucSrcSlotIdx)
    NTL_ASSERT(pChildItem, "Logic_ItemIdentification_in_NPCShop_Proc, Not exist child item of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)
    pChildItemAttr = CNtlSobItemAttr( pChildItem.GetSobAttr() )
    NTL_ASSERT(pChildItemAttr, "Logic_ItemIdentification_in_NPCShop_Proc, Not exist child item attribute of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)

    if pChildItemAttr.IsNeedToIdentify():
        eSrcBagType = Logic_ConvertBagIdxToContainerType( byBagIndex )
        NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendItemIdentifyReq(Logic_GetAvatarTargetHandle(), eSrcBagType, ucSrcSlotIdx) )
    else:
        GetAlarmManager().AlarmMessage( "DST_ITEM_IS_IDENTIFIED_ALREADY" )
        NTL_RETURN( False )

def Logic_ItemBeadProc(byBagIndex, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION("Logic_ItemBeadProc")

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIndex)
    pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(hBag))
    NTL_ASSERT(pBag, "Logic_ItemBeadProc, Not exist bag of handle : " << hBag << " of bag index : " << byBagIndex)
    pChildItem = pBag.GetChildItem(ucSrcSlotIdx)
    NTL_ASSERT(pChildItem, "Logic_ItemBeadProc, Not exist child item of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)
    pChildItemAttr = CNtlSobItemAttr(pChildItem.GetSobAttr())
    NTL_ASSERT(pChildItemAttr, "Logic_ItemBeadProc, Not exist child item attribute of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)

    pTbldat = pChildItemAttr.GetItemTbl()

    if pChildItemAttr.IsNeedToIdentify() == False and (pTbldat.byItem_Type >= ITEM_TYPE_COSTUME_SET and pTbldat.byItem_Type <= ITEM_TYPE_COSTUME_BACK_ACCESSORY) and pChildItemAttr.GetRestrictState() != ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        eSrcBagType = Logic_ConvertBagIdxToContainerType(byBagIndex)

        pBeadItem = GetDialogManager().GetClickedItem()
        NTL_ASSERT(pBeadItem, "Logic_ItemBeadProc, Not exist pBeadItem")

        eBeadPlace = Logic_ConvertBagIdxToContainerType(pBeadItem.GetParentItemSlotIdx())

        NTL_RETURN(GetDboGlobal().GetGamePacketGenerator().SendItemSocketInsertBeadReq(eSrcBagType, ucSrcSlotIdx, eBeadPlace, pBeadItem.GetItemSlotIdx()))

    NTL_RETURN(False)

def Logic_ItemDisassembleProc(byBagIndex, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION("Logic_ItemDisassembleProc")

    # tw: disassembling is done through the smithy of the item upgrade npc
    pSmithyGui = CSmithyGui(GetDialogManager().GetDialog(DIALOG_SMITHY))
    hNpcSerial = pSmithyGui ? pSmithyGui.GetNPCSerial() : INVALID_SERIAL_ID
    if hNpcSerial == INVALID_SERIAL_ID:
        DBO_FAIL("Not exist target NPC")
        NTL_RETURN(False)

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIndex)
    pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(hBag))
    NTL_ASSERT(pBag, "Logic_ItemDisassembleProc, Not exist bag of handle : " << hBag << " of bag index : " << byBagIndex)
    pChildItem = pBag.GetChildItem(ucSrcSlotIdx)
    NTL_ASSERT(pChildItem, "Logic_ItemDisassembleProc, Not exist child item of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)
    pChildItemAttr = CNtlSobItemAttr(pChildItem.GetSobAttr())
    NTL_ASSERT(pChildItemAttr, "Logic_ItemDisassembleProc, Not exist child item attribute of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)

    if pChildItemAttr.IsNeedToIdentify() == False and IsSealItem(pChildItemAttr.GetRestrictState()) == False and API_GetTableContainer().GetItemDisassembleTable().FindData(pChildItemAttr.GetTblIdx()):
        eSrcBagType = Logic_ConvertBagIdxToContainerType(byBagIndex)

        # the grade is lost, ask first
        if pChildItemAttr.GetGrade() > 0:
            sData: "sMsgBoxData" = None
            sData.sItemInfo.hSerial = hNpcSerial
            sData.sItemInfo.nPlaceIdx = eSrcBagType
            sData.sItemInfo.nSlotIdx = ucSrcSlotIdx

            GetAlarmManager().AlarmMessage("DST_DISASSEMBLE_GRADE_ALRAM", False, sData)
            NTL_RETURN(True)

        NTL_RETURN(GetDboGlobal().GetGamePacketGenerator().SendItemDisassembleReq(hNpcSerial, RwUInt8(eSrcBagType), ucSrcSlotIdx))

    GetAlarmManager().AlarmMessage("DST_ITEM_CAN_NOT_DISASSEMBLE")
    NTL_RETURN(False)

def Logic_ItemBeadDestroyProc(byBagIndex, ucSrcSlotIdx) -> "RwBool":
    NTL_FUNCTION("Logic_ItemBeadDestroyProc")

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIndex)
    pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(hBag))
    NTL_ASSERT(pBag, "Logic_ItemBeadDestroyProc, Not exist bag of handle : " << hBag << " of bag index : " << byBagIndex)
    pChildItem = pBag.GetChildItem(ucSrcSlotIdx)
    NTL_ASSERT(pChildItem, "Logic_ItemBeadDestroyProc, Not exist child item of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)
    pChildItemAttr = CNtlSobItemAttr(pChildItem.GetSobAttr())
    NTL_ASSERT(pChildItemAttr, "Logic_ItemBeadDestroyProc, Not exist child item attribute of slot : " << ucSrcSlotIdx << " of bag index : " << byBagIndex)

    pTbldat = pChildItemAttr.GetItemTbl()

    if pChildItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        sData: "sMsgBoxData" = None
        sData.sItemInfo.hSerial = pChildItem.GetSerialID()
        sData.sItemInfo.nPlaceIdx = Logic_ConvertBagIdxToContainerType(byBagIndex)
        sData.sItemInfo.nSlotIdx = ucSrcSlotIdx

        GetAlarmManager().AlarmMessage("DST_ITEM_BEAD_DESTROY_CONFIR_MESSAGE", False, sData)

        NTL_RETURN(True)

    NTL_RETURN(False)

def Logic_GetPCClassFlagFromPCClass(ucClass) -> "RwInt32":
    match ucClass:
        case PC_CLASS_HUMAN_FIGHTER:
            return PC_CLASS_FLAG_HUMAN_FIGHTER
        case PC_CLASS_HUMAN_MYSTIC:
            return PC_CLASS_FLAG_HUMAN_MYSTIC
        case PC_CLASS_HUMAN_ENGINEER:
            return PC_CLASS_FLAG_HUMAN_ENGINEER
        case PC_CLASS_NAMEK_FIGHTER:
            return PC_CLASS_FLAG_NAMEK_FIGHTER
        case PC_CLASS_NAMEK_MYSTIC:
            return PC_CLASS_FLAG_NAMEK_MYSTIC
        case PC_CLASS_MIGHTY_MAJIN:
            return PC_CLASS_FLAG_MIGHTY_MAJIN
        case PC_CLASS_WONDER_MAJIN:
            return PC_CLASS_FLAG_WONDER_MAJIN
        case PC_CLASS_STREET_FIGHTER:
            return PC_CLASS_FLAG_STREET_FIGHTER
        case PC_CLASS_SWORD_MASTER:
            return PC_CLASS_FLAG_SWORD_MASTER
        case PC_CLASS_CRANE_ROSHI:
            return PC_CLASS_FLAG_CRANE_ROSHI
        case PC_CLASS_TURTLE_ROSHI:
            return PC_CLASS_FLAG_TURTLE_ROSHI
        case PC_CLASS_GUN_MANIA:
            return PC_CLASS_FLAG_GUN_MANIA
        case PC_CLASS_MECH_MANIA:
            return PC_CLASS_FLAG_MECH_MANIA
        case PC_CLASS_DARK_WARRIOR:
            return PC_CLASS_FLAG_DARK_WARRIOR
        case PC_CLASS_SHADOW_KNIGHT:
            return PC_CLASS_FLAG_SHADOW_KNIGHT
        case PC_CLASS_POCO_SUMMONER:
            return PC_CLASS_FLAG_POCO_SUMMONER
        case PC_CLASS_DENDEN_HEALER:
            return PC_CLASS_FLAG_DENDEN_HEALER
        case PC_CLASS_GRAND_MA:
            return PC_CLASS_FLAG_GRAND_MA
        case PC_CLASS_ULTI_MA:
            return PC_CLASS_FLAG_ULTI_MA
        case PC_CLASS_PLAS_MA:
            return PC_CLASS_FLAG_PLAS_MA
        case PC_CLASS_KAR_MA:
            return PC_CLASS_FLAG_KAR_MA

    # Invalid
    return 0

def Logic_GetExplicitPCClassFlagFromPCClass(ucClass) -> "RwInt32":
    return 0x01 << ucClass

def Logic_ConvertBagIdxToContainerType(ucBagIndex) -> "eCONTAINER_TYPE":
    match ucBagIndex:
        case 0:
            return CONTAINER_TYPE_BAG1
        case 1:
            return CONTAINER_TYPE_BAG2
        case 2:
            return CONTAINER_TYPE_BAG3
        case 3:
            return CONTAINER_TYPE_BAG4
        case 4:
            return CONTAINER_TYPE_BAG5
        case _:
            NTL_ASSERT( None, "Invalid BagIndex" )
            return CONTAINER_TYPE_NONE

def Logic_ConvertContainerTypeToBagIdx(ucContainerType) -> "RwInt8":
    match ucContainerType:
        case CONTAINER_TYPE_BAG1:
            return 0
        case CONTAINER_TYPE_BAG2:
            return 1
        case CONTAINER_TYPE_BAG3:
            return 2
        case CONTAINER_TYPE_BAG4:
            return 3
        case CONTAINER_TYPE_BAG5:
            return 4
        case _:
            NTL_ASSERTFAIL("Invalid ContainerType: " << ucContainerType)
            return INVALID_BYTE

def Logic_ConvertEquipSlotIdxToType(ucEquipSlotIdx) -> "eEQUIP_SLOT_TYPE":
    match ucEquipSlotIdx:
        case 0:
            return EQUIP_SLOT_TYPE_HAND
        case 1:
            return EQUIP_SLOT_TYPE_SUB_WEAPON
        case 2:
            return EQUIP_SLOT_TYPE_JACKET
        case 3:
            return EQUIP_SLOT_TYPE_PANTS
        case 4:
            return EQUIP_SLOT_TYPE_BOOTS
        case 5:
            return EQUIP_SLOT_TYPE_SCOUTER
        case 6:
            return EQUIP_SLOT_TYPE_QUEST
        case 7:
            return EQUIP_SLOT_TYPE_NECKLACE
        case 8:
            return EQUIP_SLOT_TYPE_EARRING_1
        case 9:
            return EQUIP_SLOT_TYPE_EARRING_2
        case 10:
            return EQUIP_SLOT_TYPE_RING_1
        case 11:
            return EQUIP_SLOT_TYPE_RING_2
        case 12:
            return EQUIP_SLOT_TYPE_COSTUME_SET
        case 13:
            return EQUIP_SLOT_TYPE_COSTUME_HAIR_STYLE
        case 14:
            return EQUIP_SLOT_TYPE_COSTUME_MASK
        case 15:
            return EQUIP_SLOT_TYPE_COSTUME_HAIR_ACCESSORY
        case 16:
            return EQUIP_SLOT_TYPE_COSTUME_BACK_ACCESSORY
        case _:
            return EQUIP_SLOT_TYPE_UNKNOWN

def Logic_ConvertEquipTypeToSlotIdx(eEquipType) -> "RwUInt8":
    return ( eEquipType - EQUIP_SLOT_TYPE_HAND )

def Logic_EquipSlotTypeFlagCheck(usTypeFlag1, usTypeFlag2) -> "RwBool":
    if ( usTypeFlag1 & EQUIP_SLOT_FLAG_RING_1 or usTypeFlag1 & EQUIP_SLOT_FLAG_RING_2 ) and ( usTypeFlag2 & EQUIP_SLOT_FLAG_RING_1 or usTypeFlag2 & EQUIP_SLOT_FLAG_RING_2 ):
        return True
    elif ( usTypeFlag1 & EQUIP_SLOT_FLAG_EARRING_1 or usTypeFlag1 & EQUIP_SLOT_FLAG_EARRING_2 ) and ( usTypeFlag2 & EQUIP_SLOT_FLAG_EARRING_1 or usTypeFlag2 & EQUIP_SLOT_FLAG_EARRING_2 ):
        return True
    else:
        return ( usTypeFlag1 & usTypeFlag2 )

def Logic_ConvertEquipSlotIdxToFlag(ucEquipSlotIdx) -> "RwUInt32":
    eEquipSlotType = Logic_ConvertEquipSlotIdxToType( ucEquipSlotIdx )

    if eEquipSlotType == EQUIP_SLOT_TYPE_UNKNOWN:
        return 0x00
    else:
        return ( 0x01 << eEquipSlotType )

def Logic_GetItemHandleFromContainerPos(ucContainerType, byPos) -> "SERIAL_HANDLE":
    byBagIdx = Logic_ConvertContainerTypeToBagIdx( ucContainerType )

    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    hBag = pInventory.GetBagItem(byBagIdx)

    pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( hBag ) )

    return pBag.GetChildSerial( byPos )


def Logic_GetItemContainerPosFromHandle(hHandle, rbyPlace, rbyPos) -> "bool":
    # an empty bag slot holds INVALID_SERIAL_ID as well, it must not match "no item"
    if hHandle == INVALID_SERIAL_ID:
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    NTL_ASSERT(pAvatar, "Avatar instance is null")

    pInventory = pAvatar.GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBag = pInventory.GetBagItem(i)
        if hBag == INVALID_SERIAL_ID:
            continue

        pBag = CNtlSobItem(GetNtlSobManager().GetSobObject(hBag))
        if pBag:
            for j in range(0, pBag.GetChildNum()):
                if pBag.GetChildSerial(j) == hHandle:
                    rbyPlace = Logic_ConvertBagIdxToContainerType(i)
                    rbyPos = j
                    return True

    return False

def Logic_ConvertClassToClassFlag(ucClass) -> "RwUInt32":
    return 0x01 << ucClass

def Logic_ConverWarehouseIdxToContainderType(byWarehouseIndex) -> "eCONTAINER_TYPE":
    match byWarehouseIndex:
        case 0:
            return CONTAINER_TYPE_BANK1
        case 1:
            return CONTAINER_TYPE_BANK2
        case 2:
            return CONTAINER_TYPE_BANK3
        case 3:
            return CONTAINER_TYPE_BANK4
        case _:
            NTL_ASSERT( None, "Invalid Warehouse Index" )
            return CONTAINER_TYPE_NONE

def Logic_ConverContainerTypeToWarehouseIdx(eContainerType) -> "RwUInt8":
    match eContainerType:
        case CONTAINER_TYPE_BANK1:
            return 0
        case CONTAINER_TYPE_BANK2:
            return 1
        case CONTAINER_TYPE_BANK3:
            return 2
        case CONTAINER_TYPE_BANK4:
            return 3
        case _:
            NTL_ASSERT( None, "Invalid ContainerType" )
            return INVALID_BYTE

def Logic_ConverGuildWarehouseIdxToContainderType(byGuildwarehouseIndex) -> "eCONTAINER_TYPE":
    match byGuildwarehouseIndex:
        case 0:
            return CONTAINER_TYPE_GUILD1
        case 1:
            return CONTAINER_TYPE_GUILD2
        case 2:
            return CONTAINER_TYPE_GUILD3
        case _:
            NTL_ASSERT( None, "Invalid guild warehouse Index" )
            return CONTAINER_TYPE_NONE

def Logic_ConverContainerTypeToGuildWarehouseIdx(eContainerType) -> "RwUInt8":
    match eContainerType:
        case CONTAINER_TYPE_GUILD1:
            return 0
        case CONTAINER_TYPE_GUILD2:
            return 1
        case CONTAINER_TYPE_GUILD3:
            return 2
        case _:
            NTL_ASSERT( None, "Invalid ContainerType" )
            return INVALID_BYTE

def Logic_CanAcceptOthersAsk() -> "RwBool":
    if GetDialogManager().IsOpenDialog(DIALOG_QUESTPROPOSAL) or GetDialogManager().IsOpenDialog(DIALOG_QUESTREWARD):
        return False

    if GetNtlWorldConcept().IsEnableAction(E_ACTION_CAN_COMMUNICATION) == False:
        return False

    return True

def Logic_IsStackMovable(hSrcSerial, hDestSerial, nSplitCount) -> "RwBool":
    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
    NTL_ASSERT( pSrcItem, "Logic_IsStackMove : SrcItem is null" )
    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
    if pSrcItemAttr.IsNeedToIdentify():
        return False

    if nSplitCount == 0:
        return False

    # 1. 목적슬롯이 비어있지 않다면
    if hDestSerial != INVALID_SERIAL_ID:
        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestSerial) )
        NTL_ASSERT( pDestItem, "Logic_IsStackMove : DestItem is null" )
        pDestItemAttr = CNtlSobItemAttr( pDestItem.GetSobAttr() )

        # 1-2. 미확인 아이템이 아니어야
        if pDestItemAttr.IsNeedToIdentify():
            return False

        # 2. 같은 종류의 아이콘이어야
        if pSrcItemAttr.GetItemTbl().tblidx != pDestItemAttr.GetItemTbl().tblidx:
            return False

        # 3. 목적지의 아이템스택이 최대값보다 작아야
        if pDestItemAttr.GetStackNum() >= pDestItemAttr.GetItemTbl().byMax_Stack:
            #
            if nSplitCount < pSrcItemAttr.GetStackNum():
                return True
            else:
                return False

        # 4. 근원지가 최대 아이템 갯수보다 적게 덜어야
        if nSplitCount >= pSrcItemAttr.GetItemTbl().byMax_Stack:
            return False
    else:
        # 1. 가진 만큼을 모두 들었다면 그냥 Move
        if pSrcItemAttr.GetStackNum() <= nSplitCount:
            return False

    return True

def Logic_IsStackMovable_to_GuildWarehouse(pGuildWarehouseItem, hSrcSerial, nSplitCount) -> "RwBool":
    pSrcItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
    NTL_ASSERT( pSrcItem, "Logic_IsStackMove : SrcItem is null" )
    pSrcItemAttr = CNtlSobItemAttr( pSrcItem.GetSobAttr() )
    if pSrcItemAttr.IsNeedToIdentify():
        return False

    if nSplitCount == 0:
        return False

    NTL_ASSERT(pGuildWarehouseItem, "Logic_IsStackMovable_to_GuildWarehouse, Invalid pointer")
    if pGuildWarehouseItem.hHandle != INVALID_SERIAL_ID:
        # 0. 목적슬롯이 미확인 아이템이 아니어야
        if pGuildWarehouseItem.bNeedToIdentify:
            return False

        # 1. 목적슬롯이 비어있지 않다면 같은 종류의 아이콘이어야
        if pSrcItemAttr.GetItemTbl().tblidx != pGuildWarehouseItem.pITEM_TBLDAT.tblidx:
            return False

        # 2. 목적지의 아이템스택이 최대값보다 작아야
        if pGuildWarehouseItem.byStackcount >= pGuildWarehouseItem.pITEM_TBLDAT.byMax_Stack:
            if nSplitCount < pSrcItemAttr.GetStackNum():
                return True
            else:
                return False

        # 3. 근원지가 최대 아이템 갯수보다 적게 덜어야
        if nSplitCount >= pSrcItemAttr.GetItemTbl().byMax_Stack:
            return False
    else:
        # 1. 가진 만큼을 모두 들었다면 그냥 Move
        if pSrcItemAttr.GetStackNum() <= nSplitCount:
            return False

    return True

def Logic_IsStackMovable_from_GuildWarehouse(pGuildWarehouseItem, hDestSerial, nSplitCount) -> "RwBool":
    if pGuildWarehouseItem.bNeedToIdentify:
        return False

    if nSplitCount == 0:
        return False

    # 1. 목적슬롯이 비어있지 않다면
    if hDestSerial != INVALID_SERIAL_ID:
        pDestItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hDestSerial) )
        NTL_ASSERT( pDestItem, "Logic_IsStackMovable_from_GuildWarehouse : DestItem is null" )
        pDestItemAttr = CNtlSobItemAttr( pDestItem.GetSobAttr() )

        # 1-2. 목적지 아이콘이 미확인 아이템이 아니어야
        if pDestItemAttr.IsNeedToIdentify():
            return False

        # 2. 같은 종류의 아이콘이어야
        if pGuildWarehouseItem.pITEM_TBLDAT.tblidx != pDestItemAttr.GetItemTbl().tblidx:
            return False

        # 3. 목적지의 아이템스택이 최대값보다 작아야
        if pDestItemAttr.GetStackNum() >= pDestItemAttr.GetItemTbl().byMax_Stack:
            #
            if nSplitCount < pGuildWarehouseItem.byStackcount:
                return True
            else:
                return False

        # 4. 근원지가 최대 아이템 갯수보다 적게 덜어야
        if nSplitCount >= pGuildWarehouseItem.pITEM_TBLDAT.byMax_Stack:
            return False
    else:
        # 1. 가진 만큼을 모두 들었다면 그냥 Move
        if pGuildWarehouseItem.byStackcount <= nSplitCount:
            return False

    return True

def Logic_IsStackMovable_from_GuildWarehouse(pGuildWarehouseSrcItem, pGuildWarehouseDestItem, nSplitCount) -> "RwBool":
    if pGuildWarehouseSrcItem.bNeedToIdentify:
        return False

    if pGuildWarehouseDestItem.bNeedToIdentify:
        return False

    if nSplitCount == 0:
        return False

    if pGuildWarehouseDestItem.hHandle != INVALID_SERIAL_ID:
        # 1. 목적슬롯이 비어있지 않다면 같은 종류의 아이콘이어야
        if pGuildWarehouseSrcItem.pITEM_TBLDAT.tblidx != pGuildWarehouseDestItem.pITEM_TBLDAT.tblidx:
            return False

        # 2. 목적지의 아이템스택이 최대값보다 작아야
        if pGuildWarehouseDestItem.byStackcount >= pGuildWarehouseDestItem.pITEM_TBLDAT.byMax_Stack:
            if nSplitCount < pGuildWarehouseDestItem.byStackcount:
                return True
            else:
                return False

        # 3. 근원지가 최대 아이템 갯수보다 적게 덜어야
        if nSplitCount >= pGuildWarehouseSrcItem.pITEM_TBLDAT.byMax_Stack:
            return False
    else:
        # 1. 가진 만큼을 모두 들었다면 그냥 Move
        if pGuildWarehouseSrcItem.byStackcount <= nSplitCount:
            return False

    return True

def Logic_ItemDeleteProc(pInfo, pPacketLock) -> "RwBool":
    NTL_FUNCTION( "Logic_ItemDeletePRoc" )

    if pInfo.hSerial == INVALID_SERIAL_ID:
        NTL_RETURN( False )

    if pInfo.ePlace == PLACE_QUESTBAG:
        NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendQuestItemDeleteReq(pInfo.nSlotIdx, pPacketLock ) )

    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( pInfo.hSerial ) )
    if not pItem:
        NTL_WARNING_MESSAGE( "Logic_ItemDeleteProc : Item Is Null ( " << pInfo.hSerial << " )" )
        NTL_RETURN( False )

    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
    if not pItemAttr:
        DBO_FAIL( "Not exist item attribute of sob item handle : " << pInfo.hSerial)
        NTL_RETURN( False )

    # dragonball scramble: a discarded battle dragonball is dropped back on the ground by the server
    uiItemTblidx = pItemAttr.GetTblIdx()
    bBattleDragonBall = (uiItemTblidx >= DBO_BATTLE_DRAGONBALL_FIRST_TBLIDX and uiItemTblidx <= DBO_BATTLE_DRAGONBALL_LAST_TBLIDX)

    if not bBattleDragonBall and Logic_IsCanDiscardItem(pItemAttr) == False:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, "DST_ITEM_CAN_NOT_DELETE")
        NTL_RETURN(False)

    if pItemAttr.GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_SEAL:
        CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, "DST_SEALING_NOT_EXTRACT")
        NTL_RETURN(False)

    if not pItemAttr.IsNeedToIdentify() and GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DOJO_SCRAMBLE):
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        pDojo = pAvatar.GetDojo()
        pSCRAMBLE_INFO = pDojo.GetScramble()

        pDOJO_TBLDAT = sDOJO_TBLDAT( API_GetTableContainer().GetDojoTable().FindData(pSCRAMBLE_INFO.uiScrambleDojoTableIndex) )
        if not pDOJO_TBLDAT:
            DBO_FAIL("Not exist dojo table of index : " << pSCRAMBLE_INFO.uiScrambleDojoTableIndex)
            NTL_RETURN(False)

        pITEM_TBLDAT = pItemAttr.GetItemTbl()
        if not pITEM_TBLDAT:
            DBO_FAIL( "Not exist item table of sob item handle : " << pInfo.hSerial)
            NTL_RETURN( False )

        # 도장 쟁탈전 중에는 인장 제어기를 없앨 수 없다
        if pDOJO_TBLDAT.controllerTblidx == pITEM_TBLDAT.tblidx:
            GetAlarmManager().AlarmMessage("DST_WORLD_CONCEPT_DOJO_SCRAMBLE")
            NTL_RETURN(False)

    eSrcPlace: "eCONTAINER_TYPE" = None

    if pInfo.ePlace == PLACE_BAG:
        eSrcPlace = Logic_ConvertBagIdxToContainerType( pInfo.nPlaceIdx )
    elif pInfo.ePlace == PLACE_EQUIP:
        eSrcPlace = CONTAINER_TYPE_EQUIP
        if not pItem.EmptyChild():
            if pItem.IsScouterItem():
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_SCOUTER_BODY_IS_NOT_EMPTY" )
            else:
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_ITEM_BAG_IS_NOT_EMPTY" )

            NTL_RETURN( False )
    elif pInfo.ePlace == PLACE_BAGSLOT:
        eSrcPlace = CONTAINER_TYPE_BAGSLOT
        if not pItem.EmptyChild():
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_ITEM_BAG_IS_NOT_EMPTY" )
            NTL_RETURN( False )
    elif pInfo.ePlace == PLACE_SCOUTER_SLOT:
        eSrcPlace = CONTAINER_TYPE_EQUIP
        if not pItem.EmptyChild():
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_SCOUTER_BODY_IS_NOT_EMPTY" )
            NTL_RETURN( False )
    elif pInfo.ePlace == PLACE_WAREHOUSE:
        eSrcPlace = Logic_ConverWarehouseIdxToContainderType(pInfo.nPlaceIdx )

        if not pItem.EmptyChild():
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_ITEM_BAG_IS_NOT_EMPTY" )
            NTL_RETURN( False )

        NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendBankDeleteItem( eSrcPlace, pItem.GetItemSlotIdx(), pPacketLock ) )
    else:
        NTL_RETURN( False )

    NTL_RETURN( GetDboGlobal().GetGamePacketGenerator().SendItemDeleteReq( eSrcPlace, pItem.GetItemSlotIdx(), pPacketLock ) )

def Logic_ItemDirectEquipProc(hSrcSerial, eSrcPlace, ucSrcSlotIdx) -> "RwBool":
    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hSrcSerial ) )
    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

    if pItem.IsBagItem():
        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

        for i in range(1, NTL_MAX_BAGSLOT_COUNT):
            if pInventory.GetBagItem( i ) == INVALID_SERIAL_ID:
                return Logic_ItemMoveProc( hSrcSerial, eSrcPlace, ucSrcSlotIdx, PLACE_BAGSLOT, INVALID_SERIAL_ID, i, 0 )

        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_MOVE_TO_BAGSLOT_FULLBAGSLOT" )
    else:
        if pItem.IsEquipItem():
            # 스카우터의 경우는 한가지 더 체크 peessi: 할 필요가 없어졌음. 내부로직에서 처리한다.
            #if( pItem->IsScouterItem() )
            #{
            #	// 스카우터를 장착하려고 할 때 이미 스카우터가 장착되어 있는 것이 비어있지 않다면
            #	CNtlInventory* pInventory = GetNtlSLGlobal()->GetSobAvatar()->GetInventory();
            #	RwUInt32 uiScouterSerial = pInventory->GetEquipItem(EQUIP_SLOT_TYPE_SCOUTER);

            #	if( INVALID_SERIAL_ID != uiScouterSerial )
            #	{
            #		CNtlSobItem* pScouterItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject( uiScouterSerial ) );
            #		if( pScouterItem->ExistChild() )
            #		{
            #			GetAlarmManager()->AlarmMessage(DST_SCOUTER_MUST_CLEAR_SCOUTER);
            #			return FALSE;
            #		}
            #	}
            #}

            # 일반 장착 아이템
            for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
                dwSlotFlag = Logic_ConvertEquipSlotIdxToFlag( i )

                if Logic_EquipSlotTypeFlagCheck(dwSlotFlag, pItemAttr.GetItemTbl().dwEquip_Slot_Type_Bit_Flag ):
                    if i == EQUIP_SLOT_TYPE_EARRING_1 or i == EQUIP_SLOT_TYPE_RING_1:
                        pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
                        if pInventory.GetEquipItem( i ) != INVALID_SERIAL_ID:
                            continue

                    return Logic_ItemMoveProc( hSrcSerial, eSrcPlace, ucSrcSlotIdx, PLACE_EQUIP, INVALID_SERIAL_ID, i, 0 )

            GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_MOVE_NOT_EQUIAL_EQUIPTYPE" )

    return False

def Logic_UseProc(hSrcSerial, param1=0xFF*/, param2=0xFFFFFFFF*/, param3=False*/) -> "RwBool":
    if INVALID_SERIAL_ID == hSrcSerial:
        return False

    pSobObject = GetNtlSobManager().GetSobObject( hSrcSerial )
    if not pSobObject:
        DBO_WARNING_MESSAGE("Not exist sob object of handle : " << hSrcSerial)
        return False

    slClass = pSobObject.GetClassID()
    if slClass == SLCLASS_SLOT_ITEM:
        pSobItem = CNtlSobItem(pSobObject)
        NTL_ASSERT(pSobItem, "Can not dynamic cast to sob item pointer")

        pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
        NTL_ASSERT(pSobItem, "Can not dynamic cast to sob item attr pointer")

        # mascot skill items are spent through the mascot windows, not used directly
        pItemTbl = pSobItemAttr ? pSobItemAttr.GetItemTbl() : None
        if pItemTbl and pItemTbl.byItem_Type == ITEM_TYPE_EVENT_MASCOT_CHANGE_SKILL:
            pReMake = CMascotSkillReMake(GetDialogManager().GetDialog(DIALOG_MASCOT_SKILL_REMAKE))
            if pReMake:
                pReMake.OpenWithItem(hSrcSerial)

            return True

        if Logic_IsMascotSkillGradeUpItem(pItemTbl):
            pMascotGui = CMascotGui(GetDialogManager().GetDialog(DIALOG_MASCOT))
            RwUInt8 byPlace, byPos
            if pMascotGui and Logic_GetItemContainerPosFromHandle(hSrcSerial, byPlace, byPos):
                pMascotGui.StartSkillGradeUp(byPlace, byPos)

            return True

        # if (sub_4D0B60(v21))
        # {
        # v30 = *(_DWORD *)(*(_DWORD *)(sub_46BA10() + 456) + 16);
        # if (*(_BYTE *)(*(_DWORD *)(v22 + 68) + 365))
        # {
        # v60 = a4;
        # v61 = 2;
        # v31 = sub_47A030(v12);
        # v32 = v12[42];
        # v62 = v31;
        # v63 = v32;
        # result = sub_E639E0(0, 2, v32, v31);
        # sub_6209D0(*(_DWORD *)(*(_DWORD *)(v22 + 68) + 12));
        # if (*(_DWORD *)(v33 + 28) < 8u)
        # v34 = v33 + 8;
        # else
        # v34 = *(_DWORD *)(v33 + 8);
        # GetAlarmManager()->FormattedAlarmMessage(0, "DST_COMMERCIAL_MB_USE_TERM_LIMETED_ITEM_MSG", 0, (int)&v60, 0, 0, v34);
        # }
        # else
        # {
        # result = 0.0;
        # AlarmMessage("DST_COMMERCIAL_CANT_EXTEND_TERM_LIMETED_ITEM", 0, 0, 0.0, 0, 0);
        # }
        # return result;
        # }

        # result = sub_49BC60(a4);
        # if (v35)
        # {
        # (_DWORD *)(sub_DF28E0() + 904) = 1;
        # v36 = a5;
        # v37 = (int *)(sub_DF28E0() + 908);
        # v37 = a4;
        # v37[1] = a5;
        # v38 = *(_DWORD *)(v9 + 80);
        # if (!v38)
        # return result;
        # v9 = *(_DWORD *)(v38 + 68);
        # if (!v9)
        # return result;
        # if (*(_BYTE *)(v9 + 344) != 1 && *(_BYTE *)(v9 + 344) != 7)
        # {
        # v39 = *(_DWORD *)(*(_DWORD *)(sub_46BA10() + 456) + 16);
        # sub_6209D0(*(_DWORD *)(v9 + 12));
        # if (*(_DWORD *)(v40 + 28) < 8u)
        # v41 = v40 + 8;
        # else
        # v41 = *(_DWORD *)(v40 + 8);
        # GetAlarmManager()->FormattedAlarmMessage(0, "DST_REVERTED_MB_CONFIRM_ACTIVATE", 0, 0, 0, 0, v41);
        # return result;
        # }
        # }
        # else
        # {
        # v36 = a5;
        # }
        # a1 = *(_DWORD *)(v22 + 68);
        # if (a1)
        # {
        # v42 = *(_BYTE *)(a1 + 182);
        # if (v42 == 57 || v42 == 92)
        # {
        # dword_1540C68 = a4;
        # dword_1540D68 = v36;
        # GetAlarmManager()->FormattedAlarmMessage(0, "DST_REGISTER_MASCOT_MB_CONFIRM", 0, (int)&dword_1540C68, 0, 0, v59);
        # return result;
        # }
        # }
        # sub_49CE10(a1, 291);
        # if (v43)
        # {
        # v61 = v36;
        # v60 = a4;
        # sub_464EC0(a1);
        # GetAlarmManager()->FormattedAlarmMessage(0, "DST_SYS_EFFECT_CONFIRM_USE_BOOSTER_MSG", 0, (int)&v60, 0, 0, v44);
        # return result;
        # }
    elif slClass == SLCLASS_SKILL:
        pass  # TODO(snake): port the rest of this
    elif slClass == SLCLASS_HTBSKILL:
        pass  # TODO(snake): port the rest of this
    elif slClass == SLCLASS_ACTIONSKILL:
        pass  # TODO(snake): port the rest of this
    else:
        DBO_WARNING_MESSAGE("Unknown class: " << slClass)
        return False

    return Logic_UseProcSub(hSrcSerial, param1, param2, param3)

def Logic_UseProcSub(hSrcSerial, param1, param2, param3) -> "RwBool":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_CAN_COMMUNICATION):
        return False

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    NTL_ASSERT(pAvatar, "Not exist avatar instance")

    hTarget = param2
    if hTarget == INVALID_SERIAL_ID:
        hTarget = Logic_GetAvatarTargetHandle()

    pSobObject = GetNtlSobManager().GetSobObject(hSrcSerial)
    if not pSobObject:
        DBO_WARNING_MESSAGE("Not exist sob object of handle : " << hSrcSerial)
        return False

    if Logic_IsVehicleDriver(pAvatar):
        # TO DO
        #GetAlarmManager()->AlarmMessage("DST_VEHICLE_ASK_GET_OFF");

        GetAlarmManager().AlarmMessage("GAME_COMMON_CANT_DO_THAT_IN_RIDEON_STATE", True)
        return False

    pIcon = CNtlSobIcon(pSobObject.GetIcon())

    if pIcon.IsUsePossible():
        nUseProcSubForSpecialTypeItem = Logic_UseProcSubForSpecialTypeItem(pSobObject, hTarget, pIcon)
        #	DBO_WARNING_MESSAGE("nUseProcSubForSpecialTypeItem: " << nUseProcSubForSpecialTypeItem);
        if nUseProcSubForSpecialTypeItem == 1:
            pIcon.Use(hTarget, param1, INVALID_SERIAL_ID, param3)
        elif nUseProcSubForSpecialTypeItem == 2:
            return True
    else:
        GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(pIcon.GetErrorMsg(), ""), True)

    return False

def Logic_UseProcSubForSpecialTypeItem(pSob, hTarget, pIcon) -> "int":
    if pSob.GetClassID() != SLCLASS_SLOT_ITEM:
        return 1

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pItemAttr = CNtlSobItemAttr(pSob.GetSobAttr())
    if pItemAttr == None:
        return 1

    pItemTbldat = pItemAttr.GetItemTbl()
    if not pItemTbldat:
        return 1

    RwUInt8 byPlace, byPos
    if Logic_GetItemContainerPosFromHandle(pSob.GetSerialID(), byPlace, byPos) == False:
        return 0

    if Logic_GetItemSystemEffectValue(pItemTbldat, ACTIVE_LEARN_SKILL):
        GetDboGlobal().GetGamePacketGenerator().SendSkillLearnByItemReq(byPlace, byPos)
        return 2
    #DBO_WARNING_MESSAGE("pItemTbldat->byItem_Type: " << (int)pItemTbldat->byItem_Type);
    match pItemTbldat.byItem_Type:
        case ITEM_TYPE_CAPSULE:  # vehicle
            if pAvatar.IsAirMode():
                GetAlarmManager().AlarmMessage("GAME_ITEM_CANT_USE_NOW", True)
                return 0

            return 1
        break
        case ITEM_TYPE_QUICK_TELEPORT:
            pass  # TODO(snake): port the rest of this

        break
        case ITEM_TYPE_CRESCENT_POPO:
            pass  # TODO(snake): port the rest of this

        break
        case ITEM_TYPE_PARTY_POPO:
            pass  # TODO(snake): port the rest of this

        break
        case ITEM_TYPE_SKILL_POINT_RESET:
            pass  # TODO(snake): port the rest of this

        break
        case ITEM_TYPE_CHARACTER_NAME_CHANGE:
            # v32 = GetNtlSLGlobal();
            # if (!sub_45EC30((_DWORD *)(v32 + 64780), 0xFu))
            # return 0;

            msgExData: "sMsgBoxData" = None
            msgExData.sItemInfo.nPlaceIdx = byPlace
            msgExData.sItemInfo.nSlotIdx = byPos

            GetAlarmManager().AlarmMessage("DST_RENAME_MB_CHARAC_RENAME", False, msgExData)
        break
        case ITEM_TYPE_GUILD_NAME_CHANGE:
            # v34 = GetNtlSLGlobal();
            # if (!sub_45EC30((_DWORD *)(v34 + 64780), 0xEu))
            # return 0;

            if Logic_I_am_GuildLeader() == False:
                GetAlarmManager().AlarmMessage("DST_GUILD_IS_ONLY_MASTER")
                return 0

            msgExData: "sMsgBoxData" = None
            msgExData.sItemInfo.nPlaceIdx = byPlace
            msgExData.sItemInfo.nSlotIdx = byPos

            GetAlarmManager().AlarmMessage("DST_GUILD_CHANGE_GUILD_NAME", False, msgExData)
        break
        case ITEM_TYPE_SKILL_POINT_RESET_PLUS:
            # v28 = GetNtlSLGlobal();
            # if (!sub_45EC30((_DWORD *)(v28 + 64780), 9u))
            # return 0;

            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()
            if not pItemTextTable:
                return 0

            pAvatarAttr = CNtlSobAvatarAttr(pAvatar.GetSobAttr())

            msgExData: "sMsgBoxData" = None
            msgExData.sItemInfo.nPlaceIdx = byPlace
            msgExData.sItemInfo.nSlotIdx = byPos

            GetAlarmManager().FormattedAlarmMessage("DST_COMMERCIAL_SKILL_POINT_RESET_PLUS_MSG", False, msgExData, pItemTextTable.GetText(pItemAttr.GetItemTbl().Name).c_str(), pAvatarAttr.GetLevel() - 1 - pAvatarAttr.m_uiSp)
        break
        case ITEM_TYPE_SKILL_ONE_POINT_RESET:
            pass  # TODO(snake): port the rest of this

        break
        case ITEM_TYPE_TMQ_LIMIT_COUNT_PLUS:
            GetAlarmManager().AlarmMessage("GAME_ITEM_CANT_USE_NOW", True)
            return 0
        break

        case _:
            return 1

    return 2

#
# \brief Rp Bonus Skill 사용
# \param hSrcSerial
# \retrun Up 에서 사용처리 여부 (TRUE : Up을 무시, FALSE : Up을 처리)
def Logic_UseProcRpBonusSkill(hSrcSerial) -> "RwBool":
    hTarget = Logic_GetAvatarTargetHandle()

    pSobObject = GetNtlSobManager().GetSobObject( hSrcSerial )
    uiClassID = pSobObject.GetClassID()
    pSkillIcon = CNtlSobSkillIcon( pSobObject.GetIcon() )
    pSkillAttr = pSobObject.GetSobAttr()

    # You can put TRUE only if uiClassID is Skill.
    if uiClassID == SLCLASS_SKILL:
        # If you are dead, you will not be able to use Rp Bonus Skill.
        if GetNtlSLGlobal().GetSobAvatar().IsDie():
            return True

        # If it is in automatic mode, it will send already selected value.
        # If you are in manual mode, send an event that pops up the UI you choose.
        if pSkillAttr.m_bRPBonusAutoMode:
            if pSkillAttr.m_byRPBonusType != DBO_RP_BONUS_TYPE_INVALID:
                if pSkillIcon.Use( hTarget, pSkillAttr.m_byRPBonusType ):
                    CDboEventGenerator.RpBonusAuto( pSkillAttr.m_byRPBonusType )
            else:
                return False
        else:
            CDboEventGenerator.RpBonusSelect( void(pSkillIcon) )

        return True

    return False


def Logic_ItemBagClearProc(hSrcSerial, ucSrcSlotIdx) -> "RwBool":
    return True

def Logic_IsBagClearable(hSrcSerial, ucSrcSlotIdx) -> "RwBool":
    return True

def Logic_ItemGetGUI_EXTEND_MODEByCommonPointType(byCommonPointType) -> "RwInt32":
    # item의 모드 분류 Common_Point_Type
    eMode = CCommercialExtendGui.ZENNY_EXTEND
    match byCommonPointType:
        case 1:  #/ Netpy
            eMode = CCommercialExtendGui.NETPY_EXTEND
        break
        case 2:  #/ Cash
            eMode = CCommercialExtendGui.CASH_EXTEND
        break
        #default:/// Zenny
        #	break;

    return eMode

def Logic_ItemDropConfirmProc() -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_CPASULE_KIT_WND_TRASH ):
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_DISCARD_NOT_STATE" )
        return

    if not GetIconMoveManager().IsActive():
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_DISCARD_NOT_PICKUP" )
        return

    if GetIconMoveManager().GetSrcPlace() == PLACE_GUILD_WAREHOUSE:
        GetAlarmManager().AlarmMessage( "DST_GUILD_WAREHOUSE_CAN_NOT_DISCARD" )
        return

    if GetIconMoveManager().GetSrcPlace() != PLACE_BAG and GetIconMoveManager().GetSrcPlace() != PLACE_EQUIP and GetIconMoveManager().GetSrcPlace() != PLACE_QUESTBAG and GetIconMoveManager().GetSrcPlace() != PLACE_BAGSLOT and GetIconMoveManager().GetSrcPlace() != PLACE_WAREHOUSE and GetIconMoveManager().GetSrcPlace() != PLACE_SCOUTER_SLOT:
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_MOVE_THERE" )
        return


    pPickedObj = GetNtlSobManager().GetSobObject( GetIconMoveManager().GetSrcSerial() )
    NTL_ASSERT( pPickedObj, "Logic_ItemDropConfirmProc : Invalid PickupIcon Serial" )
    if not pPickedObj:
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_DISCARD_NOT_PICKUP" )
        return

    if pPickedObj.GetClassID() == SLCLASS_SLOT_ITEM or pPickedObj.GetClassID() == SLCLASS_SLOT_QUESTITEM:
        nPlaceSlotIndex = -1

        if GetIconMoveManager().GetSrcPlace() == PLACE_BAG or GetIconMoveManager().GetSrcPlace() == PLACE_WAREHOUSE:
            pPickedItemObj = CNtlSobItem( pPickedObj )
            nPlaceSlotIndex = pPickedItemObj.GetParentItemSlotIdx()

        data: "sMsgBoxData" = None
        data.sItemInfo.hSerial = GetIconMoveManager().GetSrcSerial()
        data.sItemInfo.ePlace = GetIconMoveManager().GetSrcPlace()
        data.sItemInfo.nPlaceIdx = nPlaceSlotIndex
        data.sItemInfo.nSlotIdx = GetIconMoveManager().GetSrcSlotIdx()

        CDboEventGenerator.EnableItemIcon( False, data.sItemInfo.ePlace, data.sItemInfo.nSlotIdx, data.sItemInfo.nPlaceIdx )

        if pPickedObj.GetClassID() == SLCLASS_SLOT_ITEM:
            pItemAttr = CNtlSobItemAttr( pPickedObj.GetSobAttr() )
            pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

            if pItemAttr.IsNeedToIdentify():

                GetAlarmManager().FormattedAlarmMessage( "DST_ITEM_CONFIRM_DROP", False, data, GetDisplayStringManager().GetString( "DST_MAILSYSTEM_NOT_IDENTIFICATION_ITEM" ) )
            else:
                if pItemAttr.IsExpired() and pItemAttr.GetItemTbl().bIsCanRenewal:
                    GetAlarmManager().FormattedAlarmMessage( "DST_COMMERCIAL_MB_DELETE_TERM_LIMETED_ITEM_MSG", False, data, pItemTextTable.GetText( pItemAttr.GetItemTbl().Name ).c_str() )
                else:
                    if pItemAttr.GetItemTbl().byMax_Stack > 1:
                        GetAlarmManager().FormattedAlarmMessage( "DST_STACKITEM_CONFIRM_DROP", False, data, pItemTextTable.GetText( pItemAttr.GetItemTbl().Name ).c_str(), pItemAttr.GetStackNum() )
                    else:
                        GetAlarmManager().FormattedAlarmMessage( "DST_ITEM_CONFIRM_DROP", False, data, pItemTextTable.GetText( pItemAttr.GetItemTbl().Name ).c_str() )
        else:
            pQuestItemAttr = CNtlSobQuestItemAttr( pPickedObj.GetSobAttr() )
            pQuestItemTextTable = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

            GetAlarmManager().FormattedAlarmMessage( "DST_STACKITEM_CONFIRM_DROP", False, data, pQuestItemTextTable.GetText( pQuestItemAttr.GetQuestItemTbl().ItemName ).c_str(), pQuestItemAttr.GetStackNum() )

        GetIconMoveManager().IconMoveEnd()
    else:
        GetAlarmManager().AlarmMessage( "DST_ITEM_CAN_NOT_DISCARD_NOT_PICKUP" )
        return

def Logic_FindEmptyItemSlot(pBagIndex, pSlotIndex) -> "RwBool":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if pInventory.GetBagItem( i ) == INVALID_SERIAL_ID:
            continue

        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem( i ) ) )

        pSrcItemAttr = CNtlSobItemAttr(pBag.GetSobAttr())
        if not pSrcItemAttr:
            continue

        if pSrcItemAttr.IsExpired():  # check if bag is expired.
            continue

        for j in range(0, pBag.GetChildNum()):
            if pBag.GetChildSerial( j ) == INVALID_SERIAL_ID:
                *pBagIndex = i
                *pSlotIndex = j
                return True

    return False

def Logic_FindEmptyItemSlot() -> "RwBool":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        if pInventory.GetBagItem( i ) == INVALID_SERIAL_ID:
            continue

        pBag = CNtlSobItem( GetNtlSobManager().GetSobObject( pInventory.GetBagItem( i ) ) )

        for j in range(0, pBag.GetChildNum()):
            if pBag.GetChildSerial( j ) == INVALID_SERIAL_ID:
                return True

    return False

def Logic_WorldItemLooting(pWorldItem) -> "RwBool":
    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_LOOTING ):
        return False

    if pWorldItem:
        pAttr = CNtlSobWorldItemAttr( pWorldItem.GetSobAttr() )

        if pAttr.IsItem():
            GetDboGlobal().GetGamePacketGenerator().SendPickUpWorldItemReq( pWorldItem.GetSerialID() )
        else:
            GetDboGlobal().GetGamePacketGenerator().SendPickUpWorldZennyReq( pWorldItem.GetSerialID() )

        return True

    return False

def Logic_WhichBagHasItem(hItemSerial) -> "RwInt32":
    pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hItemSerial ) )
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    return Logic_ConvertBagIdxToContainerType( pInventory.FindBagSlot( pItem.GetParentItemSerial() ) )

def Logic_FindInventoryItemByTableId(tblidx) -> "CNtlSobItem":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBagSerial = pInventory.GetBagItem( i )

        if hBagSerial != INVALID_SERIAL_ID:
            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagSerial ) )
            pBagItemAttr = CNtlSobItemAttr( pBagItem.GetSobAttr() )
            if tblidx == pBagItemAttr.GetTblIdx():
                return pBagItem

            for j in range(0, pBagItem.GetChildNum()):
                pItem = pBagItem.GetChildItem( j )

                if pItem:
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                    if tblidx == pItemAttr.GetTblIdx():
                        return pItem

    return None

def Logic_FindInventoryItemCountByTableId(tblidx) -> "RwUInt32":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    nCount = 0

    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBagSerial = pInventory.GetBagItem( i )

        if hBagSerial != INVALID_SERIAL_ID:
            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagSerial ) )
            pBagItemAttr = CNtlSobItemAttr( pBagItem.GetSobAttr() )
            if tblidx == pBagItemAttr.GetTblIdx():
                nCount += pBagItemAttr.GetStackNum()

            for j in range(0, pBagItem.GetChildNum()):
                pItem = pBagItem.GetChildItem( j )

                if pItem:
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                    if tblidx == pItemAttr.GetTblIdx():
                        nCount += pItemAttr.GetStackNum()

    return nCount

def Logic_FindEquipItemByTableId(tblidx) -> "CNtlSobItem":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        hEquipItemSerial = pInventory.GetEquipItem( i )

        if hEquipItemSerial != INVALID_SERIAL_ID:
            pEquipItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hEquipItemSerial ) )
            pEquipItemAttr = CNtlSobItemAttr( pEquipItem.GetSobAttr() )
            if tblidx == pEquipItemAttr.GetTblIdx():
                return pEquipItem

            if i == EQUIP_SLOT_TYPE_SCOUTER:
                for j in range(0, pEquipItem.GetChildNum()):
                    pItem = pEquipItem.GetChildItem( j )

                    if pItem:
                        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )

                        if tblidx == pItemAttr.GetTblIdx():
                            return pItem

    return None

def Logic_FindInventoryItemMinDurByDurationGroup(uiDurationGroup) -> "CNtlSobItem":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    pRetNtlSobItem = None
    uiRemaintime = 0xFFFFFFFF

    #/ Bag 검색
    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBagSerial = pInventory.GetBagItem( i )

        if hBagSerial != INVALID_SERIAL_ID:
            pBagItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hBagSerial ) )

            pBagItemAttr = CNtlSobItemAttr( pBagItem.GetSobAttr() )
            pITEM_TBLDAT = pBagItemAttr.GetItemTbl()

            if uiDurationGroup == pITEM_TBLDAT.dwDurationGroup and uiRemaintime > pBagItemAttr.GetRemainTime():
                pRetNtlSobItem = pBagItem
                uiRemaintime = pBagItemAttr.GetRemainTime()

            for j in range(0, pBagItem.GetChildNum()):
                pItem = pBagItem.GetChildItem( j )

                if pItem:
                    pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                    if not pItemAttr:
                        continue

                    pITEM_TBLDAT = pItemAttr.GetItemTbl()
                    if not pITEM_TBLDAT:
                        continue

                    if uiDurationGroup == pITEM_TBLDAT.dwDurationGroup and uiRemaintime > pItemAttr.GetRemainTime():
                        pRetNtlSobItem = pItem
                        uiRemaintime = pItemAttr.GetRemainTime()

    #/ Eqip 검색 (scouter 포함)
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        hEquipItemSerial = pInventory.GetEquipItem( i )

        if hEquipItemSerial != INVALID_SERIAL_ID:
            pEquipItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hEquipItemSerial ) )
            pEquipItemAttr = CNtlSobItemAttr( pEquipItem.GetSobAttr() )
            pITEM_TBLDAT = pEquipItemAttr.GetItemTbl()

            if uiDurationGroup == pITEM_TBLDAT.dwDurationGroup and uiRemaintime > pEquipItemAttr.GetRemainTime():
                pRetNtlSobItem = pEquipItem
                uiRemaintime = pEquipItemAttr.GetRemainTime()

            if i == EQUIP_SLOT_TYPE_SCOUTER:
                for j in range(0, pEquipItem.GetChildNum()):
                    pItem = pEquipItem.GetChildItem( j )

                    if pItem:
                        pItemAttr = CNtlSobItemAttr( pItem.GetSobAttr() )
                        pITEM_TBLDAT = pEquipItemAttr.GetItemTbl()

                        if uiDurationGroup == pITEM_TBLDAT.dwDurationGroup and uiRemaintime > pItemAttr.GetRemainTime():
                            pRetNtlSobItem = pItem
                            uiRemaintime = pItemAttr.GetRemainTime()

    return pRetNtlSobItem

def Logic_FindInventoryItemByItemType(eType, byPlace, byPos) -> "RwBool":
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()

    #/ Bag 검색
    for i in range(0, NTL_MAX_BAGSLOT_COUNT):
        hBagSerial = pInventory.GetBagItem(i)

        if hBagSerial != INVALID_SERIAL_ID:
            pBagItem = CNtlSobItem(GetNtlSobManager().GetSobObject(hBagSerial))

            for j in range(0, pBagItem.GetChildNum()):
                pItem = pBagItem.GetChildItem(j)

                if pItem:
                    pItemAttr = CNtlSobItemAttr(pItem.GetSobAttr())
                    if pItemAttr.IsNeedToIdentify():
                        continue

                    pITEM_TBLDAT = pItemAttr.GetItemTbl()
                    if pITEM_TBLDAT.byItem_Type == eType:
                        *byPlace = i
                        *byPos = j

                        return True

    return False

def Logic_CaculDayHourMinSecond(uiInSecond, pOut) -> "VOID":
    pOut.uiSec = uiInSecond
    pOut.uiMin = uiInSecond / 60  #/ s -> m
    pOut.uiSec -= pOut.uiMin * 60
    pOut.uiHour = pOut.uiMin / 60  #/ m -> h					/// m -> h
    pOut.uiMin -= pOut.uiHour * 60
    pOut.uiDay = pOut.uiHour / 24  #/ h -> d
    pOut.uiHour -= pOut.uiDay * 24

def Logic_IsMailRemainTimeOverDay(tmTime) -> "RwBool":
    awcBuffer = L""

    serverTime = GetNtlSLGlobal().GetServerTime()

    tmServerTime: "tm" = None

    errid = _localtime64_s( tmServerTime, (__time64_t*)&serverTime )
    if 0 != errid:
        DBO_FAIL( "Logic_IsMailRemainTimeOverDay - "<< serverTime )
        return False

    remainTime = tmTime - serverTime
    if remainTime <= 0:
        swprintf_s( awcBuffer, 256, GetDisplayStringManager().GetString( "DST_BUDOKAI_TIME_MINUTE" ), 0. )
        return False

    tmRemainTime: "tm" = None

    errid = _localtime64_s( tmRemainTime, (__time64_t*)&remainTime )
    if 0 != errid:
        DBO_FAIL( "Logic_IsMailRemainTimeOverDay - "<< remainTime )
        return False

    if tmRemainTime.tm_yday > 0:
        return True

    return False

def Logic_EnableIcon(bEnable, byPlace, uiSlotIdx) -> "VOID":
    if byPlace >= CONTAINER_TYPE_BAG_FIRST and byPlace <= CONTAINER_TYPE_BAG_LAST:
        CDboEventGenerator.EnableItemIcon( bEnable, PLACE_BAG, uiSlotIdx, byPlace - CONTAINER_TYPE_BAG1 )
    elif byPlace == CONTAINER_TYPE_EQUIP:
        CDboEventGenerator.EnableItemIcon( bEnable, PLACE_EQUIP, uiSlotIdx )
    elif byPlace == CONTAINER_TYPE_BAGSLOT:
        CDboEventGenerator.EnableItemIcon( bEnable, PLACE_BAGSLOT, uiSlotIdx )
    elif byPlace >= CONTAINER_TYPE_BANK1 and byPlace <= CONTAINER_TYPE_BANK4:
        CDboEventGenerator.EnableItemIcon( bEnable, PLACE_WAREHOUSE, uiSlotIdx, byPlace - CONTAINER_TYPE_BANK1 )

    # QuestIcon은 다른 패킷에서 이벤트 호출.

def Logic_EnableBagItemIcon(hItem, bEnable) -> "VOID":
    RwUInt8 byPlace, byPos
    if Logic_GetItemContainerPosFromHandle( hItem, byPlace, byPos ):
        Logic_EnableIcon( bEnable, byPlace, byPos )

def Logic_IsUpdateType(iType, pData) -> "RwBool":
    # NtlSLEvent.h파일안의 EEventAvatarInfoUpdateType형의 타입만 검사

    pPacket = SNtlEventSobInfoUpdate( pData )

    if pPacket.uiUpdateType & iType:
        return True

    return False

def Logic_CreateTexture(pFilename, eTexType=TEXTYPE_ICON*/, pcPathName=None */) -> "gui.CTexture":
    buf: "str" = None

    match eTexType:
        case TEXTYPE_ICON:
            buf += "icon\\"
            break
        case TEXTYPE_ILLUST:
            buf += "illust\\"
            break
        case TEXTYPE_MAP:
            buf += pcPathName
            break
        case TEXTYPE_LANDMARK:
            buf += "landmark\\"
            break
        case TEXTTYPE_WARFOG:
            buf += "warfog\\"
            break
        case TEXTTYPE_EMBLEM:
            buf += "emblem\\"
            break
        case TEXTTYPE_DWCCARD:
            buf += "DWC_card\\"
            break

    buf += pFilename
    pImage = None
    pImage = g_TextureMgr.CreateTexture( buf.c_str() )

    if not pImage:
        if eTexType == TEXTYPE_ICON:
            pImage = g_TextureMgr.CreateTexture( "icon\\DEF_NTL_ICO.png" )

    return pImage

def Logic_DeleteTexture(pTexture) -> "VOID":
    if pTexture:
        g_TextureMgr.DeleteTexture( pTexture )

def Logic_GetSmallIconName(pcIconName) -> "str":
    if not pcIconName:
        return None

    acBuffer = ""
    sprintf_s(acBuffer, 128, "%s", pcIconName)

    pChangeString = strstr(acBuffer, ".")
    strncpy(pChangeString, "_S.PNG", 6)

    return acBuffer

#
# \brief PC의 Class Icon Surface 얻기
# 외곽선이 있는 아이콘은 가로/세로 25px 의 크기이며, 외곽선이 없는 아이콘은
# 가로/세로 19px의 크기이다.
# \param byClass		NtlCharacter.h 에 선언되어 있는 PC 클래스 상수
# \param bOutLine		외곽선의 유/무 ( 디폴트 : TRUE )
# \return 찾아낸 서페이스
def Logic_GetPCClassIconSurface(byClass, TRUE) -> "gui.CSurface":
    surface: "gui.CSurface" = None

    strSrfName: "str" = None

    match byClass:
        case PC_CLASS_HUMAN_FIGHTER:  #(무도가)
            strSrfName = "srfHuman_Fighter"
            break
        case PC_CLASS_HUMAN_MYSTIC:  #(기공사)
            strSrfName = "srfHuman_Mystic"
            break
        case PC_CLASS_HUMAN_ENGINEER:  #(엔지니어)
            strSrfName = "srfHuman_Engineer"
            break
        case PC_CLASS_NAMEK_FIGHTER:  #(전사)
            strSrfName = "srfNamek_Fighter"
            break
        case PC_CLASS_NAMEK_MYSTIC:  #(용족)
            strSrfName = "srfNamek_Mystic"
            break
        case PC_CLASS_MIGHTY_MAJIN:  #(대마인)
            strSrfName = "srfMighty_Majin"
            break
        case PC_CLASS_WONDER_MAJIN:  #(의마인)
            strSrfName = "srfWonder_Majin"
            break
        case PC_CLASS_STREET_FIGHTER:  #(격투가)
            strSrfName = "srfStreet_Fighter"
            break
        case PC_CLASS_SWORD_MASTER:  #(검술가)
            strSrfName = "srfSword_Master"
            break
        case PC_CLASS_CRANE_ROSHI:  #(학선사)
            strSrfName = "srfCrane_Roshi"
            break
        case PC_CLASS_TURTLE_ROSHI:  #(거북선사)
            strSrfName = "srfTurtle_Roshi"
            break
        case PC_CLASS_GUN_MANIA:  #(건매니아)
            strSrfName = "srfGun_Mania"
            break
        case PC_CLASS_MECH_MANIA:  #(메카매니아)
            strSrfName = "srfMech_Mania"
            break
        case PC_CLASS_DARK_WARRIOR:  #(마계전사)
            strSrfName = "srfDark_Warrior"
            break
        case PC_CLASS_SHADOW_KNIGHT:  #(마도전사)
            strSrfName = "srfShadow_Knight"
            break
        case PC_CLASS_DENDEN_HEALER:  #(덴덴도사)
            strSrfName = "srfDenden_Healer"
            break
        case PC_CLASS_POCO_SUMMONER:  #(포코도사)
            strSrfName = "srfPoco_Summoner"
            break
        case PC_CLASS_GRAND_MA:  #(그랜마)
            strSrfName = "srfGrand_Ma"
            break
        case PC_CLASS_ULTI_MA:  #(얼티마)
            strSrfName = "srfUlti_Ma"
            break
        case PC_CLASS_PLAS_MA:  #(플라즈마)
            strSrfName = "srfPlas_Ma"
            break
        case PC_CLASS_KAR_MA:  #(카르마)
            strSrfName = "srfKar_Ma"
            break
        case _:
            NTL_ASSERT( False, "Not exist class" )

    # OutLine 이 있는 아이콘이라면 _Out이라는 단어를 붙여준다.
    if bOutLine:
        strSrfName += "_Out"

    # 서페이스를 가져와서 리턴
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", strSrfName )

    return surface

#
# \brief NPC의 Class Icon Surface 얻기
# 외곽선이 있는 아이콘은 가로/세로 25px 의 크기이며, 외곽선이 없는 아이콘은
# 가로/세로 14px의 크기이다.
# \param byClass		NtlCharacter.h 에 선언되어 있는 NPC 클래스 상수
# \param bOutLine		외곽선의 유/무 ( 디폴트 : TRUE )
# \return 찾아낸 서페이스
def Logic_GetNPCClassIconSurface(byClass, TRUE) -> "gui.CSurface":
    surface: "gui.CSurface" = None

    strSrfName: "str" = None

    match byClass:
        case NPC_JOB_WEAPON_MERCHANT:
            case NPC_JOB_SPECIAL_WEAPON_MERCHANT:
                strSrfName = "srfWeapon_Merchant"
                break
        case NPC_JOB_ARMOR_MERCHANT:
            case NPC_JOB_SPECIAL_ARMOR_MERCHANT:  # 의복상인
                strSrfName = "srfArmor_Merchant"
                break

        case NPC_JOB_GOODS_MERCHANT:
            case NPC_JOB_SPECIAL_GOODS_MERCHANT:
                case NPC_JOB_ALIEN_ENGINEER:  # 잡화상인
                    strSrfName = "srfGoods_Merchant"
                    break


        case NPC_JOB_SCOUTER_MERCHANT:
            case NPC_JOB_SPECIAL_SCOUTER_MERCHANT:
                case NPC_JOB_SCOUTER_MERCHANT2:
                    case NPC_JOB_SPECIAL_SCOUTER_MERCHANT2:  # 스카우터상인
                        strSrfName = "srfScouter_Merchant"
                        break

        case NPC_JOB_GUARD:  # 경비
            strSrfName = "srfGuard"
            break

        case NPC_JOB_SKILL_TRAINER_HFI:  # 무도가 교관
            case NPC_JOB_SKILL_TRAINER_HMY:  # 기공사 교관
                case NPC_JOB_SKILL_TRAINER_HEN:  # 엔지니어 교관
                    case NPC_JOB_SKILL_TRAINER_NFI:  # 전사 교관
                        case NPC_JOB_SKILL_TRAINER_NMY:  # 용족 교관
                            case NPC_JOB_SKILL_TRAINER_MMI:  # 대마인 교관
                                case NPC_JOB_SKILL_TRAINER_MWO:
                                    case NPC_JOB_GRAND_SKILL_TRAINER_HFI:  # 무도가 그랜드 스킬마스터
                                        case NPC_JOB_GRAND_SKILL_TRAINER_HMY:  # 기공사 그랜드 스킬마스터
                                            case NPC_JOB_GRAND_SKILL_TRAINER_HEN:  # 엔지니어 그랜드 스킬마스터
                                                case NPC_JOB_GRAND_SKILL_TRAINER_NFI:  # 전사 그랜드 스킬마스터
                                                    case NPC_JOB_GRAND_SKILL_TRAINER_NMY:  # 용족 그랜드 스킬마스터
                                                        case NPC_JOB_GRAND_SKILL_TRAINER_MMI:  # 대마인 그랜드 스킬마스터
                                                            case NPC_JOB_GRAND_SKILL_TRAINER_MWO:  # 의마인 교관
                                                                strSrfName = "srfSkill_Trainer"
                                                                break

        case NPC_JOB_BANKER:  # 창고지기
            strSrfName = "srfBanker"
            break

        case NPC_JOB_TALKER:
            case NPC_JOB_COMIC_NPC:  # 이야기꾼
                strSrfName = "srfTalker"
                break

        case NPC_JOB_GUILD_MANAGER:
            case NPC_JOB_DOJO_MANAGER:  # 도장 관리인
                case NPC_JOB_DOJO_MERCHANT:  # 도장 상인
                    case NPC_JOB_DOJO_SEAL:  # 도장 인장
                        case NPC_JOB_DOJO_BANKER:  # 도장 창고
                            strSrfName = "srfDojoNPC"
                            break

        case NPC_JOB_SUMMON_PET:  # 소환수
            strSrfName = "srfSummon_Pet"
            break

        case NPC_JOB_DOGI_MERCHANT:  # 도복 상인
            strSrfName = "srfDogi_Merchant"
            break

        case NPC_JOB_SPECIAL_FOODS_MERCHANT:  # 고급 식료품 상인
            strSrfName = "srfSpecial_Foods_Merchant"
            break

        case NPC_JOB_SUB_WEAPON_MERCHANT:  # 보조 무기 상인
            strSrfName = "srfSub_Weapon_Merchant"
            break
        case NPC_JOB_GATE_KEEPER:  # 문지기
            strSrfName = "srfGate_Keeper"
            break
        case NPC_JOB_VENDING_MACHINE:  # 자판기
            strSrfName = "srfVending_Machine"
            break
        case NPC_JOB_TIMEMACHINE_MERCHANT:  # 타임머신진입 NPC
            strSrfName = "srfTimeMachine_Merchant"
            break
        case NPC_JOB_PORTAL_MAN:  # 순간 이동 서비스맨
            strSrfName = "srfPortal_Man"
            break
        case NPC_JOB_BUS:  # 버스
            strSrfName = "srfBus"
            break

        #case NPC_JOB_RECEPTION:					strSrfName = "srfReception";				break;// The people who receive the first ball

        case NPC_JOB_BUDOHSI_MERCHANT:
            case NPC_JOB_BUDOHSI_MERCHANT2:
                case NPC_JOB_BUDOHSI_MERCHANT3:  # 무도사 상인
                    strSrfName = "srfBudo_Merchant"
                    break

        case NPC_JOB_REFEREE:  # 심판
            strSrfName = "srfRefree"
            break

        case NPC_JOB_GAMBLE_MERCHANT:
            case NPC_JOB_AIR_GAMBLE_MERCHANT:  # 뽑기 상인
                strSrfName = "srfGamble_Merchant"
                break

        case NPC_JOB_CHAMPION_MERCHANT:  # 챔피언 상인
            strSrfName = "srfChampion_Merchant"
            break

        case NPC_JOB_MIX_MASTER:
            case NPC_JOB_MIX_MASTER2:
                strSrfName = "srfHoipoiNPC"
                break

        case NPC_JOB_QUEST_MERCHANT:
            strSrfName = "srfRepeatQuestNPC"
            break

        case NPC_JOB_MASCOT_MERCHANT:
            case NPC_JOB_MASCOT_GAMBLE_MERCHANT:
                case NPC_JOB_MASCOTEX_MERCHANT:
                    case NPC_JOB_MASCOT_GAMBLE_MERCHANT_2:
                        strSrfName = "srfMascot_Merchant"
                        break

        case NPC_JOB_EVENT_NPC:
            strSrfName = "srfEventNPC"
            break
        case NPC_JOB_DWC_TELEPORT:
            strSrfName = "srfDWC"
            break

        case NPC_JOB_BATTLE_DUNGEON_MANAGER:
            strSrfName = "srfCCBDNPC"
            break

        case NPC_JOB_ITEM_UPGRADE:
            strSrfName = "srfItemUpgradeNPC"
            break
        case NPC_JOB_VEHICLE_MERCHANT:
            strSrfName = "srfVehicle_Merchant"
            break



        case _:
            NTL_ASSERT( False, "Not exist class: " << byClass)

    # If the icon is an OutLine, add the word _Out.
    if bOutLine:
        strSrfName += "_Out"

    # Take a surface and return
    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", strSrfName )

    return surface

def Logic_GetSmallRPTypeMark(eRpType) -> "gui.CSurface":
    surface: "gui.CSurface" = None

    match eRpType:
        case DBO_RP_BONUS_TYPE_KNOCKDOWN:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPKnockDown" )
        break
        case DBO_RP_BONUS_TYPE_RESULT_PLUS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPPower" )
        break
        case DBO_RP_BONUS_TYPE_KEEP_TIME_PLUS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPKeepTime" )
        break
        case DBO_RP_BONUS_TYPE_CASTING_TIME_MINUS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPCastTime" )
        break
        case DBO_RP_BONUS_TYPE_COOL_TIME_MINUS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPCoolTime" )
        break
        case DBO_RP_BONUS_TYPE_EP_MINUS:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPEP" )
        break
        case DBO_RP_BONUS_TYPE_GUARD_CRASH:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfGuardCrash" )
        break
        case _:
            surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "gui\\SkillCustomize.srf", "srfRPNoUse" )
        break

    return surface

def Logic_GetBattleAttributeIconSurface(byAttribute, bOutLine=True */) -> "gui.CSurface":
    surface: "gui.CSurface" = None

    filename: "str" = None

    match byAttribute:
        case BATTLE_ATTRIBUTE_NONE:
            filename = "srfNone"
            break
        case BATTLE_ATTRIBUTE_HONEST:
            filename = "srfHonest"
            break
        case BATTLE_ATTRIBUTE_STRANGE:
            filename = "srfStrange"
            break
        case BATTLE_ATTRIBUTE_WILD:
            filename = "srfWild"
            break
        case BATTLE_ATTRIBUTE_ELEGANCE:
            filename = "srfElegance"
            break
        case BATTLE_ATTRIBUTE_FUNNY:
            filename = "srfFunny"
            break
        case _:
            break
            /* return surface
            */

    if not bOutLine:
        filename += "Small"

    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", filename )

    return surface


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Weight
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# level 0 = within the limit, 1.. = common config "OverweightEffectN"
static const char* s_aszOverweightLevelName[] =
    "DST_LIMIT_LIGHT", "DST_LIMIT_BREAK", "DST_LIMIT_HEAVY", "DST_LIMIT_MANYHEAVY",
    "DST_LIMIT_PROXIMITY", "DST_LIMIT_SOMEHEAVY", "DST_LIMIT_VERYHEAVY"

s_byOverweightDisplayLevelCount = _countof( s_aszOverweightLevelName )

def Logic_GetAvatarTotalWeight(arg0) -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    pInventory = pAvatar.GetInventory()
    uiWeight = 0

    # only equipment has a weight, broken items are still worn so they count too
    for i in range(0, NTL_MAX_EQUIP_ITEM_SLOT):
        hItem = pInventory.GetEquipItem( i )
        if hItem == INVALID_SERIAL_ID:
            continue

        pItem = CNtlSobItem( GetNtlSobManager().GetSobObject( hItem ) )
        if not pItem:
            continue

        pItemTbl = CNtlSobItemAttr( pItem.GetSobAttr() ).GetItemTbl()
        if pItemTbl:
            uiWeight += pItemTbl.dwWeight

    return uiWeight

def Logic_GetAvatarWeightLimit(arg0) -> "RwUInt32":
    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return 0

    return CNtlSobAvatarAttr( pAvatar.GetSobAttr() ).m_dwWeightLimit

def Logic_GetAvatarWeightRate(arg0) -> "RwReal":
    return Dbo_GetWeightRateInPercent( Logic_GetAvatarTotalWeight(), Logic_GetAvatarWeightLimit() )

def Logic_GetAvatarOverweightLevel(arg0) -> "RwUInt8":
    return API_GetTableContainer().GetCommonConfigTable().GetOverweightLevel( Logic_GetAvatarWeightRate() )

def Logic_GetOverweightLevelName(byLevel) -> "WCHAR":
    if byLevel >= s_byOverweightDisplayLevelCount:
        byLevel = s_byOverweightDisplayLevelCount - 1

    return GetDisplayStringManager().GetString( s_aszOverweightLevelName[byLevel] )

def Logic_GetOverweightIconSurface(byLevel) -> "gui.CSurface":
    surface: "gui.CSurface" = None

    # srfLimitBuff10 (green, light) .. srfLimitBuff70 (purple, heaviest)
    if byLevel >= s_byOverweightDisplayLevelCount:
        byLevel = s_byOverweightDisplayLevelCount - 1

    acName = [None] * 32  # was char[32]
    sprintf_s( acName, 32, "srfLimitBuff%d", (byLevel + 1) * 10 )

    surface = GetNtlGuiManager().GetSurfaceManager().GetSurface( "StatusBar.srf", acName )

    return surface


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Passive skill 사용 가능 유무 검사
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_IsPassiveDashUsePossible() -> "RwBool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = CNtlAvatarSkillContainer( pSobAvatar.GetSkillContainer() )

    if Logic_IsDirectMode(pSobAvatar):
        return False

    # check aspect state
    if Logic_IsTransformGreatNamek(pSobAvatar) or Logic_IsTransformSpinAttack(pSobAvatar) or Logic_IsTransformRollingAttack(pSobAvatar) or pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_PURE_MAJIN or pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_VEHICLE:
        return False

    # check state
    byStateID = Logic_GetActorStateId(pSobAvatar)

    if byStateID != NTL_FSMSID_IDLE and byStateID != NTL_FSMSID_MOVE and byStateID != NTL_FSMSID_ADJUSTMOVE and byStateID != NTL_FSMSID_JUMP and byStateID != NTL_FSMSID_CHARGING and byStateID != NTL_FSMSID_SIT and byStateID != NTL_FSMSID_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_POSE and byStateID != NTL_FSMSID_FIGHTING and byStateID != NTL_FSMSID_HURT and byStateID != NTL_FSMSID_SKILL_FOLLOW and byStateID != NTL_FSMSID_HTB_FOLLOW:
        return False

    # check condition
    if Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TAUNT) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DIRECT_PLAY) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CONFUSED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TERROR) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_FAKE_DEATH) /* or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_RABIES)*/ or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DRUNK):
        return False

    # check flying
    if pSobAvatar.IsAirMode():
        return False

    uiCurrLp = Logic_GetLp(pSobAvatar)
    uiCurrEp = Logic_GetEp(pSobAvatar)
    uiCurrRp = Logic_GetRp(pSobAvatar)

    RwUInt16 wReqEp, wReqRp
    wReqLp: "RwUInt32" = None

    bCanDash = pSkillContainer.CanDash(wReqLp, wReqEp, wReqRp)

    if bCanDash:
        if wReqLp > uiCurrLp:
            CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, "GAME_SKILL_NOT_ENOUGH_LP")
            return False

        if wReqEp > uiCurrEp:
            CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, "GAME_SKILL_NOT_ENOUGH_EP")
            return False

        if uiCurrRp > uiCurrRp:
            CNtlSLEventGenerator.SysMsg(INVALID_SERIAL_ID, "GAME_SKILL_NOT_ENOUGH_RP_BALL")
            return False

    return bCanDash

def Logic_IsPassiveChargingUsePossible() -> "RwBool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = CNtlAvatarSkillContainer( pSobAvatar.GetSkillContainer() )
    if pSkillContainer.CanCharging() == False:
        return False

    if Logic_IsDirectMode(pSobAvatar):
        return False

    # check state
    byStateID = Logic_GetActorStateId(pSobAvatar)
    if byStateID != NTL_FSMSID_IDLE and byStateID != NTL_FSMSID_MOVE and byStateID != NTL_FSMSID_ADJUSTMOVE and byStateID != NTL_FSMSID_CHARGING and byStateID != NTL_FSMSID_SIT and byStateID != NTL_FSMSID_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_POSE and byStateID != NTL_FSMSID_FIGHTING and byStateID != NTL_FSMSID_HURT and byStateID != NTL_FSMSID_SKILL_FOLLOW and byStateID != NTL_FSMSID_HTB_FOLLOW:
        return False

    # check aspect state
    if Logic_IsTransformSpinAttack(pSobAvatar) or Logic_IsTransformRollingAttack(pSobAvatar) or pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_VEHICLE:
        return False

    # check condition
    if Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TAUNT) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DIRECT_PLAY) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CONFUSED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TERROR) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CHARGING_BLOCKED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_FAKE_DEATH) /* or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_RABIES)*/ or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DRUNK):
        return False

    # check flying
    if pSobAvatar.IsAirMode():
        return False

    return True

def Logic_IsPassiveBlockingUsePossible() -> "RwBool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = CNtlAvatarSkillContainer( pSobAvatar.GetSkillContainer() )
    if pSkillContainer.CanBlocking() == False:
        return False

    if Logic_IsDirectMode(pSobAvatar):
        return False

    # check state
    byStateID = Logic_GetActorStateId(pSobAvatar)
    if byStateID != NTL_FSMSID_IDLE and byStateID != NTL_FSMSID_MOVE and byStateID != NTL_FSMSID_ADJUSTMOVE and byStateID != NTL_FSMSID_CHARGING and byStateID != NTL_FSMSID_SIT and byStateID != NTL_FSMSID_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_FOLLOW and byStateID != NTL_FSMSID_FIGHTING_POSE and byStateID != NTL_FSMSID_FIGHTING and byStateID != NTL_FSMSID_HURT and byStateID != NTL_FSMSID_SKILL_FOLLOW and byStateID != NTL_FSMSID_HTB_FOLLOW:
        return False

    # check aspect state
    if Logic_IsTransformSpinAttack(pSobAvatar) or Logic_IsTransformRollingAttack(pSobAvatar) or pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId == ASPECTSTATE_VEHICLE:
        return False

    # check condition
    if Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TAUNT) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DIRECT_PLAY) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CONFUSED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TERROR) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_FAKE_DEATH) /* or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_RABIES)*/ or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DRUNK):
        return False

    # check flying
    if pSobAvatar.IsAirMode():
        return False

    return True

def Logic_IsPassiveBlockingUsePossibleCoolTime() -> "RwBool":
    return (CSubGaugeGui.m_eGuardGaugeState == CSubGaugeGui.STATE_NONE ) ? True : False

def Logic_IsAirMode() -> "RwBool":
    return Logic_GetAvatarActor().IsAirMode()

def Logic_IsAirPossible() -> "bool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = CNtlAvatarSkillContainer(pSobAvatar.GetSkillContainer())

    if pSkillContainer.CanAir():
        return True

    # If player doesn't have the flying skill, check if they have flying buff active.
    pSobBuff: "CNtlSobBuff" = None
    pSobBuffAttr: "CNtlSobBuffAttr" = None
    it: "CNtlBuffContainer.ListBuff.iterator" = None
    pBuffContainer = pSobAvatar.GetBuffContainer()
    pUseItemTbl = API_GetTableContainer().GetUseItemTable()

    for it in range(pBuffContainer.GetBeginBuff(), pBuffContainer.GetEndBuff()):
        pSobBuff = (*it)
        pSobBuffAttr = CNtlSobBuffAttr(pSobBuff.GetSobAttr())
        if pSobBuffAttr.GetBuffType() == DBO_OBJECT_SOURCE_ITEM:
            pItemTbl = pSobBuffAttr.GetItemTbl()
            if pItemTbl:
                pUseItemTblData = sUSE_ITEM_TBLDAT(pUseItemTbl.FindData(pItemTbl.Use_Item_Tblidx))
                if pUseItemTblData:
                    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
                        effectcode = API_GetTableContainer().GetSystemEffectTable().GetEffectCodeWithTblidx(pUseItemTblData.aSystem_Effect[i])
                        if Dbo_IsSystemEffectForFly(effectcode):
                            return True
    return False

def Logic_IsAirDashPossible() -> "RwBool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    pSkillContainer = CNtlAvatarSkillContainer(pSobAvatar.GetSkillContainer())

    if Logic_IsDirectMode(pSobAvatar):
        return False

    return True

def Logic_IsPassiveAirPossible() -> "bool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if Logic_IsAirPossible() == False:
        return False

    if Logic_IsDirectMode(pSobAvatar):
        return False

    if GetNtlSLGlobal().GetAvatarInfo().bCombatMode:
        GetAlarmManager().AlarmMessage("DST_AIR_CAN_NOT_USE_BATTLE_MODE")
        return False

    if Logic_CanRequestFreeBattle() == False:
        GetAlarmManager().AlarmMessage("GAME_GAMERULE_REG_CANT_PLAY_IN_FREEBATTLE", True)
        return False

    if Logic_GetActiveWorldAllowFlight() == False:
        GetAlarmManager().AlarmMessage("GAME_MATCH_CAN_NOT_USE_SKILL_IN_THIS_WORLD", True)
        return False

    #check server-state
    byServerState = Logic_GetServerState(pSobAvatar)
    if byServerState != CHARSTATE_STANDING and byServerState != CHARSTATE_MOVING and byServerState != CHARSTATE_DESTMOVE and byServerState != CHARSTATE_FOLLOWING and byServerState != CHARSTATE_SLIDING and byServerState != CHARSTATE_KEEPING_EFFECT:
        GetAlarmManager().AlarmMessage("DST_AIR_CAN_NOT_FLY")
        return False

    # check client-state
    byStateID = Logic_GetActorStateId(pSobAvatar)
    if byStateID != NTL_FSMSID_JUMP:
        return False

    # check aspect state
    if pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_SUPER_SAIYAN and pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_PURE_MAJIN and pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_KAIOKEN and pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_INVALID:
        return False

    # check condition
    if Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TAUNT) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DIRECT_PLAY) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CONFUSED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TERROR) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_FAKE_DEATH) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_RABIES) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DRUNK):
        return False

    # dragonball scramble participants can not fly
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DRAGONBALL_SCRAMBLE):
        GetAlarmManager().AlarmMessage("SCRAMBLE_CANNOT_DO_WHILE_JOINED", True)
        return False

    return True

def Logic_IsPassiveAirPossibleUi() -> "bool":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()

    if Logic_IsAirPossible() == False:
        return False

    if Logic_IsDirectMode(pSobAvatar):
        return False

    if GetNtlSLGlobal().GetAvatarInfo().bCombatMode:
        return False

    if Logic_CanRequestFreeBattle() == False:
        return False

    if Logic_GetActiveWorldAllowFlight() == False:
        return False

    # check aspect state
    if pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_SUPER_SAIYAN and pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_KAIOKEN and pSobAvatar.GetAspectState().sAspectStateBase.byAspectStateId != ASPECTSTATE_INVALID:
        return False

    # check condition
    if Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TAUNT) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DIRECT_PLAY) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_CONFUSED) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_TERROR) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_FAKE_DEATH) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_RABIES) or Logic_IsCondition(pSobAvatar, CHARCOND_FLAG_DRUNK):
        return False

    # dragonball scramble participants can not fly
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_DRAGONBALL_SCRAMBLE):
        return False

    return True

def IsV2LessLength(vPos, vPos2, fLength) -> "RwBool":
    v2Sub: "RwV2d" = None
    RwV2dSub(v2Sub, vPos, vPos2)

    fSquaredLength = CNtlMath.MathRwV2dSquaredLength(v2Sub)

    if (fLength*fLength) > fSquaredLength:
        return True

    return False

def IsV2LessorEqualLength(vPos, vPos2, fLength) -> "RwBool":
    v2Sub: "RwV2d" = None
    RwV2dSub(v2Sub, vPos, vPos2)

    fSquaredLength = CNtlMath.MathRwV2dSquaredLength(v2Sub)

    if (fLength*fLength) >= fSquaredLength:
        return True

    return False

def IsV2MoreLength(vPos, vPos2, fLength) -> "RwBool":
    v2Sub: "RwV2d" = None
    RwV2dSub(v2Sub, vPos, vPos2)

    fSquaredLength = CNtlMath.MathRwV2dSquaredLength(v2Sub)

    if (fLength*fLength) < fSquaredLength:
        return True

    return False

def IsV2MoreorEqualLength(vPos, vPos2, fLength) -> "RwBool":
    v2Sub: "RwV2d" = None
    RwV2dSub(v2Sub, vPos, vPos2)

    fSquaredLength = CNtlMath.MathRwV2dSquaredLength(v2Sub)

    if (fLength*fLength) <= fSquaredLength:
        return True

    return False

def IsV2EqualLength(vPos, vPos2, fLength) -> "RwBool":
    v2Sub: "RwV2d" = None
    RwV2dSub(v2Sub, vPos, vPos2)

    fSquaredLength = CNtlMath.MathRwV2dSquaredLength(v2Sub)

    if (fLength*fLength) == fSquaredLength:
        return True

    return False

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#	user option load/save
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def Logic_GetActiveServerName() -> "WCHAR":
    hServer = GetLobbyManager().GetSelectedServerHandle()
    if INVALID_SERVERFARMID == hServer:
        return L"DBO_SERVER"

    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return L"DBO_SERVER"

    return pLobby.GetServerName()

def Logic_MakeLoadGameOptFileName(strFileName, pCharName) -> "RwBool":
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # 계정
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # server
    wstr = Logic_GetActiveServerName()
    WideCharToMultiByte(GetACP(), 0, wstr.c_str(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # character name
    .WideCharToMultiByte(GetACP(), 0, pCharName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        .FindClose( hFile )
        return False

    .FindClose( hFile )

    strFileName = str

    return True


def Logic_MakeSaveGameOptFileName(strFileName, pCharName) -> "RwBool":
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # server
    wstr = Logic_GetActiveServerName()
    WideCharToMultiByte(GetACP(), 0, wstr.c_str(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 캐릭터 이름.
    .WideCharToMultiByte(GetACP(), 0, pCharName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    strFileName = str

    return True
#
# \brief eNTL_STORAGE_GROUP_ACCOUNT 관련 옵션들을 로드한다.
def Logic_LoadAccountOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # 계정
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += ACCOUNTOPT_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        # NtlLogFilePrint("Logic_LoadAccountOption");
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_ACCOUNT, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_ACCOUNT 관련 옵션들을 저장한다.
def Logic_SaveAccountOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += ACCOUNTOPT_SERIALIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_ACCOUNT, str.c_str() )

#
# \brief user\<account> folder of the account typed in the login screen.
# The name is typed before the server checked it, so anything that could leave the user folder is refused.
def Logic_GetAccountFolderName(strFolder) -> "RwBool":
    pwcUserID = GetDboGlobal().GetUserData().wchUserID
    if pwcUserID[0] == L'\0' or wcspbrk(pwcUserID, L"\\/:*?\"<>|") or wcsstr(pwcUserID, L".."):
        return False

    chBuffer = [None] * 128  # was RwChar[128]
    if .WideCharToMultiByte(GetACP(), 0, pwcUserID, -1, chBuffer, len(chBuffer), None, None) == 0:
        return False

    strFolder = USEROPT_SERIALIZE_FOLDERNAME
    strFolder += "\\"
    strFolder += chBuffer
    return True

#
# \brief The account typed in the login screen already accepted the current contract version
def Logic_IsAccountContractAccepted() -> "RwBool":
    strFileName: "str" = None
    if not Logic_GetAccountFolderName(strFileName):
        return False

    strFileName += "\\"
    strFileName += ACCOUNTCONTRACT_SERIALIZE_FILENAME

    fp = None
    if fopen_s(fp, strFileName.c_str(), "rt") != 0:
        return False

    uiVersion = 0
    iRead = fscanf_s(fp, "%u", uiVersion)
    fclose(fp)

    return iRead == 1 and uiVersion == GetDboGlobal().GetContractVersion()

def Logic_SaveAccountContractAccepted() -> None:
    strFolder: "str" = None
    if not Logic_GetAccountFolderName(strFolder):
        return

    # make sure user\<account> exists
    .CreateDirectory(USEROPT_SERIALIZE_FOLDERNAME, None)
    .CreateDirectory(strFolder.c_str(), None)

    strFileName = strFolder + "\\" + ACCOUNTCONTRACT_SERIALIZE_FILENAME

    fp = None
    if fopen_s(fp, strFileName.c_str(), "wt") != 0:
        return

    fprintf(fp, "%u", GetDboGlobal().GetContractVersion())
    fclose(fp)

#
# \brief eNTL_STORAGE_GROUP_SYSTEM 관련 옵션들을 로드한다.
def Logic_LoadSystemOption() -> None:

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # file name
    str += "\\"
    str += SYSTEMENV_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        # NtlLogFilePrint("Logic_LoadSystemOption");
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_SYSTEM, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_SYSTEM 관련 옵션들을 저장한다.
def Logic_SaveSystemOption() -> None:

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += SYSTEMENV_SERIALIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_SYSTEM, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_GAMEINFO 관련 옵션들을 로드한다.
def Logic_LoadGameOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # 계정
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += GAMEENV_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        # NtlLogFilePrint("Logic_LoadGameOption");
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_GAMEINFO, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_GAMEINFO 관련 옵션들을 저장한다.
def Logic_SaveGameOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += GAMEENV_SERIALIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_GAMEINFO, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_EXTRA load function.
def Logic_LoadExtraOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    #
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += EXTRAENV_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        # NtlLogFilePrint("Logic_LoadExtraOption");
        .FindClose(hFile)
        return

    .FindClose(hFile)

    GetNtlStorageManager().Load(eNTL_STORAGE_GROUP_EXTRA, str.c_str())

#
# \brief eNTL_STORAGE_GROUP_EXTRA save function.
def Logic_SaveExtraOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose(hFile)

    #
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose(hFile)

    # file name
    str += "\\"
    str += EXTRAENV_SERIALIZE_FILENAME

    GetNtlStorageManager().Save(eNTL_STORAGE_GROUP_EXTRA, str.c_str())

def Logic_LoadCharacterOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    #
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    #
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    #
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += CHARACTERENV_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        GetNtlStorageManager().Reset( eNTL_STORAGE_GROUP_CHARACTER )
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_CHARACTER, str.c_str() )

def Logic_SaveCharacterOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    # 서버 이름.
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 캐릭터 이름.
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += CHARACTERENV_SERIALIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_CHARACTER, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_SCOUTER 관련 옵션들을 로드한다.
def Logic_LoadScouterOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # 계정
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    # 서버 이름.
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # 캐릭터 이름.
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += SCOUTEROPT_SERILIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_SCOUTER, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_SCOUTER 관련 옵션들을 저장한다.
def Logic_SaveScouterOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    # 서버 이름.
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 캐릭터 이름.
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += SCOUTEROPT_SERILIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_SCOUTER, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_QUEST 관련 옵션들을 로드한다.
def Logic_LoadQuestOption() -> None:
    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME

    # 계정
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    # 서버 이름.
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # 캐릭터 이름.
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer

    # file name
    str += "\\"
    str += QUESTOPT_SERIALIZE_FILENAME

    finddata: "WIN32_FIND_DATA" = None
    hFile = .FindFirstFile(str.c_str(), finddata)

    if hFile == INVALID_HANDLE_VALUE or finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
        .FindClose( hFile )
        return

    .FindClose( hFile )

    GetNtlStorageManager().Load( eNTL_STORAGE_GROUP_QUEST, str.c_str() )

#
# \brief eNTL_STORAGE_GROUP_QUEST 관련 옵션들을 저장한다.
def Logic_SaveQuestOption() -> None:
    # Perfomence


    chBuffer = [None] * 128  # was RwChar[128]
    pUserData = GetDboGlobal().GetUserData()

    hFile: "HANDLE" = None
    finddata: "WIN32_FIND_DATA" = None

    # user
    str = USEROPT_SERIALIZE_FOLDERNAME
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 계정.
    .WideCharToMultiByte(GetACP(), 0, pUserData.wchUserID, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    hServer = GetLobbyManager().GetSelectedServerHandle()
    pLobby = GetLobbyManager().GetLobby(hServer)
    if not pLobby:
        DBO_FAIL("Not exist lobby infomation of server handle : " << hServer)
        return

    # 서버 이름.
    .WideCharToMultiByte(GetACP(), 0, pLobby.GetServerName(), -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # 캐릭터 이름.
    bySelChar = pLobby.GetSelectedCharacterIndex()
    pLOBBY_CHARACTER = pLobby.GetCharacter( bySelChar )
    if not pLOBBY_CHARACTER:
        DBO_FAIL("Not exist character of index : " << pLobby.GetSelectedCharacterIndex())
        NTL_RETURNVOID()

    .WideCharToMultiByte(GetACP(), 0, pLOBBY_CHARACTER.tSummary.awchName, -1, chBuffer, 128, None, None)
    str += "\\"
    str += chBuffer
    hFile = .FindFirstFile(str.c_str(), finddata)
    if hFile == INVALID_HANDLE_VALUE or not (finddata.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY):
        .CreateDirectory(str.c_str(), None)

    .FindClose( hFile )

    # file name
    str += "\\"
    str += QUESTOPT_SERIALIZE_FILENAME

    GetNtlStorageManager().Save( eNTL_STORAGE_GROUP_QUEST, str.c_str() )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#	game의 각종 callback 함수.
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_CallbackHtmlUserTag(pTag, uiId, strOut) -> None:
    strTag = pTag
    if strTag == L"npc":
        # sNPC_TBLDAT *pNpcTblData = reinterpret_cast<sNPC_TBLDAT*>( API_GetTableContainer()->GetNpcTable()->FindData(uiId) );
        pNPCText = API_GetTableContainer().GetTextAllTable().GetNPCTbl()
        if pNPCText:
            strOut = pNPCText.GetText( uiId )
    elif strTag == L"object":
        pObjText = API_GetTableContainer().GetTextAllTable().GetObjectTbl()
        strOut = pObjText.GetText( uiId )
    elif strTag == L"mob":
        # sMOB_TBLDAT *pMobTblData = reinterpret_cast<sMOB_TBLDAT*>( API_GetTableContainer()->GetMobTable()->FindData(uiId) );
        pMobText = API_GetTableContainer().GetTextAllTable().GetMobTbl()
        if pMobText:
            strOut = pMobText.GetText( uiId )
    elif strTag == L"etc":
        pETCText = API_GetTableContainer().GetTextAllTable().GetETCTbl()
        strOut = pETCText.GetText( uiId )
    elif strTag == L"user":
        strOut = Logic_GetName(GetNtlSLGlobal().GetSobAvatar())
    elif strTag == L"class":
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        pSobAvatarAttr = CNtlSobAvatarAttr(pSobAvatar.GetSobAttr())

        strOut = Logic_GetClassName( pSobAvatarAttr.GetClass() )
    elif strTag == L"race":
        strOut = Logic_GetPlayerRaceName( uiId )
    elif strTag == L"place":  # 2008.1.3 추가 comment by Kell
        pPlaceText = API_GetTableContainer().GetTextAllTable().GetMapNameTbl()
        strOut = pPlaceText.GetText( uiId )
    elif strTag == L"item":
        pItemText = API_GetTableContainer().GetTextAllTable().GetItemTbl()
        strOut = pItemText.GetText( uiId )
    elif strTag == L"questitem":
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()
        strOut = pQuestItemText.GetText( uiId )
    elif strTag == L"skill":
        pSkillText = API_GetTableContainer().GetTextAllTable().GetSkillTbl()
        strOut = pSkillText.GetText( uiId )

def Logic_CallbackHtmlLinkTag(pComponent, byType, uiIndex, strFilename) -> None:
    # File
    if byType == gui.eHTML_LINK_FILE:
        pHtmlBox = gui.CHtmlBox( pComponent )
        pHtmlBox.SetHtmlFromFile( strFilename.c_str() )
    # Interface ( Table )
    elif byType == gui.eHTML_LINK_INTERFACE:
        pScriptTblData = sSCRIPT_LINK_TBLDAT( API_GetTableContainer().GetScriptLinkTable().FindData( uiIndex ) )
        if pScriptTblData:
            CDboEventGenerator.ScriptLinkNotify( pScriptTblData.byType, pScriptTblData.byAction, pScriptTblData.wszValue )

def Logic_AllRepairCost() -> "RwUInt32":
    uiRepairCost = 0
    pInventory = GetNtlSLGlobal().GetSobAvatar().GetInventory()
    pSobItem = None
    pSobItemAttr = None
    pITEM_TBLDAT = None
    hItem = INVALID_SERIAL_ID

    # 장착 아이템의 수리 가격
    for i in range(0, EQUIP_SLOT_TYPE_COUNT):
        hItem = pInventory.GetEquipItem(i)
        if hItem == INVALID_SERIAL_ID:
            continue

        pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(hItem) )
        NTL_ASSERT(pSobItem, "Logic_AllRepairCost, Not exist sob equip item of handle : " << hItem)

        pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
        NTL_ASSERT(pSobItemAttr, "Logic_AllRepairCost, Not exist sob equip item attr of handle : " << hItem)

        pITEM_TBLDAT = pSobItemAttr.GetItemTbl()
        NTL_ASSERT(pITEM_TBLDAT, "Logic_AllRepairCost, Not exist equip item table of sob item of handle : " << hItem)

        uiRepairCost += Dbo_GetRepairPay(pITEM_TBLDAT.dwCost, pSobItemAttr.GetMaxDur(), pSobItemAttr.GetDur())

    # avooo's comment : 와우처럼 가방의 아이템도 한꺼번에 고치기 위한 값이 필요한 줄 알고 코딩했다
    #					 기획의 변경이 있을지 모르니 지우지 말고 주석 처리해두자
    # 가방안의 아이템
    #
    # for( RwUInt8 i = 0 ; i < NTL_MAX_BAGSLOT_COUNT ; ++i )
    # {
    # hItem = pInventory->GetBagItem(i);
    # if( hItem == INVALID_SERIAL_ID )
    # continue;
    #
    # pSobItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject(hItem) );
    # NTL_ASSERT(pSobItem, "Logic_AllRepairCost, Not exist sob equip item of handle : " << hItem);
    #
    # pITEM_TBLDAT = Logic_GetItemDataFromSob(hItem);
    # NTL_ASSERT(pITEM_TBLDAT, "Logic_AllRepairCost, Not exist sob bag item table of item handle : " << hItem);
    #
    # for( RwUInt8 k = 0 ; k < pITEM_TBLDAT->byBag_Size ; ++k )
    # {
    # SERIAL_HANDLE hChildItem = pSobItem->GetChildSerial(k);
    # if( hChildItem == INVALID_SERIAL_ID )
    # continue;
    #
    # CNtlSobItem* pSobChildItem = reinterpret_cast<CNtlSobItem*>( GetNtlSobManager()->GetSobObject(hChildItem) );
    # NTL_ASSERT(pSobChildItem, "Logic_AllRepairCost, Not exist sob bag child item of handle : " << hChildItem);
    #
    # CNtlSobItemAttr* pSobChildItemAttr = reinterpret_cast<CNtlSobItemAttr*>( pSobChildItem->GetSobAttr() );
    # NTL_ASSERT(pSobChildItemAttr, "Logic_AllRepairCost, Not exist sob bag child item attr of handle : " << hChildItem);
    #
    # if( pSobChildItemAttr->IsNeedToIdentify() )
    # continue;
    #
    # sITEM_TBLDAT* pITEM_TBLDAT_Child = pSobChildItemAttr->GetItemTbl();
    # NTL_ASSERT(pITEM_TBLDAT_Child, "Logic_AllRepairCost, Not exist bag child item table of sob item of handle : " << hChildItem);
    #
    # uiRepairCost += Dbo_GetRepairPay(pITEM_TBLDAT_Child->dwCost, pSobChildItemAttr->GetMaxDur(), pSobChildItemAttr->GetDur());
    # }
    # }

    return uiRepairCost

def Logic_WorldItemPick(hPickSerial) -> None:
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_PICK_OBJECT):
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        return

    if Logic_IsDirectMode(pAvatar):
        return

    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_TARGETING ):
        return

    pPickActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hPickSerial) )
    if pPickActor == None:
        return

    if not pPickActor.CanClick():
        return

    pPickSobObj = GetNtlSobManager().GetSobObject(hPickSerial)

    uiCurrTargetSerialId = Logic_GetAvatarTargetHandle()

    if uiCurrTargetSerialId == INVALID_SERIAL_ID or uiCurrTargetSerialId != hPickSerial or (pPickSobObj and Logic_IsCommunityActor(pPickSobObj)):
        bTSSuccess = Logic_SobTarget(uiCurrTargetSerialId, DBO_MOVE_FOLLOW_AUTO_ATTACK)
        if not bTSSuccess:
            return

        # communication actor 이면?
        pTarActor = pPickSobObj

        if Logic_IsCommunityActor(pTarActor):
            fCummuRange = Logic_GetCommunityRange(pTarActor)
            if Logic_InFollowRange(pAvatar, pTarActor, fCummuRange):
                Logic_BeginActorCommunity(pAvatar, pTarActor)
                return

#void Logic_SobTarget( RwUInt32 hTargetSerial )
#{
#	RwUInt32 hOldTargetSerial = Logic_GetAvatarTargetHandle();
#
#	if( hOldTargetSerial != INVALID_SERIAL_ID )
#		CNtlSLEventGenerator::SobTargetSelectRelease( hOldTargetSerial );
#
#	if( hTargetSerial != hOldTargetSerial )
#		API_GetSLPacketGenerator()->SendCharTargetSelect( hTargetSerial );
#
#	CNtlSLEventGenerator::SobTargetSelect( hTargetSerial );
#}
#
#void Logic_SobTargetRelease(void)
#{
#	RwUInt32 hTargetSerial = Logic_GetAvatarTargetHandle();
#
#	if( hTargetSerial == INVALID_SERIAL_ID )
#		return;
#
#	API_GetSLPacketGenerator()->SendCharTargetSelect( INVALID_SERIAL_ID );
#
#	CNtlSLEventGenerator::SobTargetSelectRelease( hTargetSerial );
#}

def Logic_AvatarTarget() -> "bool":
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_MOVE):
        return False

    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_TARGETING ):
        return False

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar:
        return Logic_SobTarget(pSobAvatar.GetSerialID(), INVALID_BYTE)

    return False

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#  스킬 관련
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def Logic_GetHTBTotalPower(pHTBData) -> "RwReal":
    pSkillTable = API_GetTableContainer().GetSkillTable()
    pSkillData = None
    fDamageTotal = 0

    for i in range(0, NTL_HTB_MAX_SKILL_COUNT_IN_SET):
        if pHTBData.aHTBAction[i].bySkillType != 0 or pHTBData.aHTBAction[i].skillTblidx == INVALID_TBLIDX:
            continue

        pSkillData = sSKILL_TBLDAT( pSkillTable.FindData( pHTBData.aHTBAction[i].skillTblidx ) )

        if pSkillData:
            if pSkillData.skill_Effect[0] != INVALID_TBLIDX:
                fDamageTotal += pSkillData.aSkill_Effect_Value[0]
            if pSkillData.skill_Effect[1] != INVALID_TBLIDX:
                fDamageTotal += pSkillData.aSkill_Effect_Value[1]

    return fDamageTotal

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#	배틀 속성 아이콘 및 툴팁 설정
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_SetBattleAttributeMark(pComponent, byBattleAttribute, bOutLine=True */) -> None:
    surface = Logic_GetBattleAttributeIconSurface( byBattleAttribute, bOutLine )

    # ToolTip은 InfoWindow로 대체한다.

    #pComponent->Show( true );
    pComponent.GetSurface().clear()
    pComponent.AddSurface( surface )


def Logic_GetBattleAttributeColor(byBattleAttribute) -> "RwUInt32":
    match byBattleAttribute:
        case BATTLE_ATTRIBUTE_NONE:
            return INFOCOLOR_0
        case BATTLE_ATTRIBUTE_HONEST:
            return INFOCOLOR_3
        case BATTLE_ATTRIBUTE_STRANGE:
            return INFOCOLOR_8
        case BATTLE_ATTRIBUTE_WILD:
            return INFOCOLOR_5
        case BATTLE_ATTRIBUTE_ELEGANCE:
            return INFOCOLOR_2
        case BATTLE_ATTRIBUTE_FUNNY:
            return INFOCOLOR_7
        case _:
            return INFOCOLOR_9

def Logic_GetCounterpartGradeType(pOriginalSobAttr, pCounterpartSobAttr) -> "RwUInt8":
    if not pOriginalSobAttr or not pCounterpartSobAttr:
        return CGT_SIMILAR

    pSob = [None] * 2  # was CNtlSobAttr[2]
    byLevel = [None] * 2  # was RwUInt8[2]

    pSob[0] = pOriginalSobAttr
    pSob[1] = pCounterpartSobAttr

    for i in range(0, 2):
        byClassID = pSob[i].GetClassID()

        match byClassID:
            case SLCLASS_AVATAR:
                pAvatarAttr = CNtlSobAvatarAttr( pSob[i] )
                byLevel[i] = pAvatarAttr.GetLevel()
                break
            case SLCLASS_PLAYER:
                pPlayerAttr = CNtlSobPlayerAttr( pSob[i] )
                byLevel[i] = pPlayerAttr.GetLevel()
                break
            case SLCLASS_NPC:
                pNPCAttr = CNtlSobNpcAttr( pSob[i] )
                byLevel[i] = pNPCAttr.GetLevel()
                break
            case SLCLASS_MONSTER:
                pMonsterAttr = CNtlSobMonsterAttr( pSob[i] )
                byLevel[i] = pMonsterAttr.GetLevel()
                break
            case SLCLASS_PET:
                pPetAttr = CNtlSobPetAttr( pSob[i] )
                byLevel[i] = pPetAttr.GetLevel()
                break
            case _:
                return CGT_SIMILAR


    if byLevel[0] + 3 < byLevel[1]:
        return CGT_STRONG_1
    elif byLevel[0] > byLevel[1]:
        return CGT_WEAK_1

    return CGT_SIMILAR

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#	다이얼로그 관련
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_LocateDialog_in_CleintRect(pGui, bForce=False */) -> None:
    if not bForce and GetDialogManager().IsDialogMovable() == False:
        return

    RwInt32 iNewX, iNewY
    pDialog = pGui.GetDialog()
    rtScreen = pDialog.GetScreenRect()
    iCleintWidth = GetDboGlobal().GetScreenWidth()
    iCleintHeight = GetDboGlobal().GetScreenHeight()

    if (rtScreen.right - 70) >= iCleintWidth:
        iNewX = NtlRandomNumber(iCleintWidth - 300, iCleintWidth - 200)
    else:
        iNewX = rtScreen.left

    if (rtScreen.bottom - 70) >= iCleintHeight:
        iNewY = NtlRandomNumber(iCleintHeight - 300, iCleintHeight - 200)
    else:
        iNewY = rtScreen.top

    if iNewX != rtScreen.left or iNewY != rtScreen.top:
        pGui.SetPosition(iNewX, iNewY)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 부활메시지 박스
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_ShowRegenBox() -> None:
    pWorldConcept = GetNtlWorldConcept().FindGradeExtController(WORLD_CONCEPT_FIRST_GRADE)
    if pWorldConcept:
        eWorldConceptType = pWorldConcept.GetConceptType()

        match eWorldConceptType:
            case WORLD_PLAY_TLQ:
                GetAlarmManager().AlarmMessage( "DST_REGEN_PLAYER_TLQ" )
            break
            case WORLD_PLAY_TIME_MACHINE:
                GetAlarmManager().AlarmMessage( "DST_REGEN_PLAYER_TMQ" )
            break
            case WORLD_PLAY_PARTY_DUNGEON:
                GetAlarmManager().AlarmMessage( "DST_REGEN_PLAYER_PARTY_DUNGEON" )
            break
            case WORLD_PLAY_DOJO_SCRAMBLE:
                GetAlarmManager().AlarmMessage( "DST_REGEN_PLAYER_DOJO" )
            break
            case WORLD_PLAY_CCBD:
                GetAlarmManager().AlarmMessage("DST_REGEN_PLAYER_CCBD")
            break
            case WORLD_PLAY_DWC:  # the server revives in the dwc world, the box waits for retry
                GetAlarmManager().AlarmMessage("DST_REGEN_PLAYER_PARTY_DUNGEON")
            break

            case WORLD_PLAY_RANK_BATTLE:
                case WORLD_PLAY_T_BUDOKAI:
                    break

            case WORLD_PLAY_DRAGONBALL_SCRAMBLE:
                GetAlarmManager().AlarmMessage("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
            break

            case _:
                GetAlarmManager().AlarmMessage("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
                break
    else:
        GetAlarmManager().AlarmMessage("DST_REGEN_PLAYER_MAINWORLD_WITH_POPO")
        #GetAlarmManager()->AlarmMessage( "DST_REGEN_PLAYER_MAINWORLD" );

    # a summoned mascot with the rescue skill revives on the spot, except where the server forbids it
    if pWorldConcept:
        eWorldConceptType = pWorldConcept.GetConceptType()
        if eWorldConceptType == WORLD_PLAY_RANK_BATTLE or eWorldConceptType == WORLD_PLAY_T_BUDOKAI or eWorldConceptType == WORLD_PLAY_CCBD:
            return

    Logic_OfferMascotRescue()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 동영상 관련
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_SetOptionMoviePlay() -> None:
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_VOLUME_DOWN_BECAUSE_MOVIE_PLAY)
    CInputHandler.GetInstance().SetActive(False)
    GetCursorManager().ShowMouseCursor(False)

    # 동영상을 플레이 할 때는 PostEffectCamera의 Filter를 NONE으로 한다.
    # 코드 순서에 주의한다.
    CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)
    CDboApplication.GetInstance().SetRenderEnable(False)

def Logic_SetOptionMovieStop() -> None:
    CNtlSoundEventGenerator.SendEventMusic(EVENT_MUSIC_VOLUME_UP_BECAUSE_MOVIE_PLAY)
    CInputHandler.GetInstance().SetActive(True)
    GetCursorManager().ShowMouseCursor(True)

    # HDR Option을 읽어와서 복원한다.
    # 코드 순서에 주의한다
    if GetNtlStorageManager().GetBoolData(dSTORAGE_GRAPHIC_SHADER_HDR):
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_HDR)
    else:
        CNtlPostEffectCamera.SetPostEffectFilters(POST_EFFECT_FILTER_NONE)
    CDboApplication.GetInstance().SetRenderEnable(True)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# 색상 관련
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
def Logic_GetItemRankColor(byRank) -> "RwUInt32":
    uiColor = INFOCOLOR_0

    match byRank:
        case ITEM_RANK_NORMAL:
            uiColor = INFOCOLOR_0
            break
        case ITEM_RANK_SUPERIOR:
            uiColor = INFOCOLOR_1
            break
        case ITEM_RANK_EXCELLENT:
            uiColor = INFOCOLOR_7
            break
        case ITEM_RANK_RARE:
            uiColor = INFOCOLOR_5
            break
        case ITEM_RANK_LEGENDARY:
            uiColor = INFOCOLOR_8
            break

    return uiColor

def Logic_GetItemRankName(byRank) -> "WCHAR":
    match byRank:
        case ITEM_RANK_NORMAL:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_NORMAL")
            break
        case ITEM_RANK_SUPERIOR:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_SUPERIOR")
            break
        case ITEM_RANK_EXCELLENT:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_EXCELLENT")
            break
        case ITEM_RANK_RARE:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_RARE")
            break
        case ITEM_RANK_LEGENDARY:
            return GetDisplayStringManager().GetString("DST_ITEM_GRADE_LEGENDARY")
            break

        case _:
            NTL_ASSERTFAIL("Not defined item rank type: " << byRank)
        break

    return L""

# Mascot
def Logic_GetMascotRankName(byRank) -> "WCHAR":
    match byRank:
        case ITEM_RANK_NORMAL:
            return GetDisplayStringManager().GetString("DST_MASCOTEX_GRADE_1")
            break
        case ITEM_RANK_SUPERIOR:
            return GetDisplayStringManager().GetString("DST_MASCOTEX_GRADE_2")
            break
        case ITEM_RANK_EXCELLENT:
            return GetDisplayStringManager().GetString("DST_MASCOTEX_GRADE_3")
            break
        case ITEM_RANK_RARE:
            return GetDisplayStringManager().GetString("DST_MASCOTEX_GRADE_4")
            break

        case _:
            NTL_ASSERTFAIL("Not defined item rank type: " << byRank)
        break

    return L""

def Logic_GetMascotIconName(mascotTblidx) -> "RwChar":
    pItemTbl = API_GetTableContainer().GetItemTable().FindData(mascotTblidx)
    if pItemTbl and pItemTbl.szIcon_Name[0] != 0:
        return pItemTbl.szIcon_Name

    # some mascots have no item row, their icons are named after the model
    pStatusTbl = API_GetTableContainer().GetMascotStatusTable().FindData(mascotTblidx)
    if pStatusTbl == None:
        return None

    s_strIconName: "str" = None
    s_strIconName = pStatusTbl.szModel
    s_strIconName += ".png"
    return s_strIconName.c_str()

def Logic_GetMascotName(mascotTblidx) -> "WCHAR":
    s_wstrName: "str" = None

    pItemTbl = API_GetTableContainer().GetItemTable().FindData(mascotTblidx)
    if pItemTbl:
        s_wstrName = API_GetTableContainer().GetTextAllTable().GetItemTbl().GetText(pItemTbl.Name)
        return s_wstrName.c_str()

    pStatusTbl = API_GetTableContainer().GetMascotStatusTable().FindData(mascotTblidx)
    if pStatusTbl:
        return pStatusTbl.wszNameText

    return GetDisplayStringManager().GetString("DST_MASCOTEX_MASCOTNAME")

def Logic_GetMascotNeedExp(pData) -> "DWORD":
    if pData == None:
        return 0

    pStatusTbl = API_GetTableContainer().GetMascotStatusTable().FindData(pData.tblidx)
    if pStatusTbl == None or pStatusTbl.nextMascotTblidx == INVALID_TBLIDX:
        return 0

    # the server reads the needed EXP from the rank in the status table
    pGradeTbl = API_GetTableContainer().GetMascotGradeTable().FindData(pStatusTbl.byRank)
    if pGradeTbl == None:
        pGradeTbl = API_GetTableContainer().GetMascotGradeTable().FindData(pData.byItemRank)

    return pGradeTbl ? pGradeTbl.dwNeedExp : 0

def Logic_CheckMascotFusion(pData) -> "RwBool":
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_NOT_SELECT")
        return False

    pStatusTbl = API_GetTableContainer().GetMascotStatusTable().FindData(pData.tblidx)
    if pStatusTbl == None or pStatusTbl.nextMascotTblidx == INVALID_TBLIDX:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_FUSION_OVERGRADE")
        return False

    dwNeedExp = Logic_GetMascotNeedExp(pData)
    if dwNeedExp == 0 or pData.dwCurExp < dwNeedExp:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_FUSION_EXPLACK")
        return False

    return True

def Logic_ApplyMascotFusion(sResult) -> None:
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()

    # the offered mascot is consumed whatever the outcome
    bOffered = sResult.byOfferingIndex != INVALID_BYTE and pInfo.Find(sResult.byOfferingIndex) != None
    if bOffered:
        pInfo.Remove(sResult.byOfferingIndex)

    if sResult.bSuccess:
        pData = pInfo.Find(sResult.byMascotIndex)
        if pData:
            pData.tblidx = sResult.nextMascotTblidx
            pData.itemTblidx = sResult.nextMascotTblidx
            pData.byItemRank = sResult.byNewRank
            pData.dwMaxVP = sResult.dwMaxVP
            pData.dwCurExp = 0

    if bOffered:
        CDboEventGenerator.DeleteMascotRes(sResult.byOfferingIndex)

    CDboEventGenerator.MascotUpdate(sResult.byMascotIndex, MASCOT_UPDATE_FUSION, INVALID_BYTE, sResult.bSuccess)

# remote bank skill used before the bank data was loaded, opened once the load result arrives.
# Stored as the time of the request so a load that never answers (or a logout) cannot leave it
# armed for a later bank visit at an npc.
MASCOT_REMOTE_BANK_WAIT_TIME = 10000
s_dwMascotRemoteBankRequestTime = 0

def Logic_ConsumeMascotRemoteBank() -> "RwBool":
    bPending = s_dwMascotRemoteBankRequestTime != 0 and GetTickCount() - s_dwMascotRemoteBankRequestTime < MASCOT_REMOTE_BANK_WAIT_TIME
    s_dwMascotRemoteBankRequestTime = 0
    return bPending

def Logic_GetMascotSkillTbl(bySlot) -> "sSKILL_TBLDAT":
    if bySlot >= DBO_MASCOT_MAX_SKILL_COUNT:
        return None

    pData = GetNtlSLGlobal().GetAvatarMascotInfo().GetSummoned()
    if pData == None or pData.skillTblidx[bySlot] == INVALID_TBLIDX:
        return None

    return API_GetTableContainer().GetSkillTable().FindData(pData.skillTblidx[bySlot])

def Logic_IsMascotSkillGradeUpItem(pItemTbl) -> "RwBool":
    if pItemTbl == None or pItemTbl.Use_Item_Tblidx == INVALID_TBLIDX:
        return False

    pUseItemTbl = API_GetTableContainer().GetUseItemTable().FindData(pItemTbl.Use_Item_Tblidx)
    if pUseItemTbl == None:
        return False

    for i in range(0, NTL_MAX_EFFECT_IN_ITEM):
        pEffectTbl = API_GetTableContainer().GetSystemEffectTable().FindData(pUseItemTbl.aSystem_Effect[i])
        if pEffectTbl and pEffectTbl.effectCode == ACTIVE_MASCOT_SKILL_GRADEUP:
            return True

    return False

def Logic_GetMascotSkillEffectCode(pSkillTbl) -> "RwUInt32":
    if pSkillTbl == None:
        return INVALID_SYSTEM_EFFECT_CODE

    pEffectTbl = API_GetTableContainer().GetSystemEffectTable().FindData(pSkillTbl.skill_Effect[0])
    if pEffectTbl == None:
        return INVALID_SYSTEM_EFFECT_CODE

    return pEffectTbl.effectCode

def Logic_GetMascotRemoteSellTaxRate() -> "RwInt32":
    # tw: the effect value of the remote sell skill
    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        pSkillTbl = Logic_GetMascotSkillTbl(i)
        if pSkillTbl and Logic_GetMascotSkillEffectCode(pSkillTbl) == ACTIVE_REMOTE_SELL:
            return RwInt32(pSkillTbl.aSkill_Effect_Value[0])

    return DBO_MASCOT_REMOTE_SELL_TAX_RATE

def Logic_BeginMascotExSkill() -> None:
    # tw: a skill that keeps a window open is a world concept, it blocks a channel change or a scramble join
    if GetNtlWorldConcept().IsActivePlayGrade(WORLD_CONCEPT_SECOND_GRADE):
        return

    GetNtlWorldConcept().AddWorldPlayConcept(WORLD_PLAY_MASCOTEX_SKILL)

def Logic_EndMascotExSkill() -> None:
    if GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_MASCOTEX_SKILL):
        GetNtlWorldConcept().RemoveWorldPlayConcept(WORLD_PLAY_MASCOTEX_SKILL)

def Logic_UseMascotSkill(bySlot) -> None:
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = pInfo.GetSummoned()
    if pData == None:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILLGRADEUP_DONT_SUMMON")
        return

    pSkillTbl = Logic_GetMascotSkillTbl(bySlot)
    if pSkillTbl == None:
        return

    if pInfo.GetSkillCoolTimeLeft(pData.byIndex, bySlot) > 0:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_COOLTIME")
        return

    if pData.dwCurVP < pSkillTbl.dwRequire_VP:
        GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_VPLACK")
        return

    pAvatar = GetNtlSLGlobal().GetSobAvatar()

    match Logic_GetMascotSkillEffectCode(pSkillTbl):
        case PASSIVE_INFINITE_DASH:
            # works by being learned, nothing to cast
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_DASH_INFINITE")
            return
        case PASSIVE_SELF_RESCUE:
            if Logic_GetActorStateId(pAvatar) != NTL_FSMSID_FAINTING:
                GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_FAIL")
                return

            sData: "sMsgBoxData" = None
            sData.uiParam = bySlot
            GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_SKILL_RESCUE", False, sData)
            return
        case ACTIVE_NPC_TELEPORT:
            if Logic_IsActorBattleMode(pAvatar):
                GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_NPC_TELEPORT_FAIL")
                return

            # the teleport destination is the targeted npc
            pTarget = GetNtlSobManager().GetSobObject(pAvatar.GetTargetID())
            if pTarget == None or pTarget.GetClassID() != SLCLASS_NPC:
                GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_NPC_TELEPORT_USE")
                return

            pNpcTbl = CNtlSobNpcAttr(pTarget.GetSobAttr()).GetNpcTbl()
            if pNpcTbl == None:
                return

            sData: "sMsgBoxData" = None
            sData.uiParam = bySlot | (pNpcTbl.tblidx << 32)
            GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_SKILL_NPC_TELEPORT", False, sData, Logic_GetName(pTarget))
            return
        case _:
            break

    Logic_SendMascotSkill(bySlot)

def Logic_SendMascotSkill(bySlot, targetTblidx) -> None:
    worldTblidx = INVALID_TBLIDX
    if targetTblidx != INVALID_TBLIDX:
        worldTblidx = Logic_GetActiveWorldTableId()

    GetDboGlobal().GetGamePacketGenerator().SendMascotSkillReq(bySlot, worldTblidx, targetTblidx)

def Logic_MascotSkillSuccess(bySlot) -> None:
    pSkillTbl = Logic_GetMascotSkillTbl(bySlot)
    if pSkillTbl == None:
        return

    match Logic_GetMascotSkillEffectCode(pSkillTbl):
        case ACTIVE_AUTO_LOOTING:
            # the server now accepts one looting request with the drops around us
            pAvatar = GetNtlSLGlobal().GetSobAvatar()
            vAvatarPos = pAvatar.GetPosition()

            # the request holds a few drops and the server skips the ones we do not own, so send the
            # closest landed drops first (ownership is only known to the server)
            list > vecDrop

            pGroup = GetNtlSobManager().GetSobGroup(SLCLASS_WORLD_ITEM)
            if pGroup:
                for t in :iterator it = pGroup.Begin(); it != pGroup.End(); it += 1:
                    pItem = CNtlSobWorldItem(it.second)
                    if not pItem.IsEnableLoot():
                        continue

                    vItemPos = pItem.GetPosition()
                    vDist: "RwV3d" = None
                    RwV3dSubMacro(vDist, vAvatarPos, vItemPos)

                    fDist = RwV3dLength(vDist)
                    if fDist <= NTL_MAX_LOOTING_DISTANCE * 2.0:
                        vecDrop.push_back(std.make_pair(fDist, pItem.GetSerialID()))

            std.sort(vecDrop.begin(), vecDrop.end())

            ahHandle = [None] * DBO_MASCOT_MAX_LOOT  # was HOBJECT[DBO_MASCOT_MAX_LOOT]
            byCount = 0
            for i in range(0, vecDrop.size() and byCount < DBO_MASCOT_MAX_LOOT):
                ahHandle[byCount += 1] = vecDrop[i].second

            if byCount > 0:
                GetDboGlobal().GetGamePacketGenerator().SendMascotAutoLootingReq(byCount, ahHandle)
            else:
                GetAlarmManager().AlarmMessage(Logic_GetResultCodeString(GAME_LOOTING_FAIL, "GU_MASCOT_AUTO_LOOTING_RES"), True)

            break
        case ACTIVE_PARTY_SUMMON:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_PARTY_SUMMON_USE")
        break
        case ACTIVE_GUILD_SUMMON:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_GUILD_SUMMON_USE")
        break
        case ACTIVE_REMOTE_WAREHOUSE:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_REMOTE_WAREHOUSE_USE")

            # opens without a banker; if the bank was not loaded yet the load result opens it
            pWarehouse = GetNtlSLGlobal().GetSobAvatar().GetWarehouse()
            if pWarehouse.IsRecieveData_from_Server():
                bPacketLock = False
                GetDboGlobal().GetGamePacketGenerator().SendBankStart(INVALID_SERIAL_ID, bPacketLock)
            else:
                s_dwMascotRemoteBankRequestTime = max(GetTickCount(), (DWORD)1)

            break
        case ACTIVE_REMOTE_SELL:
            GetAlarmManager().AlarmMessage("DST_MASCOTEX_SKILL_REMOTE_SELL_USE")
            GetDialogManager().OpenDialog(DIALOG_MASCOT_REMOTE_SELL)
            break
        case _:
            break

def Logic_OfferMascotRescue() -> None:
    pInfo = GetNtlSLGlobal().GetAvatarMascotInfo()
    pData = pInfo.GetSummoned()
    if pData == None:
        return

    for i in range(0, DBO_MASCOT_MAX_SKILL_COUNT):
        pSkillTbl = Logic_GetMascotSkillTbl(i)
        if pSkillTbl == None or Logic_GetMascotSkillEffectCode(pSkillTbl) != PASSIVE_SELF_RESCUE:
            continue

        if pData.dwCurVP < pSkillTbl.dwRequire_VP or pInfo.GetSkillCoolTimeLeft(pData.byIndex, i) > 0:
            return

        sData: "sMsgBoxData" = None
        sData.uiParam = i
        GetAlarmManager().FormattedAlarmMessage("DST_MASCOTEX_SKILL_RESCUE", False, sData)
        return

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Dragon World Challenge
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Logic_IsDwcEnterable(pDwcTbldat) -> "RwBool":
    # tw: the level and every admission condition, the server sends the completed ones as achievements
    if pDwcTbldat == None:
        return False

    if Logic_GetLevel(GetNtlSLGlobal().GetSobAvatar()) < pDwcTbldat.byLevel_Min:
        return False

    pDwcInfo = GetNtlSLGlobal().GetDwcInfo()

    for i in range(0, MAX_DWC_ADMISSION_CONDITION_COUNT):
        if pDwcTbldat.aConditionTblidx[i] == INVALID_TBLIDX:
            break

        if not pDwcInfo.IsAchievementComplete(pDwcTbldat.aConditionTblidx[i]):
            return False

    return True

def Logic_GetAvatarDwc() -> "sDWC_TBLDAT":
    worldTblidx = GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.tblidx

    pDwcTable = API_GetTableContainer().GetDwcTable()
    for e in :TABLEIT it = pDwcTable.Begin(); it != pDwcTable.End(); it += 1:
        pDwcTbldat = sDWC_TBLDAT(it.second)
        if pDwcTbldat.worldTblidx == worldTblidx:
            return pDwcTbldat

    return None

def Logic_GetDwcText(uiTextTblidx) -> "str":
    pTextTable = API_GetTableContainer().GetTextAllTable().GetDWCTbl()
    if pTextTable == None or uiTextTblidx == INVALID_TBLIDX:
        return str()

    return pTextTable.GetText(uiTextTblidx)

def Logic_GetDwcCardTexture(pMissionTbldat, byGrade) -> "str":
    # tw: dwc_card\dwc_crd_001_{n,s,e,r,l}.png, the table stores the image name as a wide string
    s_acGrade = [ 'n', 's', 'e', 'r', 'l' ]

    if pMissionTbldat == None:
        return str()

    if byGrade >= MAX_DWC_REWARD_GRADE_COUNT:
        byGrade = DWC_REWARD_GRADE_NORMAL

    pwcImage = WCHAR(pMissionTbldat.szImageName)
    iMaxChar = len(pMissionTbldat.szImageName) / len(WCHAR)

    strTexture = "DWC_card\\"
    for i in range(0, iMaxChar and pwcImage[i] != L'\0'):
        strTexture += tolower(pwcImage[i])

    strTexture += '_'
    strTexture += s_acGrade[byGrade]
    strTexture += ".png"
    return strTexture
