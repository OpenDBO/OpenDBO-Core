# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLApi.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLApi.cpp` (798 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)

# shared
from TableContainer import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)

# presentation
from NtlPLDamageBox import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlFSMLookAtManager import *  # noqa: F403 (it is fine)
from NtlSLEventHandler import *  # noqa: F403 (it is fine)
from NtlNetSender import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlPacketLockManager import *  # noqa: F403 (it is fine)
from NtlTriggerDirectSync import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from NtlClock import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSobIcon import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlSobElapsedController import *  # noqa: F403 (it is fine)
from NtlSoundMoodManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)


g_memStaus: "MEMORYSTATUSEX" = None

g_uiSystemMouseClickInterval = MAX_MOUSE_CLICK_INTERVAL
g_fCurMouseClickInterval = 0.

g_pDevMasterInfo = None

g_pTableContainer = None

g_pDTContainer = None
g_pNetSender = None
g_pSLPacketGenerator = None
g_pTriggerSyncManager = None
g_pPacketLocker = None

g_pActionMap = None
g_pSobMgr = None
g_pFSMLookAtManager = None

g_pSLGlobal = None
g_pSLEventHander = None
g_pGameCameraManager = None

g_pWorldConcept = None
g_pGameClock = None

g_pDTCinematicManager = None

g_pCamera = None


def API_GetGlobalMemoryStatus() -> "MEMORYSTATUSEX":
    return &g_memStaus

