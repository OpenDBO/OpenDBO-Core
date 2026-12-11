# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TableContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/TableContainer.h` (686 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	TableContainer.h
#
#	Begin		:	2007-01-31
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from SpawnTable import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

CNtlFileSerializer = object  # forward declaration (python: "what is a forward declaration")
CNtlBitFlagManager = object  # forward declaration (python: "what is a forward declaration")

CExpTable = object  # forward declaration (python: "what is a forward declaration")
CHelpTable = object  # forward declaration (python: "what is a forward declaration")
CMerchantTable = object  # forward declaration (python: "what is a forward declaration")
CMobTable = object  # forward declaration (python: "what is a forward declaration")
CNewbieTable = object  # forward declaration (python: "what is a forward declaration")
CNPCTable = object  # forward declaration (python: "what is a forward declaration")
CPCTable = object  # forward declaration (python: "what is a forward declaration")
CStatusTransformTable = object  # forward declaration (python: "what is a forward declaration")

CItemOptionTable = object  # forward declaration (python: "what is a forward declaration")
CItemTable = object  # forward declaration (python: "what is a forward declaration")
CUseItemTable = object  # forward declaration (python: "what is a forward declaration")
CDragonBallTable = object  # forward declaration (python: "what is a forward declaration")
CDragonBallRewardTable = object  # forward declaration (python: "what is a forward declaration")
CDragonBallReturnPointTable = object  # forward declaration (python: "what is a forward declaration")

CActionTable = object  # forward declaration (python: "what is a forward declaration")
CChatCommandTable = object  # forward declaration (python: "what is a forward declaration")
CDirectionLinkTable = object  # forward declaration (python: "what is a forward declaration")
CFormulaTable = object  # forward declaration (python: "what is a forward declaration")
CServerConfigTable = object  # forward declaration (python: "what is a forward declaration")

CCharmTable = object  # forward declaration (python: "what is a forward declaration")

CQuestDropTable = object  # forward declaration (python: "what is a forward declaration")
CQuestItemTable = object  # forward declaration (python: "what is a forward declaration")
CQuestProbabilityTable = object  # forward declaration (python: "what is a forward declaration")
CQuestTextDataTable = object  # forward declaration (python: "what is a forward declaration")
CQuestRewardTable = object  # forward declaration (python: "what is a forward declaration")

CHTBSetTable = object  # forward declaration (python: "what is a forward declaration")
CSkillTable = object  # forward declaration (python: "what is a forward declaration")
CSystemEffectTable = object  # forward declaration (python: "what is a forward declaration")

CTextAllTable = object  # forward declaration (python: "what is a forward declaration")
CChattingFilterTable = object  # forward declaration (python: "what is a forward declaration")

CObjectTable = object  # forward declaration (python: "what is a forward declaration")
CSpawnTable = object  # forward declaration (python: "what is a forward declaration")
CWayPointTable = object  # forward declaration (python: "what is a forward declaration")
CWorldTable = object  # forward declaration (python: "what is a forward declaration")
CWorldZoneTable = object  # forward declaration (python: "what is a forward declaration")
CWorldPlayTable = object  # forward declaration (python: "what is a forward declaration")
CWorldMapTable = object  # forward declaration (python: "what is a forward declaration")
CLandMarkTable = object  # forward declaration (python: "what is a forward declaration")
CModelToolCharDataTable = object  # forward declaration (python: "what is a forward declaration")
CModelToolObjDataTable = object  # forward declaration (python: "what is a forward declaration")
CWorldPathTable = object  # forward declaration (python: "what is a forward declaration")

CTimeQuestTable = object  # forward declaration (python: "what is a forward declaration")
CRankBattleTable = object  # forward declaration (python: "what is a forward declaration")
CBudokaiTable = object  # forward declaration (python: "what is a forward declaration")
CDungeonTable = object  # forward declaration (python: "what is a forward declaration")

CTableFileNameList = object  # forward declaration (python: "what is a forward declaration")

