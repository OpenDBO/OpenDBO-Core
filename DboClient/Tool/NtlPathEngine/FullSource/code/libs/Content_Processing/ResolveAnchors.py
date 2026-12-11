# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ResolveAnchors.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ResolveAnchors.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ResolveAnchors import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

void
def ResolveAnchors(mesh, anchorsAndShapes, numberOfTerrainLayers, anchorPositions):
    anchorPositions.resize(anchorsAndShapes.numberOfAnchors())
    i: "tSigned32" = None
    for i in range(0, anchorsAndShapes.numberOfAnchors()):
        p = anchorPositions[i]
        tSigned32 x, y
        float zStart, zEnd
        anchorsAndShapes.anchor_HorizontalPosition(i, x, y)
        anchorsAndShapes.anchor_VerticalRange(i, zStart, zEnd)
        if anchorsAndShapes.anchor_Attribute(i, PE_AnchorAttribute_ResolvesToTerrain) == 1:
            p = mesh.positionInSection(0, x, y)
            if p.cell == -1:
                builder: "cAttributesBuilder" = None
                builder.add("anchorName", anchorsAndShapes.anchor_Name(i))
                builder.add("anchorX", x)
                builder.add("anchorY", y)
                builder.add("_resolvesToTerrain", "1")
                Error("NonFatal", "Failed to resolve position for anchor," " the anchor will be skipped and shapes at this anchor will not be placed.", builder.get())
        else:
            coords = [None] * 3  # was tSigned32[3]
            coords[0] = x
            coords[1] = y
            coords[2] = tSigned32(zEnd)
            p = mesh.positionFor3DPoint_ExcludeTerrain(coords, numberOfTerrainLayers)
            if p.cell != -1:
                height = mesh.heightAtPosition(p)
                if height < zStart:
                    p.cell = -1
            if p.cell == -1:
                builder: "cAttributesBuilder" = None
                builder.add("anchorName", anchorsAndShapes.anchor_Name(i))
                builder.add("anchorX", x)
                builder.add("anchorY", y)
                Error("NonFatal", "Failed to resolve position for anchor," " the anchor will be skipped and shapes at this anchor will not be placed.", builder.get())
