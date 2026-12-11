# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ExternalShapeInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ExternalShapeInfo.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)

class cExternalShapeInfo:
    # public:  (we are all consenting adults here)

    self._externalShape: "tMesh_3D_FaceTracked" = None
    self._shapeExternalFace: "tFace_3D_FaceTracked" = None
    self._insidePortalEdges: "list" = None
    self._portalResolveRanges: "list" = None
    self._behindPortalEdges: "list" = None
    self._insideEdgeOnTransformed: "list" = None
    self._behindPortalEdgePoints: "list" = None
    self._portalResolvesToTerrain: "cBitVector" = None
    self._errorAttributes: "cAttributesBuilder" = None
    self._portalFaceIndices: "list" = None
    self._shapeFaceIndex: "tSigned32" = None
