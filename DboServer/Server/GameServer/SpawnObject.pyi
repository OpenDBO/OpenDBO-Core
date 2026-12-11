# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SpawnObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SpawnObject.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_SPAWN_OBJECT_H__  (preprocessor? i barely know her)
__INC_DBOG_SPAWN_OBJECT_H__ = True

from GameObject import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)

from NtlWorld import *  # noqa: F403 (it is fine)

from World import *  # noqa: F403 (it is fine)
from WorldCell import *  # noqa: F403 (it is fine)
from WorldZone import *  # noqa: F403 (it is fine)
from WorldObjectLinker import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

#====================================================================
#  CSpawnObject
#  Class for everything which spawn on world
#====================================================================
class CSpawnObject(CGameObject):

    # public:  (we are all consenting adults here)
    def __init__(self, eObjType): ...
    def __del__(self): ...

    def EncodeInsertPacket(self, pPlayer) -> None: ...  #SHOW OBJECT PACKET
    def EncodeRemovePacket(self, pPlayer) -> None: ...  #HIDE OBJECT PACKET

    def Create(self) -> "bool": ...
    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def IsLocInWorldBoundary(self, rLoc, pWorld) -> "bool": ...

    # public:  (we are all consenting adults here)

    def OnEnterWorld(self, pWorld) -> None: ...
    def OnLeaveWorld(self, pWorld) -> None: ...
    def OnEnterWorldCell(self, pWorldCell) -> None: ...
    def OnLeaveWorldCell(self, pWorldCell) -> None: ...
    def OnEnterWorldZone(self, pWorldZone) -> None: ...
    def OnLeaveWorldZone(self, pWorldZone) -> None: ...
    def OnEnterWorldComplete(self) -> None: ...

    @abstractmethod
    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    def Broadcast(self, pPacket, except=None) -> None: ...  #send to others with exception
    def BroadcastToNeighbor(self, pPacket) -> None: ...  #send to others but not to myself

    def GetWorldID(self) -> "WORLDID":
        return m_worldID
    def GetWorldTblidx(self) -> "TBLIDX": ...
    def SetWorldID(self, world) -> None:
        m_worldID = world

    def GetCurWorld(self) -> "CWorld":
        return m_pCurWorld
    def GetCurWorldCell(self) -> "CWorldCell":
        return m_pCurWorldCell
    def GetCurWorldZone(self) -> "CWorldZone":
        return m_pCurWorldZone
    def GetWorldObjectLinker(self) -> "CWorldObjectLinker":
        return &m_worldLinker
    def GetWorldCellObjectLinker(self) -> "CWorldObjectLinker":
        return &m_worldCellLinker
    def GetWorldZoneObjectLinker(self) -> "CWorldObjectLinker":
        return &m_worldZoneLinker


    def GetCurLoc(self) -> "CNtlVector":
        return m_vCurLoc
    def GetCurDir(self) -> "CNtlVector":
        return m_vCurDir


    def SetCurLoc(self, loc, pDestWorld=None) -> "bool": ...
    def SetCurLoc(self, loc, pDestWorld=None) -> "bool": ...

    def SetCurDir(self, dir) -> None:
        m_vCurDir.operator=(dir)
    def SetCurDir(self, dir) -> None:
        m_vCurDir.operator=(dir)
    def SetCurDir(self, x, y, z) -> None:
        m_vCurDir.x = x
        m_vCurDir.y = y
        m_vCurDir.z = z

    def IsInRange(self, rLoc, fRange) -> "bool": ...
    def IsInRange(self, pTarget, fRange) -> "bool": ...

    def IsInRange3(self, rLoc, fRange) -> "bool": ...
    def IsInRange3(self, pTarget, fRange) -> "bool": ...

    def IsInRangeWithTolerance(self, rLoc, fRange, fTolerance) -> "bool": ...

    def IsOutRange(self, rLoc, fRange) -> "bool": ...
    def IsOutRangeWithTolerance(self, rLoc, fRange, fTolerance) -> "bool": ...

    def SetMapNameTblidx(self, idx) -> None:
        mapNameTblidx = idx
    def GetMapNameTblidx(self) -> "TBLIDX":
        return mapNameTblidx

    def GetObjectRadius(self) -> "float":
        return 0.0

    def GetDistance(self, pTarget) -> "float": ...
    def GetDistance(self, rLoc) -> "float": ...
    def GetDistance3(self, rLoc) -> "float": ...

    def IsFrontSide(self, pTarget) -> "bool": ...
    def IsInDegreeAngle(self, pTarget, nDegree) -> "bool": ...
    def IsInRangeFront(self, pTarget, fRange) -> "bool": ...
    def IsInRangeBack(self, pTarget, fRange) -> "bool": ...

    def GetPcInRange(self, fRange, rVec) -> None: ...


    # protected:  (we are all consenting adults here)

    self.m_worldID: "WORLDID" = None  # Worlds instance handle

    self.m_vCurLoc: "CNtlVector" = None
    self.m_vCurDir: "CNtlVector" = None
    self.m_bIsLocValidityChecked: "bool" = None

    # private:  (we are all consenting adults here)
    self.mapNameTblidx: "TBLIDX" = None

    # protected:  (we are all consenting adults here)
    self.m_pCurWorld: "CWorld" = None
    self.m_pCurWorldCell: "CWorldCell" = None
    self.m_pCurWorldZone: "CWorldZone" = None
    self.m_worldLinker: "CWorldObjectLinker" = None
    self.m_worldCellLinker: "CWorldObjectLinker" = None
    self.m_worldZoneLinker: "CWorldObjectLinker" = None

    self.m_dwWorldUpadateTick: "DWORD" = None


# #endif
