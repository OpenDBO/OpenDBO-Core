# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/GameServer.h` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿#pragma once

from NtlSfx import *  # noqa: F403 (it is fine)
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlServer import *  # noqa: F403 (it is fine)

from GameSessionFactory import *  # noqa: F403 (it is fine)
from NtlSharedWeather import *  # noqa: F403 (it is fine)


CChatServerSession = object  # forward declaration (python: "what is a forward declaration")
CMasterServerSession = object  # forward declaration (python: "what is a forward declaration")
CQueryServerSession = object  # forward declaration (python: "what is a forward declaration")
CGameProcessor = object  # forward declaration (python: "what is a forward declaration")
CGameMain = object  # forward declaration (python: "what is a forward declaration")
CGameData = object  # forward declaration (python: "what is a forward declaration")
CActionPatternSystem = object  # forward declaration (python: "what is a forward declaration")


class CGameServer(CNtlServerApp):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.m_dwCurTickCount: "DWORD" = None
    self.m_dwLastTimePerformanceLogged: "DWORD" = None
    self.m_dwLastTimeLoadReported: "DWORD" = None
    self.m_dwLastTimeMemoryUseLogged: "DWORD" = None

    self.m_tmCurrentTime: "time_t" = None

    # public:  (we are all consenting adults here)

    def OnInitApp(self) -> "int": ...
    def OnAppStart(self) -> "int": ...
    def OnCreate(self) -> "int": ...

    def OnConfiguration(self, lpszConfigFile) -> "int": ...
    def OnCommandInput(self, sCmd) -> "BOOL": ...

    def Run(self) -> None: ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...
    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)

    def DoUpdatePerformanceLog(self, dwNow) -> None: ...
    def DoReportLoad(self, dwNow) -> None: ...
    def DoUpdateMemoryUseLog(self, dwNow) -> None: ...

    # public:  (we are all consenting adults here)

    def GetCurTickCount(self) -> "DWORD":
        return m_dwCurTickCount
    def GetTime(self) -> "time_t":
        return m_tmCurrentTime

    def IsTestServer(self) -> "BOOL":
        return m_config.bTestServer

    def GetConfigChatServerIP(self) -> "CNtlString":
        return m_config.strChatServerIP
    def GetConfigChatServerPort(self) -> "WORD":
        return m_config.wChatServerPort
    def GetConfigCharServerIP(self) -> "CNtlString":
        return m_config.strCharServerIP
    def GetConfigCharServerPort(self) -> "WORD":
        return m_config.wCharServerPort

    def GetLogPath(self) -> "CNtlString":
        return m_config.strLogPath
    def GetTsPath(self) -> "CNtlString":
        return m_config.strTsPath

    def GetGsChannel(self) -> "SERVERCHANNELID":
        return m_config.byChannel
    def GetGsServerId(self) -> "SERVERFARMID":
        return m_config.byServerID

    def GetPlayerMaxLevel(self) -> "BYTE":
        return m_config.MaxLevel
    def GetSoloExpRate(self) -> "int":
        return m_config.SoloExpRate
    def GetPartyExpRate(self) -> "int":
        return m_config.PartyExpRate
    def GetItemDropRate(self) -> "int":
        return m_config.ItemDropRate
    def GetZeniDropRate(self) -> "int":
        return m_config.ZeniDropRate
    def GetZeniBonusRate(self) -> "int":
        return m_config.ZeniBonusRate
    def GetZeniPartyBonusRate(self) -> "int":
        return m_config.ZeniPartyBonusRate
    def GetQuestMoneyRate(self) -> "int":
        return m_config.QuestMoneyRate
    def GetQuestExpRate(self) -> "int":
        return m_config.QuestExpRate

    def IsMonsterTargetFallbackEnabled(self) -> "bool":
        return m_bMonsterTargetFallback

    def IsDojoChannel(self) -> "bool":
        return m_config.byChannel == DOJO_CHANNEL_INDEX
    self.m_strNaviBackend: "str" = None  # [Navigator] Backend=pathengine|detour|shadow (empty = pathengine)
    self.m_strNaviBackendOverride: "str" = None  # [Navigator] BackendOverride=1:detour,2:pathengine (empty = none)
    self.m_strNaviDetourDataPath: "str" = None  # [Navigator] DetourDataPath (empty = <DataPath>/../path_navi_detour)
    self.m_dwNaviSelfTest = 0  # [Navigator] SelfTest: N random queries per detour/shadow world after loading (0 = off)
    self.m_dwNaviShadowSampleRate = 100  # [Navigator] ShadowSampleRate: compare 1 of every N calls in shadow mode
    self.m_strNaviShadowLogPath: "str" = None  # [Navigator] ShadowLogPath (empty = ./logs/navi_shadow.log)


    def GetActionPatternSystem(self) -> "CActionPatternSystem":
        return m_pActionPatternSystem
    def GetGameData(self) -> "CGameData":
        return m_pGameData
    def GetGameMain(self) -> "CGameMain":
        return m_pGameMain
    def GetGameProcessor(self) -> "CGameProcessor":
        return m_pGameProcessor

    def GetLog(self) -> "CNtlLog":
        return &m_log



    # public:  (we are all consenting adults here)
    self.m_config: "sGAME_SERVERCONFIG" = None
    self.m_bMonsterTargetFallback = False  # [GAMECONFIG] MonsterTargetFallback

    # private:  (we are all consenting adults here)

    self.m_log: "CNtlLog" = None

    # private:  (we are all consenting adults here)

    self.m_pChatServerSession: "CChatServerSession" = None
    self.m_pMasterServerSession: "CMasterServerSession" = None
    self.m_pQueryServerSession: "CQueryServerSession" = None

    # private:  (we are all consenting adults here)

    self.m_serverChatConnector: "CNtlConnector" = None
    self.m_serverQueryConnector: "CNtlConnector" = None
    self.m_serverMasterConnector: "CNtlConnector" = None
    self.m_clientAcceptor: "CNtlAcceptor" = None

    # private:  (we are all consenting adults here)

    self.m_pGameProcessor: "CGameProcessor" = None
    self.m_pGameMain: "CGameMain" = None
    self.m_pGameData: "CGameData" = None
    self.m_pActionPatternSystem: "CActionPatternSystem" = None

    self.m_sharedWeather: "NtlSharedWeather.Policy" = None

    # public:  (we are all consenting adults here)

    def GetSharedWeather(self) -> "NtlSharedWeather.Policy":
        return m_sharedWeather


    def GetChatServerSession(self) -> "CChatServerSession":
        return m_pChatServerSession
    def SetChatServerSession(self, pServerSession) -> None:
        m_pChatServerSession = pServerSession

    def GetQueryServerSession(self) -> "CQueryServerSession":
        return m_pQueryServerSession
    def SetQueryServerSession(self, pServerSession) -> None:
        m_pQueryServerSession = pServerSession

    def GetMasterServerConnector(self) -> "CNtlConnector":
        return &m_serverMasterConnector

    def GetMasterServerSession(self) -> "CMasterServerSession":
        return m_pMasterServerSession
    def SetMasterServerSession(self, pServerSession) -> None:
        m_pMasterServerSession = pServerSession
