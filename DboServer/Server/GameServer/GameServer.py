# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameServer.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/GameServer.cpp` (721 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#include "stdafx.h"
from GameServer import *  # noqa: F403 (it is fine)
from NtlRandom import *  # noqa: F403 (it is fine)

from SubNeighborServerInfoManager import *  # noqa: F403 (it is fine)
from EventMgr import *  # noqa: F403 (it is fine)

from ItemManager import *  # noqa: F403 (it is fine)
from freebattle import *  # noqa: F403 (it is fine)
from trade import *  # noqa: F403 (it is fine)
from Party import *  # noqa: F403 (it is fine)
from DungeonManager import *  # noqa: F403 (it is fine)
from TriggerManager import *  # noqa: F403 (it is fine)
from ObjectManager import *  # noqa: F403 (it is fine)
from privateshop import *  # noqa: F403 (it is fine)
from RankBattle import *  # noqa: F403 (it is fine)
from PartyMatching import *  # noqa: F403 (it is fine)
from ShenronManager import *  # noqa: F403 (it is fine)
from DojoManager import *  # noqa: F403 (it is fine)
from Guild import *  # noqa: F403 (it is fine)

from GameProcessor import *  # noqa: F403 (it is fine)
from GameData import *  # noqa: F403 (it is fine)
from GameMain import *  # noqa: F403 (it is fine)
from ActionPatternSystem import *  # noqa: F403 (it is fine)
from ug_opcodes import *  # noqa: F403 (it is fine)
from qg_opcodes import *  # noqa: F403 (it is fine)
from tg_opcodes import *  # noqa: F403 (it is fine)
from mg_opcodes import *  # noqa: F403 (it is fine)
from ScriptAlgoObjectManager import *  # noqa: F403 (it is fine)
from DynamicFieldSystemEvent import *  # noqa: F403 (it is fine)
from DragonballHunt import *  # noqa: F403 (it is fine)
from DragonballScramble import *  # noqa: F403 (it is fine)
from DojoWar import *  # noqa: F403 (it is fine)
from BudokaiManager import *  # noqa: F403 (it is fine)
from ExpEvent import *  # noqa: F403 (it is fine)
from BusSystem import *  # noqa: F403 (it is fine)
from scsManager import *  # noqa: F403 (it is fine)
from HoneyBeeEvent import *  # noqa: F403 (it is fine)
from FairyEvent import *  # noqa: F403 (it is fine)



def __init__(self):
    Init()


def __del__(self):
    Destroy()



