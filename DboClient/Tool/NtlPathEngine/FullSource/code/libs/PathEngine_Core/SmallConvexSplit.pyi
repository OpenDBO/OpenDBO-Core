# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/SmallConvexSplit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/SmallConvexSplit.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef SMALL_CONVEX_SPLIT_INCLUDED  (preprocessor? i barely know her)
SMALL_CONVEX_SPLIT_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)
cCombinedLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cCombinedPointCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cElementLookupCollisionTester = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")

class cSmallConvexSplit:
    self._isSmallConvex: "cBitVector" = None
    list _ownedShapes
    self._smallConvexOnOriginal: "cLocalisedConvexShapeSet" = None
    self._nonSmallConvex: "cLocalisedConvexShapeSet" = None
    #    cMeshWithTrackedTransform<tMesh>* _smallConvexPartitioned;
    #    cLocalisedConvexShapeSet* _smallConvexOnPartitioned;

    void
    def constructorCommon(self, qc, baseObstacleExpansions): ...

    # public:  (we are all consenting adults here)

    def __init__(self, qc, baseObstacleExpansions, edgeExpansionCollisionTester, maxCircumference): ...

    def __init__(self, is, qc, baseObstacleExpansions): ...

    def __del__(self): ...

    def save(self, os) -> None: ...

    # returns zero if no partitioning applies
    def getPartitioned(self) -> "cMeshWithTrackedTransform<tMesh>": ...

    def translateToPartitioned(self, f, p) -> "tFace": ...

    def refSmallConvexOnPartitioned(self) -> "cLocalisedConvexShapeSet": ...
    def refSmallConvexOnOriginal(self) -> "cLocalisedConvexShapeSet": ...
    def refNonSmallConvex(self) -> "cLocalisedConvexShapeSet": ...

# #endif
