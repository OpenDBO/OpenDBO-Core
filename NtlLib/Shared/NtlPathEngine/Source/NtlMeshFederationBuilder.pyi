# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationBuilder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlMeshFederationBuilder.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlMeshFederationBuilder.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 11
# Abstract		: Pathengine iMeshFederation Builder
#
# Desc:
#

# #ifndef _NTL_MESH_FEDERATION_BUILDER_H_  (preprocessor? i barely know her)
_NTL_MESH_FEDERATION_BUILDER_H_ = True

import vector  # surely this is on PyPI

CNtlSimpleDOM = object  # forward declaration (python: "what is a forward declaration")

class CNtlMeshFederationBuilder:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Federation by WorldMesh
    def BuildFederation_FromWorldMesh(self, pWorldMeshName, tileSize, overlap) -> None: ...

    # Federation by WorldMesh with option
    def BuildFederation_FromWorldMesh(self, pWorldMeshName, tileSize, overlap, bPreProcessCollision, bPreProcessPathFind, vecAgentSize) -> None: ...

    # Federation by Tiling
    def BuildFederation_TileByTile(self, placementFilename, tileSize, overlap) -> None: ...

    # Placed Content Chunk
    def LoadContentChunkPlacement(self, placementScript, loadedChunks, placedInstances, setUniqueSectionIDs) -> None: ...

    # Loading Chunk
    def LoadChunk(self, name) -> "iContentChunk": ...

    # Build placed Tile by index
    def BuildTile(self, tileName, federation, tileIndex, placedInstances) -> None: ...

# #endif
