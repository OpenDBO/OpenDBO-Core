# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/item.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/item.cpp` (1790 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from item import *  # noqa: F403 (it is fine)
from GameServer import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from CPlayer import *  # noqa: F403 (it is fine)
from Monster import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from ItemPet import *  # noqa: F403 (it is fine)
from NtlPacketGQ import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketGT import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainerManager import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from QuestProbabilityTable import *  # noqa: F403 (it is fine)
from ItemRecipeTable import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from TimeLeapDungeon import *  # noqa: F403 (it is fine)
from TriggerObject import *  # noqa: F403 (it is fine)
from WpsAlgoObject import *  # noqa: F403 (it is fine)
from NtlNavi import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from SpellAreaChecker import *  # noqa: F403 (it is fine)
from ItemOptionTable import *  # noqa: F403 (it is fine)


def __init__(self):
    hHandle = INVALID_HOBJECT
    item_data.itemNo = 0
    item_data.itemId = 0
    ZeroMemory(item_data.awchMaker, NTL_MAX_SIZE_CHAR_NAME + 1)
    m_pOwner = None
    memset(item_data, None, len(sITEM_DATA))

    m_pProto = None

    item_data.itemId = INVALID_ITEMID

    m_bEquipped = False
    m_bTrading = False
    m_bIsLocked = False

    m_byKeyPlace = INVALID_BYTE
    m_byKeyPos = INVALID_BYTE
    m_byApplyTargetCount = INVALID_BYTE
    memset(m_ahApplyTarget, INVALID_HOBJECT, len(m_ahApplyTarget))
    m_pUseItemTbldat = None

def __del__(self):
    SetLocked(True)
    if not IsTrading() and GetID() != INVALID_HOBJECT:
        g_pObjectManager.DeleteUID(GetID())


#set item tbldat
def SetTbldat(self, table) -> None:
    m_pProto = table

#trade item
def TradeItem(self, newowner) -> "bool":
    app = g_pApp

    std.pair<BYTE, BYTE> inv = newowner.GetPlayerItemContainer().GetEmptyInventory()

    if inv.first != INVALID_BYTE:
        SetID(g_pObjectManager.CreateUID())
        g_pItemManager.AddItem(self)
        SetTrading(True)

        SetPlace(inv.first)
        SetPos(inv.second)

        newowner.GetPlayerItemContainer().AddReservedInventory(inv.first, inv.second)

        return True
    else:
        ERR_LOG(LOG_USER, "Couldnt create item for player %u. No free slot found", newowner.GetCharID())

    return False


#set count
def SetCount(self, byCount, bIsNew=False*/, bQuery=False*/, bSendPacket=True*/) -> "bool":
    app = g_pApp
    bymaxstack = m_pProto.byMax_Stack

    item_data.byStackcount = byCount < bymaxstack ? byCount : bymaxstack

    if item_data.byStackcount == 0:
        if m_pOwner:
            if IsBagContainer(GetPlace()) and IsBag():
                m_pOwner.GetPlayerItemContainer().RemoveActiveBag(GetPos())

            #del from map
            m_pOwner.GetPlayerItemContainer().RemoveItem(GetPlace(), GetID())

            #query
            if bQuery:
                CNtlPacket packet2(len(sGQ_ITEM_DELETE_REQ))
                res2 = packet2.GetPacketData()
                res2.wOpCode = GQ_ITEM_DELETE_REQ
                res2.charId = m_pOwner.GetCharID()
                res2.itemId = GetItemID()
                res2.handle = GetID()
                res2.byPlace = GetPlace()
                res2.byPos = GetPos()
                packet2.SetPacketLen(len(sGQ_ITEM_DELETE_REQ))
                app.SendTo(app.GetQueryServerSession(), packet2)

            if bSendPacket:
                #delete item packet
                CNtlPacket packet(len(sGU_ITEM_DELETE))
                res = packet.GetPacketData()
                res.wOpCode = GU_ITEM_DELETE
                res.hSrcItem = GetID()
                res.bySrcPlace = GetPlace()
                res.bySrcPos = GetPos()
                packet.SetPacketLen(len(sGU_ITEM_DELETE))
                app.Send(m_pOwner.GetClientSessionID(), packet)

        #destroy item
        g_pItemManager.DestroyItem(self)

        return True
    elif m_pOwner:
        if bSendPacket:
            #send item update packet
            CNtlPacket packet(len(sGU_ITEM_STACK_UPDATE))
            res = packet.GetPacketData()
            res.wOpCode = GU_ITEM_STACK_UPDATE
            res.bIsNew = bIsNew
            res.byStack = item_data.byStackcount
            res.hItemHandle = GetID()
            packet.SetPacketLen(len(sGU_ITEM_STACK_UPDATE))
            app.Send(m_pOwner.GetClientSessionID(), packet)

        #query
        if bQuery:
            CNtlPacket packet2(len(sGQ_ITEM_STACK_UPDATE_REQ))
            res2 = packet2.GetPacketData()
            res2.wOpCode = GQ_ITEM_STACK_UPDATE_REQ
            res2.handle = m_pOwner.GetID()
            res2.charId = m_pOwner.GetCharID()
            res2.itemId = GetItemID()
            res2.hItem = GetID()
            res2.byPlace = GetPlace()
            res2.byPos = GetPos()
            res2.byStackCount = item_data.byStackcount
            packet2.SetPacketLen(len(sGQ_ITEM_STACK_UPDATE_REQ))
            app.SendTo(app.GetQueryServerSession(), packet2)

        return True

    return False
#remove from character
def RemoveFromCharacter(self) -> "CItem":
    if not m_pOwner:
        ERR_LOG(LOG_USER, "owner null")
        return (self)

    CNtlPacket packet(len(sGU_ITEM_DELETE))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_DELETE
    res.hSrcItem = GetID()
    res.bySrcPlace = GetPlace()
    res.bySrcPos = GetPos()
    packet.SetPacketLen(len(sGU_ITEM_DELETE))
    g_pApp.Send(m_pOwner.GetClientSessionID(), packet)

    #del from map
    m_pOwner.GetPlayerItemContainer().RemoveItem(GetPlace(), GetID())

    m_pOwner = None
    item_data.byPlace = item_data.byPosition = 0

    return (self)

#add to character
def AddToCharacter(self, pPlayer) -> "bool":
    m_pOwner = pPlayer
    item_data.charId = pPlayer.GetCharID()

    pPlayer.GetPlayerItemContainer().AddItem(self)

    return True

#set durability
def UpdateDurability(self, byDur) -> None:
    app = g_pApp

    item_data.byCurrentDurability = byDur

    CNtlPacket packet(len(sGU_ITEM_DUR_UPDATE))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_DUR_UPDATE
    res.byDur = byDur
    res.hItemHandle = GetID()
    packet.SetPacketLen( len(sGU_ITEM_DUR_UPDATE) )
    app.Send(m_pOwner.GetClientSessionID() , packet )

def IsExpired(self) -> "bool":
    app = g_pApp

    if item_data.byDurationType != eDURATIONTYPE_FLATSUM:
        return False

    return app.GetTime() >= item_data.nUseEndTime

def IsLocked(self, bCheckEquipped=True*/) -> "bool":
    if m_bIsLocked or m_bTrading:
        return True

    if bCheckEquipped and m_bEquipped:
        return True

    return False

def SetItemData(self, pData, itemId) -> None:
    NTL_SAFE_WCSCPY(item_data.awchMaker, pData.awchMaker)
    item_data.bNeedToIdentify = False
    item_data.byBattleAttribute = BATTLE_ATTRIBUTE_NONE
    item_data.byCurrentDurability = pData.byCurrentDurability
    item_data.byDurationType = pData.byDurationType
    item_data.byGrade = pData.byGrade
    item_data.byPlace = pData.byPlace
    item_data.byPosition = pData.byPos
    item_data.byRank = pData.byRank
    item_data.byRestrictState = pData.byRestrictState
    item_data.byStackcount = pData.byStack
    #item_data.charId = //this is set inside function AddToCharacter
    item_data.itemId = itemId
    item_data.itemNo = pData.tblItem
    item_data.nUseEndTime = pData.nUseEndTime
    item_data.nUseStartTime = pData.nUseStartTime
    memcpy(item_data.sOptionSet, pData.sOptionSet, len(pData.sOptionSet))

