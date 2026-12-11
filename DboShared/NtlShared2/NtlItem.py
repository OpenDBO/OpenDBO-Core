# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlItem.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlItem.cpp` (992 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlItem.cpp
#
#	Begin		:	2007-06-28
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlBattle import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)
from NtlHex import *  # noqa: F403 (it is fine)

def Dbo_GetFinalOffence(wBaseOffence, byGrade) -> "WORD":
    if ITEM_GRADE_LEVEL_0 == byGrade:
        return wBaseOffence
    else:
        wFinal = wBaseOffence

        for i in range(1, byGrade + 1):
            fBonus = 0

            if i >= 1 and i <= 5:
                fBonus = floor(wBaseOffence * 0.10)
            elif i >= 6 and i <= 9:
                fBonus = floor(wBaseOffence * 0.15)
            elif i >= 10 and i <= 14:
                fBonus = floor(wBaseOffence * 0.20)
            else:
                fBonus = floor(wBaseOffence * 0.30)

            if fBonus < 1.0:
                fBonus = 1.0

            wFinal += fBonus

        return wFinal

def Dbo_GetFinalDefence(wBaseDefence, byGrade) -> "WORD":
    if ITEM_GRADE_LEVEL_0 == byGrade:
        return wBaseDefence
    else:
        wFinal = wBaseDefence

        for i in range(1, byGrade + 1):
            fBonus = 0

            if i >= 1 and i <= 4:
                fBonus = floor(wBaseDefence * 0.05)
            elif i >= 5 and i <= 9:
                fBonus = floor(wBaseDefence * 0.10)
            elif i >= 10 and i <= 13:
                fBonus = floor(wBaseDefence * 0.15)
            else:
                fBonus = floor(wBaseDefence * 0.20)

            if fBonus < 1.0:
                fBonus = 1.0

            wFinal += fBonus

        return wFinal


def Dbo_GetHoipoiStoneCount(byStoneType, byItemType, byGrade) -> "BYTE":
    # 일반 호이포이 스톤
    byNeedCountBasicWeapon = [2,2,2,4,4,4,6,6,6,8,8,8,10,10,10]
    byNeedCountBasicArmor = [1,1,1,2,2,2,3,3,3,4,4,4,5, 5, 5]
    # 퓨어 호이포이 스톤
    byNeedCountPureWeapon = [2,2,2,4,4,4,6,6,6,8,8,8,10,10,10]
    byNeedCountPureArmor = [1,1,1,2,2,2,3,3,3,4,4,4,5, 5, 5]
    # 블랙 호이포이 스톤
    byNeedCountBlackWeapon = [2,2,2,2,2,4,4,4,4,4,6,6,6, 6, 6]
    byNeedCountBlackArmor = [1,1,1,1,1,2,2,2,2,2,3,3,3, 3, 3]

    # 블랙 호이포이 스톤에 대한 처리
    if ITEM_TYPE_BLACK_STONE == byStoneType:
        byGrade -= 1

    # 그레이드가 잘못된 경우 인밸리드.
    if byGrade < 0 or byGrade >= NTL_ITEM_MAX_GRADE:
        return INVALID_BYTE

    if ITEM_TYPE_WEAPON_FIRST <= byItemType and ITEM_TYPE_WEAPON_LAST >= byItemType:
        if ITEM_TYPE_STONE == byStoneType:
            return byNeedCountBasicWeapon[byGrade]
        if ITEM_TYPE_PURE_STONE == byStoneType:
            return byNeedCountPureWeapon[byGrade]
        if ITEM_TYPE_BLACK_STONE == byStoneType:
            return byNeedCountBlackWeapon[byGrade]
    elif ITEM_TYPE_ARMOR_FIRST <= byItemType and ITEM_TYPE_ARMOR_LAST >= byItemType:
        if ITEM_TYPE_STONE == byStoneType:
            return byNeedCountBasicArmor[byGrade]
        if ITEM_TYPE_PURE_STONE == byStoneType:
            return byNeedCountPureArmor[byGrade]
        if ITEM_TYPE_BLACK_STONE == byStoneType:
            return byNeedCountBlackArmor[byGrade]

    # 여기까지 왔다면 아이템 타입이 잘못되었기 때문임.
    return INVALID_BYTE

