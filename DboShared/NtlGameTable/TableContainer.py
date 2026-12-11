# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/TableContainer.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/TableContainer.cpp` (2854 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	TableContainer.cpp
#
#	Begin		:	2007-01-31
#
#	Copyright	:	�� NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from ......NtlLib.Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)

from ExpTable import *  # noqa: F403 (it is fine)
from HelpTable import *  # noqa: F403 (it is fine)
from MerchantTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NewbieTable import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from PCTable import *  # noqa: F403 (it is fine)
from StatusTransformTable import *  # noqa: F403 (it is fine)
from GuideHintTable import *  # noqa: F403 (it is fine)

from ItemOptionTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from UseItemTable import *  # noqa: F403 (it is fine)
from SetItemTable import *  # noqa: F403 (it is fine)

from DragonBallTable import *  # noqa: F403 (it is fine)
from DragonBallRewardTable import *  # noqa: F403 (it is fine)
from DragonBallReturnPointTable import *  # noqa: F403 (it is fine)

from ActionTable import *  # noqa: F403 (it is fine)
from ChatCommandTable import *  # noqa: F403 (it is fine)
from DirectionLinkTable import *  # noqa: F403 (it is fine)
from FormulaTable import *  # noqa: F403 (it is fine)
from ServerConfigTable import *  # noqa: F403 (it is fine)

from CharmTable import *  # noqa: F403 (it is fine)

from QuestDropTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from QuestProbabilityTable import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from QuestRewardTable import *  # noqa: F403 (it is fine)

from HTBSetTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)

from TextAllTable import *  # noqa: F403 (it is fine)
from ChattingFilterTable import *  # noqa: F403 (it is fine)

from ObjectTable import *  # noqa: F403 (it is fine)
from SpawnTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from WorldZoneTable import *  # noqa: F403 (it is fine)
from WorldMapTable import *  # noqa: F403 (it is fine)
from LandMarkTable import *  # noqa: F403 (it is fine)
from WorldPathTable import *  # noqa: F403 (it is fine)
from WorldPlayTable import *  # noqa: F403 (it is fine)
from PortalTable import *  # noqa: F403 (it is fine)
from NpcSpeechTable import *  # noqa: F403 (it is fine)
from SetItemTable import *  # noqa: F403 (it is fine)

from TimeQuestTable import *  # noqa: F403 (it is fine)
from RankBattleTable import *  # noqa: F403 (it is fine)
from BudokaiTable import *  # noqa: F403 (it is fine)
from ScriptLinkTable import *  # noqa: F403 (it is fine)
from DungeonTable import *  # noqa: F403 (it is fine)

from ModelToolCharDataTable import *  # noqa: F403 (it is fine)
from ModelToolObjDataTable import *  # noqa: F403 (it is fine)

from QuestNarrationTable import *  # noqa: F403 (it is fine)

from VehicleTable import *  # noqa: F403 (it is fine)

from ItemRecipeTable import *  # noqa: F403 (it is fine)

from DynamicObjectTable import *  # noqa: F403 (it is fine)
from MobMovePatternTable import *  # noqa: F403 (it is fine)

from DojoTable import *  # noqa: F403 (it is fine)
from ItemMixMachineTable import *  # noqa: F403 (it is fine)

from HLSItemTable import *  # noqa: F403 (it is fine)

from NtlFileSerializer import *  # noqa: F403 (it is fine)
from NtlStringHandler import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)


#new
from CharTitleTable import *  # noqa: F403 (it is fine)
from DwcTable import *  # noqa: F403 (it is fine)
from DwcMissionTable import *  # noqa: F403 (it is fine)
from ItemBagListTable import *  # noqa: F403 (it is fine)
from ItemEnchantTable import *  # noqa: F403 (it is fine)
from ItemGroupListTable import *  # noqa: F403 (it is fine)
from MascotTable import *  # noqa: F403 (it is fine)
from QuestRewardSelectTable import *  # noqa: F403 (it is fine)
from MascotGradeTable import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from ItemMixExpTable import *  # noqa: F403 (it is fine)
from ItemUpgradeRateNewTable import *  # noqa: F403 (it is fine)
from AirCostumeTable import *  # noqa: F403 (it is fine)
from CommonConfigTable import *  # noqa: F403 (it is fine)
from SlotMachineTable import *  # noqa: F403 (it is fine)
from HlsSlotMachineItemTable import *  # noqa: F403 (it is fine)
from ItemDisassembleTable import *  # noqa: F403 (it is fine)
from ContentsOnOffTable import *  # noqa: F403 (it is fine)
from NpcServerTable import *  # noqa: F403 (it is fine)
from MobServerTable import *  # noqa: F403 (it is fine)
from MobServerTable import *  # noqa: F403 (it is fine)
from EventSystemTable import *  # noqa: F403 (it is fine)
from DynamicFieldSystemTable import *  # noqa: F403 (it is fine)



