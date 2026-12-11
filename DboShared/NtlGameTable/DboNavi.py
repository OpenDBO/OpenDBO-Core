# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DboNavi.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/DboNavi.cpp` (148 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from DboNavi import *  # noqa: F403 (it is fine)

DWORD CDboNavi.CREATE_INVALID = 0x00000000
DWORD CDboNavi.CREATE_TILE_INFO = 0x00000001
DWORD CDboNavi.CREATE_FIELD_INFO = 0x00000002
DWORD CDboNavi.CREATE_PATH_ENGINE_INFO = 0x00000004

def __init__(self):
    Init()

def __del__(self):
    Destroy()

def Create(self, pCreateParam) -> "bool":
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_TOWN, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_SWIM, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_PC_BATTLE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_PC_SHOP, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_PC_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_NPC_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_ALL_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FORBID_MOB_MOVE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA, DBO_WORLD_ATTR_BASIC_DAMAGE_SMALL)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_ENABLE_SWIM)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_DAMAGE_LARGE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_LAVA_SWIM, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_DRAGONBALL_SCRAMBLE_SAFE_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FREE_PVP_ZONE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_VEHICLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_SHOP)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_PC_BATTLE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_FORBID_MOB_MOVE)
    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_FREE_PVP_ZONE, DBO_WORLD_ATTR_BASIC_DRAGONBALL_SCRAMBLE_SAFE_ZONE)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_MINI_INDOOR_TILE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR)

    RegisterTerrainAttributeGroup(DBO_WORLD_ATTR_GROUP_MINI_INDOOR_GATE, DBO_WORLD_ATTR_BASIC_MINI_INDOOR)


    if (pCreateParam.dwCreateInfoFlag & CREATE_TILE_INFO) and (pCreateParam.dwCreateInfoFlag & CREATE_FIELD_INFO):
        _ASSERT(pCreateParam.pszWeTileInfoPath)
        _ASSERT(pCreateParam.pszWeFieldInfoPath)
        _ASSERT(pCreateParam.pWorldTable)

        m_DboWeInfoGroup.Create(pCreateParam.pszWeTileInfoPath, pCreateParam.pszWeFieldInfoPath, pCreateParam.pWorldTable)
    elif pCreateParam.dwCreateInfoFlag & CREATE_TILE_INFO:
        _ASSERT(pCreateParam.pszWeTileInfoPath)
        _ASSERT(pCreateParam.pWorldTable)

        m_DboWeInfoGroup.Create(pCreateParam.pszWeTileInfoPath, None, pCreateParam.pWorldTable)
    elif pCreateParam.dwCreateInfoFlag & CREATE_FIELD_INFO:
        _ASSERT(pCreateParam.pszWeFieldInfoPath)
        _ASSERT(pCreateParam.pWorldTable)

        m_DboWeInfoGroup.Create(None, pCreateParam.pszWeFieldInfoPath, pCreateParam.pWorldTable)

    return True

def Destroy(self) -> None:
    .ZeroMemory(m_adwBasicAttributeCheckFlag, len(m_adwBasicAttributeCheckFlag))

    m_DboWeInfoGroup.Destroy()

def Init(self) -> None:
    .ZeroMemory(m_adwBasicAttributeCheckFlag, len(m_adwBasicAttributeCheckFlag))

def GetAttribute(self, uiWorldIndex, x, z) -> "DWORD":
    return m_DboWeInfoGroup.GetAttribute(uiWorldIndex, x, z)

def GetTextAllIndex(self, worldTblidx, x, z) -> "TBLIDX":
    return m_DboWeInfoGroup.GetTextAllIndex(worldTblidx, x, z)

def GetZoneIndex(self, worldTblidx, x, z) -> "ZONEID":
    return m_DboWeInfoGroup.GetZoneIndex(worldTblidx, x, z)

def IsBasicAttributeSet(self, eAttrBasic, uiWorldIndex, x, z) -> "bool":
    if eAttrBasic < DBO_WORLD_ATTR_BASIC_FIRST or eAttrBasic > DBO_WORLD_ATTR_BASIC_LAST:
        return False

    dwAttributeGroup = GetAttribute(uiWorldIndex, x, z)

    if 0 == (dwAttributeGroup & m_adwBasicAttributeCheckFlag[eAttrBasic]):
        #	printf("IsBasicAttributeSet: dwAttributeGroup %u m_adwBasicAttributeCheckFlag[eAttrBasic] %u \n", dwAttributeGroup, m_adwBasicAttributeCheckFlag[eAttrBasic]);
        return False

    return True

def CanSee(self, uiWorldIndex, curX, curY, curZ, desX, desY, desZ) -> "bool":
    return m_DboWeInfoGroup.CanSee(uiWorldIndex, curX, curY, curZ, desX, desY, desZ)

def RegisterTerrainAttributeGroup(self, eAttrGroup, eAttrBasic) -> None:
    m_adwBasicAttributeCheckFlag[eAttrBasic] |= 0x00000001 << eAttrGroup
