# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/LobbyManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/LobbyManager.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: LobbyManager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 8. 6
# Abstract		:
# Update		:
#
# Desc			: 실제 본 게임전까지의 로비를 관리한다

# pragma once: Python only imports a module once, so this is now a feature

# share
from NtlCharacter import *  # noqa: F403 (it is fine)

# client
from Lobby import *  # noqa: F403 (it is fine)


sDBO_GAME_SERVER_FARM_INFO = object  # forward declaration (python: "what is a forward declaration")

MAP_LOBBY = dict
ITER_LOBBY = dict.iterator


class CLobbyManager:
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CLobbyManager": ...
    def CreateInstance(self) -> "RwBool": ...
    def DestoryInstance(self) -> "VOID": ...

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> "VOID": ...

    def ClearLobby(self) -> "VOID": ...
    def CleanUp_Deleted_Character(self) -> "VOID": ...


    def SetWaitServerInfo(self, bWait) -> "VOID": ...
    def SetWaitChannelInfo(self, bWait) -> "VOID": ...
    def SetSelectedServerHandle(self, hServer) -> "VOID": ...
    def SetServerInfo(self, pServerInfo) -> "VOID": ...
    def SetReservedRename(self, pwcName) -> "VOID": ...


    def GetLobbyBegin(self) -> "ITER_LOBBY": ...
    def GetLobbyEnd(self) -> "ITER_LOBBY": ...

    def GetSelectedServerHandle(self) -> "SERVER_HANDLE": ...
    def GetLobby(self, hServer) -> "CLobby": ...
    def GetLobbyCount(self) -> "RwUInt32": ...
    def GetReservedRename(self) -> "WCHAR": ...


    def IsWaitingServerListInfo(self) -> "RwBool": ...
    def IsWaitingChannelInfo(self) -> "RwBool": ...
    def IsFistAcceptServer(self) -> "RwBool": ...  #< t: 유저가 접속했던 서버가 없다


    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CLobbyManager" = None

    self.m_hSelectedServer: "SERVER_HANDLE" = None
    self.m_bWaitServerListInfo: "RwBool" = None
    self.m_bWaitChannelInfo: "RwBool" = None

    self.m_wstrReservedRename: "str" = None

    self.m_mapLobby: "MAP_LOBBY" = None

def GetLobbyManager() -> "CLobbyManager":
    return CLobbyManager.GetInstance()

def SetWaitServerInfo(self, bWait) -> "VOID":
    m_bWaitServerListInfo = bWait

def SetWaitChannelInfo(self, bWait) -> "VOID":
    m_bWaitChannelInfo = bWait

def SetSelectedServerHandle(self, hServer) -> "VOID":
    m_hSelectedServer = hServer

def SetReservedRename(self, pwcName) -> "VOID":
    if not pwcName:
        return

    m_wstrReservedRename = pwcName

def GetLobbyBegin(self) -> "ITER_LOBBY":
    return m_mapLobby.begin()

def GetLobbyEnd(self) -> "ITER_LOBBY":
    return m_mapLobby.end()

def GetSelectedServerHandle(self) -> "SERVER_HANDLE":
    return m_hSelectedServer

def GetLobbyCount(self) -> "RwUInt32":
    return m_mapLobby.size()

def GetReservedRename(self) -> "WCHAR":
    return m_wstrReservedRename.c_str()

def IsWaitingServerListInfo(self) -> "RwBool":
    return m_bWaitServerListInfo

def IsWaitingChannelInfo(self) -> "RwBool":
    return m_bWaitChannelInfo