DBO_CREATE_TABLE = lambda table_class_name, serializer, file_name_without_extension, table_pointer_variable, table_call_back: None
{ \
if None != table_pointer_variable:
    \
{ \
CTable.CallErrorCallbackFunction("The table is already created.(Table : %s)", #table_class_name); \
del table_pointer_variable
\
\
pTable = table_class_name
\
if None == pTable:
    \
{ \
CTable.CallErrorCallbackFunction("new operation failed.(Table : %s)", #table_class_name); \
Destroy(); \
return False
\
\
if False == pTable.Create(m_dwCodePage):
    \
{ \
CTable.CallErrorCallbackFunction("%s::Create() failed.(Table : %s)", #table_class_name); \
del pTable
\
\
Destroy(); \
return False
\
\
if None == table_call_back:
    \
{ \
if False == InitializeTable(pTable, serializer, file_name_without_extension, table_call_back):
    \
{ \
CTable.CallErrorCallbackFunction("InitializeTable() failed.(Table : %s)", #table_class_name); \
del pTable
\
\
Destroy(); \
return False
\
\
\
else:
    \
{ \
if False == InitializePackTable(pTable, serializer, file_name_without_extension, table_call_back):
    \
{ \
CTable.CallErrorCallbackFunction("InitializeTable() failed.(Table : %s)", #table_class_name); \
del pTable
\
\
Destroy(); \
return False
\
\
\
table_pointer_variable = pTable
\
\

DBO_RELOAD_TABLE = lambda table_class_name, serializer, file_name_without_extension, table_pointer_variable: None
{ \
if None == table_pointer_variable:
    \
{ \
CTable.CallErrorCallbackFunction("The table is not created.(Table : %s)", #table_class_name); \
return False
\
\
if False == ReloadTable( table_pointer_variable, serializer, file_name_without_extension ):
    \
{ \
CTable.CallErrorCallbackFunction("%s::ReloadTable() failed.(Table : %s)", #table_class_name); \
return False
\
\


DBO_UPDATE_TABLE = lambda table_class_name, serializer, file_name_without_extension, table_pointer_variable: None
{ \
if None == table_pointer_variable:
    \
{ \
CTable.CallErrorCallbackFunction("The table is not created.(Table : %s)", #table_class_name); \
return False
\
\
if False == UpdateTable( table_pointer_variable, serializer, file_name_without_extension ):
    \
{ \
CTable.CallErrorCallbackFunction("%s::UpdateTable() failed.(Table : %s)", #table_class_name); \
return False
\
\

DBO_CREATE_AND_REGISTER_TABLE = lambda table_class_name, serializer, file_name_without_extension, table_map, tblidx, table_call_back: None
{ \
pNewTable = None
\
DBO_CREATE_TABLE(table_class_name, serializer, file_name_without_extension, pNewTable, table_call_back); \
\
if False == table_map.insert(std.pair<TBLIDX, table_class_name*>(tblidx, pNewTable)).second:
    \
{ \
_ASSERTE( not "table_map.insert Fail"); \
del pNewTable
\
\
Destroy(); \
return False
\
\


DBO_EXPORT_TABLE = lambda table_object_pointer, serializer, file_name_without_extension, need_to_encrypt: None
{ \
serializer.Refresh(); \
\
wstrFullPath: "NtlWString" = None
\
\
wstrFullPath = m_wstrPath
\
wstrFullPath += NTL_W("\\"); \
wstrFullPath += file_name_without_extension
\
if False == need_to_encrypt:
    \
{ \
wstrFullPath += NTL_W(".rdf"); \
\
table_object_pointer.SaveToBinary(serializer); \
\
serializer.SaveFile((wstrFullPath.c_str()), False); \
\
else:
    \
{ \
wstrFullPath += NTL_W(".edf"); \
\
dataSerializer: "CNtlFileSerializer" = None
\
table_object_pointer.SaveToBinary(dataSerializer); \
\
nDataSize = dataSerializer.GetDataSize(); \
serializer << nDataSize
\
serializer.In(dataSerializer.GetData(), nDataSize); \
\
serializer.SaveFile((wstrFullPath.c_str()), True, NTL_W("KEY_FOR_GAME_DATA_TABLE")); \
\

DBO_EXPORT_REGISTERED_TABLE = lambda table_class_name, serializer, file_name_without_extension, need_to_encrypt, table_map, tblidx: None
{ \
dict.iterator iter
\
iter = table_map.find(tblidx); \
\
if table_map.end() != iter:
    \
{ \
pTable = iter.second
\
if None != pTable:
    \
{ \
DBO_EXPORT_TABLE(pTable, serializer, file_name_without_extension, need_to_encrypt); \
\
\


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    Init()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    Destroy()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Init(self) -> None:
    m_pExpTable = None
    m_pHelpTable = None
    m_pMerchantTable = None
    m_pMobTable = None
    m_pNewbieTable = None
    m_pNpcTable = None
    m_pPcTable = None
    m_pStatusTransformTable = None
    m_pGuideHintTable = None

    #new
    m_pCharTitleTable = None
    m_pDwcTable = None
    m_pDwcMissionTable = None
    m_pItemBagListTable = None
    m_pItemEnchantTable = None
    m_pItemGroupListTable = None
    m_pMascotTable = None
    m_pQuestRewardSelectTable = None
    m_pMascotGradeTable = None
    m_pMascotStatusTable = None
    m_pItemMixExpTable = None
    m_pItemUpgradeRateNewTable = None
    m_pAirCostumeTable = None
    m_pCommonConfigTable = None
    m_pNpcServerTable = None
    m_pMobServerTable = None
    m_pEventSystemTable = None
    m_pDynamicFieldSystemTable = None

    m_pItemOptionTable = None
    m_pItemTable = None

    m_pUseItemTable = None
    m_pSetItemTable = None

    m_pDragonBallTable = None
    m_pDragonBallRewardTable = None
    m_pDragonBallReturnPointTable = None

    m_pActionTable = None
    m_pChatCommandTable = None
    m_pDirectionLinkTable = None
    m_pFormulaTable = None
    m_pServerConfigTable = None

    m_pCharmTable = None

    m_pQuestDropTable = None
    m_pQuestItemTable = None
    m_pQuestProbalityTable = None
    m_pQuestTextDataTable = None
    m_pQuestRewardTable = None

    m_pHTBSetTable = None
    m_pSkillTable = None
    m_pSystemEffectTable = None

    m_pTextAllTable = None
    m_pChattingFilterTable = None

    m_mapObjectTable.clear()
    m_mapNpcSpawnTable.clear()
    m_mapMobSpawnTable.clear()
    m_pWorldTable = None
    m_pWorldZoneTable = None
    m_pWorldPlayTable = None

    m_pWorldMapTable = None
    m_pLandMarkTable = None

    m_pTimeQuestTable = None
    m_pRankBattleTable = None
    m_pBudokaiTable = None

    m_pCharDataAnimTable = None
    m_pObjDataAnimTable = None

    m_pWorldPathTable = None

    m_pPortalTable = None

    m_pNpcSpeechTable = None

    m_pScriptLinkTable = None
    m_pItemDisassembleTable = None
    m_pDungeonTable = None

    m_pQuestNarrationTable = None

    m_pVehicleTable = None

    m_pItemRecipeTable = None

    m_pDynamicObjectTable = None

    m_pMobMovePatternTable = None

    m_pDojoTable = None

    m_pItemMixMachineTable = None

    m_pHLSItemTable = None
    m_pSlotMachineTable = None
    m_pHlsSlotMachineItemTable = None



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, rTableFlag, pszPath, pFileNameList, eLoadingMethod, dwCodePage, pCall) -> "bool":
    pwszPath = Ntl_MB2WC(pszPath)
    if None == pwszPath:
        return False

    bResult = Create(rTableFlag, pwszPath, pFileNameList, eLoadingMethod, dwCodePage, pCall)

    Ntl_CleanUpHeapStringW(pwszPath)

    return bResult

def SetPath(self, pszPath) -> None:
    pwszPath = Ntl_MB2WC(pszPath)
    if None == pwszPath:
        return
    SetPath(pwszPath)
    Ntl_CleanUpHeapStringW(pwszPath)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Create(self, rTableFlag, pwszPath, pFileNameList, eLoadingMethod, dwCodePage, pCall) -> "bool":
    m_wstrPath = pwszPath
    m_eLoadingMethod = eLoadingMethod
    m_dwCodePage = dwCodePage

    serializer: "CNtlFileSerializer" = None

    #--------------------------------------------------------------------------------
    # Character
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_EXP):
        DBO_CREATE_TABLE(CExpTable, serializer, pFileNameList.GetFileNameW(TABLE_EXP), m_pExpTable, pCall)
    if False != rTableFlag.IsSet(TABLE_HELP):
        DBO_CREATE_TABLE(CHelpTable, serializer, pFileNameList.GetFileNameW(TABLE_HELP), m_pHelpTable, pCall)
    if False != rTableFlag.IsSet(TABLE_MERCHANT):
        DBO_CREATE_TABLE(CMerchantTable, serializer, pFileNameList.GetFileNameW(TABLE_MERCHANT), m_pMerchantTable, pCall)
    if False != rTableFlag.IsSet(TABLE_MOB):
        DBO_CREATE_TABLE(CMobTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB), m_pMobTable, pCall)
    if False != rTableFlag.IsSet(TABLE_NEWBIE):
        DBO_CREATE_TABLE(CNewbieTable, serializer, pFileNameList.GetFileNameW(TABLE_NEWBIE), m_pNewbieTable, pCall)
    if False != rTableFlag.IsSet(TABLE_NPC):
        DBO_CREATE_TABLE(CNPCTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC), m_pNpcTable, pCall)
    if False != rTableFlag.IsSet(TABLE_PC):
        DBO_CREATE_TABLE(CPCTable, serializer, pFileNameList.GetFileNameW(TABLE_PC), m_pPcTable, pCall)
    if False != rTableFlag.IsSet(TABLE_STATUS_TRANSFORM):
        DBO_CREATE_TABLE(CStatusTransformTable, serializer, pFileNameList.GetFileNameW(TABLE_STATUS_TRANSFORM), m_pStatusTransformTable, pCall)
    if False != rTableFlag.IsSet(TABLE_GUIDE_HINT):
        DBO_CREATE_TABLE(CGuideHintTable, serializer, pFileNameList.GetFileNameW(TABLE_GUIDE_HINT), m_pGuideHintTable, pCall)
    #-NEW----------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_CHARTITLE):
        DBO_CREATE_TABLE(CCharTitleTable, serializer, pFileNameList.GetFileNameW(TABLE_CHARTITLE), m_pCharTitleTable, pCall)

    if False != rTableFlag.IsSet(TABLE_DWC):
        DBO_CREATE_TABLE(CDwcTable, serializer, pFileNameList.GetFileNameW(TABLE_DWC), m_pDwcTable, pCall)
    if False != rTableFlag.IsSet(TABLE_DWCMISSION):
        DBO_CREATE_TABLE(CDwcMissionTable, serializer, pFileNameList.GetFileNameW(TABLE_DWCMISSION), m_pDwcMissionTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM_BAG_LIST):
        DBO_CREATE_TABLE(CItemBagListTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_BAG_LIST), m_pItemBagListTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM_ENCHANT):
        DBO_CREATE_TABLE(CItemEnchantTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_ENCHANT), m_pItemEnchantTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM_GROUP_LIST):
        DBO_CREATE_TABLE(CItemGroupListTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_GROUP_LIST), m_pItemGroupListTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM_UPGRADE_RATE_NEW):
        DBO_CREATE_TABLE(CItemUpgradeRateNewTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_UPGRADE_RATE_NEW), m_pItemUpgradeRateNewTable, pCall)
    if False != rTableFlag.IsSet(TABLE_MASCOT):
        DBO_CREATE_TABLE(CMascotTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT), m_pMascotTable, pCall)
    if False != rTableFlag.IsSet(TABLE_QUEST_REWARD_SELECT):
        DBO_CREATE_TABLE(CQuestRewardSelectTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_REWARD_SELECT), m_pQuestRewardSelectTable, pCall)
    if False != rTableFlag.IsSet(TABLE_MASCOT_GRADE):
        DBO_CREATE_TABLE(CMascotGradeTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT_GRADE), m_pMascotGradeTable, pCall)
    if False != rTableFlag.IsSet(TABLE_MASCOT_STATUS):
        DBO_CREATE_TABLE(CMascotStatusTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT_STATUS), m_pMascotStatusTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM_MIX_EXP):
        DBO_CREATE_TABLE(CItemMixExpTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_MIX_EXP), m_pItemMixExpTable, pCall)
    if False != rTableFlag.IsSet(TABLE_AIR_COSTUME):
        DBO_CREATE_TABLE(CAirCostumeTable, serializer, pFileNameList.GetFileNameW(TABLE_AIR_COSTUME), m_pAirCostumeTable, pCall)
    if False != rTableFlag.IsSet(TABLE_COMMON_CONFIG):
        DBO_CREATE_TABLE(CCommonConfigTable, serializer, pFileNameList.GetFileNameW(TABLE_COMMON_CONFIG), m_pCommonConfigTable, pCall)

    if False != rTableFlag.IsSet(TABLE_NPC_SERVER):
        DBO_CREATE_TABLE(CNpcServerTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC_SERVER), m_pNpcServerTable, pCall)
    # #ifdef _IS_SERVER_  (preprocessor? i barely know her)
    if False != rTableFlag.IsSet(TABLE_MOB_SERVER):
        DBO_CREATE_TABLE(CMobServerTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB_SERVER), m_pMobServerTable, pCall)

    if False != rTableFlag.IsSet(TABLE_EVENT_SYSTEM):
        DBO_CREATE_TABLE(CEventSystemTable, serializer, pFileNameList.GetFileNameW(TABLE_EVENT_SYSTEM), m_pEventSystemTable, pCall)

    if False != rTableFlag.IsSet(TABLE_DYNAMIC_FIELD_SYSTEM):
        DBO_CREATE_TABLE(CDynamicFieldSystemTable, serializer, pFileNameList.GetFileNameW(TABLE_DYNAMIC_FIELD_SYSTEM), m_pDynamicFieldSystemTable, pCall)
    # #endif
    #--------------------------------------------------------------------------------



    #--------------------------------------------------------------------------------
    # Item
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_ITEM_OPTION):
        DBO_CREATE_TABLE(CItemOptionTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_OPTION), m_pItemOptionTable, pCall)
    if False != rTableFlag.IsSet(TABLE_ITEM):
        DBO_CREATE_TABLE(CItemTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM), m_pItemTable, pCall)
    if False != rTableFlag.IsSet(TABLE_USE_ITEM):
        DBO_CREATE_TABLE(CUseItemTable, serializer, pFileNameList.GetFileNameW(TABLE_USE_ITEM), m_pUseItemTable, pCall)
    if False != rTableFlag.IsSet(TABLE_SET_ITEM):
        DBO_CREATE_TABLE(CSetItemTable, serializer, pFileNameList.GetFileNameW(TABLE_SET_ITEM), m_pSetItemTable, pCall)
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL):
        DBO_CREATE_TABLE(CDragonBallTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL), m_pDragonBallTable, pCall)
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL_REWARD):
        DBO_CREATE_TABLE(CDragonBallRewardTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL_REWARD), m_pDragonBallRewardTable, pCall)
    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL_RETURN_POINT):
        DBO_CREATE_TABLE(CDragonBallReturnPointTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL_RETURN_POINT), m_pDragonBallReturnPointTable, pCall)
    # #endif
    if False != rTableFlag.IsSet(TABLE_ITEM_DISASSEMBLE):
        DBO_CREATE_TABLE(CItemDisassembleTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_DISASSEMBLE), m_pItemDisassembleTable, pCall)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Misc
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_ACTION):
        DBO_CREATE_TABLE(CActionTable, serializer, pFileNameList.GetFileNameW(TABLE_ACTION), m_pActionTable, pCall)
    if False != rTableFlag.IsSet(TABLE_CHAT_COMMAND):
        DBO_CREATE_TABLE(CChatCommandTable, serializer, pFileNameList.GetFileNameW(TABLE_CHAT_COMMAND), m_pChatCommandTable, pCall)
    if False != rTableFlag.IsSet(TABLE_DIRECTION_LINK):
        DBO_CREATE_TABLE(CDirectionLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_DIRECTION_LINK), m_pDirectionLinkTable, pCall)
    if False != rTableFlag.IsSet(TABLE_FORMULA):
        DBO_CREATE_TABLE(CFormulaTable, serializer, pFileNameList.GetFileNameW(TABLE_FORMULA), m_pFormulaTable, pCall)
    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_SERVERCONFIG):
        DBO_CREATE_TABLE(CServerConfigTable, serializer, pFileNameList.GetFileNameW(TABLE_SERVERCONFIG), m_pServerConfigTable, pCall)
    # #endif
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Party
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_CHARM):
        DBO_CREATE_TABLE(CCharmTable, serializer, pFileNameList.GetFileNameW(TABLE_CHARM), m_pCharmTable, pCall)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Quest
    #--------------------------------------------------------------------------------
    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_QUEST_DROP):
        DBO_CREATE_TABLE(CQuestDropTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_DROP), m_pQuestDropTable, pCall)
    # #endif
    if False != rTableFlag.IsSet(TABLE_QUEST_ITEM):
        DBO_CREATE_TABLE(CQuestItemTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_ITEM), m_pQuestItemTable, pCall)
    if False != rTableFlag.IsSet(TABLE_QUEST_PROBABILITY):
        DBO_CREATE_TABLE(CQuestProbabilityTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_PROBABILITY), m_pQuestProbalityTable, pCall)
    if False != rTableFlag.IsSet(TABLE_QUEST_TEXT_DATA):
        DBO_CREATE_TABLE(CQuestTextDataTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_TEXT_DATA), m_pQuestTextDataTable, pCall)
    if False != rTableFlag.IsSet(TABLE_QUEST_REWARD):
        DBO_CREATE_TABLE(CQuestRewardTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_REWARD), m_pQuestRewardTable, pCall)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Skill
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_HTB_SET):
        DBO_CREATE_TABLE(CHTBSetTable, serializer, pFileNameList.GetFileNameW(TABLE_HTB_SET), m_pHTBSetTable, pCall)
    if False != rTableFlag.IsSet(TABLE_SKILL):
        DBO_CREATE_TABLE(CSkillTable, serializer, pFileNameList.GetFileNameW(TABLE_SKILL), m_pSkillTable, pCall)
    if False != rTableFlag.IsSet(TABLE_SYSTEM_EFFECT):
        DBO_CREATE_TABLE(CSystemEffectTable, serializer, pFileNameList.GetFileNameW(TABLE_SYSTEM_EFFECT), m_pSystemEffectTable, pCall)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Text
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_TEXT_ALL):
        DBO_CREATE_TABLE(CTextAllTable, serializer, pFileNameList.GetFileNameW(TABLE_TEXT_ALL), m_pTextAllTable, pCall)
    if False != rTableFlag.IsSet(TABLE_CHATTING_FILTER):
        DBO_CREATE_TABLE(CChattingFilterTable, serializer, pFileNameList.GetFileNameW(TABLE_CHATTING_FILTER), m_pChattingFilterTable, pCall)

    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # World
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_WORLD):
        DBO_CREATE_TABLE(CWorldTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD), m_pWorldTable, pCall)
    if False != rTableFlag.IsSet(TABLE_WORLD_ZONE):
        DBO_CREATE_TABLE(CWorldZoneTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_ZONE), m_pWorldZoneTable, pCall)
    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_WORLD_PLAY):
        DBO_CREATE_TABLE(CWorldPlayTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_PLAY), m_pWorldPlayTable, pCall)
    # #endif
    if False != rTableFlag.IsSet(TABLE_OBJECT):
        for e in :TABLEIT iter = m_pWorldTable.Begin(); m_pWorldTable.End() != iter; iter += 1:
            pWorldTableData = (iter.second)

            if wcslen(pWorldTableData.wszObjSpawn_Table_Name) > 0:
                DBO_CREATE_AND_REGISTER_TABLE(CObjectTable, serializer, pWorldTableData.wszObjSpawn_Table_Name, m_mapObjectTable, pWorldTableData.tblidx, pCall)
    if False != rTableFlag.IsSet(TABLE_NPC_SPAWN):
        for e in :TABLEIT iter = m_pWorldTable.Begin(); m_pWorldTable.End() != iter; iter += 1:
            pWorldTableData = (iter.second)

            if wcslen(pWorldTableData.wszNpcSpawn_Table_Name) > 0:
                DBO_CREATE_AND_REGISTER_TABLE(CSpawnTable, serializer, pWorldTableData.wszNpcSpawn_Table_Name, m_mapNpcSpawnTable, pWorldTableData.tblidx, pCall)
    if False != rTableFlag.IsSet(TABLE_MOB_SPAWN):
        for e in :TABLEIT iter = m_pWorldTable.Begin(); m_pWorldTable.End() != iter; iter += 1:
            pWorldTableData = (iter.second)

            if wcslen(pWorldTableData.wszMobSpawn_Table_Name) > 0:
                DBO_CREATE_AND_REGISTER_TABLE(CSpawnTable, serializer, pWorldTableData.wszMobSpawn_Table_Name, m_mapMobSpawnTable, pWorldTableData.tblidx, pCall)
    if False != rTableFlag.IsSet(TABLE_WORLD_MAP):
        DBO_CREATE_TABLE(CWorldMapTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_MAP), m_pWorldMapTable, pCall)
    if False != rTableFlag.IsSet(TABLE_LAND_MARK):
        DBO_CREATE_TABLE(CLandMarkTable, serializer, pFileNameList.GetFileNameW(TABLE_LAND_MARK), m_pLandMarkTable, pCall)

    #--------------------------------------------------------------------------------
    #
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_TIMEQUEST):
        DBO_CREATE_TABLE(CTimeQuestTable, serializer, pFileNameList.GetFileNameW(TABLE_TIMEQUEST), m_pTimeQuestTable, pCall)

    if False != rTableFlag.IsSet(TABLE_RANKBATTLE):
        DBO_CREATE_TABLE(CRankBattleTable, serializer, pFileNameList.GetFileNameW(TABLE_RANKBATTLE), m_pRankBattleTable, pCall)

    if False != rTableFlag.IsSet(TABLE_BUDOKAI):
        DBO_CREATE_TABLE(CBudokaiTable, serializer, pFileNameList.GetFileNameW(TABLE_BUDOKAI), m_pBudokaiTable, pCall)

    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_PASS_POINT):
        if None == m_pWorldTable:
            Destroy()
            return False

        pTable = CWorldPathTable
        if None == pTable:
            Destroy()
            return False

        if False == pTable.Create(pFileNameList.GetFileName(TABLE_PASS_POINT)):
            print("pTable->Create CWorldPathTable failed \n")
            del pTable
            pTable = None

            Destroy()
            return False


        for e in :TABLEIT iter = m_pWorldTable.Begin(); m_pWorldTable.End() != iter; iter += 1:
            pWorldTableData = (iter.second)

            if False == pTable.CreateWorldPath(pWorldTableData.tblidx, pWorldTableData.szName):
                pass  # TODO(snake): port the rest of this
                #	printf("pTable->CreateWorldPath failed \n");
                #delete pTable;
                #pTable = NULL;

                #Destroy();
                #return false;

        m_pWorldPathTable = pTable

    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # GraphicData
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_MODEL_TOOL_CHAR):
        if None == m_pPcTable:
            #- yoshiki : To log system!
            Destroy()
            return False

        pTable = CModelToolCharDataTable
        if None == pTable:
            #- yoshiki : To log system!
            Destroy()
            return False
        if False == pTable.Create(pFileNameList.GetFileName(TABLE_MODEL_TOOL_CHAR), False, None):
            del pTable

            #- yoshiki : To log system!
            Destroy()
            return False

        m_pCharDataAnimTable = pTable
    if False != rTableFlag.IsSet(TABLE_MODEL_TOOL_OBJ):
        if None == m_pPcTable:
            #- yoshiki : To log system!
            Destroy()
            return False

        pTable = CModelToolObjDataTable
        if None == pTable:
            #- yoshiki : To log system!
            Destroy()
            return False
        if False == pTable.Create(pFileNameList.GetFileName(TABLE_MODEL_TOOL_OBJ)):
            del pTable

            #- yoshiki : To log system!
            Destroy()
            return False

        m_pObjDataAnimTable = pTable

    # #endif

    if False != rTableFlag.IsSet(TABLE_PORTAL):
        DBO_CREATE_TABLE(CPortalTable, serializer, pFileNameList.GetFileNameW(TABLE_PORTAL), m_pPortalTable, pCall)

    if False != rTableFlag.IsSet(TABLE_SPEECH):
        DBO_CREATE_TABLE(CNpcSpeechTable, serializer, pFileNameList.GetFileNameW(TABLE_SPEECH), m_pNpcSpeechTable, pCall)

    if False != rTableFlag.IsSet(TABLE_SCRIPT_LINK):
        DBO_CREATE_TABLE(CScriptLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_SCRIPT_LINK), m_pScriptLinkTable, pCall)

    if False != rTableFlag.IsSet(TABLE_DUNGEON):
        DBO_CREATE_TABLE(CDungeonTable, serializer, pFileNameList.GetFileNameW(TABLE_DUNGEON), m_pDungeonTable, pCall)

    if False != rTableFlag.IsSet(TABLE_QUEST_NARRATION):
        DBO_CREATE_TABLE(CQuestNarrationTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_NARRATION), m_pQuestNarrationTable, pCall)

    if False != rTableFlag.IsSet(TABLE_VEHICLE):
        DBO_CREATE_TABLE(CVehicleTable, serializer, pFileNameList.GetFileNameW(TABLE_VEHICLE), m_pVehicleTable, pCall)

    if False != rTableFlag.IsSet(TABLE_ITEM_RECIPE):
        DBO_CREATE_TABLE(CItemRecipeTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_RECIPE), m_pItemRecipeTable, pCall)

    if False != rTableFlag.IsSet(TABLE_DYNAMIC_OBJECT):
        DBO_CREATE_TABLE(CDynamicObjectTable, serializer, pFileNameList.GetFileNameW(TABLE_DYNAMIC_OBJECT), m_pDynamicObjectTable, pCall)

    if False != rTableFlag.IsSet(TABLE_MOB_MOVE_PATTERN):
        DBO_CREATE_TABLE(CMobMovePatternTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB_MOVE_PATTERN), m_pMobMovePatternTable, pCall)

    if False != rTableFlag.IsSet(TABLE_DOJO):
        DBO_CREATE_TABLE(CDojoTable, serializer, pFileNameList.GetFileNameW(TABLE_DOJO), m_pDojoTable, pCall)

    if False != rTableFlag.IsSet(TABLE_MIX_MACHINE):
        DBO_CREATE_TABLE(CItemMixMachineTable, serializer, pFileNameList.GetFileNameW(TABLE_MIX_MACHINE), m_pItemMixMachineTable, pCall)

    if False != rTableFlag.IsSet(TABLE_HLS_ITEM):
        DBO_CREATE_TABLE(CHLSItemTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_ITEM), m_pHLSItemTable, pCall)

    if False != rTableFlag.IsSet(TABLE_HLS_SLOT_MACHINE):
        DBO_CREATE_TABLE(CSlotMachineTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_SLOT_MACHINE), m_pSlotMachineTable, pCall)
    # #ifdef _IS_SERVER_
    if False != rTableFlag.IsSet(TABLE_HLS_SLOT_MACHINE_ITEM):
        DBO_CREATE_TABLE(CHlsSlotMachineItemTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_SLOT_MACHINE_ITEM), m_pHlsSlotMachineItemTable, pCall)
    # #endif

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Destroy(self) -> None:
    m_wstrPath.clear()
    m_eLoadingMethod = CTable.LOADING_METHOD_INVALID
    m_dwCodePage = 0

    #--------------------------------------------------------------------------------
    # Character
    #--------------------------------------------------------------------------------
    if None != m_pExpTable:
        del m_pExpTable
        m_pExpTable = None
    if None != m_pHelpTable:
        del m_pHelpTable
        m_pHelpTable = None
    if None != m_pMerchantTable:
        del m_pMerchantTable
        m_pMerchantTable = None
    if None != m_pMobTable:
        del m_pMobTable
        m_pMobTable = None
    if None != m_pNewbieTable:
        del m_pNewbieTable
        m_pNewbieTable = None
    if None != m_pNpcTable:
        del m_pNpcTable
        m_pNpcTable = None
    if None != m_pPcTable:
        del m_pPcTable
        m_pPcTable = None
    if None != m_pStatusTransformTable:
        del m_pStatusTransformTable
        m_pStatusTransformTable = None
    if None != m_pGuideHintTable:
        del m_pGuideHintTable
        m_pGuideHintTable = None

    #-NEW----------------------------------------------------------------------------
    if None != m_pCharTitleTable:
        del m_pCharTitleTable
        m_pCharTitleTable = None
    if None != m_pDwcTable:
        del m_pDwcTable
        m_pDwcTable = None
    if None != m_pDwcMissionTable:
        del m_pDwcMissionTable
        m_pDwcMissionTable = None
    if None != m_pItemBagListTable:
        del m_pItemBagListTable
        m_pItemBagListTable = None
    if None != m_pItemEnchantTable:
        del m_pItemEnchantTable
        m_pItemEnchantTable = None
    if None != m_pItemGroupListTable:
        del m_pItemGroupListTable
        m_pItemGroupListTable = None
    if None != m_pItemUpgradeRateNewTable:
        del m_pItemUpgradeRateNewTable
        m_pItemUpgradeRateNewTable = None
    if None != m_pMascotTable:
        del m_pMascotTable
        m_pMascotTable = None
    if None != m_pQuestRewardSelectTable:
        del m_pQuestRewardSelectTable
        m_pQuestRewardSelectTable = None
    if None != m_pMascotGradeTable:
        del m_pMascotGradeTable
        m_pMascotGradeTable = None
    if None != m_pMascotStatusTable:
        del m_pMascotStatusTable
        m_pMascotStatusTable = None
    if None != m_pItemMixExpTable:
        del m_pItemMixExpTable
        m_pItemMixExpTable = None
    if None != m_pAirCostumeTable:
        del m_pAirCostumeTable
        m_pAirCostumeTable = None
    if None != m_pCommonConfigTable:
        del m_pCommonConfigTable
        m_pCommonConfigTable = None
    if None != m_pNpcServerTable:
        del m_pNpcServerTable
        m_pNpcServerTable = None
    if None != m_pMobServerTable:
        del m_pMobServerTable
        m_pMobServerTable = None
    if None != m_pEventSystemTable:
        del m_pEventSystemTable
        m_pEventSystemTable = None
    if None != m_pDynamicFieldSystemTable:
        del m_pDynamicFieldSystemTable
        m_pDynamicFieldSystemTable = None

    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Item
    #--------------------------------------------------------------------------------
    if None != m_pItemOptionTable:
        del m_pItemOptionTable
        m_pItemOptionTable = None
    if None != m_pItemTable:
        del m_pItemTable
        m_pItemTable = None
    if None != m_pUseItemTable:
        del m_pUseItemTable
        m_pUseItemTable = None
    if None != m_pSetItemTable:
        del m_pSetItemTable
        m_pSetItemTable = None
    if None != m_pDragonBallTable:
        del m_pDragonBallTable
        m_pDragonBallTable = None
    if None != m_pDragonBallRewardTable:
        del m_pDragonBallRewardTable
        m_pDragonBallRewardTable = None
    if None != m_pDragonBallReturnPointTable:
        del m_pDragonBallReturnPointTable
        m_pDragonBallReturnPointTable = None
    if None != m_pItemDisassembleTable:
        del m_pItemDisassembleTable
        m_pItemDisassembleTable = None

    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Misc
    #--------------------------------------------------------------------------------
    if None != m_pActionTable:
        del m_pActionTable
        m_pActionTable = None
    if None != m_pChatCommandTable:
        del m_pChatCommandTable
        m_pChatCommandTable = None
    if None != m_pDirectionLinkTable:
        del m_pDirectionLinkTable
        m_pDirectionLinkTable = None
    if None != m_pFormulaTable:
        del m_pFormulaTable
        m_pFormulaTable = None
    if None != m_pServerConfigTable:
        del m_pServerConfigTable
        m_pServerConfigTable = None
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Party
    #--------------------------------------------------------------------------------
    if None != m_pCharmTable:
        del m_pCharmTable
        m_pCharmTable = None
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Quest
    #--------------------------------------------------------------------------------
    if None != m_pQuestDropTable:
        del m_pQuestDropTable
        m_pQuestDropTable = None
    if None != m_pQuestItemTable:
        del m_pQuestItemTable
        m_pQuestItemTable = None
    if None != m_pQuestProbalityTable:
        del m_pQuestProbalityTable
        m_pQuestProbalityTable = None
    if None != m_pQuestTextDataTable:
        del m_pQuestTextDataTable
        m_pQuestTextDataTable = None
    if None != m_pQuestRewardTable:
        del m_pQuestRewardTable
        m_pQuestRewardTable = None
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Skill
    #--------------------------------------------------------------------------------
    if None != m_pHTBSetTable:
        del m_pHTBSetTable
        m_pHTBSetTable = None
    if None != m_pSkillTable:
        del m_pSkillTable
        m_pSkillTable = None
    if None != m_pSystemEffectTable:
        del m_pSystemEffectTable
        m_pSystemEffectTable = None
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Text
    #--------------------------------------------------------------------------------
    if None != m_pTextAllTable:
        del m_pTextAllTable
        m_pTextAllTable = None
    if None != m_pChattingFilterTable:
        del m_pChattingFilterTable
        m_pChattingFilterTable = None
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # World
    #--------------------------------------------------------------------------------
    if None != m_pWorldPathTable:
        del m_pWorldPathTable
        m_pWorldPathTable = None
    if None != m_pWorldTable:
        del m_pWorldTable
        m_pWorldTable = None
    if None != m_pWorldZoneTable:
        del m_pWorldZoneTable
        m_pWorldZoneTable = None

    for it in range(m_mapObjectTable.begin(), m_mapObjectTable.end()):
        del it.second
    m_mapObjectTable.clear()

    for it in range(m_mapNpcSpawnTable.begin(), m_mapNpcSpawnTable.end()):
        del it.second
    m_mapNpcSpawnTable.clear()

    for it in range(m_mapMobSpawnTable.begin(), m_mapMobSpawnTable.end()):
        del it.second
    m_mapMobSpawnTable.clear()

    if None != m_pWorldMapTable:
        del m_pWorldMapTable
        m_pWorldMapTable = None
    if None != m_pLandMarkTable:
        del m_pLandMarkTable
        m_pLandMarkTable = None
    if None != m_pWorldPlayTable:
        del m_pWorldPlayTable
        m_pWorldPlayTable = None
    #--------------------------------------------------------------------------------


    #--------------------------------------------------------------------------------
    # Rule
    #--------------------------------------------------------------------------------
    if None != m_pTimeQuestTable:
        del m_pTimeQuestTable
        m_pTimeQuestTable = None

    if None != m_pRankBattleTable:
        del m_pRankBattleTable
        m_pRankBattleTable = None

    if None != m_pBudokaiTable:
        del m_pBudokaiTable
        m_pBudokaiTable = None

    if None != m_pDungeonTable:
        del m_pDungeonTable
        m_pDungeonTable = None
    #--------------------------------------------------------------------------------
    # GraphicData
    #--------------------------------------------------------------------------------
    if None != m_pCharDataAnimTable:
        del m_pCharDataAnimTable
        m_pCharDataAnimTable = None
    if None != m_pObjDataAnimTable:
        del m_pObjDataAnimTable
        m_pObjDataAnimTable = None
    #--------------------------------------------------------------------------------
    if None != m_pPortalTable:
        del m_pPortalTable
        m_pPortalTable = None
    #--------------------------------------------------------------------------------
    if None != m_pNpcSpeechTable:
        del m_pNpcSpeechTable
        m_pNpcSpeechTable = None
    #--------------------------------------------------------------------------------
    if None != m_pScriptLinkTable:
        del m_pScriptLinkTable
        m_pScriptLinkTable = None
    #--------------------------------------------------------------------------------
    if None != m_pQuestNarrationTable:
        del m_pQuestNarrationTable
        m_pQuestNarrationTable = None
    #--------------------------------------------------------------------------------
    if None != m_pVehicleTable:
        del m_pVehicleTable
        m_pVehicleTable = None
    #--------------------------------------------------------------------------------
    if None != m_pItemRecipeTable:
        del m_pItemRecipeTable
        m_pItemRecipeTable = None
    #--------------------------------------------------------------------------------
    if None != m_pDynamicObjectTable:
        del m_pDynamicObjectTable
        m_pDynamicObjectTable = None
    #--------------------------------------------------------------------------------
    if None != m_pMobMovePatternTable:
        del m_pMobMovePatternTable
        m_pMobMovePatternTable = None
    #--------------------------------------------------------------------------------
    if None != m_pDojoTable:
        del m_pDojoTable
        m_pDojoTable = None
    #--------------------------------------------------------------------------------
    if None != m_pItemMixMachineTable:
        del m_pItemMixMachineTable
        m_pItemMixMachineTable = None
    #--------------------------------------------------------------------------------
    if None != m_pHLSItemTable:
        del m_pHLSItemTable
        m_pHLSItemTable = None
    #--------------------------------------------------------------------------------
    if None != m_pSlotMachineTable:
        del m_pSlotMachineTable
        m_pSlotMachineTable = None
    #--------------------------------------------------------------------------------