def OnInitApp(self) -> "int":
    m_tmCurrentTime = time(None)
    NtlRandInit(m_tmCurrentTime)

    m_nMaxSessionCount = m_config.nMaxConnection + 3

    m_dwCurTickCount = 0

    NTL_PRINT(PRINT_APP, "Init Session Factory ")
    m_pSessionFactory = CGameSessionFactory

    NTL_PRINT(PRINT_APP, "Init Timed-Event Manager")
    m_pEventMgr = EventMgr
    UNREFERENCED_PARAMETER(m_pEventMgr)

    NTL_PRINT(PRINT_APP, "Create Neighborserverinfomanager")
    m_pNeighborServerInfoManager = CSubNeighborServerInfoManager
    UNREFERENCED_PARAMETER(m_pNeighborServerInfoManager)

    pScriptAlgoMgr = CScriptAlgoObjectManager
    UNREFERENCED_PARAMETER(pScriptAlgoMgr)

    NTL_PRINT(PRINT_APP, "Create Game Data")
    m_pGameData = CGameData
    m_pGameData.Create(0)

    NTL_PRINT(PRINT_APP, "Create Game Main")
    m_pGameMain = CGameMain
    m_pGameMain.Create(m_pGameData)

    NTL_PRINT(PRINT_APP, "Create Game Processor")
    m_pGameProcessor = CGameProcessor
    m_pGameProcessor.Create(100, m_pGameMain)

    NTL_PRINT(PRINT_APP, "Create Actionpatter System")
    m_pActionPatternSystem = CActionPatternSystem
    m_pActionPatternSystem.Create()

    NTL_PRINT(PRINT_APP,"Init Trigger Manager")
    trigger_manager = CTriggerManager
    trigger_manager.Init(m_config.bLoadTriggersEnc)

    NTL_PRINT(PRINT_APP,"Init Trade Manager ")
    trade_manager = CTradeManager
    UNREFERENCED_PARAMETER(trade_manager)

    NTL_PRINT(PRINT_APP,"Init Dungeon Manager ")
    dungeon_manager = CDungeonManager
    UNREFERENCED_PARAMETER(dungeon_manager)

    NTL_PRINT(PRINT_APP, "Init Guild System")
    guild = CGuildManager
    UNREFERENCED_PARAMETER(guild)

    NTL_PRINT(PRINT_APP,"Init Party Manager ")
    party_manager = CPartyManager
    UNREFERENCED_PARAMETER(party_manager)

    NTL_PRINT(PRINT_APP,"Init Item Manager ")
    item_manager = CItemManager
    UNREFERENCED_PARAMETER(item_manager)

    NTL_PRINT(PRINT_APP,"Init Free Battle Manager ")
    freebattle_manager = CFreeBattleManager
    UNREFERENCED_PARAMETER(freebattle_manager)

    NTL_PRINT(PRINT_APP, "Init Private shop Manager ")
    privateshop_manager = CShopManager
    UNREFERENCED_PARAMETER(privateshop_manager)

    NTL_PRINT(PRINT_APP, "Init Rank Battle Manager ")
    rankbattle_manager = CRankbattle
    UNREFERENCED_PARAMETER(rankbattle_manager)

    NTL_PRINT(PRINT_APP, "Init Party Matching")
    partymatching_manager = CPartyMatching
    UNREFERENCED_PARAMETER(partymatching_manager)

    NTL_PRINT(PRINT_APP, "Init Shenron Manager")
    shenron_manager = CShenronManager
    UNREFERENCED_PARAMETER(shenron_manager)

    NTL_PRINT(PRINT_APP, "Prepare Opcodes System")
    cUG_opcodes = CUG_Opcodes
    UNREFERENCED_PARAMETER(cUG_opcodes)
    cQG_opcodes = CQG_Opcodes
    UNREFERENCED_PARAMETER(cQG_opcodes)
    cTG_opcodes = CTG_Opcodes
    UNREFERENCED_PARAMETER(cTG_opcodes)
    cMG_opcodes = CMG_Opcodes
    UNREFERENCED_PARAMETER(cMG_opcodes)

    pDynEvent = CDynamicFieldSystemEvent
    UNREFERENCED_PARAMETER(pDynEvent)

    NTL_PRINT(PRINT_APP, "Prepare DragonballHunt Event System")
    pDragonballHunt = CDragonballHunt
    UNREFERENCED_PARAMETER(pDragonballHunt)

    NTL_PRINT(PRINT_APP, "Prepare DragonballScramble Event System")
    pDragonballScramble = CDragonballScramble
    UNREFERENCED_PARAMETER(pDragonballScramble)

    NTL_PRINT(PRINT_APP, "Prepare DojoWar System")
    pDojoWar = CDojoWar
    UNREFERENCED_PARAMETER(pDojoWar)

    NTL_PRINT(PRINT_APP, "Exp Event System")
    pExpEvent = CExpEvent
    UNREFERENCED_PARAMETER(pExpEvent)

    NTL_PRINT(PRINT_APP, "Bus System")
    pBusSystem = CBusSystem
    UNREFERENCED_PARAMETER(pBusSystem)

    NTL_PRINT(PRINT_APP, "SCS System")
    pScs = CScsManager
    UNREFERENCED_PARAMETER(pScs)

    NTL_PRINT(PRINT_APP, "HoneyBee System")
    pHoneyBee = CHoneyBeeEvent
    UNREFERENCED_PARAMETER(pScs)

    NTL_PRINT(PRINT_APP, "Fairy System")
    pFairy = CFairyEvent
    UNREFERENCED_PARAMETER(pFairy)

    if not m_pGameMain.PrepareWorldAndObject():
        NTL_PRINT(PRINT_APP, "m_pGameMain->PrepareWorldAndObject() == FALSE")
        return NTL_FAIL

    return NTL_SUCCESS

