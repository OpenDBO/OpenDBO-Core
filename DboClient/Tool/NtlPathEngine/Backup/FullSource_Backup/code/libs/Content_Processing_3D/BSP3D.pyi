# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3D.h` (99 lines of C++)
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
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef BSP_3D_INCLUDED  (preprocessor? i barely know her)
BSP_3D_INCLUDED = True

from Plane import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from iFacesCanBeCombinedCallback import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cPlane = object  # forward declaration (python: "what is a forward declaration")
cBitVector = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cBSPTree  (duck typing has entered the chat)
cBSP3DManager = object  # forward declaration (python: "what is a forward declaration")
cBSPStats = object  # forward declaration (python: "what is a forward declaration")
cSourceDataLookup = object  # forward declaration (python: "what is a forward declaration")

void
def CombineOperands_PostBSP(vertices, result, splitters, progressCallBack): ...

void
def GetSplitterProjectionTypes(splitters, projectionTypes): ...

void
def Simplify_PostBSP(vertices, facesCanBeCombinedCallback, result, splitters, projectionTypes, progressCallBack): ...

void
def RemoveDownwardFacingFaces(mesh, splitters): ...

void
def CombineOperands(primitives, keepDiscardedFaces, result, vertices, stats, isGroundSurface, isVertical, progressCallBack): ...

void
def CombineOperandsAndExtractGround(primitives, result, vertices, stats, maxStepHeight, maxSlopeFraction, approximate, isGroundSurface, isVertical, progressCallBack): ...

void
def CombineOperandsAndExtractGround(primitives, facesCanBeCombinedCallback, result, vertices, stats, maxStepHeight, maxSlopeFraction, sourceDataLookup, options, progressCallBack): ...

# #endif