CGuideHintTable = object  # forward declaration (python: "what is a forward declaration")
CPortalTable = object  # forward declaration (python: "what is a forward declaration")
CNpcSpeechTable = object  # forward declaration (python: "what is a forward declaration")
CSetItemTable = object  # forward declaration (python: "what is a forward declaration")
CScriptLinkTable = object  # forward declaration (python: "what is a forward declaration")
CQuestNarrationTable = object  # forward declaration (python: "what is a forward declaration")

CVehicleTable = object  # forward declaration (python: "what is a forward declaration")
CItemRecipeTable = object  # forward declaration (python: "what is a forward declaration")


CDynamicObjectTable = object  # forward declaration (python: "what is a forward declaration")
CMobMovePatternTable = object  # forward declaration (python: "what is a forward declaration")
CDojoTable = object  # forward declaration (python: "what is a forward declaration")
CItemMixMachineTable = object  # forward declaration (python: "what is a forward declaration")

CHLSItemTable = object  # forward declaration (python: "what is a forward declaration")

#new
CCharTitleTable = object  # forward declaration (python: "what is a forward declaration")
CDwcTable = object  # forward declaration (python: "what is a forward declaration")
CDwcMissionTable = object  # forward declaration (python: "what is a forward declaration")
CItemBagListTable = object  # forward declaration (python: "what is a forward declaration")
CItemEnchantTable = object  # forward declaration (python: "what is a forward declaration")
CItemGroupListTable = object  # forward declaration (python: "what is a forward declaration")
CMascotTable = object  # forward declaration (python: "what is a forward declaration")
CQuestRewardSelectTable = object  # forward declaration (python: "what is a forward declaration")
CMascotGradeTable = object  # forward declaration (python: "what is a forward declaration")
CMascotStatusTable = object  # forward declaration (python: "what is a forward declaration")
CItemMixExpTable = object  # forward declaration (python: "what is a forward declaration")
CItemUpgradeRateNewTable = object  # forward declaration (python: "what is a forward declaration")
CAirCostumeTable = object  # forward declaration (python: "what is a forward declaration")
CCommonConfigTable = object  # forward declaration (python: "what is a forward declaration")
CSlotMachineTable = object  # forward declaration (python: "what is a forward declaration")
CHlsSlotMachineItemTable = object  # forward declaration (python: "what is a forward declaration")
CItemDisassembleTable = object  # forward declaration (python: "what is a forward declaration")
CNpcServerTable = object  # forward declaration (python: "what is a forward declaration")
CMobServerTable = object  # forward declaration (python: "what is a forward declaration")
CEventSystemTable = object  # forward declaration (python: "what is a forward declaration")
CDynamicFieldSystemTable = object  # forward declaration (python: "what is a forward declaration")



