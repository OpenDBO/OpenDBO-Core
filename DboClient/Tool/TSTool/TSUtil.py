# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSUtil.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSUtil.cpp` (136 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TSUtil import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)


def CreateTableContainer(pPath, eLoadingMethod) -> "CTableContainer":
    flagManager: "CNtlBitFlagManager" = None
    if False == flagManager.Create(CTableContainer.TABLE_COUNT):
        return None

    fileNameList: "CTableFileNameList" = None
    if False == fileNameList.Create():
        return None

    flagManager.Set(CTableContainer.TABLE_WORLD)
    flagManager.Set(CTableContainer.TABLE_PC)
    flagManager.Set(CTableContainer.TABLE_MOB)
    flagManager.Set(CTableContainer.TABLE_NPC)
    flagManager.Set(CTableContainer.TABLE_ITEM)
    flagManager.Set(CTableContainer.TABLE_ITEM_OPTION)
    flagManager.Set(CTableContainer.TABLE_SKILL)
    flagManager.Set(CTableContainer.TABLE_SYSTEM_EFFECT)
    flagManager.Set(CTableContainer.TABLE_NEWBIE)
    flagManager.Set(CTableContainer.TABLE_MERCHANT)
    flagManager.Set(CTableContainer.TABLE_HTB_SET)
    flagManager.Set(CTableContainer.TABLE_USE_ITEM)
    flagManager.Set(CTableContainer.TABLE_SET_ITEM)
    flagManager.Set(CTableContainer.TABLE_CHARM)
    flagManager.Set(CTableContainer.TABLE_ACTION)
    flagManager.Set(CTableContainer.TABLE_CHAT_COMMAND)
    flagManager.Set(CTableContainer.TABLE_QUEST_ITEM)
    flagManager.Set(CTableContainer.TABLE_QUEST_TEXT_DATA)
    flagManager.Set(CTableContainer.TABLE_TEXT_ALL)
    flagManager.Set(CTableContainer.TABLE_OBJECT)
    flagManager.Set(CTableContainer.TABLE_WORLD_MAP)
    flagManager.Set(CTableContainer.TABLE_LAND_MARK)
    flagManager.Set(CTableContainer.TABLE_HELP)
    flagManager.Set(CTableContainer.TABLE_GUIDE_HINT)
    flagManager.Set(CTableContainer.TABLE_DRAGONBALL)
    flagManager.Set(CTableContainer.TABLE_DRAGONBALL_REWARD)
    flagManager.Set(CTableContainer.TABLE_TIMEQUEST)
    flagManager.Set(CTableContainer.TABLE_BUDOKAI)
    flagManager.Set(CTableContainer.TABLE_RANKBATTLE)
    flagManager.Set(CTableContainer.TABLE_DIRECTION_LINK)
    flagManager.Set(CTableContainer.TABLE_CHATTING_FILTER)
    flagManager.Set(CTableContainer.TABLE_PORTAL)
    flagManager.Set(CTableContainer.TABLE_SPEECH)
    flagManager.Set(CTableContainer.TABLE_SCRIPT_LINK)
    flagManager.Set(CTableContainer.TABLE_QUEST_NARRATION)
    flagManager.Set(CTableContainer.TABLE_VEHICLE)
    flagManager.Set(CTableContainer.TABLE_DUNGEON)
    flagManager.Set(CTableContainer.TABLE_MOB_MOVE_PATTERN)
    flagManager.Set(CTableContainer.TABLE_DYNAMIC_OBJECT)
    flagManager.Set(CTableContainer.TABLE_ITEM_RECIPE)
    flagManager.Set(CTableContainer.TABLE_MIX_MACHINE)
    flagManager.Set(CTableContainer.TABLE_DOJO)
    flagManager.Set(CTableContainer.TABLE_QUEST_REWARD)
    flagManager.Set(CTableContainer.TABLE_WORLD_ZONE)
    flagManager.Set(CTableContainer.TABLE_NPC_SPAWN)
    flagManager.Set(CTableContainer.TABLE_NPC_SERVER)

    fileNameList.SetFileName(CTableContainer.TABLE_WORLD, "Table_World_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_PC, "Table_PC_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_MOB, "Table_MOB_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_NPC, "Table_NPC_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM, "Table_Item_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_OPTION, "Table_Item_Option_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_SKILL, "Table_Skill_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_SYSTEM_EFFECT, "Table_System_Effect_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_NEWBIE, "Table_Newbie_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_MERCHANT, "Table_Merchant_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_HTB_SET, "Table_HTB_Set_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_USE_ITEM, "Table_Use_Item_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_SET_ITEM, "Table_Set_Item_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_CHARM, "Table_Charm_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_ACTION, "Table_Action_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_CHAT_COMMAND, "Table_Chat_Command_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_ITEM, "Table_Quest_Item_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_TEXT_DATA, "Table_Quest_Text_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_TEXT_ALL, "Table_Text_All_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_OBJECT, "Table_Object")
    fileNameList.SetFileName(CTableContainer.TABLE_WORLD_MAP, "Table_Worldmap_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_LAND_MARK, "Table_Landmark_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_HELP, "Table_Help_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_GUIDE_HINT, "Table_Guide_Hint_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DRAGONBALL, "Table_Dragon_Ball_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DRAGONBALL_REWARD, "Table_DB_Reward_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_TIMEQUEST, "Table_TMQ_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_BUDOKAI, "Table_Tenkaichibudokai_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_RANKBATTLE, "Table_RankBattle_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DIRECTION_LINK, "Table_Direction_Link_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_CHATTING_FILTER, "Table_Chatting_Filter_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_PORTAL, "Table_Portal_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_SPEECH, "Table_NPC_Speech_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_SCRIPT_LINK, "Table_Script_Link_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_NARRATION, "Table_Quest_Narration_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_VEHICLE, "Table_Vehicle_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DUNGEON, "Table_Dungeon_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_MOB_MOVE_PATTERN, "Table_Mob_Move_Pattern_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DYNAMIC_OBJECT, "Table_Dynamic_Object_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_RECIPE, "Table_Item_Recipe_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_MIX_MACHINE, "Table_Item_Mix_Machine_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DOJO, "Table_Dojo_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_REWARD, "Table_Quest_Reward_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_WORLD_ZONE, "Table_World_Zone_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_NPC_SERVER, "table_npc_data_server")  # required for mini map so we dont show npcs that are not spawned

    pTblContainer = CTableContainer

    if not pTblContainer.Create( flagManager, pPath, fileNameList, eLoadingMethod, GetACP(), None ):
        del pTblContainer

        return None

    return pTblContainer

def DeleteTableContainer(pTblContainer) -> None:
    if pTblContainer:
        del pTblContainer
        pTblContainer = None