def GenerateOptionSet(self, bEnchantAble) -> None:
    item_data.sOptionSet.Init()

    if bEnchantAble:
        if GetRank() < ITEM_RANK_SUPERIOR or GetRank() > ITEM_RANK_LEGENDARY:
            return
        if GetTbldat().byItem_Type > ITEM_TYPE_RING:
            return

        #CREATE RANDOM OPTION
        fRemainingWorth = Dbo_GetItemWorth(GetRank(), m_pProto.byNeed_Min_Level)
        flag: "CNtlBitFlagManager" = None
        flag.Create(256)

        for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
            #	printf("%u | item worth %f GetRank() %u %u\n", GetTblidx(), fRemainingWorth, GetRank(), m_pProto.byRank);
            if not g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(GetTbldat(), item_data.byRank, i == 0, i == NTL_MAX_SYSTEM_EFFECT_COUNT - 1, flag, fRemainingWorth, item_data.sOptionSet.aRandomOption[i]):
                break
    else:
        #SET DEFINED OPTION
        if CanHaveOption() and GetOptionTblidx() != INVALID_TBLIDX:
            item_data.sOptionSet.aOptionTblidx[0] = GetOptionTblidx()

def GenerateOptionSet(self, bEnchantAble, pTbldat, pItemData) -> None:
    pItemData.sOptionSet.Init()

    if bEnchantAble:
        if CanChangeOption(pTbldat.byEquip_Type, pItemData.byRank, pItemData.byRestrictState, pTbldat.byNeed_Min_Level) == False:
            return

        #CREATE RANDOM OPTION
        fRemainingWorth = Dbo_GetItemWorth(pItemData.byRank, pTbldat.byNeed_Min_Level)
        flag: "CNtlBitFlagManager" = None
        flag.Create(256)

        for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
            #	printf("%u | item worth %f GetRank() %u %u\n", GetTblidx(), fRemainingWorth, GetRank(), m_pProto.byRank);
            if not g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(pTbldat, pItemData.byRank, i == 0, i == NTL_MAX_SYSTEM_EFFECT_COUNT - 1, flag, fRemainingWorth, pItemData.sOptionSet.aRandomOption[i]):
                break
    else:
        #SET DEFINED OPTION
        if pTbldat.bIsCanHaveOption and pTbldat.Item_Option_Tblidx != INVALID_TBLIDX:
            pItemData.sOptionSet.aOptionTblidx[0] = pTbldat.Item_Option_Tblidx

def SetOptionSet(self, rSet) -> None:
    memcpy(item_data.sOptionSet, rSet, len(sITEM_OPTION_SET))

def ChangeOption(self, wOptionIndex, pTbldat, byRank, sOptionSet) -> "bool":
    fRemainingWorth = Dbo_GetItemWorth(byRank, pTbldat.byNeed_Min_Level)

    if fRemainingWorth == 0.0:
        return False

    flag: "CNtlBitFlagManager" = None
    flag.Create(256)

    if wOptionIndex == INVALID_WORD:  #brown box. Re-roll all options
        sOptionSet.Init()  #reset all

        for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
            g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(pTbldat, byRank, i == 0, i == NTL_MAX_SYSTEM_EFFECT_COUNT - 1, flag, fRemainingWorth, sOptionSet.aRandomOption[i])
    else:  #silver box. Keep the selected attrbute but random stat
        sOptionSet.Init()  #reset all

        sOptionSet.aRandomOption[0].optionValue = 0
        sOptionSet.aRandomOption[0].wOptionIndex = wOptionIndex

        for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
            g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(pTbldat, byRank, i == 0, i == NTL_MAX_SYSTEM_EFFECT_COUNT - 1, flag, fRemainingWorth, sOptionSet.aRandomOption[i])

        if sOptionSet.aRandomOption[0].optionValue == 0:  #selected option is not valid for this item
            return False

    return True

def CanTrade(self) -> "bool":
    if IsLocked():
        return False

    if NeedToIdentify() == False and GetRestrictState() != ITEM_RESTRICT_STATE_TYPE_SEAL:
        if BIT_FLAG_TEST(GetTbldat().wFunction_Bit_Flag, ITEM_FUNC_BIT_FLAG_TRADE_FORBIDDEN):
            return False
        elif GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
            return False

        elif GetDurationtype() != eDURATIONTYPE_NORMAL:
            return False

    if GetPlace() < CONTAINER_TYPE_BAG1 or GetPlace() > CONTAINER_TYPE_BAG5:
        return False

    return True

def CanSell(self) -> "bool":
    if IsLocked():
        return False

    if GetGrade() > 0:
        return False

    if GetTbldat().byEquip_Type == EQUIP_TYPE_COSTUME:
        return False

    if not NeedToIdentify():
        if BIT_FLAG_TEST(GetTbldat().wFunction_Bit_Flag, ITEM_FUNC_BIT_FLAG_SELL_FORBIDDEN):
            return False

        elif GetDurationtype() != eDURATIONTYPE_NORMAL:
            return False

    return True

def CanAuctionhouse(self) -> "bool":
    if NeedToIdentify():
        return False

    return CanTrade()  #if cant trade then we cant put into auctionhouse !

def CanMail(self) -> "bool":
    return CanTrade()  #if cant trade then we cant put into mail !

def CanPrivateshop(self) -> "bool":
    return CanTrade()  #if cant trade then we cant put into private shop !

def CanDelete(self) -> "bool":
    if IsLocked() or BIT_FLAG_TEST(GetTbldat().wFunction_Bit_Flag, ITEM_FUNC_BIT_FLAG_DELETE_FORBIDDEN):
        return False

    return True

def CanWarehouse(self, bIsSharedBank) -> "bool":
    if IsLocked():
        return False

    elif not NeedToIdentify():
        if BIT_FLAG_TEST(GetTbldat().wFunction_Bit_Flag, ITEM_FUNC_BIT_FLAG_STORE_FORBIDDEN):
            return False

        elif GetDurationtype() != eDURATIONTYPE_NORMAL:
            return False

        elif GetTblidx() >= 200041 and GetTblidx() <= 200048:  # 1-7 Star Event Dragon Ball
            return False

        if bIsSharedBank:
            if GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_USE or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
                return False

    if GetPlace() == CONTAINER_TYPE_BAGSLOT:
        return False

    return True

def CanDojowarehouse(self) -> "bool":
    if GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_USE or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        return False

    return CanWarehouse(False)  #if cant put in normal warehouse then cant put into dojo warehouse

def CanGuildWarehouse(self) -> "bool":
    if GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_LIMIT or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_CHARACTER_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_ACCOUNT_GET or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_USE or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_BATTLE_DRAGONBALL or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_QUEST or GetRestrictState() == ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD:
        return False

    return CanWarehouse(False)  #if cant put in normal warehouse then cant put into dojo warehouse


def UseItem(self, byKeyPlace, byKeyPos, byApplyTargetCount, ahApplyTarget, pUseItemTbldat, hTarget) -> None:
    m_byKeyPlace = byKeyPlace
    m_byKeyPos = byKeyPos

    m_pUseItemTbldat = pUseItemTbldat

    UseItemCheckTarget(hTarget, byApplyTargetCount, ahApplyTarget)

    if pUseItemTbldat.dwCastingTimeInMilliSecs > 0:
        SetLocked(True)

        fCastingTime = pUseItemTbldat.dwCastingTimeInMilliSecs

        if m_pOwner.GetCharAtt().GetCastingTimeChangePercent() != 0.0:
            fCastingTime += fCastingTime * m_pOwner.GetCharAtt().GetCastingTimeChangePercent() / 100.0

        m_pOwner.SendCharStateItemCasting(fCastingTime, fCastingTime, GetTblidx(), hTarget)
    else:  #if no casting then use immidiently
        Cast()

