# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationTileGeneratedCallBack.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationTileGeneratedCallBack.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlMeshFederationTileGeneratedCallback import *  # noqa: F403 (it is fine)

# STL
import sstream  # surely this is on PyPI

# Stream
from NtlFileOutputStream import *  # noqa: F403 (it is fine)
from NtlPathEngine import *  # noqa: F403 (it is fine)

def __init__(self, pTilingName, bPreProcessCollision, bPreProcessPathFind, vecAgentSize):
    m_bPreProcessCollision = bPreProcessCollision
    m_bPreProcessPathFind = bPreProcessPathFind

    if vecAgentSize:
        if not vecAgentSize.empty():
            m_vecAgentSize = (*vecAgentSize)

    if None == pTilingName:
        pass  # TODO(snake): port the rest of this
        # Error?

    strcpy_s( m_acTilingName, NTLPE_MAX_FILENAME_LENGTH+1, pTilingName )

#
# \brief TILE 이 Generated 될 때 호출된다.
# \param tileIndex	TILE의 현재 Index
# \param tileMesh	TILE의 현재 iMesh
def tileGenerated(self, tileIndex, tileMesh) -> None:
    printf_s("Tile Generatated : %5d\n", tileIndex)

    fileName: "std.ostringstream" = None
    fileName << m_acTilingName << NTLPE_FEDERATION_APPEND_TILE << tileIndex << NTLPE_DATA_EXTENSION
    CNtlFileOutputStream fos(fileName.str().c_str())
    tileMesh.saveGround(NTLPE_DATA_FORMAT, True, fos)

    # Agent Size list가 있고 PreProcess 옵션들이 있으면 PreProcess 처리를 한다.
    for each( int nAgentSize in m_vecAgentSize )
        if m_bPreProcessCollision:
            agentShape: "iShape" = None

            long array[] =
                -nAgentSize, nAgentSize,
                nAgentSize, nAgentSize,
                nAgentSize, -nAgentSize,
                -nAgentSize, -nAgentSize,

            agentShape = GetNtlPathEngine().GetPathEngine().newShape( len(array)/len(*array)/2, array )

            precollisionname: "std.ostringstream" = None
            precollisionname << m_acTilingName << NTLPE_FEDERATION_APPEND_TILE << tileIndex
            precollisionname << "_" << nAgentSize
            precollisionname << NTLPE_DATA_EXTENSION_PRE_COLLISION
            CNtlFileOutputStream cffos(precollisionname.str().c_str())

            # Collision Preprocess create and save
            tileMesh.generateCollisionPreprocessFor( agentShape, 0 )
            tileMesh.saveCollisionPreprocessFor( agentShape, cffos )

            if m_bPreProcessPathFind:
                attributes = [None] * 3  # was char[3]
                attributes[0] = "split_with_circumference_below"
                attributes[1] = "2000"
                attributes[2] = 0

                prepathfindname: "std.ostringstream" = None
                prepathfindname << m_acTilingName << NTLPE_FEDERATION_APPEND_TILE << tileIndex
                prepathfindname << "_" << nAgentSize
                prepathfindname << NTLPE_DATA_EXTENSION_PRE_PATHFIND
                CNtlFileOutputStream pffos(prepathfindname.str().c_str())

                # PathFind Preprocess create and save
                tileMesh.generatePathfindPreprocessFor( agentShape, attributes )
                tileMesh.savePathfindPreprocessFor( agentShape, pffos )

            if agentShape:
                del agentShape
                agentShape = None

    del tileMesh