def OnAppStart(self) -> "int":
    NTL_PRINT(PRINT_APP, "Init Dojo Manager")
    dojo_manager = CDojoManager
    UNREFERENCED_PARAMETER(dojo_manager)

    NTL_PRINT(PRINT_APP, "Prepare Budokai System")
    pBudokaiManager = CBudokaiManager
    UNREFERENCED_PARAMETER(pBudokaiManager)

    rc = NTL_SUCCESS

    rc = m_clientAcceptor.Create(m_config.strClientAcceptAddr.c_str(), m_config.wClientAcceptPort, 1, m_config.wClientAcceptPort, SESSION_CLIENT, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection, m_config.nMaxConnection)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_clientAcceptor, True)
    if NTL_SUCCESS != rc:
        return rc

    #Connect chat server
    rc = m_serverChatConnector.Create(m_config.strChatServerConAddr.c_str(), m_config.wChatServerConPort, SESSION_SERVER_CON_CHAT, 1000)
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_serverChatConnector, True)
    if NTL_SUCCESS != rc:
        return rc

    #Query server connector
    rc = m_serverQueryConnector.Create(m_config.strQueryServerIP.c_str(), m_config.wQueryServerPort, SESSION_SERVER_CON_QUERY_GAME, INVALID_DWORD, INVALID_DWORD)  #dont try to reconnect. Server will shut down once dc
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_serverQueryConnector, True)
    if NTL_SUCCESS != rc:
        return rc

    #Connect master server
    rc = m_serverMasterConnector.Create(m_config.strMasterServerIP.c_str(), m_config.wMasterServerPort, SESSION_SERVER_CON_GAME_TO_MASTER, INVALID_DWORD, INVALID_DWORD)  #dont try to reconnect. Server will shut down once dc
    if NTL_SUCCESS != rc:
        return rc
    rc = m_network.Associate(m_serverMasterConnector, True)
    if NTL_SUCCESS != rc:
        return rc


    NTL_PRINT(PRINT_APP, "GAME SERVER READY ")

    return NTL_SUCCESS


def OnCreate(self) -> "int":
    return NTL_SUCCESS


def Run(self) -> None:
    DWORD dwNow, dwLastLoop = 0

    while True:
        LARGE_INTEGER m_freq, rStart, rEnd, rLoadReport, rMemoryUsage

        QueryPerformanceFrequency(m_freq)
        QueryPerformanceCounter(rStart)

        dwNow = GetTickCount()
        m_dwCurTickCount = dwNow
        m_tmCurrentTime = time(None)

        #	DoUpdatePerformanceLog(dwNow); //requires too much time
        DoReportLoad(dwNow)
        QueryPerformanceCounter(rLoadReport)

        DoUpdateMemoryUseLog( dwNow)
        QueryPerformanceCounter(rMemoryUsage)

        if GetMasterServerSession():  #master server is the last one we connect.. So only loop when we are connected to master server
            m_pGameProcessor.Run(dwNow)

        dwLastLoop = GetTickCount()
        QueryPerformanceCounter(rEnd)

        fDur = ((rEnd.QuadPart - rStart.QuadPart)) * 1000. / (m_freq.QuadPart)

        if fDur > 200.:
            NTL_PRINT(PRINT_APP, "dwLastLoop %u - m_dwCurTickCount %u = %u > 200.", m_dwCurTickCount, dwLastLoop, dwLastLoop - m_dwCurTickCount)
            ERR_LOG(LOG_SYSTEM, "MainLoop: Total %f, LoadReport %f, MemoryUsage %f, GameProcess %f", fDur, ((rLoadReport.QuadPart - rStart.QuadPart)) * 1000. / (m_freq.QuadPart), ((rMemoryUsage.QuadPart - rLoadReport.QuadPart)) * 1000. / (m_freq.QuadPart), ((rEnd.QuadPart - rMemoryUsage.QuadPart)) * 1000. / (m_freq.QuadPart) )

        Wait(1)

    ERR_LOG(LOG_SYSTEM, "CGameServer::Run(): IsRunnable() == false")


