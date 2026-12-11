# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SummonPet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SummonPet.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CSUMMONPET__  (preprocessor? i barely know her)
__CSUMMONPET__ = True

from Npc import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CSummonPet(CNpc):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    self.FOLLOW_BEGIN_DISTANCE_IN_METERS = 4
    self.FOLLOW_END_DISTANCE_IN_METERS = 2
    self.TELEPORT_BEGIN_DISTANCE_IN_METERS = 55

    # protected:  (we are all consenting adults here)

    def CopyToObjectInfo(self, pObjectInfo, playerCharID) -> None: ...

    # private:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CreateDataAndSpawn(self, hOwner, sourceTblidx, npcTbldat, worldId, rCurLoc, rCurDir) -> "bool": ...

    def Despawn(self, bSendPacket=False) -> None: ...

    def CopySummonPetProfile(self, pProfile) -> None: ...

    def Spawn(self, pOwner) -> None: ...

    def LeaveGame(self) -> None: ...

    def ConsiderAttackTarget(self, dwTickTime) -> "HOBJECT": ...

    def AttackProgress(self, dwTickDiff, fMultiple) -> "bool": ...

    # public:  (we are all consenting adults here)

    def GetOwner(self) -> "CPlayer": ...
    def GetOwnerID(self) -> "HOBJECT":
        return m_hOwner
    def GetLevel(self) -> "BYTE": ...

    def GetAttackTarget(self) -> "HOBJECT":
        return m_hAttackTarget
    def SetAttackTarget(self, hAttackTarget) -> None:
        m_hAttackTarget = hAttackTarget

    def GetToggleAttack(self) -> "bool":
        return m_bToggleAttack
    def SetToggleAttack(self, bFlag) -> None:
        m_bToggleAttack = bFlag



    # private:  (we are all consenting adults here)

    self.m_hOwner: "HOBJECT" = None

    self.m_sourceTblidx: "TBLIDX" = None

    self.m_hAttackTarget: "HOBJECT" = None

    self.m_bToggleAttack: "bool" = None




# #endif
