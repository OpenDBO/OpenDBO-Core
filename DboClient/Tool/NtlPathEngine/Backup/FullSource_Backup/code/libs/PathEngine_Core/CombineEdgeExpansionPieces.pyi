# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineEdgeExpansionPieces.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineEdgeExpansionPieces.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COMBINE_EDGE_EXPANSION_PIECES_INCLUDED  (preprocessor? i barely know her)
COMBINE_EDGE_EXPANSION_PIECES_INCLUDED = True

from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cCircuitElement = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")

# the input vector will be clearer and no reference to these pieces should be retained externally
void
def CombineEdgeExpansionPieces(qc, pieces, facesInMesh, expandShape, result): ...

# #endif