class CTableContainer:
    # public:  (we are all consenting adults here)
    class eTABLE(IntEnum):
        # Character
        TABLE_EXP = 0
        TABLE_HELP = auto()
        TABLE_MERCHANT = auto()
        TABLE_MOB = auto()
        TABLE_NEWBIE = auto()
        TABLE_NPC = auto()
        TABLE_PC = auto()
        TABLE_STATUS_TRANSFORM = auto()
        TABLE_GUIDE_HINT = auto()

        # Item
        TABLE_ITEM_OPTION = auto()
        TABLE_ITEM = auto()
        TABLE_USE_ITEM = auto()
        TABLE_SET_ITEM = auto()
        TABLE_DRAGONBALL = auto()
        TABLE_DRAGONBALL_REWARD = auto()
        TABLE_DRAGONBALL_RETURN_POINT = auto()  #new


        # Misc
        TABLE_ACTION = auto()
        TABLE_CHAT_COMMAND = auto()
        TABLE_DIRECTION_LINK = auto()
        TABLE_FORMULA = auto()
        TABLE_SERVERCONFIG = auto()

        # Party
        TABLE_CHARM = auto()

        # Quest
        TABLE_QUEST_DROP = auto()
        TABLE_QUEST_ITEM = auto()
        TABLE_QUEST_PROBABILITY = auto()
        TABLE_QUEST_TEXT_DATA = auto()
        TABLE_QUEST_REWARD = auto()
        TABLE_QUEST_REWARD_SELECT = auto()  #new

        # Rule
        TABLE_RANKBATTLE = auto()
        TABLE_TIMEQUEST = auto()
        TABLE_BUDOKAI = auto()

        # Skill
        TABLE_HTB_SET = auto()
        TABLE_SKILL = auto()
        TABLE_SYSTEM_EFFECT = auto()

        # Text
        TABLE_TEXT_ALL = auto()
        TABLE_CHATTING_FILTER = auto()
        TABLE_TEXT_SERVER = auto()

        # World
        TABLE_LAND_MARK = auto()
        TABLE_OBJECT = auto()
        TABLE_NPC_SPAWN = auto()
        TABLE_MOB_SPAWN = auto()
        TABLE_WORLD_MAP = auto()
        TABLE_WORLD = auto()
        TABLE_WORLD_ZONE = auto()
        TABLE_WORLD_PLAY = auto()

        # GraphicData
        TABLE_MODEL_TOOL_CHAR = auto()
        TABLE_MODEL_TOOL_OBJ = auto()

        # World Data
        TABLE_PASS_POINT = auto()

        # Portal Data
        TABLE_PORTAL = auto()

        TABLE_SPEECH = auto()

        TABLE_SCRIPT_LINK = auto()
        TABLE_DUNGEON = auto()

        TABLE_QUEST_NARRATION = auto()

        TABLE_VEHICLE = auto()
        TABLE_ITEM_RECIPE = auto()
        TABLE_ITEM_RECIPE_NEW = auto()  #new
        TABLE_DYNAMIC_OBJECT = auto()
        TABLE_MOB_MOVE_PATTERN = auto()
        TABLE_DOJO = auto()
        TABLE_ITEM_UPGRADE_RATE_NEW = auto()  #new
        TABLE_MIX_MACHINE = auto()
        TABLE_ITEM_MIX_EXP = auto()  #new

        TABLE_HLS_ITEM = auto()
        TABLE_HLS_SLOT_MACHINE = auto()
        TABLE_HLS_SLOT_MACHINE_ITEM = auto()

        TABLE_NPC_SERVER = auto()  #new
        TABLE_MOB_SERVER = auto()  #new
        TABLE_ITEM_ENCHANT = auto()  #new
        TABLE_ITEM_DISASSEMBLE = auto()

        #mascot
        TABLE_MASCOT = auto()  #new
        TABLE_MASCOT_GRADE = auto()  #new
        TABLE_MASCOT_STATUS = auto()  #new

        TABLE_COMMON_CONFIG = auto()  #new
        TABLE_DWC = auto()  #new
        TABLE_DWCMISSION = auto()  #new
        TABLE_CHARTITLE = auto()  #new
        TABLE_EVENT_SYSTEM = auto()  #new
        TABLE_DYNAMIC_FIELD_SYSTEM = auto()  #new
        TABLE_ITEM_BAG_LIST = auto()  #new
        TABLE_ITEM_GROUP_LIST = auto()  #new
        TABLE_AIR_COSTUME = auto()  #new

        TABLE_COUNT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)

    SPAWNTABLEMAP = dict
    SPAWNTABLEIT = SPAWNTABLEMAP.iterator
    SPAWNTABLEVAL = SPAWNTABLEMAP.value_type

    OBJTABLEMAP = dict
    OBJTABLEIT = OBJTABLEMAP.iterator
    OBJTABLEVAL = OBJTABLEMAP.value_type


    # public:  (we are all consenting adults here)

    class ICallBack:
        # public:  (we are all consenting adults here)
        @abstractmethod
        def Call(self, pfilename, pSeralize, pszCryptPassword) -> "bool": ...

    # Create 사용 시 pCall 이 NULL 일 경우 이전의 방식과 동일하게 동작한다. pCall -> Client 사용용
    # Create pCall used in this way, the behavior is the same as the previous case NULL. pCall -> Client for use
    def Create(self, rTableFlag, pszPath, pFileNameList, eLoadingMethod, dwCodePage, pCall) -> "bool": ...

    def Create(self, rTableFlag, pwszPath, pFileNameList, eLoadingMethod, dwCodePage, pCall) -> "bool": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...


    # public:  (we are all consenting adults here)

    def Reload(self, rTableFlag, pFileNameList) -> "bool": ...

    #update current tables with the ones from localize folder (required for merge tool)
    def Update(self, rTableFlag, pFileNameList) -> "bool": ...

    def SaveToFile(self, rTableFlag, pFileNameList, bNeedToEncrypt) -> "bool": ...

    def SetPath(self, pszPath) -> None: ...

    def SetPath(self, pwszPath) -> None:
        m_wstrPath = pwszPath

    # protected:  (we are all consenting adults here)

    def InitializeTable(self, pTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializeTable(self, pTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializeTable(self, pTextAllTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializeTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializePackTable(self, pTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializePackTable(self, pTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializePackTable(self, pTextAllTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def InitializePackTable(self, pTextAllTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool": ...

    def ReloadTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...
    def ReloadTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...

    #Update tables with data from localize folder
    def UpdateTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...
    def UpdateTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...

    def UpdateTextAllTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...
    def UpdateTextAllTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension) -> "bool": ...

    # private:  (we are all consenting adults here)

    # template<class T>  (duck typing has entered the chat)
    def DboCreateTable(self, szClassName, serializer, pwszFileName, pTable, pCall) -> None:
        if not *pTable:
            pNewTable = T

            if False == pNewTable.Create(m_dwCodePage):
                CTable.CallErrorCallbackFunction("%s::Create() failed.(Table : %s)", szClassName)
                del pNewTable

            *pTable = pNewTable

        if None == pCall:
            if False == InitializeTable(*pTable, serializer, pwszFileName, None):
                CTable.CallErrorCallbackFunction("InitializeTable() failed.(Table : %s)", szClassName)
                del pTable
        else:
            if False == InitializePackTable(*pTable, serializer, pwszFileName, pCall):
                CTable.CallErrorCallbackFunction("InitializeTable() failed.(Table : %s)", szClassName)
                del pTable

    # public:  (we are all consenting adults here)

    # Character
    def GetExpTable(self) -> "CExpTable":
        return m_pExpTable

    def GetGuideHintTable(self) -> "CGuideHintTable":
        return m_pGuideHintTable

    def GetHelpTable(self) -> "CHelpTable":
        return m_pHelpTable

    def GetMerchantTable(self) -> "CMerchantTable":
        return m_pMerchantTable

    def GetMobTable(self) -> "CMobTable":
        return m_pMobTable

    def GetNewbieTable(self) -> "CNewbieTable":
        return m_pNewbieTable

    def GetNpcTable(self) -> "CNPCTable":
        return m_pNpcTable

    def GetPcTable(self) -> "CPCTable":
        return m_pPcTable

    def GetStatusTransformTable(self) -> "CStatusTransformTable":
        return m_pStatusTransformTable

    #new
    def GetCharTitleTable(self) -> "CCharTitleTable":
        return m_pCharTitleTable
    def GetDwcTable(self) -> "CDwcTable":
        return m_pDwcTable
    def GetDwcMissionTable(self) -> "CDwcMissionTable":
        return m_pDwcMissionTable
    def GetItemBagListTable(self) -> "CItemBagListTable":
        return m_pItemBagListTable
    def GetItemEnchantTable(self) -> "CItemEnchantTable":
        return m_pItemEnchantTable
    def GetItemGroupListTable(self) -> "CItemGroupListTable":
        return m_pItemGroupListTable
    def GetMascotTable(self) -> "CMascotTable":
        return m_pMascotTable
    def GetQuestRewardSelectTable(self) -> "CQuestRewardSelectTable":
        return m_pQuestRewardSelectTable
    def GetMascotGradeTable(self) -> "CMascotGradeTable":
        return m_pMascotGradeTable
    def GetMascotStatusTable(self) -> "CMascotStatusTable":
        return m_pMascotStatusTable
    def GetItemMixExpTable(self) -> "CItemMixExpTable":
        return m_pItemMixExpTable
    def GetItemUpgradeRateNewTable(self) -> "CItemUpgradeRateNewTable":
        return m_pItemUpgradeRateNewTable
    def GetAirCostumeTable(self) -> "CAirCostumeTable":
        return m_pAirCostumeTable
    def GetCommonConfigTable(self) -> "CCommonConfigTable":
        return m_pCommonConfigTable
    def GetNpcServerTable(self) -> "CNpcServerTable":
        return m_pNpcServerTable
    def GetMobServerTable(self) -> "CMobServerTable":
        return m_pMobServerTable

    # Item
    def GetDragonBallRewardTable(self) -> "CDragonBallRewardTable":
        return m_pDragonBallRewardTable
    def GetDragonBallTable(self) -> "CDragonBallTable":
        return m_pDragonBallTable
    def GetDragonBallReturnPointTable(self) -> "CDragonBallReturnPointTable":
        return m_pDragonBallReturnPointTable

    def GetItemOptionTable(self) -> "CItemOptionTable":
        return m_pItemOptionTable

    def GetItemTable(self) -> "CItemTable":
        return m_pItemTable

    def GetUseItemTable(self) -> "CUseItemTable":
        return m_pUseItemTable

    def GetSetItemTable(self) -> "CSetItemTable":
        return m_pSetItemTable

    def GetItemDisassembleTable(self) -> "CItemDisassembleTable":
        return m_pItemDisassembleTable

    # Misc
    def GetActionTable(self) -> "CActionTable":
        return m_pActionTable

    def GetChatCommandTable(self) -> "CChatCommandTable":
        return m_pChatCommandTable

    def GetDirectionLinkTable(self) -> "CDirectionLinkTable":
        return m_pDirectionLinkTable

    def GetFormulaTable(self) -> "CFormulaTable":
        return m_pFormulaTable

    def GetServerConfigTable(self) -> "CServerConfigTable":
        return m_pServerConfigTable

    # Party
    def GetCharmTable(self) -> "CCharmTable":
        return m_pCharmTable

    # Quest
    def GetQuestDropTable(self) -> "CQuestDropTable":
        return m_pQuestDropTable

    def GetQuestItemTable(self) -> "CQuestItemTable":
        return m_pQuestItemTable

    def GetQuestProbabilityTable(self) -> "CQuestProbabilityTable":
        return m_pQuestProbalityTable

    def GetQuestTextDataTable(self) -> "CQuestTextDataTable":
        return m_pQuestTextDataTable

    def GetQuestRewardTable(self) -> "CQuestRewardTable":
        return m_pQuestRewardTable

    # Rule
    def GetRankBattleTable(self) -> "CRankBattleTable":
        return m_pRankBattleTable

    def GetTimeQuestTable(self) -> "CTimeQuestTable":
        return m_pTimeQuestTable

    def GetBudokaiTable(self) -> "CBudokaiTable":
        return m_pBudokaiTable

    def GetDungeonTable(self) -> "CDungeonTable":
        return m_pDungeonTable
    # Skill
    def GetHTBSetTable(self) -> "CHTBSetTable":
        return m_pHTBSetTable

    def GetSkillTable(self) -> "CSkillTable":
        return m_pSkillTable

    def GetSystemEffectTable(self) -> "CSystemEffectTable":
        return m_pSystemEffectTable

    # Text
    def GetTextAllTable(self) -> "CTextAllTable":
        return m_pTextAllTable
    def GetChattingFilterTable(self) -> "CChattingFilterTable":
        return m_pChattingFilterTable

    # World
    def GetLandMarkTable(self) -> "CLandMarkTable":
        return m_pLandMarkTable

    def GetObjectTable(self, worldTblidx) -> "CObjectTable": ...

    def GetNpcSpawnTable(self, worldTblidx) -> "CSpawnTable": ...

    def GetMobSpawnTable(self, worldTblidx) -> "CSpawnTable": ...

    def GetWorldMapTable(self) -> "CWorldMapTable":
        return m_pWorldMapTable

    def GetWorldTable(self) -> "CWorldTable":
        return m_pWorldTable

    def GetWorldZoneTable(self) -> "CWorldZoneTable":
        return m_pWorldZoneTable

    # Graphic Data
    def GetModelToolCharDataTable(self) -> "CModelToolCharDataTable":
        return m_pCharDataAnimTable

    def GetModelToolObjDataTable(self) -> "CModelToolObjDataTable":
        return m_pObjDataAnimTable

    # World Data
    def GetWorldPathTable(self) -> "CWorldPathTable":
        return m_pWorldPathTable

    def GetWorldPlayTable(self) -> "CWorldPlayTable":
        return m_pWorldPlayTable

    # Portal Data
    def GetPortalTable(self) -> "CPortalTable":
        return m_pPortalTable

    def GetNpcSpeechTable(self) -> "CNpcSpeechTable":
        return m_pNpcSpeechTable

    def GetScriptLinkTable(self) -> "CScriptLinkTable":
        return m_pScriptLinkTable

    def GetQuestNarrationTable(self) -> "CQuestNarrationTable":
        return m_pQuestNarrationTable

    def GetVehicleTable(self) -> "CVehicleTable":
        return m_pVehicleTable

    def GetItemRecipeTable(self) -> "CItemRecipeTable":
        return m_pItemRecipeTable

    def GetDynamicObjectTable(self) -> "CDynamicObjectTable":
        return m_pDynamicObjectTable

    def GetMobMovePatternTable(self) -> "CMobMovePatternTable":
        return m_pMobMovePatternTable

    def GetDojoTable(self) -> "CDojoTable":
        return m_pDojoTable

    def GetItemMixMachineTable(self) -> "CItemMixMachineTable":
        return m_pItemMixMachineTable

    def GetHLSItemTable(self) -> "CHLSItemTable":
        return m_pHLSItemTable

    def GetSlotMachineTable(self) -> "CSlotMachineTable":
        return m_pSlotMachineTable

    def GetSlotMachineItemTable(self) -> "CHlsSlotMachineItemTable":
        return m_pHlsSlotMachineItemTable

    def GetEventSystemTable(self) -> "CEventSystemTable":
        return m_pEventSystemTable
    def GetDynamicFieldSystemTable(self) -> "CDynamicFieldSystemTable":
        return m_pDynamicFieldSystemTable


    # public:  (we are all consenting adults here)

    def BeginObjectTable(self) -> "OBJTABLEIT": ...

    def EndObjectTable(self) -> "OBJTABLEIT": ...

    def BeginNpcSpawnTable(self) -> "SPAWNTABLEIT": ...

    def EndNpcSpawnTable(self) -> "SPAWNTABLEIT": ...

    def BeginMobSpawnTable(self) -> "SPAWNTABLEIT": ...

    def EndMobSpawnTable(self) -> "SPAWNTABLEIT": ...


    # protected:  (we are all consenting adults here)

    self.m_wstrPath: "NtlWString" = None

    self.m_eLoadingMethod: "CTable.eLOADING_METHOD" = None

    self.m_dwCodePage: "DWORD" = None

    # Character
    self.m_pExpTable: "CExpTable" = None

    self.m_pGuideHintTable: "CGuideHintTable" = None

    self.m_pHelpTable: "CHelpTable" = None

    self.m_pMerchantTable: "CMerchantTable" = None

    self.m_pMobTable: "CMobTable" = None

    self.m_pNewbieTable: "CNewbieTable" = None

    self.m_pNpcTable: "CNPCTable" = None

    self.m_pPcTable: "CPCTable" = None

    self.m_pStatusTransformTable: "CStatusTransformTable" = None

    #new
    self.m_pCharTitleTable: "CCharTitleTable" = None
    self.m_pDwcTable: "CDwcTable" = None
    self.m_pDwcMissionTable: "CDwcMissionTable" = None
    self.m_pItemBagListTable: "CItemBagListTable" = None
    self.m_pItemEnchantTable: "CItemEnchantTable" = None
    self.m_pItemGroupListTable: "CItemGroupListTable" = None
    self.m_pMascotTable: "CMascotTable" = None
    self.m_pQuestRewardSelectTable: "CQuestRewardSelectTable" = None
    self.m_pMascotGradeTable: "CMascotGradeTable" = None
    self.m_pMascotStatusTable: "CMascotStatusTable" = None
    self.m_pItemMixExpTable: "CItemMixExpTable" = None
    self.m_pItemUpgradeRateNewTable: "CItemUpgradeRateNewTable" = None
    self.m_pAirCostumeTable: "CAirCostumeTable" = None
    self.m_pCommonConfigTable: "CCommonConfigTable" = None
    self.m_pNpcServerTable: "CNpcServerTable" = None
    self.m_pMobServerTable: "CMobServerTable" = None
    self.m_pEventSystemTable: "CEventSystemTable" = None
    self.m_pDynamicFieldSystemTable: "CDynamicFieldSystemTable" = None

    # Item
    self.m_pDragonBallRewardTable: "CDragonBallRewardTable" = None
    self.m_pDragonBallTable: "CDragonBallTable" = None
    self.m_pDragonBallReturnPointTable: "CDragonBallReturnPointTable" = None

    self.m_pItemOptionTable: "CItemOptionTable" = None

    self.m_pItemTable: "CItemTable" = None

    self.m_pUseItemTable: "CUseItemTable" = None

    self.m_pSetItemTable: "CSetItemTable" = None

    self.m_pItemDisassembleTable: "CItemDisassembleTable" = None

    # Misc
    self.m_pActionTable: "CActionTable" = None

    self.m_pChatCommandTable: "CChatCommandTable" = None

    self.m_pDirectionLinkTable: "CDirectionLinkTable" = None

    self.m_pFormulaTable: "CFormulaTable" = None

    self.m_pServerConfigTable: "CServerConfigTable" = None

    # Party
    self.m_pCharmTable: "CCharmTable" = None

    # Quest
    self.m_pQuestDropTable: "CQuestDropTable" = None  # 퀘스트 드롭 아이템 테이블

    self.m_pQuestItemTable: "CQuestItemTable" = None  # 퀘스트 아이템 테이블

    self.m_pQuestProbalityTable: "CQuestProbabilityTable" = None

    self.m_pQuestTextDataTable: "CQuestTextDataTable" = None

    self.m_pQuestRewardTable: "CQuestRewardTable" = None

    # Rule
    self.m_pRankBattleTable: "CRankBattleTable" = None

    self.m_pTimeQuestTable: "CTimeQuestTable" = None

    self.m_pBudokaiTable: "CBudokaiTable" = None

    self.m_pDungeonTable: "CDungeonTable" = None
    # Skill
    self.m_pHTBSetTable: "CHTBSetTable" = None

    self.m_pSkillTable: "CSkillTable" = None

    self.m_pSystemEffectTable: "CSystemEffectTable" = None

    # Text
    self.m_pTextAllTable: "CTextAllTable" = None
    self.m_pChattingFilterTable: "CChattingFilterTable" = None

    # World
    self.m_pLandMarkTable: "CLandMarkTable" = None

    self.m_mapObjectTable: "OBJTABLEMAP" = None

    self.m_mapNpcSpawnTable: "SPAWNTABLEMAP" = None

    self.m_mapMobSpawnTable: "SPAWNTABLEMAP" = None

    self.m_pWorldMapTable: "CWorldMapTable" = None

    self.m_pWorldTable: "CWorldTable" = None

    self.m_pWorldZoneTable: "CWorldZoneTable" = None

    self.m_pWorldPlayTable: "CWorldPlayTable" = None

    # Graphic Data
    self.m_pCharDataAnimTable: "CModelToolCharDataTable" = None

    self.m_pObjDataAnimTable: "CModelToolObjDataTable" = None

    # World Data
    self.m_pWorldPathTable: "CWorldPathTable" = None

    # Portal Data
    self.m_pPortalTable: "CPortalTable" = None

    self.m_pNpcSpeechTable: "CNpcSpeechTable" = None

    self.m_pScriptLinkTable: "CScriptLinkTable" = None

    self.m_pQuestNarrationTable: "CQuestNarrationTable" = None

    self.m_pVehicleTable: "CVehicleTable" = None

    self.m_pItemRecipeTable: "CItemRecipeTable" = None

    self.m_pDynamicObjectTable: "CDynamicObjectTable" = None

    self.m_pMobMovePatternTable: "CMobMovePatternTable" = None

    self.m_pDojoTable: "CDojoTable" = None

    self.m_pItemMixMachineTable: "CItemMixMachineTable" = None

    self.m_pHLSItemTable: "CHLSItemTable" = None

    self.m_pSlotMachineTable: "CSlotMachineTable" = None

    self.m_pHlsSlotMachineItemTable: "CHlsSlotMachineItemTable" = None