def UseItemCheckTarget(self, hAppointTargetHandle, byApplyTargetCount, ahApplyTarget) -> None:
    m_byApplyTargetCount = byApplyTargetCount

    if m_byApplyTargetCount == 0 and m_pUseItemTbldat.byApply_Target != DBO_SKILL_APPLY_TARGET_SELF:  # required for item to resurrect a single party member
        m_byApplyTargetCount = 1
        ahApplyTarget[0] = hAppointTargetHandle
    #printf("m_byApplyTargetCount:%u, byApplyTargetCount:%u, byApply_Target:%u \n", m_byApplyTargetCount, byApplyTargetCount, m_pUseItemTbldat->byApply_Target);
    rSpellAreaChecker: "CSpellAreaChecker" = None
    rSpellAreaChecker.Create()

    pAppointTarget = None
    #printf("m_pUseItemTbldat->byAppoint_Target: %u \n", m_pUseItemTbldat->byAppoint_Target);
    if m_pUseItemTbldat.byAppoint_Target == DBO_SKILL_APPOINT_TARGET_SELF:
        if m_byApplyTargetCount <= 1:
            m_byApplyTargetCount = 1
            m_ahApplyTarget[0] = m_pOwner.GetID()

            return

    if m_pUseItemTbldat.byApply_Target == DBO_SKILL_APPLY_TARGET_ANY:  # trigger object
        pAppointTarget = m_pOwner.GetCurWorld().FindStaticObject(hAppointTargetHandle)

        if pAppointTarget:
            m_byApplyTargetCount = 1
            m_ahApplyTarget[0] = hAppointTargetHandle

            return
    else:
        pAppointTarget = (hAppointTargetHandle == INVALID_HOBJECT) ? m_pOwner : g_pObjectManager.GetChar(hAppointTargetHandle)

    if pAppointTarget == None:
        m_byApplyTargetCount = 0
        return

    rSpellAreaChecker.PrepareForSelection(m_pOwner, pAppointTarget, m_pUseItemTbldat.byApply_Range, m_pUseItemTbldat.byApply_Area_Size_1, m_pUseItemTbldat.byApply_Area_Size_2)

    targetList: "sSKILL_TARGET_LIST" = None

    for i in range(0, m_byApplyTargetCount):
        pTarget = g_pObjectManager.GetChar(ahApplyTarget[i])
        if not pTarget or not pTarget.IsInitialized() or pTarget.GetCurWorld() == None:
            continue

        match m_pUseItemTbldat.byApply_Target:
            case DBO_SKILL_APPLY_TARGET_SELF:
                targetList.AddTarget(m_pOwner.GetID())
            break
            case DBO_SKILL_APPLY_TARGET_ENEMY:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None) and m_pOwner.IsInRange(pTarget, m_pUseItemTbldat.fUse_Range_Max + 10.) == True:
                    targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ALLIANCE:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None) and m_pOwner.IsInRange(pTarget, m_pUseItemTbldat.fUse_Range_Max + 10.) == True:
                    if pTarget.IsNPC():
                        targetList.AddTarget(ahApplyTarget[i])
                    elif pTarget.IsPC():
                        pPcTarget = pTarget

                        if pPcTarget.GetPcIsFreeBattle() == False and pPcTarget.IsPvpZone() == False:
                            targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_PARTY:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None) and m_pOwner.IsInRange(pTarget, m_pUseItemTbldat.fUse_Range_Max + 10.) == True:
                    if pTarget.IsPC() and pTarget.GetPartyID() != INVALID_PARTYID and pTarget.GetPartyID() == m_pOwner.GetPartyID():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_MOB_PARTY:
                ERR_LOG(LOG_SYSTEM, "DBO_SKILL_APPLY_TARGET_MOB_PARTY dont know. GetTblidx %u", GetTblidx())
            break

            case DBO_SKILL_APPLY_TARGET_SUMMON:
                if pTarget.IsSummonPet():
                    targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_NPC:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None) and m_pOwner.IsInRange(pTarget, m_pUseItemTbldat.fUse_Range_Max + 10.) == True:
                    if pTarget.IsNPC():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_MOB:
                if rSpellAreaChecker.IsObjectInApplyRange(pTarget, None) and m_pOwner.IsInRange(pTarget, m_pUseItemTbldat.fUse_Range_Max + 10.) == True:
                    if pTarget.IsMonster():
                        targetList.AddTarget(ahApplyTarget[i])
            break

            case DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE:
                ERR_LOG(LOG_SYSTEM, "DBO_SKILL_APPLY_TARGET_ANY_ALLIANCE dont know. Skill id %u", GetTblidx())
            break

            case _:
                ERR_LOG(LOG_SYSTEM, "fail : switch( m_pUseItemTbldat->byApply_Target(%u) )", m_pUseItemTbldat.byApply_Target)
            break

    m_byApplyTargetCount = targetList.byTargetCount
    #printf("targetList.byTargetCount: %u \n", targetList.byTargetCount);
    memcpy(m_ahApplyTarget, targetList.ahTarget, len(m_ahApplyTarget))


