# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WayPointList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WayPointList.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_WAYPOINTLIST_H__  (preprocessor? i barely know her)
__DBOG_WAYPOINTLIST_H__ = True


from WorldPathTable import *  # noqa: F403 (it is fine)


class CWayPointList:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self, pPathData) -> "bool": ...
    def Create(self, worldTblidx, pathTblidx) -> "bool": ...

    def Destroy(self) -> None: ...

    def GetCurWayPoint(self, rLoc) -> "bool": ...

    def GetNextWayPoint(self, rLoc) -> "bool": ...

    def GetSecondNextWayPoint(self, rLoc) -> "bool": ...

    def GetWayPointRadius(self) -> "float": ...

    def IsEmpty(self) -> "bool": ...

    def InitStep(self) -> None: ...

    def GetCurStep(self) -> "BYTE":
        return m_byCurStep

    def GetMaxStep(self) -> "BYTE":
        return m_pPathData._NumPathPoint


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pPathData: "sPATH_LIST" = None

    self.m_byCurStep: "BYTE" = None


# #endif
