# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldCell.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldCell.h` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_CELL_H__  (preprocessor? i barely know her)
__WORLD_CELL_H__ = True

from WorldObjectList import *  # noqa: F403 (it is fine)

CWorld = object  # forward declaration (python: "what is a forward declaration")
CWorldZone = object  # forward declaration (python: "what is a forward declaration")
CSpawnObject = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CWorldCell:

    # public:  (we are all consenting adults here)

    class CELLDIR(IntEnum):
        SELF = 0x0
        L_TOP = auto()
        TOP = auto()
        R_TOP = auto()
        RIGHT = auto()
        R_BOTTOM = auto()
        BOTTOM = auto()
        L_BOTTOM = auto()
        LEFT = auto()

        MAX_CELLDIR = auto()
        FIRST = SELF
        LAST = MAX_CELLDIR - 1
        NONE = MAX_CELLDIR

    class QUADPAGE(IntEnum):
        QUADPAGE_FIRST = 0x0
        QUADPAGE_SECOND = auto()
        QUADPAGE_THIRD = auto()
        QUADPAGE_FOURTH = auto()

        QUADPAGE_COUNT = auto()
        QUADPAGE_LAST = QUADPAGE_COUNT - 1

    class QUADDIR(IntEnum):
        QUADDIR_SELF = 0x0
        QUADDIR_HOTIZONTAL = auto()
        QUADDIR_DIAGONAL = auto()
        QUADDIR_VERTICAL = auto()

        QUADDIR_COUNT = auto()
        QUADDIR_FIRST = QUADDIR_SELF
        QUADDIR_LAST = QUADDIR_COUNT - 1

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def Create(self, pWorld, cellID, rStart, rEnd) -> "int": ...
    def Destroy(self) -> None: ...

    def GetCellId(self) -> "CELLID": ...
    def GetSibling(self, dir) -> "CWorldCell": ...
    def GetQuadSibling(self, page, dir) -> "CWorldCell": ...
    def GetSiblingID(self, dir) -> "CELLID": ...
    def IsValidCellID(self, cellID) -> "bool": ...

    def GetObjectList(self) -> "CWorldObjectList": ...

    def GetWorldZone(self) -> "CWorldZone": ...

    def GetStartLoc(self) -> "CNtlVector": ...
    def GetEndLoc(self) -> "CNtlVector": ...

    def GetNearbyPlayerCount(self) -> "DWORD": ...

    def Broadcast(self, rPacketList) -> None: ...
    def Broadcast(self, pPacket, pExcept=None, bQuad=False) -> None: ...

    def EnterObject(self, pSpawnObject, bIsServerStart=False) -> "int": ...
    def LeaveObject(self, pSpawnObject) -> "int": ...

    def AddObject(self, pSpawnObject) -> None: ...
    def RemoveObject(self, pSpawnObject) -> None: ...
    def MoveObject(self, pSpawnObject) -> "bool": ...

    def GetCellDir(self, rLoc) -> "CELLDIR": ...
    def GetCellQuadPage(self, rLoc) -> "QUADPAGE": ...

    def IsInsideObject(self, pSpawnObject) -> "bool": ...
    def IsInBoundary(self, rhs) -> "bool": ...
    def IsAdjoining(self, rhs) -> "bool": ...
    def UpdateNearbyPlayerCount_Enter(self) -> None: ...
    def UpdateNearbyPlayerCount_Leave(self) -> None: ...
    def NotifyEnterObject(self, pObject) -> None: ...
    def NotifyLeaveObject(self, pObject) -> None: ...
    def MoveCell(self, pSpawnObject, dir) -> "bool": ...
    def MoveZone(self, pSpawnObject) -> "bool": ...


    # protected:  (we are all consenting adults here)

    def OnObjectAdded(self, pSpawnObject) -> None: ...
    def OnObjectRemoved(self, pSpawnObject) -> None: ...

    def MoveObject_SELF(self, pSpawnObject, bIsServerStart=False) -> "bool": ...
    def MoveObject_LTOP(self, pSpawnObject) -> "bool": ...
    def MoveObject_TOP(self, pSpawnObject) -> "bool": ...
    def MoveObject_RTOP(self, pSpawnObject) -> "bool": ...
    def MoveObject_RIGHT(self, pSpawnObject) -> "bool": ...
    def MoveObject_RBOTTOM(self, pSpawnObject) -> "bool": ...
    def MoveObject_BOTTOM(self, pSpawnObject) -> "bool": ...
    def MoveObject_LBOTTOM(self, pSpawnObject) -> "bool": ...
    def MoveObject_LEFT(self, pSpawnObject) -> "bool": ...
    def MoveObject_NONE(self, pSpawnObject, bEnter) -> "bool": ...

    def SendPacket(self, pPacket, pExcept=None) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_cellID: "CELLID" = None

    self.m_vStart: "CNtlVector" = None
    self.m_vEnd: "CNtlVector" = None

    self.m_pParent: "CWorld" = None

    self.m_sibling = [None] * MAX_CELLDIR  # was CWorldCell[MAX_CELLDIR]

    self.m_objectList: "CWorldObjectList" = None

    self.m_pWorldZoneRef: "CWorldZone" = None

    self.m_dwNearbyPlayerCount: "DWORD" = None



# #endif