def Cast(self) -> None:
    app = g_pApp

    m_pOwner.SetItemCast(INVALID_HOBJECT)
    SetLocked(False)

    CNtlPacket packet(len(sGU_CHAR_ACTION_ITEM))
    res = packet.GetPacketData()
    res.wOpCode = GU_CHAR_ACTION_ITEM
    res.handle = m_pOwner.GetID()
    res.wResultCode = GAME_SUCCESS
    res.dwLpEpEventId = g_pObjectManager.AcquireLpEpEventID()
    res.itemTblidx = GetTblidx()

    pKeyItem = None
    if m_byKeyPlace != INVALID_BYTE and m_byKeyPos != INVALID_BYTE:
        pKeyItem = m_pOwner.GetPlayerItemContainer().GetItem(m_byKeyPlace, m_byKeyPos)


    bAddBuff = True
    i = 0
    bySkillResultCount = 0

    effectCode = [None] * NTL_MAX_EFFECT_IN_ITEM  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_ITEM]
    effectCode[0] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(m_pUseItemTbldat.aSystem_Effect[0])
    effectCode[1] = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(m_pUseItemTbldat.aSystem_Effect[1])

    buffInfo: "sBUFF_INFO" = None
    buffInfo.buffIndex = INVALID_BYTE
    buffInfo.sourceTblidx = GetTblidx()
    buffInfo.dwTimeRemaining = m_pUseItemTbldat.dwKeepTimeInMilliSecs
    buffInfo.dwInitialDuration = m_pUseItemTbldat.dwKeepTimeInMilliSecs
    buffInfo.bySourceType = DBO_OBJECT_SOURCE_ITEM

    while True:  # was: for(; i < m_byApplyTargetCount; i++)  TODO(snake): figure out what this loop does
        bSuccess = True

        for e in range(0, NTL_MAX_EFFECT_IN_SKILL):
            if effectCode[e] == INVALID_SYSTEM_EFFECT_CODE:
                break
            #	printf("CItem::Cast(): effectCode[e] %u \n", effectCode[e]);
            match effectCode[e]:
                case ACTIVE_DIRECT_HEAL:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)

                        res.aSkillResult[bySkillResultCount].effectResult[e].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT

                        if m_pUseItemTbldat.abySystem_Effect_Type[e] == SYSTEM_EFFECT_APPLY_TYPE_MAX_LP:
                            res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Lp = (pTarget.GetMaxLP() * m_pUseItemTbldat.aSystem_Effect_Value[e] / 100)
                            m_pOwner.UpdateCurLP(res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Lp, True, False)
                        else:
                            res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Lp = (m_pUseItemTbldat.aSystem_Effect_Value[e])
                            m_pOwner.UpdateCurLP(m_pUseItemTbldat.aSystem_Effect_Value[e], True, False)
                break

                case ACTIVE_DIRECT_EP_HEAL:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)

                        res.aSkillResult[bySkillResultCount].effectResult[e].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT

                        if m_pUseItemTbldat.abySystem_Effect_Type[e] == SYSTEM_EFFECT_APPLY_TYPE_MAX_EP:
                            res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Ep = (pTarget.GetMaxEP() * m_pUseItemTbldat.aSystem_Effect_Value[e] / 100)
                            m_pOwner.UpdateCurEP(res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Ep, True, False)
                        else:
                            res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Ep = m_pUseItemTbldat.aSystem_Effect_Value[e]
                            m_pOwner.UpdateCurEP(m_pUseItemTbldat.aSystem_Effect_Value[e], True, False)
                break

                case ACTIVE_HEAL_OVER_TIME:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)

                        res.aSkillResult[bySkillResultCount].effectResult[e].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT

                        buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT
                        buffInfo.aBuffParameter[e].buffParameter.dwRemainTime = m_pUseItemTbldat.dwKeepTimeInMilliSecs

                        res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Lp = m_pUseItemTbldat.aSystem_Effect_Value[e]

                        if not m_pOwner.IsSitting():  #Bug fix. When player use emote and then HOT item the client dont send sUG_CHAR_TOGG_SITDOWN packet to server.
                            m_pOwner.GetStateManager().ChangeCharState(CHARSTATE_SITTING, None, True)

                        buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                break

                case ACTIVE_EP_OVER_TIME:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)
                        res.aSkillResult[bySkillResultCount].effectResult[e].eResultType = DBO_SYSTEM_EFFECT_RESULT_TYPE_DH_HOT

                        buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_HOT
                        buffInfo.aBuffParameter[e].buffParameter.dwRemainTime = m_pUseItemTbldat.dwKeepTimeInMilliSecs

                        res.aSkillResult[bySkillResultCount].effectResult[e].DH_HOT_fHealAmount_Ep = m_pUseItemTbldat.aSystem_Effect_Value[e]

                        if not m_pOwner.IsSitting():  #Bug fix. When player use emote and then HOT item the client dont send sUG_CHAR_TOGG_SITDOWN packet to server.
                            m_pOwner.GetStateManager().ChangeCharState(CHARSTATE_SITTING, None, True)

                        buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                break

                case ACTIVE_TELEPORT_BIND:
                    if m_pOwner.GetCurWorld() != None and m_pOwner.GetCurWorld().GetRuleType() == GAMERULE_NORMAL:
                        if m_pOwner.GetDragonballScrambleBallFlag() == 0:
                            CNtlVector vBindLoc(m_pOwner.GetBindLoc())
                            m_pOwner.StartTeleport(vBindLoc, m_pOwner.GetCurDir(), m_pOwner.GetBindWorldID(), TELEPORT_TYPE_TELEPOPO)
                        else:
                            res.wResultCode = GAME_CAN_NOT_TELEPORT
                    else:
                        res.wResultCode = GAME_ITEM_CANT_USE_NOW
                break

                case ACTIVE_POISON_CURE:
                    if m_pOwner.GetStateManager().IsCharCondition(CHARCOND_POISON):
                        if Dbo_CheckProbabilityF(m_pUseItemTbldat.aSystem_Effect_Value[e]):
                            m_pOwner.GetBuffManager().EndBuff(ACTIVE_POISON)
                break

                case ACTIVE_STOMACHACHE_CURE:
                    if m_pOwner.GetStateManager().IsCharCondition(CHARCOND_STOMACHACHE):
                        if Dbo_CheckProbabilityF(m_pUseItemTbldat.aSystem_Effect_Value[e]):
                            m_pOwner.GetBuffManager().EndBuff(ACTIVE_STOMACHACHE)
                break

                case ACTIVE_PARALYZE_CURE:
                    if m_pOwner.GetCharStateID() == CHARSTATE_PARALYZED:
                        if Dbo_CheckProbabilityF(m_pUseItemTbldat.aSystem_Effect_Value[e]):
                            m_pOwner.GetBuffManager().EndBuff(ACTIVE_PARALYZE)

                break

                case ACTIVE_SUPER_SAIYAN:
                    case ACTIVE_PURE_MAJIN:
                        case ACTIVE_GREAT_NAMEK:
                            if m_pOwner.CanTransform(effectCode[e], m_pUseItemTbldat.aSystem_Effect_Value[e], False):
                                buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT
                                buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]

                                nOldMaxLP = m_pOwner.GetMaxLP()
                                wOldMaxEP = m_pOwner.GetMaxEP()

                                m_pOwner.GetBuffManager().RegisterSubBuff(buffInfo, effectCode, m_pOwner.GetID(), m_pUseItemTbldat.byBuff_Group, res.wResultCode, m_pUseItemTbldat.abySystem_Effect_Type)

                                if m_pOwner.GetMaxLP() - nOldMaxLP > 0:
                                    m_pOwner.UpdateCurLP(m_pOwner.GetMaxLP() - nOldMaxLP, True, False)

                                if m_pOwner.GetMaxEP() - wOldMaxEP > 0:
                                    m_pOwner.UpdateCurEP(m_pOwner.GetMaxEP() - wOldMaxEP, True, False)

                                res.aSkillResult[bySkillResultCount].effectResult[e].fResultValue = buffInfo.aBuffParameter[e].buffParameter.fParameter
                            else:
                                res.wResultCode = GAME_SKILL_ALREADY_TRANSFORMED
                break

                case ACTIVE_RP_UP:
                    res.aSkillResult[bySkillResultCount].effectResult[e].fResultValue = m_pUseItemTbldat.aSystem_Effect_Value[e]
                    m_pOwner.UpdateCurRP(m_pUseItemTbldat.aSystem_Effect_Value[e], True, False)
                break

                case ACTIVE_RESCUE:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)

                        if pTarget.GetCharStateID() == CHARSTATE_FAINTING:
                            if pTarget.IsPC():
                                if pTarget.GetCurWorld() and pTarget.GetCurWorld().GetRuleType() != GAMERULE_RANKBATTLE and pTarget.GetCurWorld().GetRuleType() != GAMERULE_MINORMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_MAJORMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_FINALMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_CCBATTLEDUNGEON:
                                    pTarget.Revival(pTarget.GetCurLoc(), pTarget.GetWorldID(), REVIVAL_TYPE_RESCUED)
                                    pTarget.UpdateCurLP(m_pUseItemTbldat.aSystem_Effect_Value[e], True, False)
                                else:
                                    res.wResultCode = GAME_ITEM_CANT_USE_INVALID_WORLD
                            else:
                                res.wResultCode = GAME_ITEM_USE_ONLY_PLYAER
                        else:
                            res.wResultCode = GAME_ITEM_USEFUL_ONLY_WHEN_FAINTING
                    else:
                        res.wResultCode = GAME_FAIL
                break

                case ACTIVE_QUEST_TRIGGER:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)

                        qId = m_pUseItemTbldat.aSystem_Effect_Value[e]

                        if g_pTriggerManager.FindQuestFromTS(qId) == None:
                            res.wResultCode = GAME_QUEST_NOT_EXIST
                        elif m_pOwner.GetQuests().CheckQuestCounter(qId) == False:
                            res.wResultCode = GAME_QUEST_COUNT_OVER
                        elif m_pOwner.GetQuests().GetQuestProgress(qId) != None:
                            res.wResultCode = GAME_QUEST_ALREADY_EXIST
                        else:
                            CNtlPacket itemUsePacket(len(sGU_TS_EXCUTE_TRIGGER))
                            iuRes = itemUsePacket.GetPacketData()
                            iuRes.wOpCode = GU_TS_EXCUTE_TRIGGER
                            iuRes.hExcuteItem = GetID()
                            iuRes.tId = m_pUseItemTbldat.aSystem_Effect_Value[e]
                            iuRes.byTsType = TS_TYPE_QUEST_CS
                            itemUsePacket.SetPacketLen(len(sGU_TS_EXCUTE_TRIGGER))
                            pTarget.SendPacket(itemUsePacket)
                    else:
                        res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                break

                case ACTIVE_OBJECT_TRIGGER:
                    obj = m_pOwner.GetCurWorld().FindStaticObject(m_ahApplyTarget[i])
                    if obj and BIT_FLAG_TEST(obj.GetSubState(), TOBJECT_SUBSTATE_FLAG_SHOW):
                        if obj.IsBeingExecuted() == False:
                            if m_pOwner.IsInRange(obj.GetCurLoc(), 10.):
                                if m_pOwner.GetAspectStateId() == ASPECTSTATE_VEHICLE:
                                    m_pOwner.EndVehicle(GAME_VEHICLE_END_BY_FORCED)

                                m_pOwner.SetUseItemToExcuteTriggerObject(True)

                                if obj.StartExecuting(m_pOwner, True, m_pUseItemTbldat.aSystem_Effect_Value[e]) == False:
                                    res.wResultCode = GAME_FAIL

                                m_pOwner.SetUseItemToExcuteTriggerObject(False)
                            else:
                                res.wResultCode = GAME_TARGET_TOO_FAR
                        else:
                            res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                    else:
                        res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                break

                case ACTIVE_GAMBLE_ITEM:
                    #printf("(TBLIDX)m_pUseItemTbldat->aSystem_Effect_Value[0] %u \n", (TBLIDX)m_pUseItemTbldat->aSystem_Effect_Value[0]);
                    qProbTbl = g_pTableContainer.GetQuestProbabilityTable().FindData(m_pUseItemTbldat.aSystem_Effect_Value[0])
                    if qProbTbl:
                        #printf("qProbTbl->eUseType %u \n", qProbTbl->eUseType);
                        match qProbTbl.eUseType:
                            case PROBABILITY_USE_TYPE_GAMBLE_SHOP:  #PLAYER ONLY RECEIVE 1 REWARD
                                if m_pOwner.GetPlayerItemContainer().CountEmptyInventory() == 0:
                                    res.wResultCode = GAME_ITEM_INVEN_FULL
                                else:
                                    bRewardReceived = False
                                    nCount = 0
                                    nReward = [None] * NTL_QUEST_PROBABILITY_MAX_COUNT  # was int[NTL_QUEST_PROBABILITY_MAX_COUNT]
                                    memset(nReward, None, len(nReward))

                                    REPEAT_LOOP2:
                                        pass  # TODO(snake): port the rest of this
                                    for c in range(0, qProbTbl.byCount):
                                        if nCount >= NTL_QUEST_PROBABILITY_MAX_COUNT:
                                            nCount = NTL_QUEST_PROBABILITY_MAX_COUNT - 1

                                        if qProbTbl.asProbabilityData[c].byType == eREWARD_TYPE_NORMAL_ITEM:
                                            if qProbTbl.asProbabilityData[c].tblidx != INVALID_TBLIDX:
                                                if Dbo_CheckProbability(qProbTbl.asProbabilityData[c].dwRate / 10000):
                                                    nReward[nCount += 1] = c
                                                    bRewardReceived = True
                                                    continue
                                            else:
                                                ERR_LOG(LOG_GENERAL, "ERROR type %u not set yet. Item tblidx %u", qProbTbl.asProbabilityData[c].byType, GetTblidx())
                                                res.wResultCode = GAME_FAIL
                                                break
                                        else:
                                            ERR_LOG(LOG_GENERAL, "ERROR type %u not set yet. Item tblidx %u", qProbTbl.asProbabilityData[c].byType, GetTblidx())
                                            res.wResultCode = GAME_FAIL
                                            break

                                        if c == qProbTbl.byCount - 1 and not bRewardReceived:
                                            ERR_LOG(LOG_GENERAL, "Repeat loop. Tblidx %u", GetTblidx())
                                            raise GotoError('REPEAT_LOOP2')  # python does not do goto. we are sorry.

                                    if res.wResultCode == GAME_SUCCESS and bRewardReceived == True:
                                        nRandomReward = RandomRange(0, nCount-1)

                                        if nRandomReward >= NTL_QUEST_PROBABILITY_MAX_COUNT:
                                            nRandomReward = NTL_QUEST_PROBABILITY_MAX_COUNT - 1

                                        if &qProbTbl.asProbabilityData[nReward[nRandomReward]]:
                                            byItemCount = RandomRange(qProbTbl.asProbabilityData[nReward[nRandomReward]].dwMinValue, qProbTbl.asProbabilityData[nReward[nRandomReward]].dwMaxValue)

                                            if g_pItemManager.CreateItem(m_pOwner, qProbTbl.asProbabilityData[nReward[nRandomReward]].tblidx, byItemCount) == False:
                                                res.wResultCode = GAME_FAIL
                                        else:
                                            ERR_LOG(LOG_GENERAL, "ERROR!!! &qProbTbl->asProbabilityData[nReward[nRandomReward]] is null !!! Item Tblidx %u nRandomReward %u", GetTblidx(), nRandomReward)
                                            res.wResultCode = GAME_FAIL

                            break
                            case PROBABILITY_USE_TYPE_GAMBLE_ITEM:  #PLAYER WILL RECEIVE MULTIPLE REWARDS
                                nReward = [None] * NTL_QUEST_PROBABILITY_MAX_COUNT  # was int[NTL_QUEST_PROBABILITY_MAX_COUNT]
                                ii = 0

                                REPEAT_PROBABILITY_USE_TYPE_GAMBLE_ITEM:
                                    pass  # TODO(snake): port the rest of this

                                for c in range(0, qProbTbl.byCount):
                                    if qProbTbl.asProbabilityData[c].byType == eREWARD_TYPE_NORMAL_ITEM:
                                        if qProbTbl.asProbabilityData[c].tblidx != INVALID_TBLIDX:
                                            if Dbo_CheckProbability(qProbTbl.asProbabilityData[c].dwRate / 10000) == True:
                                                nReward[ii += 1] = c
                                    else:
                                        ERR_LOG(LOG_GENERAL, "ERROR: qProbTbl->asProbabilityData[c].byType %u does not exist", qProbTbl.asProbabilityData[c].byType)

                                if ii == 0 and qProbTbl.byCount > 0:
                                    print("repeat loop x1041 \n")
                                    raise GotoError('REPEAT_PROBABILITY_USE_TYPE_GAMBLE_ITEM')  # python does not do goto. we are sorry.

                                #printf("reward count %i \n", i);
                                if m_pOwner.GetPlayerItemContainer().CountEmptyInventory() < ii:
                                    res.wResultCode = GAME_ITEM_INVEN_FULL
                                    break
                                else:
                                    for c in range(0, ii):
                                        #	printf("reward idx %u chance %u/%u \n", qProbTbl->asProbabilityData[nReward[c]].tblidx, qProbTbl->asProbabilityData[nReward[c]].dwMinValue, qProbTbl->asProbabilityData[nReward[c]].dwMaxValue);
                                        byItemCount = RandomRange(qProbTbl.asProbabilityData[nReward[c]].dwMinValue, qProbTbl.asProbabilityData[nReward[c]].dwMaxValue)
                                        g_pItemManager.CreateItem(m_pOwner, qProbTbl.asProbabilityData[nReward[c]].tblidx, byItemCount)
                            break

                            case _:
                                ERR_LOG(LOG_SYSTEM, "qProbTbl->eUseType %u not set ", qProbTbl.eUseType)
                                res.wResultCode = GAME_FAIL
                    else:
                        res.wResultCode = GAME_FAIL
                break

                case ACTIVE_VEHICLE:
                    if m_pOwner.GetAspectStateId() != ASPECTSTATE_INVALID:
                        res.wResultCode = GAME_SKILL_CANT_USE_VEHICLE_WHEN_TRANSFORMED
                    elif m_pOwner.GetDragonballScramble() == True and app.GetGsChannel() == 0:  #do not allow to ride vehicle while in scramble channel AND joined scramble
                        res.wResultCode = SCRAMBLE_CANNOT_DO_WHILE_JOINED
                    else:
                        #	if (GetNaviEngine()->IsBasicAttributeSet(m_pOwner->GetCurWorld()->GetNaviInstanceHandle(), m_pOwner->GetCurLoc().x, m_pOwner->GetCurLoc().z, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE) == false)
                        #	{
                        if not m_pOwner.StartVehicle(m_pUseItemTbldat.tblidx, GetID()):
                            res.wResultCode = GAME_FAIL
                        #	}
                        #	else res->wResultCode = GAME_VEHICLE_END_BY_FORBIDDEN_ZONE;
                break

                case ACTIVE_RECIPE_UPDATE:
                    if m_pOwner.GetHoiPoiRecipe(GetTblidx()) == None:
                        recipeTbldat = g_pTableContainer.GetItemRecipeTable().FindData(GetTblidx())
                        if recipeTbldat:
                            if recipeTbldat.bValidityAble == True:
                                if m_pOwner.GetLevel() >= recipeTbldat.byNeedMixLevel:
                                    m_pOwner.AddHoiPoiRecipe(recipeTbldat.tblidx, recipeTbldat.byRecipeType)

                                    CNtlPacket pRecipe(len(sGU_HOIPOIMIX_RECIPE_REG_NFY))
                                    rRecipe = pRecipe.GetPacketData()
                                    rRecipe.wOpCode = GU_HOIPOIMIX_RECIPE_REG_NFY
                                    rRecipe.recipeTblidx = recipeTbldat.tblidx
                                    pRecipe.SetPacketLen(len(sGU_HOIPOIMIX_RECIPE_REG_NFY))
                                    m_pOwner.SendPacket(pRecipe)

                                    CNtlPacket packetQry(len(sGQ_RECIPE_REG_REQ))
                                    resQry = packetQry.GetPacketData()
                                    resQry.wOpCode = GQ_RECIPE_REG_REQ
                                    resQry.handle = m_pOwner.GetID()
                                    resQry.charId = m_pOwner.GetCharID()
                                    resQry.byPlace = GetPlace()
                                    resQry.byPos = GetPos()
                                    resQry.itemId = GetItemID()
                                    resQry.recipeTblidx = recipeTbldat.tblidx
                                    resQry.byRecipeType = recipeTbldat.byRecipeType
                                    packetQry.SetPacketLen(len(sGQ_RECIPE_REG_REQ))
                                    app.SendTo(app.GetQueryServerSession(), packetQry)

                                else:
                                    res.wResultCode = GAME_ITEM_RECIPE_CANNOT_SET_YOU_NEED_HIGHER_LEVEL
                            else:
                                res.wResultCode = GAME_ITEM_RECIPE_REGISTER_FAIL
                        else:
                            res.wResultCode = GAME_ITEM_RECIPE_NOT_FOUND
                    else:
                        res.wResultCode = GAME_ITEM_RECIPE_NORMAL_RECIPE_ALREADY_STARTED
                break

                case ACTIVE_SCRIPT_SIGNAL_SPS:
                    pNpc = g_pObjectManager.GetNpc(m_ahApplyTarget[i])
                    if pNpc and pNpc.IsInitialized() and pNpc.GetCurWorld() and pNpc.IsNPC() and pNpc.GetPlayScript() != INVALID_TBLIDX and pNpc.IsPlayScriptEnd() == False:
                        pNpc.SetLinkPc(m_pOwner.GetCharID(), m_pOwner.GetID())

                        pMsg: "CObjMsg_SendItemEventToSps" = None
                        pMsg.itemTblidx = GetTblidx()
                        pNpc.OnObjectMsg(pMsg)
                    else:
                        res.wResultCode = GAME_TARGET_IS_WRONG_STATE
                break

                case ACTIVE_SCRIPT_EXECUTE_WPS_LOC:
                    #	printf("->tblidx %u, GetTblidx() %u, ->useWorldTblidx %u, RequiredQuestID %u \n",
                    #		m_pUseItemTbldat->tblidx, GetTblidx(), m_pUseItemTbldat->useWorldTblidx, m_pUseItemTbldat->RequiredQuestID);
                    scriptId = m_pUseItemTbldat.aSystem_Effect_Value[0]

                    if GetOwner().GetScript(scriptId) == None:
                        if GetOwner().GetCurWorld():
                            rbStart = False
                            pObj = g_pScriptAlgoManager.CreateWpsObject(scriptId, rbStart)
                            if pObj:
                                pObj.AddPlayer(GetOwner().GetID())
                                pObj.SetWorld(GetOwner().GetCurWorld())

                                GetOwner().AddScript(pObj)

                                if rbStart:
                                    pObj.Start()
                            else:
                                res.wResultCode = GAME_FAIL
                        else:
                            res.wResultCode = GAME_FAIL
                    else:
                        res.wResultCode = GAME_FAIL
                break

                case ACTIVE_SHIFT_SEAL_STATE:
                    pDojo = g_pDojoWarManager.GetDojo(m_pOwner.GetGuildID())
                    if pDojo:
                        obj = m_pOwner.GetCurWorld().FindStaticObject(m_ahApplyTarget[i])
                        if obj and BIT_FLAG_TEST(obj.GetSubState(), TOBJECT_SUBSTATE_FLAG_SHOW):
                            byState = obj.GetMainState()

                            if pDojo.UpdateSeal(m_pOwner.GetCharName(), m_pOwner.GetGuildID(), obj.GetTblidx(), byState):
                                obj.UpdateToObjectState(byState, TOBJECT_SUBSTATE_FLAG_SHOW, app.GetCurTickCount())
                        else:
                            res.wResultCode = GAME_FAIL
                    else:
                        res.wResultCode = GAME_FAIL
                break

                case ACTIVE_TELEPORT_DOJO:
                    bCanEnter = True

                    if CDojo* pDojoWar = g_pDojoWarManager.GetDojo(m_pOwner.GetGuildID()):
                        if pDojoWar.GetWarState() != eDBO_DOJO_STATUS_READY and pDojoWar.GetWarState() != eDBO_DOJO_STATUS_START:
                            bCanEnter = False

                    if bCanEnter:
                        dojobrief = g_pDojoManager.GetDojoBrief(m_pOwner.GetGuildID())
                        if dojobrief:
                            dojoTbl = g_pTableContainer.GetDojoTable().FindData(dojobrief.dojoTblidx)
                            if dojoTbl:
                                pWorld = app.GetGameMain().GetWorldManager().FindWorld(dojoTbl.zoneTblidx)
                                if pWorld:
                                    if m_pOwner.GetCurWorld() != None and m_pOwner.GetCurWorld().GetRuleType() == GAMERULE_NORMAL:
                                        m_pOwner.TeleportAnotherServer(pWorld.GetTbldat().vStart2Loc, pWorld.GetTbldat().vStart2Dir, pWorld.GetIdx(), pWorld.GetID(), TELEPORT_TYPE_DOJO, DOJO_CHANNEL_INDEX, 0, False)
                                    else:
                                        res.wResultCode = GAME_ITEM_CANT_USE_NOW
                                else:
                                    res.wResultCode = GAME_WORLD_NOT_FOUND
                            else:
                                res.wResultCode = GAME_GUILD_DOJO_NOT_FOUND_TABLE
                        else:
                            res.wResultCode = GAME_GUILD_DOJO_NOT_FOUND
                    else:
                        res.wResultCode = GAME_FAIL
                break

                case ACTIVE_LP_AUTO_RECOVER:
                    case ACTIVE_EP_AUTO_RECOVER:
                        case ACTIVE_MASCOT_VP_AUTO_RECOVERY:
                            buffInfo.dwTimeRemaining = INVALID_DWORD
                            buffInfo.dwInitialDuration = INVALID_DWORD
                            buffInfo.aBuffParameter[0].buffParameter.fParameter = 0.0
                            buffInfo.aBuffParameter[1].buffParameter.fParameter = 0.0
                            buffInfo.aBuffParameter[0].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER
                            commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(m_pUseItemTbldat.aSystem_Effect_Value[e])
                            buffInfo.aBuffParameter[0].buffParameter.commonConfigTblidx = m_pUseItemTbldat.aSystem_Effect_Value[0]
                            buffInfo.aBuffParameter[0].buffParameter.dwRemainValue = commonConfig.adwValue[2]  #remain value
                            buffInfo.aBuffParameter[1].buffParameter.dwRemainValue = commonConfig.adwValue[2]  #max value
                            buffInfo.aBuffParameter[0].buffParameter.dwRemainTime = 0  #remain time
                            buffInfo.aBuffParameter[1].buffParameter.dwRemainTime = commonConfig.adwValue[3] * 1000  #max time
                break

                case ACTIVE_DRUNK:
                    buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT
                    buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                    buffInfo.aBuffParameter[e].buffParameter.commonConfigTblidx = m_pUseItemTbldat.aSystem_Effect_Value[e]
                break

                case ACTIVE_EXCITATION_MALE:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        if pTarget.IsPC():
                            if pTarget.GetGender() == GENDER_MALE:  #only males
                                pTarget.SetLpEpEventID(res.dwLpEpEventId)

                                buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DOT
                                buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                                buffInfo.aBuffParameter[e].buffParameter.commonConfigTblidx = m_pUseItemTbldat.aSystem_Effect_Value[e]
                                buffInfo.aBuffParameter[e].buffParameter.dwRemainTime = m_pUseItemTbldat.dwKeepTimeInMilliSecs
                        else:
                            res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                    else:
                        res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                break

                case ACTIVE_EXCITATION_FEMALE:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        if pTarget.IsPC():
                            if pTarget.GetGender() != GENDER_MALE:  #only nemkian and female
                                pTarget.SetLpEpEventID(res.dwLpEpEventId)

                                commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(m_pUseItemTbldat.aSystem_Effect_Value[e])

                                buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DOT
                                buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                                buffInfo.aBuffParameter[e].buffParameter.commonConfigTblidx = m_pUseItemTbldat.aSystem_Effect_Value[e]
                                buffInfo.aBuffParameter[e].buffParameter.dwRemainTime = m_pUseItemTbldat.dwKeepTimeInMilliSecs

                                if pTarget.GetBuffManager().RegisterSubBuff(buffInfo, effectCode, m_pOwner.GetID(), m_pUseItemTbldat.byBuff_Group, res.wResultCode, m_pUseItemTbldat.abySystem_Effect_Type):
                                    pTarget.UpdateCurRP(commonConfig.adwValue[1], True, False)

                                bAddBuff = False
                        else:
                            res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                    else:
                        res.wResultCode = GAME_ITEM_CANNOT_USE_INVALID_TARGET
                break

                case ACTIVE_PARTY_POPO:
                    if m_pOwner.GetParty():
                        if m_pOwner.GetCurWorld() and m_pOwner.GetCurWorld().GetTbldat().bDynamic == False:
                            m_pOwner.GetParty().StartPartyTeleport(m_pOwner)
                        else:
                            res.wResultCode = GAME_ITEM_CANT_USE_INVALID_WORLD
                    else:
                        res.wResultCode = GAME_COMMON_YOU_ARE_NOT_IN_A_PARTY
                break

                case ACTIVE_SEX_LOOKS_CHANGE:
                    if m_pOwner.GetGender() != GENDER_ONE_SEX:  #only male and female
                        byNewGender = (m_pOwner.GetGender() == GENDER_FEMALE) ? GENDER_MALE : GENDER_FEMALE

                        if m_pOwner.GetPlayerItemContainer().WearGenderRequiredItem(byNewGender) == False:
                            CNtlPacket packetQry(len(sGQ_CHAR_CONVERT_GENDER_NFY))
                            resQry = packetQry.GetPacketData()
                            resQry.wOpCode = GQ_CHAR_CONVERT_GENDER_NFY
                            resQry.charId = m_pOwner.GetCharID()
                            resQry.byGender = byNewGender
                            packetQry.SetPacketLen(len(sGQ_CHAR_CONVERT_GENDER_NFY))
                            app.SendTo(app.GetQueryServerSession(), packetQry)
                        else:
                            res.wResultCode = GAME_ITEM_GENDER_DOESNT_MATCH
                    else:
                        res.wResultCode = GAME_ITEM_GENDER_DOESNT_MATCH
                break

                case ACTIVE_MASCOT_REGIST:
                    if m_pOwner.RegisterMascot(GetTblidx()) == False:
                        res.wResultCode = MASCOT_EXCEED_HAVE_COUNT
                break

                case ACTIVE_ADVANCED_RESCUE:  #revive party members and heal 100%
                    if m_pOwner.GetParty() == None:
                        res.wResultCode = GAME_PARTY_YOU_ARE_NOT_IN_PARTY
                        raise GotoError('END')  # python does not do goto. we are sorry.

                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        if pTarget.GetID() != m_pOwner.GetID() and pTarget.IsFainting():
                            if pTarget.GetCurWorld() and pTarget.GetCurWorld().GetRuleType() != GAMERULE_RANKBATTLE and pTarget.GetCurWorld().GetRuleType() != GAMERULE_MINORMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_MAJORMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_FINALMATCH and pTarget.GetCurWorld().GetRuleType() != GAMERULE_CCBATTLEDUNGEON:
                                pTarget.SetLpEpEventID(res.dwLpEpEventId)

                                pTarget.Revival(pTarget.GetCurLoc(), pTarget.GetWorldID(), REVIVAL_TYPE_RESCUED)
                                pTarget.UpdateCurLP(pTarget.GetMaxLP() * 100 / 100, True, False)
                                pTarget.UpdateCurEP(pTarget.GetMaxEP() * 100 / 100, True, False)

                                pTarget.GetCurLoc().CopyTo(res.aSkillResult[bySkillResultCount].vFinalSubjectLoc)
                            else:
                                bSuccess = False
                        else:
                            bSuccess = False
                    else:
                        bSuccess = False
                break

                case ACTIVE_EVENT_COIN_PLUS:
                    if app.GetChatServerSession():
                        m_pOwner.SetEventMachineCoin(m_pOwner.GetEventMachineCoin() + m_pUseItemTbldat.aSystem_Effect_Value[0])

                        #send packet to chat server that waguwagu has increased
                        CNtlPacket packetGT(len(sGT_EVENTCOIN_INCREASE_NFY))
                        resGT = packetGT.GetPacketData()
                        resGT.wOpCode = GT_EVENTCOIN_INCREASE_NFY
                        resGT.charId = m_pOwner.GetCharID()
                        resGT.dwEventCoin = m_pOwner.GetEventMachineCoin()
                        resGT.accountId = m_pOwner.GetAccountID()
                        packetGT.SetPacketLen(len(sGT_EVENTCOIN_INCREASE_NFY))
                        app.SendTo(app.GetChatServerSession(), packetGT)


                        CNtlPacket packetQry(len(sGQ_EVENT_COIN_ADD_REQ))
                        resQry = packetQry.GetPacketData()
                        resQry.wOpCode = GQ_EVENT_COIN_ADD_REQ
                        resQry.hPc = m_pOwner.GetID()
                        resQry.accountId = m_pOwner.GetAccountID()
                        resQry.charId = m_pOwner.GetCharID()
                        resQry.byIncreaseCoin = m_pUseItemTbldat.aSystem_Effect_Value[0]
                        resQry.byCoinType = 0
                        packetQry.SetPacketLen(len(sGQ_EVENT_COIN_ADD_REQ))
                        app.SendTo(app.GetQueryServerSession(), packetQry)

                    else:
                        res.wResultCode = GAME_COMMON_CANT_DO_THAT_FOR_SOME_REASON
                break

                case ACTIVE_WAGU_COIN_PLUS:
                    if app.GetChatServerSession():
                        CNtlPacket packetQry(len(sGQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ))
                        resQry = packetQry.GetPacketData()
                        resQry.wOpCode = GQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ
                        resQry.handle = m_pOwner.GetID()
                        resQry.accountId = m_pOwner.GetAccountID()
                        resQry.characterId = m_pOwner.GetCharID()
                        resQry.wWaguCoin = m_pUseItemTbldat.aSystem_Effect_Value[0]
                        resQry.qwProductId = INVALID_QWORD
                        packetQry.SetPacketLen(len(sGQ_WAGUWAGUMACHINE_COIN_INCREASE_REQ))
                        app.SendTo(app.GetQueryServerSession(), packetQry)
                    else:
                        res.wResultCode = GAME_COMMON_CANT_DO_THAT_FOR_SOME_REASON
                break

                case ACTIVE_CHAR_TITLE:
                    if m_pOwner.CheckCharTitle(m_pUseItemTbldat.aSystem_Effect_Value[e] - 1) == False:
                        m_pOwner.AddCharTitle(m_pUseItemTbldat.aSystem_Effect_Value[e] - 1)
                    else:
                        res.wResultCode = CHARTITLE_YOU_ALREADY_HAVE_THE_TITLE
                break

                case ACTIVE_CHILD_ADULT_TRANSFORM:
                    if m_pOwner.IsAdult():
                        m_pOwner.UpdateAdult(False)
                    else:
                        m_pOwner.UpdateAdult(True)
                break

                case ACTIVE_MAX_LP_UP:
                    case ACTIVE_MAX_EP_UP:
                        case ACTIVE_PHYSICAL_DEFENCE_UP:
                            case ACTIVE_ENERGY_DEFENCE_UP:
                                case ACTIVE_STR_UP:
                                    case ACTIVE_CON_UP:
                                        case ACTIVE_FOC_UP:
                                            case ACTIVE_DEX_UP:
                                                case ACTIVE_SOL_UP:
                                                    case ACTIVE_ENG_UP:
                                                        case ACTIVE_MOVE_SPEED_UP:
                                                            case ACTIVE_LP_REGENERATION:
                                                                case ACTIVE_EP_REGENERATION:
                                                                    case ACTIVE_AIR_MOVE:
                                                                        case ACTIVE_AIR_DASH:
                                                                            case ACTIVE_AIR_ACCEL:
                                                                                case ACTIVE_AIR_MOVE_DASH_ACCEL:
                                                                                    case ACTIVE_MAX_AP_UP:
                                                                                        case ACTIVE_AP_REGENERATION:
                                                                                            case ACTIVE_EXP_BOOSTER:
                                                                                                buffInfo.aBuffParameter[e].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_DEFAULT
                                                                                                buffInfo.aBuffParameter[e].buffParameter.fParameter = m_pUseItemTbldat.aSystem_Effect_Value[e]
                                                                                                res.aSkillResult[bySkillResultCount].effectResult[e].fResultValue = buffInfo.aBuffParameter[e].buffParameter.fParameter
                break

                case ACTIVE_SET_LEVEL:
                    pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
                    if pTarget and pTarget.IsInitialized():
                        pTarget.SetLpEpEventID(res.dwLpEpEventId)
                        if m_pOwner.GetLevel() < m_pUseItemTbldat.aSystem_Effect_Value[e]:
                            m_pOwner.LevelUp(pTarget.GetExp(), m_pUseItemTbldat.aSystem_Effect_Value[e] - pTarget.GetLevel())
                        else:
                            res.wResultCode = GAME_ITEM_NEED_LESS_LEVEL
                break

                case ACTIVE_MASCOT_VP_RECOVERY:
                    if m_pOwner.GetCurrentMascot():
                        res.wResultCode = m_pOwner.GetCurrentMascot().UpdateVP(m_pUseItemTbldat.aSystem_Effect_Value[e])
                    else:
                        res.wResultCode = MASCOT_FAIL
                break

                case ACTIVE_MASCOT_EXP_AUTO_PORTION:
                    buffInfo.dwTimeRemaining = INVALID_DWORD
                    buffInfo.dwInitialDuration = INVALID_DWORD
                    buffInfo.aBuffParameter[0].buffParameter.fParameter = 0.0
                    buffInfo.aBuffParameter[1].buffParameter.fParameter = 0.0
                    buffInfo.aBuffParameter[0].byBuffParameterType = DBO_BUFF_PARAMETER_TYPE_ACTIVE_LP_EP_AUTO_RECOVER
                    commonConfig = g_pTableContainer.GetCommonConfigTable().FindCommonConfig(m_pUseItemTbldat.aSystem_Effect_Value[e])
                    buffInfo.aBuffParameter[0].buffParameter.commonConfigTblidx = m_pUseItemTbldat.aSystem_Effect_Value[e]
                    buffInfo.aBuffParameter[0].buffParameter.dwRemainValue = commonConfig.adwValue[2]  #remain value
                    buffInfo.aBuffParameter[1].buffParameter.dwRemainValue = commonConfig.adwValue[2]  #max value
                    buffInfo.aBuffParameter[0].buffParameter.dwRemainTime = 0  #remain time
                    buffInfo.aBuffParameter[1].buffParameter.dwRemainTime = commonConfig.adwValue[0]  #max time
                break

                case _:
                    ERR_LOG(LOG_GENERAL, "Item Tblidx %u. Use-Item effectcode %s not setup yet.", GetTblidx() , NtlGetSystemEffectString(effectCode[e]))
                    res.wResultCode = GAME_ITEM_CANT_USE_NOW
                break

        if Dbo_IsForBlessBuff(m_pUseItemTbldat.byUse_Item_Active_Type) and res.wResultCode == GAME_SUCCESS and bAddBuff:
            pTarget = g_pObjectManager.GetPC(m_ahApplyTarget[i])
            if pTarget and pTarget.IsInitialized():
                pTarget.GetBuffManager().RegisterSubBuff(buffInfo, effectCode, m_pOwner.GetID(), m_pUseItemTbldat.byBuff_Group, res.wResultCode, m_pUseItemTbldat.abySystem_Effect_Type)

        if res.wResultCode == GAME_SUCCESS and bSuccess == True:
            res.aSkillResult[bySkillResultCount].hTarget = m_ahApplyTarget[i]
            res.bySkillResultCount += 1

            bySkillResultCount += 1

    END:
        pass  # TODO(snake): port the rest of this

    packet.SetPacketLen(len(sGU_CHAR_ACTION_ITEM))

    if res.wResultCode == GAME_SUCCESS and res.bySkillResultCount > 0:
        m_pOwner.Broadcast(packet)  #broadcast to all

        m_pOwner.BeginItemCooldown(m_pUseItemTbldat.dwCool_Time_Bit_Flag, m_pUseItemTbldat.dwCoolTimeInMilliSecs, m_pUseItemTbldat.dwCoolTimeInMilliSecs)

        if pKeyItem:
            pKeyItem.SetCount(pKeyItem.GetCount() - 1, False, True)
    else:
        m_pOwner.SendPacket(packet)  #send only to player the error message

    if BIT_FLAG_TEST(m_pUseItemTbldat.wFunction_Bit_Flag, MAKE_BIT_FLAG(USE_ITEM_FUNCTION_NON_CONSUMABLE)) == False and res.bySkillResultCount > 0:
        SetCount(GetCount() - 1, False, True)


