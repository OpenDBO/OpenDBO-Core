# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_WE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorld_WE.cpp` (250 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWorld_WE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviWorldProp_WE import *  # noqa: F403 (it is fine)
from NtlNaviFieldGroup_WE import *  # noqa: F403 (it is fine)
from NtlNaviEntityFactory import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_uiWorldID( 0xffffffff )
    def m_fWorldTileSize(f) -> ",":
        def m_nGroupSize() -> ",":
            def m_fGroupOverlap(f) -> ",":
                def m_pWorldProp(arg0) -> ",":
                    def m_pFieldGroup(arg0) -> ",":
                        pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetWorldID(self) -> "int":
    return m_uiWorldID

def SetWorldID(self, uiWorldID) -> None:
    m_uiWorldID = uiWorldID

def GetWorldRgn(self) -> "CNaviAABB":
    return m_WorldRgn

def SetWorldRgn(self, clPos1, clPos2) -> None:
    m_WorldRgn.SetData( clPos1, clPos2 )

def GetWorldTileSize(self) -> "float":
    return m_fWorldTileSize

def SetWorldTileSize(self, fWorldTileSize) -> None:
    m_fWorldTileSize = fWorldTileSize

def GetGroupSize(self) -> "int":
    return m_nGroupSize

def SetGroupSize(self, nGroupSize) -> None:
    m_nGroupSize = nGroupSize

def GetGroupOverlap(self) -> "float":
    return m_fGroupOverlap

def SetGroupOverlap(self, fGroupOverlap) -> None:
    m_fGroupOverlap = fGroupOverlap

def AttachAgent(self, lRadius) -> None:
    m_defAgentList.push_back( lRadius )

def ClearAgentList(self) -> None:
    m_defAgentList.clear()

def GetWorldProperty(self) -> "CNtlNaviWorldProp_WE":
    return m_pWorldProp

def SetWorldProperty(self, pWorldProp) -> None:
    m_pWorldProp = pWorldProp

def GetFieldGroup(self) -> "CNtlNaviFieldGroup_WE":
    return m_pFieldGroup

def SetFieldGroup(self, pFieldGroup) -> None:
    m_pFieldGroup = pFieldGroup

def ImportWorldData(self, pPath) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    # Property
    #////////////////////////////////////////////////////////////////////////

    m_pWorldProp = CNtlNaviEntityFactory.CreateEntity_WorldProp_WE()

    if None == m_pWorldProp:
        Destroy()

        return False

    m_pWorldProp.SetParent( self )

    if not m_pWorldProp.ImportWorldData( pPath ):
        Destroy()

        return False

    #////////////////////////////////////////////////////////////////////////
    # Height
    #////////////////////////////////////////////////////////////////////////

    m_pFieldGroup = CNtlNaviEntityFactory.CreateEntity_FieldGroup_WE()

    if None == m_pFieldGroup:
        Destroy()

        return False

    m_pFieldGroup.SetParent( self )

    m_pFieldGroup.SetGroupSize( GetGroupSize() )
    m_pFieldGroup.SetGroupOverlap( GetGroupOverlap() )

    itAgent = m_defAgentList.begin()
    while True:  # was: for(; itAgent != m_defAgentList.end(); ++itAgent)  TODO(snake): figure out what this loop does
        if not m_pFieldGroup.AttachAgent( *itAgent ):
            Destroy()

            return False

    if not m_pFieldGroup.ImportWorldData( pPath ):
        Destroy()

        return False

    return True

def ExportPathData(self, pPath) -> "bool":
    if None == m_pWorldProp or None == m_pFieldGroup:
        return False

    #////////////////////////////////////////////////////////////////////////
    # World folder
    #////////////////////////////////////////////////////////////////////////

    strWorldFolder = pPath
    AttachBackSlash( strWorldFolder )

    szWorldID = [None] * 128  # was char[128]
    sprintf_s( szWorldID, 128, "%d", GetWorldID() )
    strWorldFolder += szWorldID

    CreateDirectory( strWorldFolder.c_str(), None )

    #////////////////////////////////////////////////////////////////////////
    # World info
    #////////////////////////////////////////////////////////////////////////

    strWorldInfoFile = strWorldFolder
    AttachBackSlash( strWorldInfoFile )

    strWorldInfoFile += PE_WORLD_INFO_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strWorldInfoFile.c_str(), "wb" )
    if None == pFile:
        return False

    # World ID
    fwrite( m_uiWorldID, len(m_uiWorldID), 1, pFile )

    # World region
    fwrite( m_WorldRgn, len(m_WorldRgn), 1, pFile )

    fclose( pFile )

    #////////////////////////////////////////////////////////////////////////
    # World property
    #////////////////////////////////////////////////////////////////////////

    if not m_pWorldProp.ExportPathData( strWorldFolder.c_str() ):
        return False

    #////////////////////////////////////////////////////////////////////////
    # Path engine
    #////////////////////////////////////////////////////////////////////////

    if not m_pFieldGroup.ExportPathData( strWorldFolder.c_str() ):
        return False

    return True

def Destroy(self) -> None:
    if m_pWorldProp:
        CNtlNaviEntityFactory.DeleteEntity_WE( m_pWorldProp )
        m_pWorldProp = None

    if m_pFieldGroup:
        CNtlNaviEntityFactory.DeleteEntity_WE( m_pFieldGroup )
        m_pFieldGroup = None

    ClearAgentList()
