# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WorldZone.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WorldZone.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __WORLD_ZONE_H__  (preprocessor? i barely know her)
__WORLD_ZONE_H__ = True

from WorldObjectList import *  # noqa: F403 (it is fine)
from WorldZoneTable import *  # noqa: F403 (it is fine)

CWorld = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")

class CWorldZone:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pWorldZoneData, pWorldRef) -> "bool": ...
    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff, fMultiple) -> None: ...
    def CopyToInfo(self, rZoneInfo) -> "int": ...

    def GetObjectList(self) -> "CWorldObjectList":
        return &m_objectList

    def EnterObject(self, pSpawnObject) -> "int": ...
    def LeaveObject(self, pSpawnObject) -> "int": ...

    def AddObject(self, pSpawnObject) -> None: ...
    def RemoveObject(self, pSpawnObject) -> None: ...

    def Broadcast(self, pPacket, pExcept=None) -> None: ...

    def GetZoneId(self) -> "ZONEID":
        return m_pWorldZoneData.tblidx
    def ISForbiddenVehicle(self) -> "bool":
        return m_pWorldZoneData.bForbidden_Vehicle

    def HasFunc(self, wFuncFlag) -> "bool": ...

    def UpdateZoneInfo(self, bIsDark) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pWorldZoneData: "sWORLD_ZONE_TBLDAT" = None
    self.m_pWorldRef: "CWorld" = None

    self.m_objectList: "CWorldObjectList" = None

    self.m_bIsDark: "bool" = None



# #endif