#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Reload(self, rTableFlag, pFileNameList) -> "bool":
    serializer: "CNtlFileSerializer" = None

    # Mob
    if False != rTableFlag.IsSet(TABLE_MOB):
        DBO_RELOAD_TABLE( CNPCTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB), m_pMobTable )

    # Npc
    if False != rTableFlag.IsSet(TABLE_NPC):
        DBO_RELOAD_TABLE( CNPCTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC), m_pNpcTable )

    # Item
    if False != rTableFlag.IsSet(TABLE_ITEM):
        DBO_RELOAD_TABLE( CItemTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM), m_pItemTable )

    # ItemOption
    if False != rTableFlag.IsSet(TABLE_ITEM_OPTION):
        DBO_RELOAD_TABLE( CItemOptionTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_OPTION), m_pItemOptionTable )

    # UseItem
    if False != rTableFlag.IsSet(TABLE_USE_ITEM):
        DBO_RELOAD_TABLE( CUseItemTable, serializer, pFileNameList.GetFileNameW(TABLE_USE_ITEM), m_pUseItemTable )

    # SetItem
    if False != rTableFlag.IsSet(TABLE_SET_ITEM):
        DBO_RELOAD_TABLE( CSetItemTable, serializer, pFileNameList.GetFileNameW(TABLE_SET_ITEM), m_pSetItemTable )

    # Merchant
    if False != rTableFlag.IsSet(TABLE_MERCHANT):
        DBO_RELOAD_TABLE( CMerchantTable, serializer, pFileNameList.GetFileNameW(TABLE_MERCHANT), m_pMerchantTable )

    # Skill
    if False != rTableFlag.IsSet(TABLE_SKILL):
        DBO_RELOAD_TABLE( CSkillTable, serializer, pFileNameList.GetFileNameW(TABLE_SKILL), m_pSkillTable )

    # Object
    if False != rTableFlag.IsSet(TABLE_OBJECT):
        for e in :TABLEIT iter = m_pWorldTable.Begin() ; m_pWorldTable.End() != iter ; iter += 1:
            pWorldTableData = iter.second

            pObjectTable = GetObjectTable( pWorldTableData.tblidx )
            if pObjectTable:
                DBO_RELOAD_TABLE( CObjectTable, serializer, pWorldTableData.wszObjSpawn_Table_Name, pObjectTable )


    # DirectionLienk
    if False != rTableFlag.IsSet(TABLE_DIRECTION_LINK):
        DBO_RELOAD_TABLE( CDirectionLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_DIRECTION_LINK), m_pDirectionLinkTable )

    # Formula
    if False != rTableFlag.IsSet(TABLE_FORMULA):
        DBO_RELOAD_TABLE( CFormulaTable, serializer, pFileNameList.GetFileNameW(TABLE_FORMULA), m_pFormulaTable )

    if False != rTableFlag.IsSet(TABLE_SCRIPT_LINK):
        DBO_RELOAD_TABLE( CScriptLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_SCRIPT_LINK), m_pScriptLinkTable )

    if False != rTableFlag.IsSet(TABLE_DUNGEON):
        DBO_RELOAD_TABLE( CDungeonTable, serializer, pFileNameList.GetFileNameW(TABLE_DUNGEON), m_pDungeonTable )

    if False != rTableFlag.IsSet(TABLE_QUEST_NARRATION):
        DBO_RELOAD_TABLE( CQuestNarrationTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_NARRATION), m_pQuestNarrationTable )

    if False != rTableFlag.IsSet(TABLE_VEHICLE):
        DBO_RELOAD_TABLE( CVehicleTable, serializer, pFileNameList.GetFileNameW(TABLE_VEHICLE), m_pVehicleTable )

    if False != rTableFlag.IsSet(TABLE_ITEM_RECIPE):
        DBO_RELOAD_TABLE( CItemRecipeTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_RECIPE), m_pItemRecipeTable )

    if False != rTableFlag.IsSet(TABLE_DYNAMIC_OBJECT):
        DBO_RELOAD_TABLE( CDynamicObjectTable, serializer, pFileNameList.GetFileNameW(TABLE_DYNAMIC_OBJECT), m_pDynamicObjectTable )

    if False != rTableFlag.IsSet(TABLE_MOB_MOVE_PATTERN):
        DBO_RELOAD_TABLE( CMobMovePatternTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB_MOVE_PATTERN), m_pMobMovePatternTable )

    if False != rTableFlag.IsSet(TABLE_DOJO):
        DBO_RELOAD_TABLE( CDojoTable, serializer, pFileNameList.GetFileNameW(TABLE_DOJO), m_pDojoTable)

    if False != rTableFlag.IsSet(TABLE_WORLD_MAP):
        DBO_RELOAD_TABLE( CWorldMapTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_MAP), m_pWorldMapTable)

    if False != rTableFlag.IsSet(TABLE_LAND_MARK):
        DBO_RELOAD_TABLE( CLandMarkTable, serializer, pFileNameList.GetFileNameW(TABLE_LAND_MARK), m_pLandMarkTable)

    if False != rTableFlag.IsSet(TABLE_MIX_MACHINE):
        DBO_RELOAD_TABLE( CItemMixMachineTable, serializer, pFileNameList.GetFileNameW(TABLE_MIX_MACHINE), m_pItemMixMachineTable )
    if False != rTableFlag.IsSet(TABLE_HLS_ITEM):
        DBO_RELOAD_TABLE( CHLSItemTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_ITEM), m_pHLSItemTable)

    if False != rTableFlag.IsSet(TABLE_HLS_SLOT_MACHINE_ITEM):
        DBO_RELOAD_TABLE(CHlsSlotMachineTableItem, serializer, pFileNameList.GetFileNameW(TABLE_HLS_SLOT_MACHINE_ITEM), m_pHlsSlotMachineItemTable)

    return True