def Dbo_GetRepairPay(dwCost, byDur, byCurDur) -> "DWORD":
    fRate = byCurDur / byDur
    if fRate >= 1.0:
        return 0

    dwRepairCost = ((dwCost - (dwCost * fRate)) * 0.69999999)

    if dwRepairCost == 0:
        dwRepairCost = 1

    return dwRepairCost

def Dbo_GetHoipoiMixEXP(bIsSuccess, byMadeLevel, byNeedMixLevel) -> "DWORD":
    if bIsSuccess == False:
        return 0

    #
    # max receive exp = 25
    # lose 5 exp per byMadeLevel and byNeedMixLevel difference. Ex: 1 - 1 = 25 exp, 1 - 2 = 20 exp, 1 - 3 = 15 exp

    byDif = byMadeLevel - byNeedMixLevel
    if byDif >= 5:
        return 0

    return 25 - (byDif * 5)

#-----------------------------------------------------------------------------------
# 아래 함수를
# bool Dbo_SetItemData( sITEM_DATA* const pItemData_Output, sITEM_DATA* const pItemData_Input )
# 로 안한 이유:
# sITEM_DATA의 데이타가 변경되거나 추가될 경우, 작업자에 실수를 컴파일 시점에서 잡기 위함이다.
# 디버깅때 고생말고, 코딩때 고생하자~
# 그래서, 위에처럼 절대 수정하지 말것.
#-----------------------------------------------------------------------------------
def Dbo_SetItemData(pItemData, itemId, itemNo, charId, byPlace, byPosition, byStackcount, byRank, byCurrentDurability, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictType, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool":
    if None == pItemData:
        return False

    pItemData.itemId = itemId
    pItemData.itemNo = itemNo
    pItemData.charId = charId
    pItemData.byPlace = byPlace
    pItemData.byPosition = byPosition
    pItemData.byStackcount = byStackcount
    pItemData.byRank = byRank
    pItemData.byCurrentDurability = byCurrentDurability
    pItemData.bNeedToIdentify = bNeedToIdentify
    pItemData.byGrade = byGrade
    pItemData.byBattleAttribute = byBattleAttribute
    pItemData.byRestrictState = byRestrictType
    pItemData.byDurationType = byDurationType
    pItemData.nUseStartTime = nUseStartTime
    pItemData.nUseEndTime = nUseEndTime

    if None == awchMaker:
        memset( pItemData.awchMaker, 0x00, len(pItemData.awchMaker) )
    else:
        memcpy( pItemData.awchMaker, awchMaker, len( pItemData.awchMaker ) )
        (pItemData.awchMaker)[NTL_MAX_SIZE_CHAR_NAME] = NTL_W('\0')

    if None == aOptionTblidx:
        memset( pItemData.sOptionSet.aOptionTblidx, INVALID_TBLIDX, len( pItemData.sOptionSet.aOptionTblidx ) )
        memset( pItemData.sOptionSet.aRandomOption, INVALID_TBLIDX, len( pItemData.sOptionSet.aRandomOption ) )
    else:
        memcpy( pItemData.sOptionSet.aOptionTblidx, aOptionTblidx, len( pItemData.sOptionSet.aOptionTblidx ) )
        memcpy( pItemData.sOptionSet.aRandomOption, aOptionTblidx, len( pItemData.sOptionSet.aRandomOption ) )

    return True

#-----------------------------------------------------------------------------------
# 아래 함수를
# bool Dbo_SetItemData_NeedToIdentify( sITEM_DATA* const pItemData_Output, sITEM_DATA* const pItemData_Input )
# 로 안한 이유:
# sITEM_DATA의 데이타가 변경되거나 추가될 경우, 작업자에 실수를 컴파일 시점에서 잡기 위함이다.
# 디버깅때 고생말고, 코딩때 고생하자~
# 그래서, 위에처럼 절대 수정하지 말것.
#-----------------------------------------------------------------------------------
def Dbo_SetItemData_CheckNeedToIdentify(pItemData, itemId, itemNo, charId, byPlace, byPosition, byStackcount, byRank, byCurrentDurability, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictType, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool":
    if None == pItemData:
        return False

    pItemData.itemId = itemId
    pItemData.charId = charId
    pItemData.byPlace = byPlace
    pItemData.byPosition = byPosition
    pItemData.bNeedToIdentify = bNeedToIdentify

    if True == pItemData.bNeedToIdentify:
        #미확인 아이템일 경우
        return True

    #확인 아이템일 경우
    pItemData.itemNo = itemNo
    pItemData.byStackcount = byStackcount
    pItemData.byRank = byRank
    pItemData.byCurrentDurability = byCurrentDurability
    pItemData.byGrade = byGrade
    pItemData.byBattleAttribute = byBattleAttribute
    pItemData.byRestrictState = byRestrictType
    pItemData.byDurationType = byDurationType
    pItemData.nUseStartTime = nUseStartTime
    pItemData.nUseEndTime = nUseEndTime

    if None == awchMaker:
        memset( pItemData.awchMaker, 0x00, len(pItemData.awchMaker) )
    else:
        memcpy( pItemData.awchMaker, awchMaker, len( pItemData.awchMaker ) )
        (pItemData.awchMaker)[NTL_MAX_SIZE_CHAR_NAME] = NTL_W('\0')

    if None == aOptionTblidx:
        memset( pItemData.sOptionSet.aOptionTblidx, INVALID_TBLIDX, len( pItemData.sOptionSet.aOptionTblidx ) )
        memset( pItemData.sOptionSet.aRandomOption, INVALID_TBLIDX, len( pItemData.sOptionSet.aRandomOption ) )
    else:
        memcpy( pItemData.sOptionSet.aOptionTblidx, aOptionTblidx, len( pItemData.sOptionSet.aOptionTblidx ) )
        memcpy( pItemData.sOptionSet.aRandomOption, aOptionTblidx, len( pItemData.sOptionSet.aRandomOption ) )

    return True


#-----------------------------------------------------------------------------------
# 아래 함수를
# bool Dbo_SetItemProfile( sITEM_PROFILE* const pItemData_Output, sITEM_PROFILE* const pItemData_Input )
# 로 안한 이유:
# sITEM_PROFILE의 데이타가 변경되거나 추가될 경우, 작업자에 실수를 컴파일 시점에서 잡기 위함이다.
# 디버깅때 고생말고, 코딩때 고생하자~
# 그래서, 위에처럼 절대 수정하지 말것.
#-----------------------------------------------------------------------------------
def Dbo_SetItemProfile(pItemProfile, handle, tblidx, byPlace, byPos, byStackcount, byRank, byCurDur, bNeedToIdentify, byGrade, byBattleAttribute, byRestrictState, awchMaker, aOptionTblidx, byDurationType, nUseStartTime, nUseEndTime) -> "bool":

    if None == pItemProfile:
        return False

    pItemProfile.handle = handle
    pItemProfile.byPlace = byPlace
    pItemProfile.byPos = byPos
    pItemProfile.bNeedToIdentify = bNeedToIdentify

    if True == bNeedToIdentify:
        #미확인 아이템일 경우
        return True

    #확인 아이템일 경우
    pItemProfile.tblidx = tblidx
    pItemProfile.byStackcount = byStackcount
    pItemProfile.byRank = byRank
    pItemProfile.byCurDur = byCurDur
    pItemProfile.byGrade = byGrade
    pItemProfile.byBattleAttribute = byBattleAttribute
    pItemProfile.byRestrictState = byRestrictState
    pItemProfile.byDurationType = byDurationType
    pItemProfile.nUseStartTime = nUseStartTime
    pItemProfile.nUseEndTime = nUseEndTime

    if None == awchMaker:
        memset( pItemProfile.awchMaker, 0x00, len(pItemProfile.awchMaker) )
    else:
        memcpy( pItemProfile.awchMaker, awchMaker, len( pItemProfile.awchMaker ) )
        (pItemProfile.awchMaker)[NTL_MAX_SIZE_CHAR_NAME] = NTL_W('\0')

    if None == aOptionTblidx:
        memset( pItemProfile.sOptionSet.aOptionTblidx, INVALID_TBLIDX, len( pItemProfile.sOptionSet.aOptionTblidx ) )
        memset( pItemProfile.sOptionSet.aRandomOption, INVALID_TBLIDX, len( pItemProfile.sOptionSet.aRandomOption ) )
    else:
        memcpy( pItemProfile.sOptionSet.aOptionTblidx, aOptionTblidx, len( pItemProfile.sOptionSet.aOptionTblidx ) )
        memcpy( pItemProfile.sOptionSet.aRandomOption, aOptionTblidx, len( pItemProfile.sOptionSet.aRandomOption ) )

    return True


def Dbo_CheckClass(byClass, dwNeedClassBitFlag) -> "bool":
    if dwNeedClassBitFlag == 127:  # 127 = for all
        return True

    bIsSecClass = False

    if byClass >= PC_CLASS_2_FIRST:
        bIsSecClass = True

    byFirstClass = 0

    #get first class
    if bIsSecClass == True:
        if byClass == PC_CLASS_STREET_FIGHTER or byClass == PC_CLASS_SWORD_MASTER:
            byFirstClass = PC_CLASS_HUMAN_FIGHTER

        elif byClass == PC_CLASS_CRANE_ROSHI or byClass == PC_CLASS_TURTLE_ROSHI:
            byFirstClass = PC_CLASS_HUMAN_MYSTIC

        elif byClass == PC_CLASS_GUN_MANIA or byClass == PC_CLASS_MECH_MANIA:
            byFirstClass = PC_CLASS_HUMAN_ENGINEER

        elif byClass == PC_CLASS_DARK_WARRIOR or byClass == PC_CLASS_SHADOW_KNIGHT:
            byFirstClass = PC_CLASS_NAMEK_FIGHTER

        elif byClass == PC_CLASS_DENDEN_HEALER or byClass == PC_CLASS_POCO_SUMMONER:
            byFirstClass = PC_CLASS_NAMEK_MYSTIC

        elif byClass == PC_CLASS_ULTI_MA or byClass == PC_CLASS_GRAND_MA:
            byFirstClass = PC_CLASS_MIGHTY_MAJIN

        elif byClass == PC_CLASS_PLAS_MA or byClass == PC_CLASS_KAR_MA:
            byFirstClass = PC_CLASS_WONDER_MAJIN


    if dwNeedClassBitFlag & MAKE_BIT_FLAG(byClass):
        return True

    #check first class if char is second class
    if bIsSecClass == True:
        if dwNeedClassBitFlag & MAKE_BIT_FLAG(byFirstClass):
            return True

    return False

def Dbo_GetAuctionHouseSellFee(dwCost) -> "DWORD":
    fee = 1

    if dwCost == 0:
        return fee

    fee = (dwCost / 100)

    if fee == 0:
        fee = 1

    return fee


def Dbo_GetItemRestrictFlagType(byItemRestrictType, byItemRestrictState) -> "DWORD":
    const int dwArrRestrictFlag[ITEM_RESTRICT_TYPE_MAX][ITEM_RESTRICT_STATE_TYPE_MAX] =

    if byItemRestrictState <= ITEM_RESTRICT_STATE_TYPE_LIMIT or byItemRestrictState >= ITEM_RESTRICT_STATE_TYPE_SEAL:
        if byItemRestrictState < ITEM_RESTRICT_STATE_TYPE_SEAL or byItemRestrictState >= ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
            if byItemRestrictState >= ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
                byItemRestrictType = byItemRestrictState - ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD
                byItemRestrictState = 1
        else:
            byItemRestrictType = 0
            byItemRestrictState = 0
    else:
        byItemRestrictType = byItemRestrictState - 1
        byItemRestrictState = 1

    if byItemRestrictType < 10:
        if byItemRestrictState < 2:
            return dwArrRestrictFlag[byItemRestrictType][byItemRestrictState]


    return INVALID_DWORD

def Dbo_GetRandomOptionSystemEffectRate(byRvType, wMaxValue, byValue, fAttack_Physical_Revision, fAttack_Energy_Revision, fDefence_Physical_Revision, fDefence_Energy_Revision) -> "float":
    fAdjRate = 1.0
    fRetRate = 0.0

    match byRvType:
        case 1:
            fAdjRate = fAttack_Physical_Revision
        case 2:
            fAdjRate = fAttack_Energy_Revision
        case 3:
            fAdjRate = fDefence_Physical_Revision
        case 4:
            fAdjRate = fDefence_Energy_Revision
        case _:
            print("Dbo_GetRandomOptionSystemEffectRate: byRvType %u not found \n", byRvType)
            break

    if fAdjRate == INVALID_FLOAT:
        fAdjRate = 1.0

    fRetRate = ((byValue * wMaxValue) * fAdjRate) / 100.0
    if fRetRate < 1.0:
        fRetRate = 1.0

    return fRetRate

def IsBagContainer(byContainr) -> "bool":
    return byContainr == CONTAINER_TYPE_BAGSLOT

def IsInvenContainer(byContainr) -> "bool":
    return byContainr >= CONTAINER_TYPE_BAG1 and byContainr <= CONTAINER_TYPE_BAG5

def IsEquipContainer(byContainr) -> "bool":
    return byContainr == CONTAINER_TYPE_EQUIP

def IsBankContainer(byContainr) -> "bool":
    return byContainr >= CONTAINER_TYPE_BANKSLOT and byContainr <= CONTAINER_TYPE_BANK4

def IsGuildContainer(byContainr) -> "bool":
    return byContainr >= CONTAINER_TYPE_GUILD1 and byContainr <= CONTAINER_TYPE_GUILD3

def GetBagSlotPositionByContainerType(container) -> "BYTE":
    match container:
        case CONTAINER_TYPE_BAG1:
            return BAGSLOT_POSITION_BAGSLOT_POSITION_0
            break
        case CONTAINER_TYPE_BAG2:
            return BAGSLOT_POSITION_BAGSLOT_POSITION_1
            break
        case CONTAINER_TYPE_BAG3:
            return BAGSLOT_POSITION_BAGSLOT_POSITION_2
            break
        case CONTAINER_TYPE_BAG4:
            return BAGSLOT_POSITION_BAGSLOT_POSITION_3
            break
        case CONTAINER_TYPE_BAG5:
            return BAGSLOT_POSITION_BAGSLOT_POSITION_4
            break

        case _:
            return BAGSLOT_POSITION_NONE
            break

    #return BAGSLOT_POSITION_NONE; // Unreachable ~Mateo

def GetContainerTypeByBagSlotPosition(eBagSlotPosition) -> "BYTE":
    match eBagSlotPosition:
        case BAGSLOT_POSITION_BAGSLOT_POSITION_0:
            return CONTAINER_TYPE_BAG1
            break
        case BAGSLOT_POSITION_BAGSLOT_POSITION_1:
            return CONTAINER_TYPE_BAG2
            break
        case BAGSLOT_POSITION_BAGSLOT_POSITION_2:
            return CONTAINER_TYPE_BAG3
            break
        case BAGSLOT_POSITION_BAGSLOT_POSITION_3:
            return CONTAINER_TYPE_BAG4
            break
        case BAGSLOT_POSITION_BAGSLOT_POSITION_4:
            return CONTAINER_TYPE_BAG5
            break
        case _:
            return CONTAINER_TYPE_NONE
            break

    #return CONTAINER_TYPE_NONE; // Unreachable ~Mateo

def GetDisassembleHigherRankRate(byItemRank, byItemNeedMinLevel, byHigherRank, byItemNeedMaxLevel) -> "float":
    return ((byItemRank * byItemNeedMinLevel / byHigherRank * byItemNeedMaxLevel) * 100.0)

def Dbo_NeedToSaveItemCoolTime(byItemCoolTimeGroup) -> "bool":
    bResult: "bool" = None

    match byItemCoolTimeGroup:
        case ITEM_COOL_TIME_GROUP_DH_LP:
            case ITEM_COOL_TIME_GROUP_DH_EP:
                case ITEM_COOL_TIME_GROUP_HOT_LP:
                    case ITEM_COOL_TIME_GROUP_HOT_EP:
                        case ITEM_COOL_TIME_GROUP_DH_RESCUE:
                            case ITEM_COOL_TIME_GROUP_DH_POISON:
                                case ITEM_COOL_TIME_GROUP_DH_STOMACHACHE:
                                    case ITEM_COOL_TIME_GROUP_TELEPORT:
                                        case ITEM_COOL_TIME_GROUP_CB_OFFENCE:
                                            case ITEM_COOL_TIME_GROUP_CB_DEFENCE:
                                                case ITEM_COOL_TIME_GROUP_HOT_FOOD:
                                                    case ITEM_COOL_TIME_GROUP_HOT_DRINK:
                                                        case ITEM_COOL_TIME_GROUR_MASCOT_FOOT:
                                                            bResult = False
        break

        case ITEM_COOL_TIME_GROUP_GIFT_BOX:
            bResult = True
            break

        case ITEM_COOL_TIME_GROUP_TMQ_TIME_PLUS:
            case ITEM_COOL_TIME_GROUP_HLS_SKILL:
                case ITEM_COOL_TIME_GROUP_EVENT_COIN_PLUS:
                    bResult = False
        break

        case ITEM_COOL_TIME_GROUP_LINGER_LP:
            case ITEM_COOL_TIME_GROUP_LINGER_EP:
                bResult = True
        break

        case _:
            bResult = False
            break

    return bResult

def Dbo_GetItemCategoryByItemType(byItemType) -> "BYTE":
    match byItemType:
        case ITEM_TYPE_GLOVE:
            case ITEM_TYPE_STAFF:
                case ITEM_TYPE_GUN:
                    case ITEM_TYPE_DUAL_GUN:
                        return DBO_ITEM_CATEGORY_MAIN_WEAPON
                        break

        case ITEM_TYPE_CLAW:
            case ITEM_TYPE_AXE:
                case ITEM_TYPE_SCROLL:
                    case ITEM_TYPE_GEM:
                        case ITEM_TYPE_STICK:
                            case ITEM_TYPE_SWORD:
                                case ITEM_TYPE_FAN:
                                    case ITEM_TYPE_WAND:
                                        case ITEM_TYPE_BAZOOKA:
                                            case ITEM_TYPE_BACK_PACK:
                                                case ITEM_TYPE_INSTRUMENT:
                                                    case ITEM_TYPE_CLUB:
                                                        case ITEM_TYPE_DRUM:
                                                            case ITEM_TYPE_MASK:
                                                                return DBO_ITEM_CATEGORY_SUB_WEAPON
                                                                break

        case ITEM_TYPE_JACKET:
            return DBO_ITEM_CATEGORY_JACKET
            break
        case ITEM_TYPE_PANTS:
            return DBO_ITEM_CATEGORY_PANTS
            break
        case ITEM_TYPE_BOOTS:
            return DBO_ITEM_CATEGORY_BOOTS
            break
        case ITEM_TYPE_NECKLACE:
            return DBO_ITEM_CATEGORY_NECKLACE
            break
        case ITEM_TYPE_EARRING:
            return DBO_ITEM_CATEGORY_EARRING
            break
        case ITEM_TYPE_RING:
            return DBO_ITEM_CATEGORY_RING
            break

        case ITEM_TYPE_COSTUME_SET:
            return DBO_ITEM_CATEGORY_DOGI
            break
        case ITEM_TYPE_COSTUME_HAIR_STYLE:
            return DBO_ITEM_CATEGORY_HAIR
            break
        case ITEM_TYPE_COSTUME_MASK:
            return DBO_ITEM_CATEGORY_MASK
            break
        case ITEM_TYPE_COSTUME_HAIR_ACCESSORY:
            return DBO_ITEM_CATEGORY_RICHNESS
            break
        case ITEM_TYPE_COSTUME_BACK_ACCESSORY:
            return DBO_ITEM_CATEGORY_BACKPACK
            break

        case _:
            return DBO_ITEM_CATEGORY_ETC
            break

def Dbo_GetItemWorth(byItemRank, byItemLevel) -> "float":
    fItemWorthLevel = byItemLevel

    if byItemLevel < 56:
        fItemWorthLevel = byItemLevel + 5.0
    else:
        fItemWorthLevel = byItemLevel + 10.0


    match byItemRank:
        case ITEM_RANK_NOTHING:
            return 0.0
            break
        case ITEM_RANK_NORMAL:
            return pow(pow((fItemWorthLevel * 1.0) * 100.0, 1.5), 0.66666669)
        break
        case ITEM_RANK_SUPERIOR:
            return pow(pow((fItemWorthLevel * 1.1) * 100.0, 1.5), 0.66666669)
        break
        case ITEM_RANK_EXCELLENT:
            return pow(pow((fItemWorthLevel * 2.3) * 100.0, 1.5), 0.66666669)
        break
        case ITEM_RANK_RARE:
            return pow(pow((fItemWorthLevel * 2.8) * 100.0, 1.5), 0.66666669)
        break
        case ITEM_RANK_LEGENDARY:
            return pow(pow((fItemWorthLevel * 3.4) * 100.0, 1.5), 0.66666669)
        break

        case _:
            print("Dbo_GetItemWorth: \"byItemRank\" has a wrong value., byItemRank = %u \n", byItemRank)
            break

    return 0.0

def GetRequiredSealItemNum(byRank, byGrade) -> "BYTE":
    byItemNum = byGrade

    if byRank > ITEM_RANK_SUPERIOR:
        if byRank == ITEM_RANK_EXCELLENT:
            byItemNum += 1
        elif byRank == ITEM_RANK_RARE:
            byItemNum += 2
        elif byRank == ITEM_RANK_LEGENDARY:
            byItemNum += 3

    return byItemNum

def Dbo_GetChargeItemBattleAttributeChange(byRank, byItemLv) -> "DWORD":
    dwFinalCharge = 15000
    nStepCount = (byItemLv - 1) / 10

    if nStepCount:
        for nStep in range(1, nStepCount):
            dwFinalCharge *= 2
        if byRank > 3:
            dwFinalCharge *= 2

    return dwFinalCharge

def Dbo_GetChangeItemBattleAttributeSuccessRate(byAttributePosNum) -> "float":
    if byAttributePosNum == INVALID_BYTE:
        return 20.0

    return 50.0

def Dbo_GetChangeItemBattleAttributeEachRate(byAdditionalAttribute, panEachRate) -> None:
    *panEachRate = 0

    if byAdditionalAttribute == BATTLE_ATTRIBUTE_UNKNOWN:
        for j in range(BATTLE_ATTRIBUTE_HONEST, BATTLE_ATTRIBUTE_COUNT):
            panEachRate[j] = 20
    else:
        for k in range(BATTLE_ATTRIBUTE_HONEST, BATTLE_ATTRIBUTE_COUNT):
            if byAdditionalAttribute == k:
                panEachRate[k] = 24
            else:
                panEachRate[k] = 19

# main weapons, sub weapons and jackets carry a battle attribute that can be changed at the item upgrade npc
def Dbo_CanChangeItemBattleAttribute(byEquipType, byItemType) -> "bool":
    return byEquipType == EQUIP_TYPE_MAIN_WEAPON
    or byEquipType == EQUIP_TYPE_SUB_WEAPON
    or (byEquipType == EQUIP_TYPE_ARMOR and byItemType == ITEM_TYPE_JACKET)

def IsSealItem(byRestrictState) -> "bool":
    return byRestrictState == ITEM_RESTRICT_STATE_TYPE_SEAL

def IsSealing(byRestrictType, byRestrictState, byEquipType) -> "bool":
    #printf("byRestrictType %u byRestrictState %u, byEquipType %u\n", byRestrictType, byRestrictState, byEquipType);
    if byEquipType != EQUIP_TYPE_QUEST and byEquipType != EQUIP_TYPE_UNKNOWN and byEquipType <= EQUIP_TYPE_COSTUME:
        if byRestrictType == ITEM_RESTRICT_TYPE_EQUIP:
            return byRestrictState == ITEM_RESTRICT_STATE_TYPE_LIMIT or byRestrictState == ITEM_RESTRICT_STATE_TYPE_EQUIP

    return False


def CanChangeOption(byEquip_Type, byItemRank, byRestrictState, byNeed_Min_Level) -> "bool":
    if IsSealItem(byRestrictState):
        return False
    elif byItemRank < ITEM_RANK_SUPERIOR or byItemRank > ITEM_RANK_LEGENDARY:
        return False
    elif byEquip_Type != EQUIP_TYPE_MAIN_WEAPON and byEquip_Type != EQUIP_TYPE_SUB_WEAPON and byEquip_Type != EQUIP_TYPE_ARMOR and byEquip_Type != EQUIP_TYPE_ACCESSORY:
        return False
    else:
        fRemainingWorth = Dbo_GetItemWorth(byItemRank, byNeed_Min_Level)

        if fRemainingWorth == 0.0:
            return False

    return True

def GetInsertBeadByDurationType(byItem_Type) -> "bool":
    return byItem_Type == ITEM_TYPE_BEAD

def GetDefaultRestrictState(byRestrictType, byItemType, bActivate) -> "BYTE":
    #printf("byItemType %u, byRestrictType %u\n", byItemType, byRestrictType);

    if bActivate == False:
        ITEM_RESTRICT_STATE_TYPE_NONE

    if byItemType == ITEM_TYPE_DRAGONBALL:  #bind dragon balls (also blank) to character
        return ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET

    match byRestrictType:
        case ITEM_RESTRICT_TYPE_CHARACTER_GET:
            return ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET
        break
        case ITEM_RESTRICT_TYPE_ACCOUNT_GET:
            return ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET
        case ITEM_RESTRICT_TYPE_EQUIP:
            return ITEM_RESTRICT_STATE_TYPE_NONE
        case ITEM_RESTRICT_TYPE_USE:
            return ITEM_RESTRICT_STATE_TYPE_NONE
        case ITEM_RESTRICT_TYPE_DRAGONBALL:
            return ITEM_RESTRICT_STATE_TYPE_DRAGONBALL
        case ITEM_RESTRICT_TYPE_BATTLE_DRAGONBALL:
            return ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL
        case ITEM_RESTRICT_TYPE_QUEST:
            return ITEM_RESTRICT_STATE_TYPE_QUEST
        case ITEM_RESTRICT_TYPE_FOREVER_EQUIP:
            return ITEM_RESTRICT_STATE_TYPE_EQUIP
        case ITEM_RESTRICT_TYPE_FOREVER_CHARACTER_GET:
            return ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET

        case _:
            return ITEM_RESTRICT_STATE_TYPE_NONE

def GetItemTypeGroup(byItemType) -> "BYTE":
    byItemTypeGroup = ITEM_TYPE_GROUP_ETC

    if byItemType >= ITEM_TYPE_WEAPON_FIRST and byItemType <= ITEM_TYPE_WEAPON_LAST:
        byItemTypeGroup = ITEM_TYPE_GROUP_WEAPON
    elif byItemType >= ITEM_TYPE_ARMOR_FIRST and byItemType <= ITEM_TYPE_ARMOR_LAST:
        byItemTypeGroup = ITEM_TYPE_GROUP_ARMOR

    return byItemTypeGroup

def IsValidStateToUseItem(itemIdx, wNeed_State_Bit_Flag, byCurStateId, byCurAspectStateId, qwCurCharCondition, bIsSwimmingState, bIsJumpingState, byAirState) -> "bool":
    if wNeed_State_Bit_Flag == INVALID_WORD:
        return True

    bInitItemStateCheck = False
    qwInvalidItemStateCondition = 0

    if not bInitItemStateCheck:
        #cant use item when char has one of these conditions
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_DIRECT_PLAY))
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_CONFUSED))
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_TERROR))
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_FAKE_DEATH))
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_RABIES))
        BIT_FLAG_SET(qwInvalidItemStateCondition, MAKE_BIT_FLAG64(CHARCOND_DRUNK))

        bInitItemStateCheck = True

    match wNeed_State_Bit_Flag:
        case 1:  #only use-able when NOT transformed (items like super saiyan pot, vehicle have this)
            if BIT_FLAG_TEST(qwInvalidItemStateCondition, qwCurCharCondition) == True:  #check if forbidden char conditions are set
                return False

            if byCurStateId == CHARSTATE_KEEPING_EFFECT:
                return False

            if byCurAspectStateId != ASPECTSTATE_INVALID:  #check if transformed ( If we dont have this check, then we have issues using vehicle while transformed )
                return False

            if byAirState == AIR_STATE_ON:
                return False

            if bIsSwimmingState or bIsJumpingState:
                return False
        break

        case 3:  #only use-able while standing (items like food have this)
            if byCurStateId != CHARSTATE_STANDING and byCurStateId != CHARSTATE_SITTING:
                return False

            if byAirState == AIR_STATE_ON:
                return False

            if bIsSwimmingState or bIsJumpingState:
                return False
        break

        case 15:  #used by items like pet feed, bitter tea(dodge pot) exp bonus, lp/ep recover
            if itemIdx == 200309:  #bitter tea
                if BIT_FLAG_TEST(qwInvalidItemStateCondition, qwCurCharCondition) == True:  #check if forbidden char conditions are set
                    return False

                if byAirState == AIR_STATE_ON:
                    return False

                if byCurStateId == CHARSTATE_STUNNED or byCurStateId == CHARSTATE_SLEEPING or byCurStateId == CHARSTATE_PARALYZED:
                    return False
            elif itemIdx == 200310:  # turtle book
                if BIT_FLAG_TEST(qwInvalidItemStateCondition, qwCurCharCondition) == True:  #check if forbidden char conditions are set
                    return False

                if byAirState == AIR_STATE_ON:
                    return False

                if byCurStateId == CHARSTATE_STUNNED or byCurStateId == CHARSTATE_SLEEPING or byCurStateId == CHARSTATE_PARALYZED:
                    return False
        break

        case 31:  #used by flying scroll

        break

        case _:
            print("IsValidStateToUseItem: %u wNeed_State_Bit_Flag not used \n", wNeed_State_Bit_Flag)
            break

    return True
