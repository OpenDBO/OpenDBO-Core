# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ObjectManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ObjectManager.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CHAR_MANAGER__  (preprocessor? i barely know her)
__SERVER_CHAR_MANAGER__ = True

from NtlSingleton import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)
import unordered_map  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI


CPlayer = object  # forward declaration (python: "what is a forward declaration")
CGameObject = object  # forward declaration (python: "what is a forward declaration")
CMonster = object  # forward declaration (python: "what is a forward declaration")
CNpc = object  # forward declaration (python: "what is a forward declaration")
CCharacterObject = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")
CSummonPet = object  # forward declaration (python: "what is a forward declaration")

class CObjectManager(CNtlSingleton<CObjectManager>):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    self.uiSerialId: "HOBJECT" = None
    self.m_vSerialVec: "list" = None  # FIFO of recycled handles: pop_front does not shift the rest

    def SpawnNpcAndMob(self) -> None: ...

    self.m_dwLpEpEventId: "DWORD" = None

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def CreateUID(self) -> "HOBJECT": ...
    def DeleteUID(self, hHandle) -> None: ...
    def CreateCharacter(self, objtype, CharID=INVALID_CHARACTERID) -> "CGameObject": ...

    def GetObjectA(self, hHandle) -> "CGameObject": ...
    def GetCharacterObject(self, hHandle) -> "CCharacterObject": ...
    def GetChar(self, hHandle) -> "CCharacter": ...
    def GetChar(self, eObjType, hHandle) -> "CCharacter": ...
    def GetPC(self, hHandle) -> "CPlayer": ...
    def GetNpc(self, hHandle) -> "CNpc": ...
    def GetMob(self, hHandle) -> "CMonster": ...
    def GetSummonPet(self, hHandle) -> "CSummonPet": ...

    #player
    def FindByAccount(self, uiAccId) -> "CPlayer": ...
    def FindByChar(self, uiCharId) -> "CPlayer": ...
    def FindByName(self, wszCharName) -> "CPlayer": ...
    def FindByName(self, wszCharName) -> "CPlayer": ...

    def DestroyCharacter(self, ch) -> None: ...

    def AcquireLpEpEventID(self) -> "DWORD":
        m_dwLpEpEventId = UnsignedSafeIncrease<DWORD>(m_dwLpEpEventId, 1)
        return m_dwLpEpEventId

    #bot respawn system
    def AddRespawn(self, pBot) -> None: ...
    def RemoveSpawn(self, hHandle) -> None: ...
    def ProcessRespawn(self) -> None: ...

    def ProcessDelayDeleteMap(self) -> None: ...

    def GetPlayerCount(self) -> "size_t":
        return m_map_pkChrByPID.size()
    def GetPlayerMap(self) -> "dict":
        return m_map_pkChrByPID

    def SendPacketToAll(self, pPacket) -> None: ...
    def DisconnectAll(self) -> "bool": ...

    def SendToAllInZone(self, zoneId, pPacket) -> None: ...

    # private:  (we are all consenting adults here)

    dict m_map_CharByUID

    dict m_map_pkChrByPID  # only players in this map

    dict m_map_DelayDelete  #DWORD = gCurTime
    dict m_map_Respawn  #DWORD = m_dwCurTickCount

    self.m_objectArray = [None] * MAX_GAME_OBJECT  # was CGameObject[MAX_GAME_OBJECT]  # used to get objects very fast without iterating a map

    # Idle mob tick slicing ([FEATURES] TickSleepSlices in GameServer.ini, see TickProcess). Indexed like m_objectArray.
    self.m_vecTickSleep: "list" = None  # 1 = the mob reported itself idle with no player around
    self.m_vecTickSkipped: "list" = None  # time not yet given to an object because its slice was skipped
    self.m_dwTickSlice: "DWORD" = None

    # public:  (we are all consenting adults here)

    def SetTickSleepSlices(self, nSlices) -> None: ...
    def IsTickSlicingEnabled(self) -> "bool": ...
    def SetTickSleeping(self, hHandle, bSleeping) -> None: ...


GetCObjectManager = lambda : CObjectManager.GetInstance()
g_pObjectManager = GetCObjectManager()


# #endif
