# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/Export.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/interface/Export.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef EXPORT_INCLUDED  (preprocessor? i barely know her)
EXPORT_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iAnchorsAndPinnedShapes = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")
cPathEngine = object  # forward declaration (python: "what is a forward declaration")
iPathEngine = object  # forward declaration (python: "what is a forward declaration")

class cExportOptions:
    # public:  (we are all consenting adults here)

    self.tokenise: "bool" = None
    self.addMapping: "bool" = None
    self.filterFacesBySlope: "bool" = None
    self.maxSlope: "float" = None
    self.explicitlyManagedEdgeConnections: "bool" = None

    def __init__(self):
        tokenise = False
        addMapping = False
        filterFacesBySlope = False
        explicitlyManagedEdgeConnections = False
        maxSlope = 1.

bool
def PerformContentProcessing(meshes, exportOptions, optimise, horizontalThreshold, verticalThreshold, numberOfTerrainLayers, options, result, surfaceTypes, sectionIDs, userData): ...

bool
def PrevalidateAnchorsAndPinnedShapes(pathEngine, anchorsAndShapes): ...

void
def AddAnchorsAndPinnedShapes(pathEngine, mesh, anchorsAndShapes, idPrefix, numberOfTerrainLayers): ...

# #endif
