# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlSeamlessMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlSeamlessMesh.cpp` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlSeamlessMesh import *  # noqa: F403 (it is fine)

import sstream  # surely this is on PyPI

from NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# CNtlSeamlessMesh class
#////////////////////////////////////////////////////////////////////////

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_bIsLoad( false )
    __super.SetWorldIndex( NTLPE_INVALID_WORLDINDEX )
    __super.SetFieldIndex( NTLPE_INVALID_FIELDINDEX )
    __super.SetTileIndex( NTLPE_INVALID_TILEINDEX )
    __super.SetMesh( None )
    __super.SetCollisionContext( None )

def __init__(self, nWorldIndex, nFieldIndex, nTileIndex, rangeWorld, rangeLocal, nCenterAtWorldX, nCenterAtWorldY, pMesh=None*/, pContext=None*/):
    super().__init__()  # was a C++ initializer list: CNtlMesh( nWorldIndex, nFieldIndex, nTileIndex, rangeWorld, rangeLocal ,nCenterAtWorldX,nCenterAtWorldY,pMesh, pContext )
    def m_bIsLoad(false) -> ",":
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def IsLoad(self) -> "bool":
    return m_bIsLoad

def BuildMeshFromIndexs(self) -> "bool":
    acTileName = [None] * NTLPE_MAX_FILENAME_LENGTH+1  # was char[NTLPE_MAX_FILENAME_LENGTH+1]
    sprintf_s( acTileName, NTLPE_MAX_FILENAME_LENGTH+1, "%d/%d_f%d", m_nWorldIdx, m_nFieldIdx, m_nTileIdx )

    # (WorldIndex)/(FieldIdx)_f(TileIndex).mf
    filename: "std.ostringstream" = None
    filename << acTileName
    filename << NTLPE_DATA_EXTENSION

    buffer: "char" = None
    size: "long" = None

    # Load Tile
    buffer = NTLPE_LoadBinary_AllocatedBuffer( filename.str().c_str(), size )
    if not buffer:
        return False

    mesh = GetNtlPathEngine().GetPathEngine().loadMeshFromBuffer( NTLPE_DATA_FORMAT, buffer, size, 0 )
    NTLPE_FreeBuffer( buffer )

    m_pMesh = mesh

    # Load Preprocess Infos
    for each ( std.pair < int, iShape* > pair in m_mapAgentShape )
        # Load collision preprocess data
        # (WorldIndex)/(FieldIdx)_f(TileIndex)_(agentSize).cf
        cfname: "std.ostringstream" = None
        cfname << acTileName
        cfname << "_" << pair.first
        cfname << NTLPE_DATA_EXTENSION_PRE_COLLISION

        cfBuffer: "char" = None
        cfSize: "long" = None
        cfBuffer = NTLPE_LoadBinary_AllocatedBuffer( cfname.str().c_str(), cfSize )

        if not cfBuffer:
            CNtlPathEngineLog.GetInstance().Log( "failed to load collision preprocess infomantion by %s", cfname.str().c_str() )
        else:
            mesh.loadCollisionPreprocessFor( pair.second, cfBuffer, cfSize )

        NTLPE_FreeBuffer( cfBuffer )

        # Load pathfind preprocess data
        # (WorldIndex)/(FieldIdx)_f(TileIndex)_(agentSize).pf
        pfname: "std.ostringstream" = None
        pfname << acTileName
        pfname << "_" << pair.first
        pfname << NTLPE_DATA_EXTENSION_PRE_PATHFIND

        pfBuffer: "char" = None
        pfSize: "long" = None
        pfBuffer = NTLPE_LoadBinary_AllocatedBuffer( pfname.str().c_str(), pfSize )

        if not pfBuffer:
            CNtlPathEngineLog.GetInstance().Log( "failed to load pathfind preprocess infomantion by %s", pfname.str().c_str() )
        else:
            mesh.loadPathfindPreprocessFor( pair.second, pfBuffer, pfSize )

        NTLPE_FreeBuffer( pfBuffer )

    # Create collision context
    pCollisionContext = mesh.newContext()
    m_pCollisionContext = pCollisionContext

    m_bIsLoad = True

    return True

def SetLoadRange(self, nRange) -> None:
    m_nLoadRange = nRange

def GetLoadRange(self) -> "int":
    return m_nLoadRange

#
# \brief Super의 클래스와는 다르게 무조건 경계 영역을 검사하여 리턴한다.
def IsRangeOverlapped(self, range) -> "bool":
    return NTLPE_RangesOverlap( m_rangeRepresentWorld, range )