def Update(self, rTableFlag, pFileNameList) -> "bool":
    serializer: "CNtlFileSerializer" = None

    # Mob
    if False != rTableFlag.IsSet(TABLE_MOB):
        DBO_UPDATE_TABLE(CNPCTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB), m_pMobTable)
    # Npc
    if False != rTableFlag.IsSet(TABLE_NPC):
        DBO_UPDATE_TABLE(CNPCTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC), m_pNpcTable)

    # Item
    if False != rTableFlag.IsSet(TABLE_ITEM):
        DBO_UPDATE_TABLE(CItemTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM), m_pItemTable)

    # ItemOption
    if False != rTableFlag.IsSet(TABLE_ITEM_OPTION):
        DBO_UPDATE_TABLE(CItemOptionTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_OPTION), m_pItemOptionTable)

    # UseItem
    if False != rTableFlag.IsSet(TABLE_USE_ITEM):
        DBO_UPDATE_TABLE(CUseItemTable, serializer, pFileNameList.GetFileNameW(TABLE_USE_ITEM), m_pUseItemTable)

    # Merchant
    if False != rTableFlag.IsSet(TABLE_MERCHANT):
        DBO_UPDATE_TABLE(CMerchantTable, serializer, pFileNameList.GetFileNameW(TABLE_MERCHANT), m_pMerchantTable)

    # Item recipe
    if False != rTableFlag.IsSet(TABLE_ITEM_RECIPE):
        DBO_UPDATE_TABLE(CItemRecipeTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_RECIPE), m_pItemRecipeTable)

    # quest probability
    if False != rTableFlag.IsSet(TABLE_QUEST_PROBABILITY):
        DBO_UPDATE_TABLE(CQuestProbabilityTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_PROBABILITY), m_pQuestProbalityTable)

    # text all
    if False != rTableFlag.IsSet(TABLE_TEXT_ALL):
        UpdateTextAllTable(m_pTextAllTable, serializer, pFileNameList.GetFileNameW(TABLE_TEXT_ALL))

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def SaveToFile(self, rTableFlag, pFileNameList, bNeedToEncrypt) -> "bool":
    serializer: "CNtlFileSerializer" = None

    #--------------------------------------------------------------------------------
    # Character
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_EXP):
        DBO_EXPORT_TABLE(m_pExpTable, serializer, pFileNameList.GetFileNameW(TABLE_EXP), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_HELP):
        DBO_EXPORT_TABLE(m_pHelpTable, serializer, pFileNameList.GetFileNameW(TABLE_HELP), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MERCHANT):
        DBO_EXPORT_TABLE(m_pMerchantTable, serializer, pFileNameList.GetFileNameW(TABLE_MERCHANT), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MOB):
        DBO_EXPORT_TABLE(m_pMobTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_NEWBIE):
        DBO_EXPORT_TABLE(m_pNewbieTable, serializer, pFileNameList.GetFileNameW(TABLE_NEWBIE), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_NPC):
        DBO_EXPORT_TABLE(m_pNpcTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_PC):
        DBO_EXPORT_TABLE(m_pPcTable, serializer, pFileNameList.GetFileNameW(TABLE_PC), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_STATUS_TRANSFORM):
        DBO_EXPORT_TABLE(m_pStatusTransformTable, serializer, pFileNameList.GetFileNameW(TABLE_STATUS_TRANSFORM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_GUIDE_HINT):
        DBO_EXPORT_TABLE(m_pGuideHintTable, serializer, pFileNameList.GetFileNameW(TABLE_GUIDE_HINT), bNeedToEncrypt)

    #-NEW----------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_CHARTITLE):
        DBO_EXPORT_TABLE(m_pCharTitleTable, serializer, pFileNameList.GetFileNameW(TABLE_CHARTITLE), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_DWC):
        DBO_EXPORT_TABLE(m_pDwcTable, serializer, pFileNameList.GetFileNameW(TABLE_DWC), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DWCMISSION):
        DBO_EXPORT_TABLE(m_pDwcMissionTable, serializer, pFileNameList.GetFileNameW(TABLE_DWCMISSION), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_BAG_LIST):
        DBO_EXPORT_TABLE(m_pItemBagListTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_BAG_LIST), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_ENCHANT):
        DBO_EXPORT_TABLE(m_pItemEnchantTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_ENCHANT), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_GROUP_LIST):
        DBO_EXPORT_TABLE(m_pItemGroupListTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_GROUP_LIST), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_UPGRADE_RATE_NEW):
        DBO_EXPORT_TABLE(m_pItemUpgradeRateNewTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_UPGRADE_RATE_NEW), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MASCOT):
        DBO_EXPORT_TABLE(m_pMascotTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_QUEST_REWARD_SELECT):
        DBO_EXPORT_TABLE(m_pQuestRewardSelectTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_REWARD_SELECT), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MASCOT_GRADE):
        DBO_EXPORT_TABLE(m_pMascotGradeTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT_GRADE), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MASCOT_STATUS):
        DBO_EXPORT_TABLE(m_pMascotStatusTable, serializer, pFileNameList.GetFileNameW(TABLE_MASCOT_STATUS), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_MIX_EXP):
        DBO_EXPORT_TABLE(m_pItemMixExpTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_MIX_EXP), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_AIR_COSTUME):
        DBO_EXPORT_TABLE(m_pAirCostumeTable, serializer, pFileNameList.GetFileNameW(TABLE_AIR_COSTUME), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_COMMON_CONFIG):
        DBO_EXPORT_TABLE(m_pCommonConfigTable, serializer, pFileNameList.GetFileNameW(TABLE_COMMON_CONFIG), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_NPC_SERVER):
        DBO_EXPORT_TABLE(m_pNpcServerTable, serializer, pFileNameList.GetFileNameW(TABLE_NPC_SERVER), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_MOB_SERVER):
        DBO_EXPORT_TABLE(m_pMobServerTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB_SERVER), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_EVENT_SYSTEM):
        DBO_EXPORT_TABLE(m_pEventSystemTable, serializer, pFileNameList.GetFileNameW(TABLE_EVENT_SYSTEM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DYNAMIC_FIELD_SYSTEM):
        DBO_EXPORT_TABLE(m_pDynamicFieldSystemTable, serializer, pFileNameList.GetFileNameW(TABLE_DYNAMIC_FIELD_SYSTEM), bNeedToEncrypt)
    #--------------------------------------------------------------------------------



    #--------------------------------------------------------------------------------
    # Item
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_ITEM_OPTION):
        DBO_EXPORT_TABLE(m_pItemOptionTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_OPTION), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM):
        DBO_EXPORT_TABLE(m_pItemTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_USE_ITEM):
        DBO_EXPORT_TABLE(m_pUseItemTable, serializer, pFileNameList.GetFileNameW(TABLE_USE_ITEM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_SET_ITEM):
        DBO_EXPORT_TABLE(m_pSetItemTable, serializer, pFileNameList.GetFileNameW(TABLE_SET_ITEM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL):
        DBO_EXPORT_TABLE(m_pDragonBallTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL_REWARD):
        DBO_EXPORT_TABLE(m_pDragonBallRewardTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL_REWARD), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DRAGONBALL_RETURN_POINT):
        DBO_EXPORT_TABLE(m_pDragonBallReturnPointTable, serializer, pFileNameList.GetFileNameW(TABLE_DRAGONBALL_RETURN_POINT), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_ITEM_DISASSEMBLE):
        DBO_EXPORT_TABLE(m_pItemDisassembleTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_DISASSEMBLE), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Misc
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_ACTION):
        DBO_EXPORT_TABLE(m_pActionTable, serializer, pFileNameList.GetFileNameW(TABLE_ACTION), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_CHAT_COMMAND):
        DBO_EXPORT_TABLE(m_pChatCommandTable, serializer, pFileNameList.GetFileNameW(TABLE_CHAT_COMMAND), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_DIRECTION_LINK):
        DBO_EXPORT_TABLE(m_pDirectionLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_DIRECTION_LINK), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_FORMULA):
        DBO_EXPORT_TABLE(m_pFormulaTable, serializer, pFileNameList.GetFileNameW(TABLE_FORMULA), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_SERVERCONFIG):
        DBO_EXPORT_TABLE(m_pServerConfigTable, serializer, pFileNameList.GetFileNameW(TABLE_SERVERCONFIG), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Party
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_CHARM):
        DBO_EXPORT_TABLE(m_pCharmTable, serializer, pFileNameList.GetFileNameW(TABLE_CHARM), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Quest
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_QUEST_DROP):
        DBO_EXPORT_TABLE(m_pQuestDropTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_DROP), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_QUEST_ITEM):
        DBO_EXPORT_TABLE(m_pQuestItemTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_ITEM), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_QUEST_PROBABILITY):
        DBO_EXPORT_TABLE(m_pQuestProbalityTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_PROBABILITY), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_QUEST_TEXT_DATA):
        DBO_EXPORT_TABLE(m_pQuestTextDataTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_TEXT_DATA), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_QUEST_REWARD):
        DBO_EXPORT_TABLE(m_pQuestRewardTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_REWARD), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Skill
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_HTB_SET):
        DBO_EXPORT_TABLE(m_pHTBSetTable, serializer, pFileNameList.GetFileNameW(TABLE_HTB_SET), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_SKILL):
        DBO_EXPORT_TABLE(m_pSkillTable, serializer, pFileNameList.GetFileNameW(TABLE_SKILL), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_SYSTEM_EFFECT):
        DBO_EXPORT_TABLE(m_pSystemEffectTable, serializer, pFileNameList.GetFileNameW(TABLE_SYSTEM_EFFECT), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # Text
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_TEXT_ALL):
        DBO_EXPORT_TABLE(m_pTextAllTable, serializer, pFileNameList.GetFileNameW(TABLE_TEXT_ALL), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_CHATTING_FILTER):
        DBO_EXPORT_TABLE(m_pChattingFilterTable, serializer, pFileNameList.GetFileNameW(TABLE_CHATTING_FILTER), bNeedToEncrypt)
    #--------------------------------------------------------------------------------

    #--------------------------------------------------------------------------------
    # World
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_WORLD):
        DBO_EXPORT_TABLE(m_pWorldTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_WORLD_ZONE):
        DBO_EXPORT_TABLE(m_pWorldZoneTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_ZONE), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_OBJECT):
        for e in :TABLEIT iter = m_pWorldTable.Begin() ; m_pWorldTable.End() != iter ; iter += 1:
            pWorldTableData = (iter.second)

            DBO_EXPORT_REGISTERED_TABLE(CObjectTable, serializer, pWorldTableData.wszObjSpawn_Table_Name, bNeedToEncrypt, m_mapObjectTable, pWorldTableData.tblidx)
    if False != rTableFlag.IsSet(TABLE_NPC_SPAWN):
        for e in :TABLEIT iter = m_pWorldTable.Begin() ; m_pWorldTable.End() != iter ; iter += 1:
            pWorldTableData = (iter.second)

            DBO_EXPORT_REGISTERED_TABLE(CSpawnTable, serializer, pWorldTableData.wszNpcSpawn_Table_Name, bNeedToEncrypt, m_mapNpcSpawnTable, pWorldTableData.tblidx)
    if False != rTableFlag.IsSet(TABLE_MOB_SPAWN):
        for e in :TABLEIT it = m_pWorldTable.Begin() ; m_pWorldTable.End() != it ; it += 1:
            pWorldTableData = (it.second)

            DBO_EXPORT_REGISTERED_TABLE(CSpawnTable, serializer, pWorldTableData.wszMobSpawn_Table_Name, bNeedToEncrypt, m_mapMobSpawnTable, pWorldTableData.tblidx)
    if False != rTableFlag.IsSet(TABLE_WORLD_MAP):
        DBO_EXPORT_TABLE(m_pWorldMapTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_MAP), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_LAND_MARK):
        DBO_EXPORT_TABLE(m_pLandMarkTable, serializer, pFileNameList.GetFileNameW(TABLE_LAND_MARK), bNeedToEncrypt)
    #--------------------------------------------------------------------------------


    #--------------------------------------------------------------------------------
    #
    #--------------------------------------------------------------------------------
    if False != rTableFlag.IsSet(TABLE_TIMEQUEST):
        DBO_EXPORT_TABLE(m_pTimeQuestTable, serializer, pFileNameList.GetFileNameW(TABLE_TIMEQUEST), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_RANKBATTLE):
        DBO_EXPORT_TABLE(m_pRankBattleTable, serializer, pFileNameList.GetFileNameW(TABLE_RANKBATTLE), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_BUDOKAI):
        DBO_EXPORT_TABLE(m_pBudokaiTable, serializer, pFileNameList.GetFileNameW(TABLE_BUDOKAI), bNeedToEncrypt)


    #--------------------------------------------------------------------------------
    # GraphicData
    #--------------------------------------------------------------------------------
    # �׷��� ����Ÿ�� TableContainer�� export���� �ʽ��ϴ�.
    # Graphic data is not supposed to be exported via TableContainer.
    # by YOSHIKI(2007-04-05)

    if False != rTableFlag.IsSet(TABLE_PORTAL):
        DBO_EXPORT_TABLE(m_pPortalTable, serializer, pFileNameList.GetFileNameW(TABLE_PORTAL), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_SPEECH):
        DBO_EXPORT_TABLE(m_pNpcSpeechTable, serializer, pFileNameList.GetFileNameW(TABLE_SPEECH), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_WORLD_PLAY):
        DBO_EXPORT_TABLE(m_pWorldPlayTable, serializer, pFileNameList.GetFileNameW(TABLE_WORLD_PLAY), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_SCRIPT_LINK):
        DBO_EXPORT_TABLE( m_pScriptLinkTable, serializer, pFileNameList.GetFileNameW(TABLE_SCRIPT_LINK), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_DUNGEON):
        DBO_EXPORT_TABLE( m_pDungeonTable, serializer, pFileNameList.GetFileNameW(TABLE_DUNGEON), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_QUEST_NARRATION):
        DBO_EXPORT_TABLE( m_pQuestNarrationTable, serializer, pFileNameList.GetFileNameW(TABLE_QUEST_NARRATION), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_VEHICLE):
        DBO_EXPORT_TABLE( m_pVehicleTable, serializer, pFileNameList.GetFileNameW(TABLE_VEHICLE), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_ITEM_RECIPE):
        DBO_EXPORT_TABLE( m_pItemRecipeTable, serializer, pFileNameList.GetFileNameW(TABLE_ITEM_RECIPE), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_DYNAMIC_OBJECT):
        DBO_EXPORT_TABLE( m_pDynamicObjectTable, serializer, pFileNameList.GetFileNameW(TABLE_DYNAMIC_OBJECT), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_MOB_MOVE_PATTERN):
        DBO_EXPORT_TABLE( m_pMobMovePatternTable, serializer, pFileNameList.GetFileNameW(TABLE_MOB_MOVE_PATTERN), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_DOJO):
        DBO_EXPORT_TABLE( m_pDojoTable, serializer, pFileNameList.GetFileNameW(TABLE_DOJO), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_MIX_MACHINE):
        DBO_EXPORT_TABLE( m_pItemMixMachineTable, serializer, pFileNameList.GetFileNameW(TABLE_MIX_MACHINE), bNeedToEncrypt )

    if False != rTableFlag.IsSet(TABLE_HLS_ITEM):
        DBO_EXPORT_TABLE( m_pHLSItemTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_ITEM), bNeedToEncrypt)

    if False != rTableFlag.IsSet(TABLE_HLS_SLOT_MACHINE):
        DBO_EXPORT_TABLE( m_pSlotMachineTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_SLOT_MACHINE), bNeedToEncrypt)
    if False != rTableFlag.IsSet(TABLE_HLS_SLOT_MACHINE_ITEM):
        DBO_EXPORT_TABLE( m_pHlsSlotMachineItemTable, serializer, pFileNameList.GetFileNameW(TABLE_HLS_SLOT_MACHINE_ITEM), bNeedToEncrypt)
    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReloadTable(self, pTable, serializer, pszFileNameWithoutExtension) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = ReloadTable(pTable, serializer, pwszUnicodeFileName)

    del pwszUnicodeFileName

    return bResult


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ReloadTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool":
    NtlWString wstrFullPath( m_wstrPath )

    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".xml")

            if False == pTable.LoadFromXml( wstrFullPath.c_str(), True, False ):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".rdf")

            serializer.LoadFile( wstrFullPath.c_str(), False )

            if False == pTable.LoadFromBinary(serializer, True, False ):
                return False

        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".edf")

            serializer.LoadFile( wstrFullPath.c_str(), True, NTL_W("KEY_FOR_GAME_DATA_TABLE") )

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            if False == pTable.LoadFromBinary( dataSerializer, True, False ):
                return False
        break

        case _:
            return False
        break

    return True



