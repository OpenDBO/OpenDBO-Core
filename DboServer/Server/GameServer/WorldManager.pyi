# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldManager.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_MANAGER_H__  (preprocessor? i barely know her)
__WORLD_MANAGER_H__ = True


from WorldList import *  # noqa: F403 (it is fine)
from WorldIdxList import *  # noqa: F403 (it is fine)
from WorldPool import *  # noqa: F403 (it is fine)

from WorldTable import *  # noqa: F403 (it is fine)
from WorldZoneTable import *  # noqa: F403 (it is fine)


CSpawnObject = object  # forward declaration (python: "what is a forward declaration")
CWorldFactory = object  # forward declaration (python: "what is a forward declaration")
CCharacter = object  # forward declaration (python: "what is a forward declaration")


class CWorldManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pWorldFactory, pWorldTable, pWorldZoneTable) -> "int": ...
    def Destroy(self) -> None: ...

    def CreateWorld(self, worldID, pTbldat) -> "CWorld": ...
    def CreateWorld(self, pTbldat) -> "CWorld": ...

    def DestroyWorld(self, pWorld) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...

    def EnterObject(self, pSpawnObject, worldID, bIsServerStart=False) -> "int": ...
    def LeaveObject(self, pSpawnObject) -> "int": ...
    def ChangeWorld(self, pSpawnObject, destID) -> "int": ...

    def IsInBoundary(self, worldId, rLoc) -> "bool": ...

    def FindWorld(self, worldId) -> "CWorld": ...
    def GetFirst(self) -> "CWorld": ...
    def GetNext(self) -> "CWorld": ...

    def GetAvailableCount(self, tblidx) -> "int": ...

    def GetTotalWorldCount(self) -> "int": ...

    def GetZoneAndCellTotalCount(self, dwZoneCount, dwCellCount) -> None: ...

    def GetWorldFatory(self) -> "CWorldFactory":
        return m_pWorldFactory

    def GetDefaultWorldID(self) -> "WORLDID":
        return m_defaultWorldID
    def GetDefaultWorldTblidx(self) -> "TBLIDX":
        return m_defaultWorldTblidx

    def GetDefaultWorldLoc(self) -> "CNtlVector":
        return m_vDefaultWorldLoc
    def GetDefaultWorldDir(self) -> "CNtlVector":
        return m_vDefaultWorldDir

    def GetDefaultWorld(self) -> "CWorld": ...

    def GetDestLocAfterCollision(self, pCurWorld, pChar, rvShift, rvDestLoc, rvNewDir) -> "bool": ...

    def GetAdjustedHeight(self, worldId, fX, fY, fZ, nVertRange) -> "float": ...

    # protected:  (we are all consenting adults here)

    def MakeWorld(self, pTbldat) -> "CWorld": ...
    def MakeWorld(self, pTbldat, worldID) -> "CWorld": ...

    def Init(self) -> None: ...

    def CreateStaticWorld(self, pTbldat, pWorldZoneTable) -> "int": ...
    def CreateDynamicWorld(self, pTbldat, pWorldZoneTable) -> "int": ...

    def GetTextMemoryUseInfo(self, buff, nBuffSize) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_worldList: "CWorldList" = None

    self.m_worldIdxList: "CWorldIdxList" = None

    self.m_worldPool: "CWorldPool" = None

    self.m_pWorldFactory: "CWorldFactory" = None

    self.m_pDefaultWorld: "CWorld" = None

    self.m_defaultWorldID: "WORLDID" = None
    self.m_defaultWorldTblidx: "TBLIDX" = None

    self.m_vDefaultWorldLoc: "CNtlVector" = None
    self.m_vDefaultWorldDir: "CNtlVector" = None


# #endif