def OnConfiguration(self, lpszConfigFile) -> "int":
    file: "CNtlIniFile" = None
    rc = file.Create(lpszConfigFile)
    if NTL_SUCCESS != rc:
        return rc

    if not file.Read("Game Server", "Address", m_config.strClientAcceptAddr):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Game Server", "PublicAddress", m_config.strPublicClientAcceptAddr):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Game Server", "Port", m_config.wClientAcceptPort):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Game Server", "ServerID", m_config.byServerID):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Game Server", "Channel", m_config.byChannel):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Game Server", "Servername", m_config.ServerName):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    file.Read("Game Server", "Channelname", m_config.ChannelName)



    #CONNECT CHAT SERVER
    if not file.Read("Chat Connect", "Address", m_config.strChatServerIP):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Chat Connect", "Port", m_config.wChatServerPort):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Chat Connect", "ServerConAddr", m_config.strChatServerConAddr):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Chat Connect", "ServerConPort", m_config.wChatServerConPort):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    #CONNECT MASTER SERVER
    if not file.Read("Master Connect", "Address", m_config.strMasterServerIP):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Master Connect", "Port", m_config.wMasterServerPort):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL


    if not file.Read("Query Connect", "Address", m_config.strQueryServerIP):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Query Connect", "Port", m_config.wQueryServerPort):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    # CONFIG
    if not file.Read("CONFIG", "MaxConnection", m_config.nMaxConnection):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    # TABLES
    if not file.Read("TABLE", "LoadTableFormat", m_config.LoadTableFormat):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("TABLE", "Path", m_config.TablePath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    #SETTINGS
    if not file.Read("SETTINGS", "TestServer", m_config.bTestServer):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("SETTINGS", "LoadTriggersEnc", m_config.bLoadTriggersEnc):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("SETTINGS", "LogPath", m_config.strLogPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("SETTINGS", "TsPath", m_config.strTsPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL


    if not file.Read("Play Script", "DataPath", m_config.strPlayScriptPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    if not file.Read("AI Script", "DataPath", m_config.strAIScriptPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    if not file.Read("World Play Script", "DataPath", m_config.strWorldPlayScriptPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    if not file.Read("Time Quest Script", "DataPath", m_config.strTimeQuestScriptPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL


    #GRAPHIC
    if not file.Read("Graphic Data", "CharacterDataBinaryPath", m_config.m_strGraphicCharacterDataPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Graphic Data", "ObjectDataBinaryPath", m_config.m_strGraphicObjectDataPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Graphic Data", "WorldDataPath", m_config.m_strWorldDataPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    #NAVI
    if not file.Read("Navigator", "PathEngineDllName", m_config.m_strPathEngineDllName):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Navigator", "DataPath", m_config.m_strNavDataPath):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("Navigator", "EnableNavigator", m_config.m_bEnableNavigator):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
        # Navigation backend selection, pathengine when absent (original behaviour). Validated in CGameMain::PrepareNavi.
        CNtlString naviBackend, naviBackendOverride
        m_strNaviBackend = file.Read("Navigator", "Backend", naviBackend) ? naviBackend.c_str() : ""
        m_strNaviBackendOverride = file.Read("Navigator", "BackendOverride", naviBackendOverride) ? naviBackendOverride.c_str() : ""

        # Detour backend data and shadow comparison (used only when Backend/BackendOverride asks for detour or shadow).
        CNtlString naviDetourPath, naviShadowLog
        m_strNaviDetourDataPath = file.Read("Navigator", "DetourDataPath", naviDetourPath) ? naviDetourPath.c_str() : ""
        naviShadowRate = 0
        if file.Read("Navigator", "ShadowSampleRate", naviShadowRate) and naviShadowRate > 0:
            m_dwNaviShadowSampleRate = naviShadowRate
        m_strNaviShadowLogPath = file.Read("Navigator", "ShadowLogPath", naviShadowLog) ? naviShadowLog.c_str() : ""
        naviSelfTest = 0
        if file.Read("Navigator", "SelfTest", naviSelfTest) and naviSelfTest > 0:
            m_dwNaviSelfTest = naviSelfTest

    #GAME CONFIGS
    if not file.Read("GAMECONFIG", "MaxLevel", m_config.MaxLevel):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "SoloExpRate", m_config.SoloExpRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "PartyExpRate", m_config.PartyExpRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "ItemDropRate", m_config.ItemDropRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "QuestExpRate", m_config.QuestExpRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "ZeniDropRate", m_config.ZeniDropRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "ZeniBonusRate", m_config.ZeniBonusRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "ZeniPartyBonusRate", m_config.ZeniPartyBonusRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL
    if not file.Read("GAMECONFIG", "QuestMoneyRate", m_config.QuestMoneyRate):
        return NTL_ERR_SYS_CONFIG_FILE_READ_FAIL

    # Optional, off when missing.
    nMonsterTargetFallback = 0
    file.Read("GAMECONFIG", "MonsterTargetFallback", nMonsterTargetFallback)
    m_bMonsterTargetFallback = nMonsterTargetFallback == 1
    # Optional. A missing section leaves shared weather off.
    if True:  # scoped block (python does not have those, so here is an if)
        enabled = "0", worlds = "*", interval = "900", fade = "7000", mode = "rotation", biomes = ""
        file.Read("SHARED_WEATHER", "Enabled", enabled)
        file.Read("SHARED_WEATHER", "WorldTableIndices", worlds)
        file.Read("SHARED_WEATHER", "IntervalSeconds", interval)
        file.Read("SHARED_WEATHER", "FadeMs", fade)
        file.Read("SHARED_WEATHER", "Mode", mode)
        file.Read("SHARED_WEATHER", "BiomeZones", biomes)
        if not m_sharedWeather.Configure(enabled.c_str(), worlds.c_str(), interval.c_str(), fade.c_str(), mode.c_str(), biomes.c_str()):
            NTL_PRINT(PRINT_APP, "[SHARED_WEATHER] invalid configuration, shared weather disabled")
        elif m_sharedWeather.enabled:
            NTL_PRINT(PRINT_APP, "[SHARED_WEATHER] enabled, interval %u s, %u biome zones", m_sharedWeather.intervalSeconds, m_sharedWeather.biomes.size())

    #FEATURES (optional)
    if True:  # scoped block (python does not have those, so here is an if)
        # Idle mob tick slicing: idle mobs with no player around are ticked once every N object ticks. 0 or absent = off.
        nTickSleepSlices = 0
        file.Read("FEATURES", "TickSleepSlices", nTickSleepSlices)
        CObjectManager.SetTickSleepSlices(nTickSleepSlices)
        if CObjectManager.IsTickSlicingEnabled():
            NTL_PRINT(PRINT_APP, "Idle mob tick slicing on: TickSleepSlices %d", nTickSleepSlices)

    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def OnCommandInput(self, sCmd) -> "BOOL":
    if sCmd == "help":
        print("shutdown - Shutdown the server after 30 seconds \n")

        print("\n")

        print("playercount - return amount of players online\n")

        print("\n")

        print("startdbhunt - start dragonball hunt event\n")
        print("stopdbhunt - stop dragonball hunt event\n")
        print("startbossspawnevent - start boss spawn event\n")

        print("\n")
    elif sCmd == "shutdown":
        print("Server shut down begin\n")
        g_pGameProcessor.StartServerShutdownEvent()
    elif sCmd == "playercount":
        print("Currently %zu players online \n", g_pObjectManager.GetPlayerCount())
    elif sCmd == "logwpsscript":
        g_pScriptAlgoManager.LogAllActiveScripts()
    elif sCmd == "startdbhunt":
        g_pDragonballHuntEvent.StartEvent()
        NTL_PRINT(PRINT_APP, "Dragonball Hunt Event Started")
    elif sCmd == "stopdbhunt":
        g_pDragonballHuntEvent.EndEvent()
        NTL_PRINT(PRINT_APP, "Dragonball Hunt Event Stopped")
    elif sCmd == "dumpthreads":
        tThreadFactory.Instance().AllThreadDump()
    elif sCmd == "StartAdultSolo":
        g_pBudokaiManager.StartSoloAdultBudokai()
    elif sCmd == "StartAdultTeam":
        g_pBudokaiManager.StartPartyAdultBudokai()
    elif sCmd == "StartJuniorSolo":
        g_pBudokaiManager.StartSoloJuniorBudokai()
    elif sCmd == "StartJuniorTeam":
        g_pBudokaiManager.StartPartyJuniorBudokai()
    elif sCmd == "startdbscramble":
        g_pDragonballScramble.StartEvent()
        NTL_PRINT(PRINT_APP, "DragonballScramble Started")
    elif sCmd == "stopdbscramble":
        g_pDragonballScramble.EndEvent(True)
        NTL_PRINT(PRINT_APP, "DragonballScramble Stopped")
    elif sCmd == "startbeeevent":
        g_pHoneyBeeEvent.StartEvent()
        NTL_PRINT(PRINT_APP, "HoneybeeEvent Started")
    elif sCmd == "stopbeeevent":
        g_pHoneyBeeEvent.EndEvent()
        NTL_PRINT(PRINT_APP, "HoneybeeEvent Stopped")
    elif sCmd == "startfairy":
        g_pFairyEvent.StartEvent()
        NTL_PRINT(PRINT_APP, "Fairy Event Started")
    elif sCmd == "stopfairy":
        g_pFairyEvent.EndEvent()
        NTL_PRINT(PRINT_APP, "Fairy Event Stopped")

    return True


def Init(self) -> None:
    m_dwCurTickCount = 0
    m_dwLastTimePerformanceLogged = 0
    m_dwLastTimeLoadReported = 0
    m_dwLastTimeMemoryUseLogged = 0
    m_pChatServerSession = None
    m_pMasterServerSession = None
    m_pQueryServerSession = None
    m_pGameProcessor = None
    m_pGameMain = None
    m_pGameData = None
    m_pActionPatternSystem = None


def Destroy(self) -> None:
    SAFE_DELETE(m_pSessionFactory)

    m_pChatServerSession = None
    m_pMasterServerSession = None
    m_pQueryServerSession = None

    SAFE_DELETE(m_pGameProcessor)
    SAFE_DELETE(m_pGameMain)
    SAFE_DELETE(m_pGameData)


def DoUpdatePerformanceLog(self, dwNow) -> None:
    if dwNow - m_dwLastTimePerformanceLogged >= 10000:
        #	m_performance.UpdateLog();

        m_dwLastTimePerformanceLogged = dwNow


def DoReportLoad(self, dwNow) -> None:
    if dwNow - m_dwLastTimeLoadReported >= 10000:
        if m_dwLastTimeLoadReported:
            #	ERR_LOG(LOG_SYSTEM, "GetProcessProcessorLoad() = %u, GetSystemProcessorLoad() = %u, GetProcessMemoryUsage() = %u", m_performance.GetProcessProcessorLoad(), m_performance.GetSystemProcessorLoad(), m_performance.GetProcessMemoryUsage());
            g_pServerInfoManager.SendMasterServerAlive()

        m_dwLastTimeLoadReported = dwNow


def DoUpdateMemoryUseLog(self, dwNow) -> None:
    if dwNow - m_dwLastTimeMemoryUseLogged >= 60000:


        m_dwLastTimeMemoryUseLogged = dwNow


#-----------------------------------------------------------------------------------
#		GameServerMain
#-----------------------------------------------------------------------------------
def main(argc, argv) -> "int":
    app: "CGameServer" = None
    traceFileStream: "CNtlFileStream" = None

    ti: "SYSTEMTIME" = None
    GetLocalTime( ti )

    # CHECK INI FILE AND START PROGRAM
    rc = app.Create(argc, argv, argv[1])
    if NTL_SUCCESS != rc:
        return rc

    consolename: "CNtlString" = None
    consolename.Format("OpenDBO Game Server - Server %d Channel %d", app.GetGsServerId(), app.GetGsChannel())
    SetConsoleTitle(consolename.c_str())

    # LOG FILE
    m_LogFile = [None] * 256  # was char[256]
    sprintf(m_LogFile,"%s\\channel%u\\gamelog_%02u-%02u-%02u.txt", app.GetLogPath().c_str() ,app.GetGsChannel(), ti.wYear, ti.wMonth, ti.wDay)

    rc = traceFileStream.Create( m_LogFile )
    if NTL_SUCCESS != rc:
        return rc

    app.GetLog().AttachLogStream(traceFileStream.GetFilePtr())


    NtlSetPrintFlag( PRINT_APP | PRINT_SYSTEM )

    app.Start()
    app.WaitCommandInput()
    app.WaitForTerminate()

    return 0