#-----------------------------------------------------------------------------------
#		Purpose	: Update tables from localize folder
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateTable(self, pTable, serializer, pszFileNameWithoutExtension) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = UpdateTable(pTable, serializer, pwszUnicodeFileName)

    del pwszUnicodeFileName

    return bResult
#-----------------------------------------------------------------------------------
#		Purpose	: Update tables from localize folder
#		Return	:
#-----------------------------------------------------------------------------------
def UpdateTable(self, pTable, serializer, pwszFileNameWithoutExtension) -> "bool":
    NtlWString wstrFullPath( m_wstrPath )

    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".xml")

            if False == pTable.LoadFromXml( wstrFullPath.c_str(), False, True ):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".rdf")

            serializer.LoadFile( wstrFullPath.c_str(), False )

            if False == pTable.LoadFromBinary(serializer, False, True ):
                return False

        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".edf")

            serializer.LoadFile( wstrFullPath.c_str(), True, NTL_W("KEY_FOR_GAME_DATA_TABLE") )

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            if False == pTable.LoadFromBinary( dataSerializer, False, True ):
                return False
        break

        case _:
            return False
        break

    return True

def UpdateTextAllTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension) -> "bool":
    if None == pwszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pwszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pwszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = UpdateTextAllTable(pTextAllTable, serializer, pwszUnicodeFileName)

    del pwszUnicodeFileName

    return bResult

def UpdateTextAllTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension) -> "bool":
    wstrFullPath: "NtlWString" = None

    wstrFullPath = m_wstrPath
    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".xml")

            if False == pTextAllTable.LoadFromXml((wstrFullPath.c_str())):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".rdf")

            serializer.LoadFile((wstrFullPath.c_str()), False)

            if False == pTextAllTable.LoadFromBinary(serializer, False, True):
                return False
        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".edf")

            serializer.LoadFile((wstrFullPath.c_str()), True, NTL_W("KEY_FOR_GAME_DATA_TABLE"))

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            if False == pTextAllTable.LoadFromBinary(dataSerializer, False, True):
                return False
        break

        case _:
            #- yoshiki : To log system!
            return False
        break

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializeTable(self, pTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = InitializeTable(pTable, serializer, pwszUnicodeFileName, pCall)

    del pwszUnicodeFileName

    return bResult


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializeTable(self, pTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool":
    UNREFERENCED_PARAMETER(pCall)
    wstrFullPath: "NtlWString" = None

    wstrFullPath = m_wstrPath
    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".xml")

            if False == pTable.LoadFromXml( wstrFullPath.c_str(), False, False ):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".rdf")

            serializer.LoadFile( wstrFullPath.c_str() )

            if False == pTable.LoadFromBinary( serializer, False, False ):
                return False
        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".edf")

            serializer.LoadFile(wstrFullPath.c_str(), True, NTL_W("KEY_FOR_GAME_DATA_TABLE"))

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            if False == pTable.LoadFromBinary( dataSerializer, False, False ):
                print("failed to load edf \n")
                return False
        break

        case _:
            #- yoshiki : To log system!
            return False
        break

    return True
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializePackTable(self, pTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = InitializePackTable(pTable, serializer, pwszUnicodeFileName, pCall)

    del pwszUnicodeFileName

    return bResult
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializePackTable(self, pTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool":
    wstrFullPath: "NtlWString" = None

    wstrFullPath = m_wstrPath
    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    pchFileName = Ntl_WC2MB(wstrFullPath.c_str())
    pszCryptPassword = None

    strFullFileName = pchFileName

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".xml"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTable.LoadFromBinary( serializer, False, False ):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".rdf"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTable.LoadFromBinary( serializer, False, False ):
                return False
        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".edf"
            pszCryptPassword = "KEY_FOR_GAME_DATA_TABLE"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTable.LoadFromBinary(serializer, False, False):
                return False
        break

        case _:
            return False
        break

    serializer.Refresh()  #this is important or there will be issues when loading multiple tables

    return True
#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializeTable(self, pTextAllTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = InitializeTable(pTextAllTable, serializer, pwszUnicodeFileName, pCall)

    del pwszUnicodeFileName

    return bResult


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializeTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool":
    UNREFERENCED_PARAMETER(pCall)
    wstrFullPath: "NtlWString" = None

    wstrFullPath = m_wstrPath
    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".xml")

            if False == pTextAllTable.LoadFromXml((wstrFullPath.c_str())):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".rdf")

            serializer.LoadFile((wstrFullPath.c_str()), False)

            if False == pTextAllTable.LoadFromBinary(serializer, False, False):
                return False
        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            wstrFullPath += NTL_W(".edf")

            serializer.LoadFile((wstrFullPath.c_str()), True, NTL_W("KEY_FOR_GAME_DATA_TABLE"))

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            if False == pTextAllTable.LoadFromBinary(dataSerializer, False, False):
                return False
        break

        case _:
            #- yoshiki : To log system!
            return False
        break

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializePackTable(self, pTextAllTable, serializer, pszFileNameWithoutExtension, pCall) -> "bool":
    if None == pszFileNameWithoutExtension:
        return False

    iRequiredChars = .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, None, 0)
    pwszUnicodeFileName = WCHAR[iRequiredChars]
    if None == pwszUnicodeFileName:
        return False

    .MultiByteToWideChar(m_dwCodePage, 0, pszFileNameWithoutExtension, -1, pwszUnicodeFileName, iRequiredChars)

    bResult = InitializePackTable(pTextAllTable, serializer, pwszUnicodeFileName, pCall)

    del pwszUnicodeFileName

    return bResult

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def InitializePackTable(self, pTextAllTable, serializer, pwszFileNameWithoutExtension, pCall) -> "bool":
    wstrFullPath: "NtlWString" = None

    wstrFullPath = m_wstrPath
    wstrFullPath += NTL_W("\\")
    wstrFullPath += pwszFileNameWithoutExtension

    pchFileName = Ntl_WC2MB(wstrFullPath.c_str())
    pszCryptPassword = None

    strFullFileName = pchFileName

    match m_eLoadingMethod:
        case CTable::
            LOADING_METHOD_XML:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".xml"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTextAllTable.LoadFromBinary( serializer, False, False):
                return False
        break

        case CTable::
            LOADING_METHOD_BINARY:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".rdf"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTextAllTable.LoadFromBinary( serializer, False, False ):
                CTable.CallErrorCallbackFunction("CCTableContainer::InitializePackTable LoadFromBinary fail")
                return False
        break

        case CTable::
            LOADING_METHOD_SECURED_BINARY:
                pass  # TODO(snake): port the rest of this
            strFullFileName += ".edf"
            pszCryptPassword = "KEY_FOR_GAME_DATA_TABLE"

            if False == pCall.Call(strFullFileName.c_str(), serializer, pszCryptPassword):
                return False

            nDataSize = 0
            serializer >> nDataSize

            dataSerializer: "CNtlFileSerializer" = None
            serializer.Out(dataSerializer, nDataSize)

            Ntl_CleanUpHeapString(pchFileName)

            if False == pTextAllTable.LoadFromBinary( dataSerializer, False, False):
                return False
        break

        case _:
            return False
        break

    serializer.Refresh()  #this is important or there will be issues when loading multiple tables

    return True

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetNpcSpawnTable(self, worldTblidx) -> "CSpawnTable":
    it = m_mapNpcSpawnTable.find(worldTblidx)
    if it == m_mapNpcSpawnTable.end():
        return None

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetMobSpawnTable(self, worldTblidx) -> "CSpawnTable":
    it = m_mapMobSpawnTable.find(worldTblidx)
    if it == m_mapMobSpawnTable.end():
        return None

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def GetObjectTable(self, worldTblidx) -> "CObjectTable":
    it = m_mapObjectTable.find(worldTblidx)
    if it == m_mapObjectTable.end():
        return None

    return it.second


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def BeginObjectTable(self) -> "CTableContainer.OBJTABLEIT":
    return m_mapObjectTable.begin()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def EndObjectTable(self) -> "CTableContainer.OBJTABLEIT":
    return m_mapObjectTable.end()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def BeginNpcSpawnTable(self) -> "CTableContainer.SPAWNTABLEIT":
    return m_mapNpcSpawnTable.begin()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def EndNpcSpawnTable(self) -> "CTableContainer.SPAWNTABLEIT":
    return m_mapNpcSpawnTable.end()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def BeginMobSpawnTable(self) -> "CTableContainer.SPAWNTABLEIT":
    return m_mapMobSpawnTable.begin()


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def EndMobSpawnTable(self) -> "CTableContainer.SPAWNTABLEIT":
    return m_mapMobSpawnTable.end()
