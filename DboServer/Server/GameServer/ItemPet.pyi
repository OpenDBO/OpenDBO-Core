# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ItemPet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ItemPet.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CITEMPET__  (preprocessor? i barely know her)
__CITEMPET__ = True

from MascotGradeTable import *  # noqa: F403 (it is fine)
from MascotStatusTable import *  # noqa: F403 (it is fine)
from EventableObject import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CItemPet(EventableObject):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)

    def Initialize(self) -> None: ...
    def Destroy(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.pet_tbldat: "sMASCOT_STATUS_TBLDAT" = None
    self.mascotGradeTbldat: "sMASCOT_GRADE_TBLDAT" = None

    self.m_pOwner: "CPlayer" = None

    self.m_mascotData: "sMASCOT_DATA_EX" = None

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def Summon(self) -> None: ...
    def UnSummon(self) -> None: ...

    def SetSkillCooldown(self, bySkillindex, dwTime) -> None: ...
    def ResetSkillCooldown(self, bySkillindex) -> None: ...
    def IsSkillOnCooldown(self, bySkillindex) -> "bool": ...

    def OnEvent_VpRegen(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetTbldat(self) -> "sMASCOT_STATUS_TBLDAT":
        return pet_tbldat
    def GetGradeTbldat(self) -> "sMASCOT_GRADE_TBLDAT":
        return mascotGradeTbldat

    def GetTblidx(self) -> "TBLIDX":
        return pet_tbldat.tblidx

    def SetPetData(self, pettable, owner, mascotData) -> None: ...
    def GetOwner(self) -> "CPlayer":
        return m_pOwner
    def GetSourceType(self) -> "BYTE":
        return m_bySourceType
    def GetNpcTblidx(self) -> "TBLIDX":
        return m_npcTblidx

    def UpdateExp(self, dwPlusExp) -> None: ...

    def GetMascotData(self) -> "sMASCOT_DATA_EX":
        return &m_mascotData

    def LearnRandomSkill(self, bySlot) -> None: ...
    def UpdateSkill(self, bySlot, byItemPlace, byItemPos) -> None: ...
    def UpgradeSkill(self, bySlot, byItemPlace, byItemPos) -> None: ...
    def GetDashEpReduceSkill(self) -> "TBLIDX": ...

    def GetExp(self) -> "DWORD":
        return m_mascotData.dwCurExp
    def GetNeedExp(self) -> "DWORD":
        return mascotGradeTbldat.dwNeedExp
    def CanLevelUp(self) -> "bool":
        return pet_tbldat.nextMascotTblidx != INVALID_TBLIDX

    def LevelUp(self) -> None: ...

    def SetCurVP(self, dwVP) -> None:
        m_mascotData.dwCurVP = dwVP
    def GetCurVP(self) -> "DWORD":
        return m_mascotData.dwCurVP
    def GetMaxVP(self) -> "DWORD":
        return m_mascotData.dwMaxVP
    def IsVpFull(self) -> "bool":
        return m_mascotData.dwCurVP == m_mascotData.dwMaxVP
    def UpdateVP(self, dwVP) -> "WORD": ...

    def ConsiderVPLow(self, fLowVPFactor) -> "bool": ...

    def SetCanLoot(self, bFlag) -> None:
        m_bCanLoot = bFlag
    def CanLoot(self) -> "bool":
        return m_bCanLoot

    def SetCanRemoteSell(self, bFlag) -> None:
        m_bCanRemoteSell = bFlag
    def CanRemoteSell(self) -> "bool":
        return m_bCanRemoteSell

    # private:  (we are all consenting adults here)

    self.m_bySourceType: "BYTE" = None
    self.m_npcTblidx: "TBLIDX" = None

    self.m_dwSkillCooldown = [None] * DBO_MASCOT_MAX_SKILL_COUNT  # was DWORD[DBO_MASCOT_MAX_SKILL_COUNT]

    self.m_bCanLoot: "bool" = None
    self.m_bCanRemoteSell: "bool" = None



# #endif
