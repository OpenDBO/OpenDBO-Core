# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMesh.cpp` (289 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlMesh import *  # noqa: F403 (it is fine)

# Define
from NtlPathEngineDef import *  # noqa: F403 (it is fine)

# PathEngine
from NtlPathEngine import *  # noqa: F403 (it is fine)

from NtlFileOutputStream import *  # noqa: F403 (it is fine)

# Helper
from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

import sstream  # surely this is on PyPI

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_nWorldIdx(NTLPE_INVALID_WORLDINDEX)
    def m_nFieldIdx(arg0) -> ",":
        def m_nTileIdx(arg0) -> ",":
            def m_pMesh(arg0) -> ",":
                def m_pCollisionContext(arg0) -> ",":
                    memset( m_rangeRepresentWorld, 0, len( cHorizontalRange ) )
                    memset( m_rangeRepresentLocal, 0, len( cHorizontalRange ) )

def __init__(self, nWorldIndex, nFieldIndex, nTileIndex, rangeWorld, rangeLocal, nCenterAtWorldX, nCenterAtWorldY, pMesh=None */, pCollisionContext=None */):
    m_nWorldIdx = nWorldIndex
    m_nFieldIdx = nFieldIndex
    m_nTileIdx = nTileIndex
    m_rangeRepresentWorld = rangeWorld
    m_rangeRepresentLocal = rangeLocal
    m_nCenterAtWorldX = nCenterAtWorldX
    m_nCenterAtWorldY = nCenterAtWorldY
    m_pMesh = pMesh
    m_pCollisionContext = pCollisionContext

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    if m_pCollisionContext:
        del m_pCollisionContext
        m_pCollisionContext = None

    if m_pMesh:
        del m_pMesh
        m_pMesh = None

    for each( std.pair< int, iShape* > pair in m_mapAgentShape )
        if pair.second:
            del pair.second
            pair.second = None
    m_mapAgentShape.clear()

def SetWorldIndex(self, nWorldIndex) -> None:
    m_nWorldIdx = nWorldIndex

def SetFieldIndex(self, nFieldIndex) -> None:
    m_nFieldIdx = nFieldIndex

def SetTileIndex(self, nTileIndex) -> None:
    m_nTileIdx = nTileIndex

def SetMesh(self, pMesh) -> None:
    m_pMesh = pMesh

def SetCollisionContext(self, pCollisionContext) -> None:
    m_pCollisionContext = pCollisionContext

def SetRangeAtWorld(self, range) -> None:
    m_rangeRepresentWorld = range

def AddAgent(self, nRadiusSize) -> None:
    it = m_mapAgentShape.find( nRadiusSize )
    if it == m_mapAgentShape.end():
        agent: "iShape" = None
            long array[] =
                -nRadiusSize, nRadiusSize,
                nRadiusSize, nRadiusSize,
                nRadiusSize, -nRadiusSize,
                -nRadiusSize, -nRadiusSize,

            agent = GetNtlPathEngine().GetPathEngine().newShape( len(array)/len(*array)/2, array )

        m_mapAgentShape.insert( std.make_pair( nRadiusSize, agent ) )

def GetWorldIndex(self) -> "int":
    return m_nWorldIdx

def GetFieldIndex(self) -> "int":
    return m_nFieldIdx

def GetTileIndex(self) -> "int":
    return m_nTileIdx

def GetMesh(self) -> "iMesh":
    return m_pMesh

def GetCollisionContext(self) -> "iCollisionContext":
    return m_pCollisionContext


def GetRangeAtWorld(self) -> "cHorizontalRange":
    return m_rangeRepresentWorld

def IsRangeOverlapped(self, range) -> "bool":
    if not m_pMesh:
        return False

    return NTLPE_RangesOverlap( m_rangeRepresentWorld, range )

def PlaceAgent(self, shape, position) -> "iAgent":
    if not m_pMesh:
        return None

    # PathFind를 Preprocess 해놓았는가?
    if not m_pMesh.shapeCanPathfind( shape ):
        return None

    if not m_pMesh.positionIsValid( position ):
        return None

    return m_pMesh.placeAgent( shape, position )

def FindClosestUnobstructedPosition(self, shape, context, position, maximumDistance) -> "cPosition":
    target: "cPosition" = None
    if not m_pMesh:
        target.cell = -1
        return target

    return m_pMesh.findClosestUnobstructedPosition( shape, context, position, maximumDistance )

def LoadMesh(self, fileName) -> "bool":
    # 이미 존재하는 mesh가 있다.
    if m_pMesh:
        m_pMesh.destroy()
        m_pMesh = None

    buffer: "char" = None
    size: "long" = None
    buffer = NTLPE_LoadBinary_AllocatedBuffer( fileName, size )
    if not buffer:
        return False

    m_pMesh = GetNtlPathEngine().GetPathEngine().loadMeshFromBuffer( NTLPE_DATA_FORMAT, buffer, size, 0 )
    NTLPE_FreeBuffer( buffer )

    return True

def BuildPreProcessFor(self, filename, nAgentSize) -> None:
    if not m_pMesh:
        return

    agent: "iShape" = None
        long array[] =
            -nAgentSize, nAgentSize,
            nAgentSize, nAgentSize,
            nAgentSize, -nAgentSize,
            -nAgentSize, -nAgentSize,

        agent = GetNtlPathEngine().GetPathEngine().newShape( len(array)/len(*array)/2, array )

    precollisionname: "std.ostringstream" = None
    precollisionname << filename
    precollisionname << NTLPE_DATA_EXTENSION_PRE_COLLISION
    CNtlFileOutputStream cffos(precollisionname.str().c_str())

    # Collision Preprocess create and save
    m_pMesh.generateCollisionPreprocessFor( agent, 0 )
    m_pMesh.saveCollisionPreprocessFor( agent, cffos )

    attributes = [None] * 3  # was char[3]
    attributes[0] = "split_with_circumference_below"
    attributes[1] = "2000"
    attributes[2] = 0

    prepathfindname: "std.ostringstream" = None
    prepathfindname << filename
    prepathfindname << NTLPE_DATA_EXTENSION_PRE_PATHFIND
    CNtlFileOutputStream pffos(prepathfindname.str().c_str())

    # PathFind Preprocess create and save
    m_pMesh.generatePathfindPreprocessFor( agent, attributes )
    m_pMesh.savePathfindPreprocessFor( agent, pffos )


    if agent:
        agent.destroy()
        agent = None

def FindShortestPath(self, nShapeRadius, start, goal) -> "iPath":
    if m_pMesh:
        # Find shape for nShapeRadius
        it = m_mapAgentShape.find( nShapeRadius )
        if it == m_mapAgentShape.end():
            return None

        pShape = (*it).second

        return m_pMesh.findShortestPath( pShape, m_pCollisionContext, start, goal )

    return None

def GetTileCenterAtWorldX(self) -> "int":
    return m_nCenterAtWorldX

def GetTileCenterAtWorldY(self) -> "int":
    return m_nCenterAtWorldY
