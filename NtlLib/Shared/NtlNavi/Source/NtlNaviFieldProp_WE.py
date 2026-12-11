# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldProp_WE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldProp_WE.cpp` (166 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviFieldProp_WE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pParent( NULL )
    def m_uiFieldID(xffffffff) -> ",":
        def m_uiFieldProp() -> ",":
            def m_fTileSize(f) -> ",":
                def m_uiTileCnt() -> ",":
                    def m_pTilePropChunk(arg0) -> ",":
                        pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetParent(self) -> "CNtlNaviWorldProp_WE":
    return m_pParent

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def GetFieldID(self) -> "int":
    return m_uiFieldID

def SetFieldID(self, uiFieldID) -> None:
    m_uiFieldID = uiFieldID

def GetFieldProperty(self) -> "int":
    return m_uiFieldProp

def SetFieldProperty(self, uiFieldProp) -> None:
    m_uiFieldProp = uiFieldProp

def GetTileSize(self) -> "float":
    return m_fTileSize

def SetTileSize(self, fTileSize) -> None:
    m_fTileSize = fTileSize

def GetTileCount(self) -> "int":
    return m_uiTileCnt

def SetTileCount(self, uiTileCnt) -> None:
    m_uiTileCnt = uiTileCnt

def GetTilePropChunk(self) -> "int":
    return m_pTilePropChunk

def SetTilePropChunk_PointerForward(self, pTilePropChunk) -> None:
    if m_pTilePropChunk:
        del m_pTilePropChunk
        m_pTilePropChunk = None

    m_pTilePropChunk = pTilePropChunk

def ImportWorldData(self, pPath) -> "bool":
    pFile: "FILE" = None

    fopen_s( pFile, pPath, "rb" )

    if None == pFile:
        return False

    # 1. Field ID ( unsigned int )
    fread( m_uiFieldID, len( m_uiFieldID ), 1, pFile )

    # 2. Field property data ( unsigned int )
    fread( m_uiFieldProp, len( m_uiFieldProp ), 1, pFile )

    # 3. Path tile size ( unsigned int )
    uiTileSize: "int" = None
    fread( uiTileSize, len( uiTileSize ), 1, pFile )
    m_fTileSize = uiTileSize

    # 4. Total count of path tile in a field ( unsigned int )
    fread( m_uiTileCnt, len( m_uiTileCnt ), 1, pFile )

    # 5. Tile property data chunk ( unsigned int * (3.) )
    #    - unsigned int ( upper 2 byte : 일반 맵 속성, lower 2 byte : 특수 맵 속성 )
    pTilePropChunk = unsigned int[m_uiTileCnt]
    fread( pTilePropChunk, len(unsigned int) * m_uiTileCnt, 1, pFile )

    SetTilePropChunk_PointerForward( pTilePropChunk )

    fclose( pFile )

    return True

def ExportPathData(self, pPath) -> "bool":
    strPropertyFile = pPath
    AttachBackSlash( strPropertyFile )

    strPropertyFile += PE_WORLD_PROPERTY_FOLDER
    AttachBackSlash( strPropertyFile )

    strPropertyFile += PE_WORLD_PROPERTY_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strPropertyFile.c_str(), "ab" )

    if None == pFile:
        return False

    # Field ID
    fwrite( m_uiFieldID, len(m_uiFieldID), 1, pFile )

    # Field property
    fwrite( m_uiFieldProp, len(m_uiFieldProp), 1, pFile )

    # Tile size
    fwrite( m_fTileSize, len(m_fTileSize), 1, pFile )

    # Tile count
    fwrite( m_uiTileCnt, len(m_uiTileCnt), 1, pFile )

    # Tile property chunk
    fwrite( m_pTilePropChunk, len(unsigned int) * m_uiTileCnt, 1, pFile )

    fclose( pFile )

    return True

def Destroy(self) -> None:
    SetTilePropChunk_PointerForward( None )