def API_LoadSLDevMasterInformation() -> "RwUInt8":
    NTL_FUNCTION("API_LoadSLDevMasterInformation")

    doc: "CNtlXMLDoc" = None
    doc.Create()

    # xml doc load
    if doc.Load( (char*)"devmaster.xml" ) == False:
        NTL_RETURN(DEVMASTER_NOT_FOUND_FILE)

    chBuffer = [None] * 1024  # was char[1024]

    # Read master operation.
    pNode = doc.SelectSingleNode((char*)"/master_options/op")

    if not doc.GetTextWithAttributeName(pNode, "key", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_INVALID_SERIAL)

    if strcmp(chBuffer, DEVMASTER_KEY) != 0:
        NTL_RETURN(DEVMASTER_INVALID_SERIAL)

    pNode.Release()

    g_pDevMasterInfo = NTL_NEW SDevMasterInfo
    memset(g_pDevMasterInfo, 0, len(SDevMasterInfo))
    g_pDevMasterInfo.bPackFileUse = True
    g_pDevMasterInfo.bThreadLoading = True

    # Read master cheat.

    pNode = doc.SelectSingleNode((char*)"/master_options/cheat")

    if not doc.GetTextWithAttributeName(pNode, "cool_time_factor", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.fCoolingTimeFactor = atof(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "data_file_xml", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.bLoadDataXml = atoi(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "pack_file_use", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.bPackFileUse = atoi(chBuffer)

    if doc.GetTextWithAttributeName(pNode, "thread_load", chBuffer, 1024):
        g_pDevMasterInfo.bThreadLoading = atoi(chBuffer)

    pNode.Release()

    # Read master camera.

    pNode = doc.SelectSingleNode((char*)"/master_options/camera")
    if not doc.GetTextWithAttributeName(pNode, "fov", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.fCameraFov = atof(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "near", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.fCameraNear = atof(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "far", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.fCameraFar = atof(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "zoom_min", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.fCameraZoomMin = atof(chBuffer)

    if not doc.GetTextWithAttributeName(pNode, "zoom_max", chBuffer, 1024):
        NTL_RETURN(False)

    g_pDevMasterInfo.fCameraZoomMax = atof(chBuffer)

    pNode.Release()


    # Read master screen.

    pNode = doc.SelectSingleNode((char*)"/master_options/screen")
    if not doc.GetTextWithAttributeName(pNode, "modechange", chBuffer, 1024):
        NTL_RETURN(DEVMASTER_READ_ERROR)

    g_pDevMasterInfo.bScreenChangeMode = atoi(chBuffer)

    pNode.Release()

    CNtlSobIcon.SetCoolingUpdateFactor(g_pDevMasterInfo.fCoolingTimeFactor)

    g_pDevMasterInfo.bDevUser = True

    NTL_RETURN(DEVMASTER_SUCCESS)

def API_GetSLDevMasterInformation() -> "SDevMasterInfo":
    return g_pDevMasterInfo


def CreateTableContainer(byLoadMethod) -> "RwBool":
    flagManager: "CNtlBitFlagManager" = None
    if False == flagManager.Create(CTableContainer.TABLE_COUNT):
        return False

    fileNameList: "CTableFileNameList" = None
    if False == fileNameList.Create():
        return False

    flagManager.Set(CTableContainer.TABLE_EXP)
    flagManager.Set(CTableContainer.TABLE_WORLD)
    flagManager.Set(CTableContainer.TABLE_WORLD_MAP)
    flagManager.Set(CTableContainer.TABLE_LAND_MARK)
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
    flagManager.Set(CTableContainer.TABLE_CHARTITLE)
    flagManager.Set(CTableContainer.TABLE_ACTION)
    flagManager.Set(CTableContainer.TABLE_AIR_COSTUME)
    flagManager.Set(CTableContainer.TABLE_CHAT_COMMAND)
    flagManager.Set(CTableContainer.TABLE_QUEST_ITEM)
    flagManager.Set(CTableContainer.TABLE_QUEST_DROP)  # tw: the minimap marks the mobs that drop needed quest items
    flagManager.Set(CTableContainer.TABLE_QUEST_TEXT_DATA)
    flagManager.Set(CTableContainer.TABLE_TEXT_ALL)
    flagManager.Set(CTableContainer.TABLE_OBJECT)
    flagManager.Set(CTableContainer.TABLE_HELP)
    flagManager.Set(CTableContainer.TABLE_GUIDE_HINT)
    flagManager.Set(CTableContainer.TABLE_HLS_ITEM)
    flagManager.Set(CTableContainer.TABLE_HLS_SLOT_MACHINE)
    flagManager.Set(CTableContainer.TABLE_HLS_SLOT_MACHINE_ITEM)
    flagManager.Set(CTableContainer.TABLE_ITEM_DISASSEMBLE)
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
    flagManager.Set(CTableContainer.TABLE_QUEST_REWARD_SELECT)
    flagManager.Set(CTableContainer.TABLE_WORLD_ZONE)
    flagManager.Set(CTableContainer.TABLE_NPC_SPAWN)
    flagManager.Set(CTableContainer.TABLE_FORMULA)
    flagManager.Set(CTableContainer.TABLE_ITEM_MIX_EXP)
    flagManager.Set(CTableContainer.TABLE_COMMON_CONFIG)
    flagManager.Set(CTableContainer.TABLE_DWC)
    flagManager.Set(CTableContainer.TABLE_DWCMISSION)
    flagManager.Set(CTableContainer.TABLE_ITEM_ENCHANT)
    flagManager.Set(CTableContainer.TABLE_ITEM_UPGRADE_RATE_NEW)
    flagManager.Set(CTableContainer.TABLE_NPC_SERVER)
    flagManager.Set(CTableContainer.TABLE_EVENT_SYSTEM)  # names and receivers of the event manager npc rewards

    # Mascot
    flagManager.Set(CTableContainer.TABLE_MASCOT)
    flagManager.Set(CTableContainer.TABLE_MASCOT_STATUS)
    flagManager.Set(CTableContainer.TABLE_MASCOT_GRADE)

    fileNameList.SetFileName(CTableContainer.TABLE_EXP, "table_exp_data")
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
    fileNameList.SetFileName(CTableContainer.TABLE_CHARTITLE, "Table_CharTitle_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_ACTION, "Table_Action_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_AIR_COSTUME, "Table_Aircostume_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_CHAT_COMMAND, "Table_Chat_Command_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_ITEM, "Table_Quest_Item_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_DROP, "Table_Quest_Drop_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_TEXT_DATA, "Table_Quest_Text_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_TEXT_ALL, "Table_Text_All_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_WORLD_MAP, "Table_Worldmap_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_LAND_MARK, "Table_Landmark_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_HELP, "Table_Help_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_GUIDE_HINT, "Table_Guide_Hint_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_HLS_ITEM, "table_hls_item_data")
    fileNameList.SetFileName(CTableContainer.TABLE_HLS_SLOT_MACHINE, "table_slot_machine_data")
    fileNameList.SetFileName(CTableContainer.TABLE_HLS_SLOT_MACHINE_ITEM, "table_slot_machine_item_data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_DISASSEMBLE, "table_item_disassemble_data")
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
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_MIX_EXP, "Table_Item_Mix_Exp_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_MIX_MACHINE, "Table_Item_Mix_Machine_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_DOJO, "Table_Dojo_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_REWARD, "Table_Quest_Reward_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_REWARD_SELECT, "Table_Quest_Reward_Select_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_WORLD_ZONE, "Table_World_Zone_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_FORMULA, "TD_Formula")
    fileNameList.SetFileName(CTableContainer.TABLE_COMMON_CONFIG, "table_common_config_data")
    fileNameList.SetFileName(CTableContainer.TABLE_DWC, "table_dwc_data")
    fileNameList.SetFileName(CTableContainer.TABLE_DWCMISSION, "table_dwc_mission_data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_ENCHANT, "table_item_enchant_data")
    fileNameList.SetFileName(CTableContainer.TABLE_ITEM_UPGRADE_RATE_NEW, "Table_Item_Upgrade_NewRate_Data")
    fileNameList.SetFileName(CTableContainer.TABLE_NPC_SERVER, "table_npc_data_server")  # required for mini map so we dont show npcs that are not spawned
    fileNameList.SetFileName(CTableContainer.TABLE_EVENT_SYSTEM, "table_event_system_data")

    # Mascot
    fileNameList.SetFileName(CTableContainer.TABLE_MASCOT, "table_mascot_data")
    fileNameList.SetFileName(CTableContainer.TABLE_MASCOT_STATUS, "table_mascot_status_data")
    fileNameList.SetFileName(CTableContainer.TABLE_MASCOT_GRADE, "table_mascot_grade_data")

    g_pTableContainer = NTL_NEW CTableContainer

    str: "str" = None
    eLoadMethod = (CTable.eLOADING_METHOD)byLoadMethod
    if eLoadMethod == CTable.LOADING_METHOD_XML:
        str = NTL_GAME_TABLE_DATA_XML_FOLDER
    elif eLoadMethod == CTable.LOADING_METHOD_BINARY:
        str = NTL_GAME_TABLE_DATA_BIN_FOLDER
    else:
        str = NTL_GAME_TABLE_DATA_ENC_FOLDER

    bResult = False
    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_TABLE:
        tableLoad: "CTablePackLoad" = None
        bResult = g_pTableContainer.Create(flagManager, str.c_str(), fileNameList, eLoadMethod, GetACP(), tableLoad)
    else:
        bResult= g_pTableContainer.Create(flagManager, str.c_str(), fileNameList, eLoadMethod, GetACP(), None)

    return bResult


def API_SLInit(bVirtualNet, pCamera, byLoadMethod, bDTDataLoad=False*/) -> "RwBool":
    NTL_FUNCTION("API_SLInit")

    # system memory check
    .GlobalMemoryStatusEx(g_memStaus)
    Logic_CalcLimitMemory(g_memStaus.ullTotalPhys)

    # simulation event handler
    g_pSLEventHander = NTL_NEW CNtlSLEventHandler
    if not g_pSLEventHander.Create():
        NTL_RETURN(False)

    if not CreateTableContainer(byLoadMethod):
        NTL_ASSERTFAIL("API_SLInit => Game Table load fail !!!")
        NTL_RETURN(False)

    g_pDTContainer = NTL_NEW CNtlDTContainer
    if not g_pDTContainer.Create(NTL_GAME_DT_DATA_FILE):
        NTL_RETURN(False)

    if bDTDataLoad:
        g_pDTContainer.Load(NTL_GAME_DT_DATA_FILE)

    if bVirtualNet:
        g_pNetSender = NTL_NEW CNtlVirtualNetSender
    else:
        g_pNetSender = NTL_NEW CNtlNetSender

    g_pSLPacketGenerator = NTL_NEW CNtlSLPacketGenerator(g_pNetSender)

    g_pTriggerSyncManager = NTL_NEW CNtlTriggerSyncManager

    if not g_pTriggerSyncManager.Create():
        NTL_RETURN(False)

    g_pPacketLocker = NTL_NEW CNtlPacketLockManager


    # input action mapping create
    g_pActionMap = NTL_NEW CInputActionMap
    if not g_pActionMap.Create():
        NTL_RETURN(False)

    g_pSobMgr = NTL_NEW CNtlSobManager
    if not g_pSobMgr.Create():
        NTL_RETURN(False)

    g_pFSMLookAtManager = NTL_NEW CNtlFSMLookAtManager
    if not g_pFSMLookAtManager.Create():
        NTL_RETURN(False)

    SLLua_Setup()

    g_pGameCameraManager = NTL_NEW CNtlGameCameraManager
    g_pGameCameraManager.Create()
    g_pGameCameraManager.SetActiveCamera(pCamera)
    g_pCamera = pCamera

    # event handler 등록.
    CNtlSobCharProxy.RegisterEventHandler()

    g_pSLGlobal = NTL_NEW CNtlSLGlobal
    if not g_pSLGlobal.Create(True):
        NTL_RETURN(False)

    # world concept
    g_pWorldConcept = NTL_NEW CNtlWorldConcept
    if not g_pWorldConcept.Create():
        NTL_RETURN(False)

    # Game clock 등록.
    g_pGameClock = NTL_NEW CNtlClock

    g_pDTCinematicManager = NTL_NEW CNtlDTCinematicManager
    if not g_pDTCinematicManager.Create():
        NTL_RETURN(False)

    if False == CNtlSoundMoodManager.CreateInstance():
        NTL_RETURN(False)


    # Callback 등록
    LinkCallback_GetDogiColorIndex(Logic_GetSobPlayerDogiColor)


    return True

def API_SLReset() -> None:
    if g_pSLGlobal:
        g_pSLGlobal.Destroy()
        NTL_DELETE(g_pSLGlobal)

    if g_pGameCameraManager:
        g_pGameCameraManager.Destroy()
        NTL_DELETE(g_pGameCameraManager)

    if g_pDTCinematicManager:
        g_pDTCinematicManager.Destroy()
        NTL_DELETE(g_pDTCinematicManager)

    CNtlSoundMoodManager.DestroyInstance()

    SLLua_Release()

    if g_pFSMLookAtManager:
        g_pFSMLookAtManager.Destroy()
        NTL_DELETE(g_pFSMLookAtManager)

    if g_pSobMgr:
        g_pSobMgr.Destroy()
        NTL_DELETE(g_pSobMgr)

    if g_pActionMap:
        g_pActionMap.Destroy()
        NTL_DELETE(g_pActionMap)

    if g_pPacketLocker:
        NTL_DELETE(g_pPacketLocker)

    if g_pTriggerSyncManager:
        g_pTriggerSyncManager.Destroy()
        NTL_DELETE(g_pTriggerSyncManager)

    if g_pWorldConcept:
        g_pWorldConcept.Destroy()
        NTL_DELETE(g_pWorldConcept)

    if g_pGameClock:
        NTL_DELETE(g_pGameClock)

    # 추가 초기화

    g_pTriggerSyncManager = NTL_NEW CNtlTriggerSyncManager
    g_pTriggerSyncManager.Create()

    g_pPacketLocker = NTL_NEW CNtlPacketLockManager

    # input action mapping create
    g_pActionMap = NTL_NEW CInputActionMap
    g_pActionMap.Create()

    g_pSobMgr = NTL_NEW CNtlSobManager
    g_pSobMgr.Create()

    g_pFSMLookAtManager = NTL_NEW CNtlFSMLookAtManager
    g_pFSMLookAtManager.Create()

    SLLua_Setup()

    g_pGameCameraManager = NTL_NEW CNtlGameCameraManager
    g_pGameCameraManager.Create()
    g_pGameCameraManager.SetActiveCamera(g_pCamera)

    g_pSLGlobal = NTL_NEW CNtlSLGlobal
    g_pSLGlobal.Create(True)

    # world concept
    g_pWorldConcept = NTL_NEW CNtlWorldConcept
    g_pWorldConcept.Create()

    # Game clock 등록.
    g_pGameClock = NTL_NEW CNtlClock

    g_pDTCinematicManager = NTL_NEW CNtlDTCinematicManager
    g_pDTCinematicManager.Create()

    CNtlSoundMoodManager.CreateInstance()


def API_SLTerminate() -> None:
    NTL_FUNCTION("API_SLTerminate")

    if g_pDevMasterInfo:
        NTL_DELETE(g_pDevMasterInfo)

    if g_pSLGlobal:
        g_pSLGlobal.Destroy()
        NTL_DELETE(g_pSLGlobal)

    if g_pGameCameraManager:
        g_pGameCameraManager.Destroy()
        NTL_DELETE(g_pGameCameraManager)

    if g_pDTCinematicManager:
        g_pDTCinematicManager.Destroy()
        NTL_DELETE(g_pDTCinematicManager)

    CNtlSoundMoodManager.DestroyInstance()

    SLLua_Release()

    if g_pFSMLookAtManager:
        g_pFSMLookAtManager.Destroy()
        NTL_DELETE(g_pFSMLookAtManager)

    if g_pSobMgr:
        g_pSobMgr.Destroy()
        NTL_DELETE(g_pSobMgr)

    if g_pActionMap:
        g_pActionMap.Destroy()
        NTL_DELETE(g_pActionMap)

    if g_pPacketLocker:
        NTL_DELETE(g_pPacketLocker)

    if g_pTriggerSyncManager:
        g_pTriggerSyncManager.Destroy()
        NTL_DELETE(g_pTriggerSyncManager)

    if g_pSLPacketGenerator:
        NTL_DELETE(g_pSLPacketGenerator)

    if g_pNetSender:
        NTL_DELETE(g_pNetSender)

    if g_pTableContainer:
        NTL_DELETE(g_pTableContainer)

    if g_pDTContainer:
        g_pDTContainer.Destroy()
        NTL_DELETE(g_pDTContainer)

    if g_pWorldConcept:
        g_pWorldConcept.Destroy()
        NTL_DELETE(g_pWorldConcept)

    if g_pSLEventHander:
        g_pSLEventHander.Destroy()
        NTL_DELETE(g_pSLEventHander)

    if g_pGameClock:
        NTL_DELETE(g_pGameClock)

    NTL_RETURNVOID()

def API_SLResourceInit() -> "RwBool":
    CNtlPLDamageBox.CreateResource()

    return True

def API_SLResourceTerminate() -> None:
    CNtlPLDamageBox.DestroyResource()

def API_GetTableContainer() -> "CTableContainer":
    return g_pTableContainer

def API_SetTableContainer(pTblContainer) -> None:
    g_pTableContainer = pTblContainer

def API_GetSLPacketGenerator() -> "CNtlSLPacketGenerator":
    return g_pSLPacketGenerator

def API_GetSLPacketLockManager() -> "CNtlPacketLockManager":
    return g_pPacketLocker

def API_GetQuestAgency() -> "CDboTSCQAgency":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return None

    return pSobAvatar.GetQuestAgency()

def API_GetTriggerAgency() -> "CDboTSCTAgency":
    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    if pSobAvatar == None:
        return None

    return pSobAvatar.GetPCTriggerAgency()

def API_GetGameClock() -> "CNtlClock":
    return g_pGameClock

def API_GetDTContainter() -> "CNtlDTContainer":
    return g_pDTContainer

def API_InitDoubleClickInterval() -> None:
    g_uiSystemMouseClickInterval = GetDoubleClickTime()

    g_fCurMouseClickInterval = (DEF_MOUSE_CLICK_INTERVAL - MIN_MOUSE_CLICK_INTERVAL) / (MAX_MOUSE_CLICK_INTERVAL - MIN_MOUSE_CLICK_INTERVAL)

    API_SetDoubleClickInterval( g_fCurMouseClickInterval )

def API_DestroyDoubleClickInterval() -> None:
    SetDoubleClickTime( g_uiSystemMouseClickInterval )

def API_GetDoubleClickInterval() -> "RwReal":
    return g_fCurMouseClickInterval

def API_SetDoubleClickInterval(fIntervalRatio=0.*/) -> None:
    g_fCurMouseClickInterval = fIntervalRatio

    g_fCurMouseClickInterval = g_fCurMouseClickInterval <= 0. ? 0. : g_fCurMouseClickInterval
    g_fCurMouseClickInterval = g_fCurMouseClickInterval >= 1. ? 1. : g_fCurMouseClickInterval

    uiInterval = ((MAX_MOUSE_CLICK_INTERVAL - MIN_MOUSE_CLICK_INTERVAL) * g_fCurMouseClickInterval + MIN_MOUSE_CLICK_INTERVAL)

    SetDoubleClickTime( uiInterval )
