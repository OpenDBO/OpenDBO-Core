# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TextAllTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/TextAllTable.h` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	TextAll.h
#
#	Begin		:	2006-12-26
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Sang Jun, Pee ( peessi@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from Table import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

# #pragma pack(push, 4)
@dataclass  # was a struct
class sTEXT_TBLDAT(sTBLDAT):
    def __init__(self):
        wstrText = NTL_W("")

    self.wstrText: "NtlWString" = None

# #pragma pack(pop)

class CTextTable(CTable):
    # public:  (we are all consenting adults here)
    class TYPE(IntEnum):
        INDEX = auto()
        TEXT = auto()

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, dwCodePage, nField, nType) -> "BOOL": ...
    def Destroy(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Init(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def FindData(self, tblidx) -> "sTBLDAT": ...
    def GetText(self, tblidx) -> "NtlWString": ...
    def GetText(self, tblidx, pwstr) -> "BOOL": ...

    def AddTable(self, pvTable, bReload, bUpdate) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def GetSheetListInWChar(self, arg1) -> "WCHAR":
        return &(CTextTable.m_pwszSheetList[0])
    def AllocNewTable(self, pwszSheetName, dwCodePage) -> "VOID": ...
    def DeallocNewTable(self, pvTable, pwszSheetName) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, eType, bstrData) -> "bool": ...
    def SetTableData(self, pvTable, pwszSheetName, pstrDataName, bstrData) -> "bool": ...


    # public:  (we are all consenting adults here)


    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def InitializeFromXmlDoc(self, pXmlDoc, pwszFileName, bReload, bUpdate) -> "bool": ...


    # private:  (we are all consenting adults here)
    self.m_pwszSheetList = [None] * 0  # was WCHAR[]

    self.m_nField: "INT" = None
    self.m_nType: "INT" = None

class CMapNameTextTable(CTextTable):
    # public:  (we are all consenting adults here)
    def GetZoneName(self, tblidx, pwstr) -> "BOOL": ...
    def GetSectorName(self, tblidx, pwstr) -> "BOOL": ...
    def GetAreaName(self, tblidx, pwstr) -> "BOOL": ...
    def GetZoneName(self, tblidx) -> "NtlWString": ...
    def GetSectorName(self, tblidx) -> "NtlWString": ...
    def GetAreaName(self, tblidx) -> "NtlWString": ...

    def GetErrorText(self, tblidx, pwString) -> "VOID": ...

class CTextAllTable:
    # public:  (we are all consenting adults here)
    class TABLETYPE(IntEnum):
        ACTION_DATA = auto()
        CHAT_COMMMAND_DATA = auto()
        HTB_SET_DATA = auto()
        ITEM_DATA = auto()
        MERCHANT_DATA = auto()
        MOB_DATA = auto()
        NPC_DATA = auto()
        SKILL_DATA = auto()
        SYSTEM_EFFECT = auto()
        USE_ITEM_DATA = auto()
        MAP_NAME = auto()
        OBJECT_DATA = auto()
        QUEST_ITEM_DATA = auto()
        ETC_TEXT = auto()
        HELP_DATA = auto()
        HELP_POPOHINT_DATA = auto()
        DRAGON_BALL = auto()
        DB_REWARD = auto()
        TMQ_DATA = auto()
        CS_TEXT = auto()
        MILEPOST = auto()
        FILTERING = auto()
        NPC_DIALOG = auto()
        GM_TOOL = auto()
        DBO_TIP = auto()

        DWC_DATA = auto()
        CHAR_TITLE_DATA = auto()
        PARTY_DUNGEON_DATA = auto()

        TABLE_COUNT = auto()

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, dwCodePage) -> "BOOL": ...
    def Destroy(self, arg1) -> "VOID": ...

    def GetTextTbl(self, eType) -> "CTextTable":
        return m_pTextTable[eType]

    def GetActionTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[ACTION_DATA]
    def GetChatCommandTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[CHAT_COMMMAND_DATA]
    def GetHTBSetTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[HTB_SET_DATA]
    def GetItemTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[ITEM_DATA]
    def GetMerchantTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[MERCHANT_DATA]
    def GetMobTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[MOB_DATA]
    def GetNPCTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[NPC_DATA]
    def GetSkillTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[SKILL_DATA]
    def GetSystemEffectTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[SYSTEM_EFFECT]
    def GetUseItemTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[USE_ITEM_DATA]
    def GetMapNameTbl(self, arg1) -> "CMapNameTextTable":
        return CMapNameTextTable( m_pTextTable[MAP_NAME] )
    def GetObjectTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[OBJECT_DATA]
    def GetQuestItemTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[QUEST_ITEM_DATA]
    def GetETCTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[ETC_TEXT]
    def GetHelpTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[HELP_DATA]
    def GetHelpPopoTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[HELP_POPOHINT_DATA]
    def GetDragonTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[DRAGON_BALL]
    def GetDBRewardTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[DB_REWARD]
    def GetTMQTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[TMQ_DATA]
    def GetCSTextTble(self, arg1) -> "CTextTable":
        return m_pTextTable[CS_TEXT]
    def GetMilePostTable(self, arg1) -> "CTextTable":
        return m_pTextTable[MILEPOST]
    def GetFilteringTable(self, arg1) -> "CTextTable":
        return m_pTextTable[FILTERING]
    def GetNpcDialogTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[NPC_DIALOG]
    def GetGMToolTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[GM_TOOL]
    def GetDBOTipTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[DBO_TIP]
    #new
    def GetDWCTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[DWC_DATA]
    def GetCharTitleTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[CHAR_TITLE_DATA]
    def GetPartyDungeonTbl(self, arg1) -> "CTextTable":
        return m_pTextTable[PARTY_DUNGEON_DATA]

    # public:  (we are all consenting adults here)

    def Reset(self) -> None: ...

    def LoadFromXml(self, pszFileName) -> "bool": ...

    def LoadFromXml(self, pwszFileName) -> "bool": ...

    def LoadFromBinary(self, serializer, bReload, bUpdate) -> "bool": ...

    def SaveToBinary(self, serializer) -> "bool": ...


    # private:  (we are all consenting adults here)
    def TypeToField(self, eType) -> "INT": ...

    self.m_pTextTable = [None] * TABLE_COUNT  # was CTextTable[TABLE_COUNT]

    self.m_dwCodePage: "DWORD" = None

    self.m_eTableLoadType: "eTABLE_LOCAL_LOAD_TYPE" = None


    # public:  (we are all consenting adults here)

    def GetTableLoadType(self) -> "eTABLE_LOCAL_LOAD_TYPE":
        return m_eTableLoadType
    def SetTableLoadType(self, eTableLoadType) -> None:
        m_eTableLoadType = eTableLoadType
