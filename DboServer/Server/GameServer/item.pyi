# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/item.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_GAME_ITEM_H__  (preprocessor? i barely know her)
__INC_DBOG_GAME_ITEM_H__ = True

from ItemTable import *  # noqa: F403 (it is fine)

sUSE_ITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CItem:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetID(self, id) -> None:
        hHandle = id
    def GetID(self) -> "HOBJECT":
        return hHandle

    def SetItemID(self, id) -> None:
        item_data.itemId = id
    def GetItemID(self) -> "ITEMID":
        return item_data.itemId

    def SetTbldat(self, table) -> None: ...
    def GetTbldat(self) -> "sITEM_TBLDAT":
        return m_pProto

    def GetTblidx(self) -> "TBLIDX":
        return m_pProto.tblidx

    def SetOwner(self, ch) -> None:
        m_pOwner = ch
    def GetOwner(self) -> "CPlayer":
        return m_pOwner

    def TradeItem(self, newowner) -> "bool": ...

    def SetCount(self, byCount, bIsNew=False, bQuery=False, bSendPacket=True) -> "bool": ...  #bIsNew = true when increase stack
    def GetCount(self) -> "BYTE":
        return item_data.byStackcount
    def SetStackCount(self, byCount) -> None:
        item_data.byStackcount = byCount

    def RemoveFromCharacter(self) -> "CItem": ...
    def AddToCharacter(self, pPlayer) -> "bool": ...

    def GetRank(self) -> "BYTE":
        return item_data.byRank
    def SetRank(self, rank) -> None:
        item_data.byRank = rank

    def SetGrade(self, grade) -> None:
        item_data.byGrade = grade
    def GetGrade(self) -> "BYTE":
        return item_data.byGrade

    def UpdateDurability(self, byDur) -> None: ...
    def SetDurability(self, byDur) -> None:
        item_data.byCurrentDurability = byDur
    def GetDurability(self) -> "BYTE":
        return item_data.byCurrentDurability

    def GetBattleAttribute(self) -> "BYTE":
        return item_data.byBattleAttribute
    def SetBattleAttribute(self, byAttr) -> None:
        item_data.byBattleAttribute = byAttr

    def GetRestrictType(self) -> "BYTE":
        return m_pProto.byRestrictType

    def GetRestrictState(self) -> "BYTE":
        return item_data.byRestrictState
    def SetRestrictState(self, byState) -> None:
        item_data.byRestrictState = byState

    def IdentifiyItem(self, b) -> None:
        item_data.bNeedToIdentify = b
    def NeedToIdentify(self) -> "bool":
        return item_data.bNeedToIdentify

    def SetUseEndTime(self, nTime) -> None:
        item_data.nUseEndTime = nTime
    def GetUseEndTime(self) -> "DBOTIME":
        return item_data.nUseEndTime

    def SetUseStartTime(self, nTime) -> None:
        item_data.nUseStartTime = nTime
    def GetUseStartTime(self) -> "DBOTIME":
        return item_data.nUseStartTime

    def IsExpired(self) -> "bool": ...

    def GetMaker(self) -> "WCHAR":
        return item_data.awchMaker

    def GetPlace(self) -> "BYTE":
        return item_data.byPlace
    def GetPos(self) -> "BYTE":
        return item_data.byPosition

    def IsBag(self) -> "bool":
        return m_pProto.byItem_Type == ITEM_TYPE_BAG
    def GetBagSize(self) -> "BYTE":
        return m_pProto.byBag_Size

    def SetPlace(self, byPlace) -> None:
        item_data.byPlace = byPlace
    def SetPos(self, byPos) -> None:
        item_data.byPosition = byPos

    def SetEquipped(self, bFlag) -> None:
        m_bEquipped = bFlag
    def IsEquipped(self) -> "bool":
        return m_bEquipped

    def SetTrading(self, bFlag) -> None:
        m_bTrading = bFlag
    def IsTrading(self) -> "bool":
        return m_bTrading

    def SetLocked(self, bFlag) -> None:
        m_bIsLocked = bFlag
    def IsLocked(self, bCheckEquipped=True) -> "bool": ...

    def SetItemData(self, pData, itemId) -> None: ...
    def SetItemData(self, itemdata) -> None:
        memcpy(item_data, itemdata, len(sITEM_DATA))
    def GetItemData(self) -> "sITEM_DATA":
        return item_data

    def GenerateOptionSet(self, bEnchantAble=False) -> None: ...
    def GenerateOptionSet(self, bEnchantAble, pTbldat, pItemData) -> None: ...
    def GetOptionSet(self) -> "sITEM_OPTION_SET":
        return item_data.sOptionSet
    def CanHaveOption(self) -> "bool":
        return m_pProto.bIsCanHaveOption
    def GetOptionTblidx(self) -> "TBLIDX":
        return m_pProto.Item_Option_Tblidx
    def SetOptionSet(self, rSet) -> None: ...

    def ChangeOption(self, wOptionIndex, pTbldat, byRank, sOptionSet) -> "bool": ...

    def GetEquipType(self) -> "BYTE":
        return m_pProto.byEquip_Type

    def SetDurationtype(self, byType) -> None:
        item_data.byDurationType = byType
    def GetDurationtype(self) -> "BYTE":
        return item_data.byDurationType

    def CanTrade(self) -> "bool": ...
    def CanSell(self) -> "bool": ...
    def CanAuctionhouse(self) -> "bool": ...
    def CanMail(self) -> "bool": ...
    def CanPrivateshop(self) -> "bool": ...
    def CanDelete(self) -> "bool": ...
    def CanWarehouse(self, bIsSharedBank) -> "bool": ...
    def CanDojowarehouse(self) -> "bool": ...
    def CanGuildWarehouse(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def UseItem(self, byKeyPlace, byKeyPos, byApplyTargetCount, ahApplyTarget, pUseItemTbldat, hTarget) -> None: ...
    def UseItemCheckTarget(self, hAppointTargetHandle, byApplyTargetCount, ahApplyTarget) -> None: ...
    def Cast(self) -> None: ...  #called after finish casting

    def CancelCasting(self) -> None: ...

    def InsertSocketBead(self, pBeadItem) -> "WORD": ...
    def DestroySocketBead(self, bTimeOut) -> None: ...
    def SetSocketBead(self, byRestrictState, byDurationType, pRandomOption, nUseStartTime, nUseEndTime) -> None: ...

    def HasScouterEffect(self, nEffectCode) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.hHandle: "HOBJECT" = None

    self.item_data: "sITEM_DATA" = None  # Item data
    self.m_pProto: "sITEM_TBLDAT" = None  # ITEM TBLDAT
    self.m_pOwner: "CPlayer" = None  # Item Owner

    self.m_bEquipped: "bool" = None
    self.m_bTrading: "bool" = None
    self.m_bIsLocked: "bool" = None  # true = cant move, update, del..

    #item usage
    self.m_byKeyPlace: "BYTE" = None
    self.m_byKeyPos: "BYTE" = None
    self.m_byApplyTargetCount: "BYTE" = None
    self.m_ahApplyTarget = [None] * 32  # was HOBJECT[32]
    self.m_pUseItemTbldat: "sUSE_ITEM_TBLDAT" = None


# #endif
