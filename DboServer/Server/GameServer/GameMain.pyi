# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/GameMain.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/GameMain.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_GAME_MAIN_H__  (preprocessor? i barely know her)
__DBOG_GAME_MAIN_H__ = True

from ObjectManager import *  # noqa: F403 (it is fine)
from WorldManager import *  # noqa: F403 (it is fine)
from WorldFactory import *  # noqa: F403 (it is fine)

from ItemManager import *  # noqa: F403 (it is fine)
from ShenronManager import *  # noqa: F403 (it is fine)



CGameData = object  # forward declaration (python: "what is a forward declaration")
CServerNaviLog = object  # forward declaration (python: "what is a forward declaration")

class CGameMain:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pGameData) -> "bool": ...

    def Destroy(self) -> None: ...

    def PrepareWorldAndObject(self) -> "bool": ...

    def TickProcess(self, dwTickDiff, fMultiple, rWorld, rObject, rSpawn) -> None: ...

    def GetWorldManager(self) -> "CWorldManager":
        return &m_worldManager

    def GetWorldFactory(self) -> "CWorldFactory":
        return &m_worldFactory

    def GetObjectManager(self) -> "CObjectManager":
        return &m_objectManager

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def PrepareNavi(self, pGameData) -> "bool": ...

    def DestroyNavi(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_bIsActive: "bool" = None

    self.m_pNaviLog: "CServerNaviLog" = None

    self.m_worldFactory: "CWorldFactory" = None

    self.m_worldManager: "CWorldManager" = None

    self.m_objectManager: "CObjectManager" = None

    #CSpawnLocationCache * m_pSpawnLocaitonCache;


# #endif