def CancelCasting(self) -> None:
    m_pOwner.SetItemCast(INVALID_HOBJECT)
    SetLocked(False)

    CNtlPacket packet(len(sGU_ITEM_CASTING_CANCELED))
    res = packet.GetPacketData()
    res.wOpCode = GU_ITEM_CASTING_CANCELED
    res.handle = m_pOwner.GetID()
    res.wResultCode = GAME_SUCCESS
    packet.SetPacketLen(len(sGU_ITEM_CASTING_CANCELED))
    m_pOwner.Broadcast(packet)


def InsertSocketBead(self, pBeadItem) -> "WORD":
    app = g_pApp

    fRemainingWorth = Dbo_GetItemWorth(pBeadItem.GetRank(), 25)

    flag: "CNtlBitFlagManager" = None
    flag.Create(256)

    #printf("default item worth %f \n", fRemainingWorth);

    aRandomOption = [None] * 2  # was sITEM_RANDOM_OPTION[2]
    aRandomOption[0].optionValue = 0
    aRandomOption[0].wOptionIndex = INVALID_WORD
    aRandomOption[1].optionValue = 0
    aRandomOption[1].wOptionIndex = INVALID_WORD

    if not g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(GetTbldat(), pBeadItem.GetRank(), False, False, flag, fRemainingWorth, aRandomOption[0]):
        return GAME_ITEM_INVALID_BEAD_OPTION

    #printf("2 item worth %f \n", fRemainingWorth);
    g_pTableContainer.GetItemEnchantTable().ProcessRandomOption(GetTbldat(), pBeadItem.GetRank(), False, True, flag, fRemainingWorth, aRandomOption[1])


    CNtlPacket packet(len(sGQ_ITEM_SOCKET_INSERT_BEAD_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_ITEM_SOCKET_INSERT_BEAD_REQ
    res.handle = m_pOwner.GetID()
    res.charId = m_pOwner.GetCharID()
    res.byItemPlace = GetPlace()
    res.byItemPos = GetPos()
    res.ItemId = GetItemID()
    res.byRestrictState = ITEM_RESTRICT_STATE_TYPE_INSERT_BEAD
    res.byDurationType = GetTbldat().byDurationType
    res.byBeadPlace = pBeadItem.GetPlace()
    res.byBeadPos = pBeadItem.GetPos()
    res.BeadItemId = pBeadItem.GetItemID()
    res.byBeadRemainStack = UnsignedSafeDecrease<BYTE>(pBeadItem.GetCount(), 1)
    res.sItemRandomOption[0].optionValue = aRandomOption[0].optionValue
    res.sItemRandomOption[0].wOptionIndex = aRandomOption[0].wOptionIndex
    res.sItemRandomOption[1].optionValue = aRandomOption[1].optionValue
    res.sItemRandomOption[1].wOptionIndex = aRandomOption[1].wOptionIndex
    res.nUseStartTime = 0
    res.nUseEndTime = 0
    packet.SetPacketLen(len(sGQ_ITEM_SOCKET_INSERT_BEAD_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)

    pBeadItem.SetCount(res.byBeadRemainStack, False, False)

    # Update item effect fields.
    memcpy(GetOptionSet().aRandomOption[6], aRandomOption[0], len(sITEM_RANDOM_OPTION))
    memcpy(GetOptionSet().aRandomOption[7], aRandomOption[1], len(sITEM_RANDOM_OPTION))

    return GAME_SUCCESS


def DestroySocketBead(self, bTimeOut) -> None:
    app = g_pApp

    CNtlPacket packet(len(sGQ_ITEM_SOCKET_DESTROY_BEAD_REQ))
    res = packet.GetPacketData()
    res.wOpCode = GQ_ITEM_SOCKET_DESTROY_BEAD_REQ
    res.handle = m_pOwner.GetID()
    res.charId = m_pOwner.GetCharID()
    res.byItemPlace = GetPlace()
    res.byItemPos = GetPos()
    res.ItemId = GetItemID()
    res.byRestrictState = GetTbldat().byRestrictType  #set default restriction
    res.byDurationType = GetTbldat().byDurationType  #set default duration type
    res.bTimeOut = bTimeOut
    packet.SetPacketLen(len(sGQ_ITEM_SOCKET_DESTROY_BEAD_REQ))
    app.SendTo(app.GetQueryServerSession(), packet)


def SetSocketBead(self, byRestrictState, byDurationType, pRandomOption, nUseStartTime, nUseEndTime) -> None:
    item_data.byRestrictState = byRestrictState
    item_data.byDurationType = byDurationType

    if pRandomOption:
        item_data.sOptionSet.aRandomOption[6].optionValue = pRandomOption[0].optionValue
        item_data.sOptionSet.aRandomOption[6].wOptionIndex = pRandomOption[0].wOptionIndex
        item_data.sOptionSet.aRandomOption[7].optionValue = pRandomOption[1].optionValue
        item_data.sOptionSet.aRandomOption[7].wOptionIndex = pRandomOption[1].wOptionIndex
    else:
        item_data.sOptionSet.aRandomOption[6].optionValue = 0
        item_data.sOptionSet.aRandomOption[6].wOptionIndex = INVALID_WORD
        item_data.sOptionSet.aRandomOption[7].optionValue = 0
        item_data.sOptionSet.aRandomOption[7].wOptionIndex = INVALID_WORD

    item_data.nUseStartTime = nUseStartTime
    item_data.nUseEndTime = nUseEndTime

def HasScouterEffect(self, nEffectCode) -> "bool":
    pOptionTbldat = g_pTableContainer.GetItemOptionTable().FindData(m_pProto.Item_Option_Tblidx)
    if not pOptionTbldat:
        return False

    for i in range(0, NTL_MAX_SYSTEM_EFFECT_COUNT):
        effectcode = g_pTableContainer.GetSystemEffectTable().GetEffectCodeWithTblidx(pOptionTbldat.system_Effect[i])
        if effectcode == INVALID_SYSTEM_EFFECT_CODE:
            return False

        if effectcode == nEffectCode:
            return True

    return False
