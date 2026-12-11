# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/TriangulateDynamic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing_3D/TriangulateDynamic.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef TRIANGULATE_DYNAMIC_INCLUDED  (preprocessor? i barely know her)
TRIANGULATE_DYNAMIC_INCLUDED = True

from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cBSPVertices = object  # forward declaration (python: "what is a forward declaration")
cPlane = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")

void
def RemoveInternalVertex_Dynamic(mesh, v, vertices, projectionType): ...

void
def RemoveInlineEdgeVertex_NoExternalFaces_Dynamic(mesh, v, vertices, projectionType): ...

void
def RemoveInlineBoundaryVertex_Dynamic(mesh, eBoundary1, eBoundary2, vertices, projectionType1, projectionType2): ...

void
def TriangulateFace_ConvexWithInlineEdges_Dynamic(mesh, f, vertices, projectionType): ...

void
def TriangulateMesh_Dynamic(mesh, vertices, projectionTypes, progressCallBack): ...

# #endif
