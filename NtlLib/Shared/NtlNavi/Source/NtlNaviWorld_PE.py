# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_PE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_PE.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWorld_PE import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviWorldProp_PE import *  # noqa: F403 (it is fine)
from NtlNaviWorldGroup_PE import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_uiWorldID( 0xffffffff )
    def m_pWorldProp(arg0) -> ",":
        def m_pWorldGroup(arg0) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetWorldID(self) -> "int":
    return m_uiWorldID

def GetWorldRgn(self) -> "CNaviAABB":
    return m_WorldRgn

def PreLoad(self, pPath) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    # World info
    #////////////////////////////////////////////////////////////////////////

    strWorldInfoFile = pPath
    AttachBackSlash( strWorldInfoFile )

    strWorldInfoFile += PE_WORLD_INFO_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strWorldInfoFile.c_str(), "rb" )
    if None == pFile:
        Destroy()

        return False

    # World ID
    fread( m_uiWorldID, len(m_uiWorldID), 1, pFile )

    # World region
    fread( m_WorldRgn, len(m_WorldRgn), 1, pFile )

    fclose( pFile )

    return True

def ImportPathData(self, pPath, byLoadFlags) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    # World info
    #////////////////////////////////////////////////////////////////////////

    strWorldInfoFile = pPath
    AttachBackSlash( strWorldInfoFile )

    strWorldInfoFile += PE_WORLD_INFO_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strWorldInfoFile.c_str(), "rb" )
    if None == pFile:
        Destroy()

        return False

    # World ID
    fread( m_uiWorldID, len(m_uiWorldID), 1, pFile )

    # World region
    fread( m_WorldRgn, len(m_WorldRgn), 1, pFile )

    fclose( pFile )

    #////////////////////////////////////////////////////////////////////////
    # World property
    #////////////////////////////////////////////////////////////////////////

    if byLoadFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_PROPERTY:
        m_pWorldProp = CNtlNaviEntityFactory.CreateEntity_WorldProp_PE()

        m_pWorldProp.SetParent( self )

        if not m_pWorldProp.ImportPathData( pPath, byLoadFlags ):
            Destroy()

            return False

    #////////////////////////////////////////////////////////////////////////
    # World group
    #////////////////////////////////////////////////////////////////////////

    if byLoadFlags & ePATH_DATA_LOAD_FLAG_LOAD_ONLY_WORLD:
        m_pWorldGroup = CNtlNaviEntityFactory.CreateEntity_WorldGroup_PE()

        m_pWorldGroup.SetParent( self )

        if not m_pWorldGroup.ImportPathData( pPath, byLoadFlags ):
            m_pWorldGroup.Destroy()

            CNtlNaviEntityFactory.DeleteEntity_PE( m_pWorldGroup )

            m_pWorldGroup = None

            return True

    return True

def IsLoadedWorldGroup(self) -> "bool":
    if None == m_pWorldGroup:
        return False

    return True

def CanSupportAgent(self, lAgentRadius) -> "bool":
    if None == m_pWorldGroup:
        return False

    return m_pWorldGroup.CanSupportAgent( lAgentRadius )

def GetAttribute(self, x, z) -> "int":
    if None == m_pWorldProp:
        return 0

    return m_pWorldProp.GetAttribute( x, z )

def GetTextAllIndex(self, x, z) -> "int":
    if None == m_pWorldProp:
        return 0xffffffff

    return m_pWorldProp.GetTextAllIndex( x, z )

def GetZoneIndex(self, x, z) -> "int":
    if None == m_pWorldProp:
        return 0xffffffff

    return m_pWorldProp.GetZoneIndex( x, z )

def GetHeight(self, fX, fZ) -> "float":
    if None == m_pWorldGroup:
        return NAVI_FLT_MAX

    return m_pWorldGroup.GetHeight( fX, fZ )

def FindNearestPos(self, lAgentRadius, vSourcePos) -> "bool":
    if None == m_pWorldGroup:
        return False

    return m_pWorldGroup.FindNearestPos( lAgentRadius, vSourcePos )

def CollisionTest(self, lAgentRadius, vSourcePos, vTargetPos) -> "eCOL_TEST_RESULT":
    if None == m_pWorldGroup:
        return eCOL_TEST_RESULT_FAILED

    return m_pWorldGroup.CollisionTest( lAgentRadius, vSourcePos, vTargetPos )

def FindPath(self, lAgentRadius, vSourcePos, vTargetPos, defNaviPosList) -> "bool":
    if None == m_pWorldGroup:
        return False

    return m_pWorldGroup.FindPath( lAgentRadius, vSourcePos, vTargetPos, defNaviPosList )

def Destroy(self) -> None:
    if m_pWorldProp:
        m_pWorldProp.Destroy()

        CNtlNaviEntityFactory.DeleteEntity_PE( m_pWorldProp )

        m_pWorldProp = None

    if m_pWorldGroup:
        m_pWorldGroup.Destroy()

        CNtlNaviEntityFactory.DeleteEntity_PE( m_pWorldGroup )

        m_pWorldGroup = None
