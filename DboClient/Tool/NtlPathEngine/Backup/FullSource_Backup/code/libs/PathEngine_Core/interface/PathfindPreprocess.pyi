# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/PathfindPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/PathfindPreprocess.h` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PATHENGINE_CORE_PATHFIND_PREPROCESS_DEFINED  (preprocessor? i barely know her)
PATHENGINE_CORE_PATHFIND_PREPROCESS_DEFINED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CombinedCostCalculator import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cAttributesBuilder = object  # forward declaration (python: "what is a forward declaration")
cEdgeExpansion = object  # forward declaration (python: "what is a forward declaration")
cManagedShapeSet = object  # forward declaration (python: "what is a forward declaration")
cOffMeshConnections = object  # forward declaration (python: "what is a forward declaration")
cCornerProvider = object  # forward declaration (python: "what is a forward declaration")
iLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cMeshPair = object  # forward declaration (python: "what is a forward declaration")
cVisibilityGraph = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)
# template <class T> class bStateSpace  (duck typing has entered the chat)
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cShapesCostCalculator = object  # forward declaration (python: "what is a forward declaration")
iMovementCostCalculator = object  # forward declaration (python: "what is a forward declaration")
# template <class T1, class T2> class cCombinedCostCalculator  (duck typing has entered the chat)
tCombinedCostCalculator = cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator>
cCompoundContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cContextPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cSmallConvexSplit = object  # forward declaration (python: "what is a forward declaration")
cCombinedStaticCircuits = object  # forward declaration (python: "what is a forward declaration")
iQueryCallBack = object  # forward declaration (python: "what is a forward declaration")
cCombinedPointCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cManagedSoftObstacleExpansions = object  # forward declaration (python: "what is a forward declaration")
cGraph_StaticComponent = object  # forward declaration (python: "what is a forward declaration")
cStaticLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")

class iRandomStream:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass
    @abstractmethod
    def random15(self) -> "tSigned32": ...

class cPathfindPreprocess(bThreadSafeHandleTarget):
    self._edgeExpansion: "cHandle<cEdgeExpansion>" = None
    self._baseObstacleExpansions: "cHandle<cManagedShapeSet>" = None

    self._attributesBuilder: "cAttributesBuilder" = None

    self._smallConvexWereSplit: "bool" = None
    self._smallConvexMaximumCircumference: "tSigned32" = None
    self._smallConvexSplit: "cSmallConvexSplit" = None
    self._keptCombinedCircuits: "cCombinedStaticCircuits" = None

    self._baseLineTester_NonSmallConvex: "cStaticLineCollisionTester" = None
    self._basePointTester_NonSmallConvex: "cCombinedPointCollisionTester" = None

    self._softObstacleExpansions: "cHandle<cManagedSoftObstacleExpansions>" = None

    const list& _staticMesh3DCostCalculators
    self._staticCostCalculator: "tCombinedCostCalculator" = None
    self._staticCorners: "cCornerProvider" = None
    self._offMeshConnections: "cOffMeshConnections" = None
    self._endPointObstructed: "cBitVector" = None
    self._numberOfHardCorners: "tSigned32" = None

    self._graphStaticComponent: "cGraph_StaticComponent" = None

    # can be retained to help with debugging
    self._partitioned: "cMeshWithTrackedTransform<tMesh>" = None

    def processAttributes(self, attributes, collisionPreprocessAttributes) -> None: ...

    void
    def buildSmallConvexSplitAndCombinedCircuits(self, qc, keepPartitioned, justGeneratePartitioned, combinedCircuits): ...
    void
    def loadSmallConvexSplit(self, qc, is): ...
    def setupCollisionTesters(self, qc) -> None: ...

    cMeshWithTrackedTransform<tMesh>*
    def generateSilhouetteRegionsPartition(self, qc, combinedCircuits): ...

    void
    def createCostCalculator(self): ...

    void
    def createStaticCorners(self, qc, mesh3DCorners, combinedCircuits): ...

    def saveElementCorners(self, os) -> None: ...

    void
    def createStaticCornersFromPersistence(self, qc, is, mesh3DCorners): ...

    def buildEndPointObstructed(self, qc) -> None: ...

    # public:  (we are all consenting adults here)

    # offMeshConnections cannot be modified over the lifetime of the preprocess

    # build
    def __init__(self, qc, edgeExpansion, baseObstacleExpansions, collisionPreprocessAttributes, offMeshConnections, softObstacleExpansions, mesh3DCorners, mesh3DCostCalculators, attributes, keepPartitioned, justGeneratePartitioned=False): ...

    # load from persistence
    def __init__(self, qc, edgeExpansion, baseObstacleExpansions, collisionPreprocessAttributes, offMeshConnections, softObstacleExpansions, mesh3DCorners, mesh3DCostCalculators, is, attributes): ...

    def __del__(self): ...

    def save(self, os) -> None: ...

    def getAttributes(self) -> "char *const": ...

    def testCollision_SmallConvex(self, qc, from, to) -> "bool": ...
    def testPointCollision_SmallConvex(self, qc, face, point) -> "bool": ...
    def refLineTester_NonSmallConvex(self) -> "iLineCollisionTester": ...
    def refPointTester_NonSmallConvex(self) -> "cCombinedPointCollisionTester": ...

    void
    def pushPathAroundSmallConvex(self, path, connectionIndices, result, connectionIndicesResult): ...

    void
    def pushPathAroundSmallConvex(self, path, connectionIndices, result, connectionIndicesResult, dynamicExpansions): ...

    def getSmallConvexPotentiallyOverlapped(self, shape, appendTo) -> None: ...


    def getSmallConvexOnOriginal(self) -> "cLocalisedConvexShapeSet": ...
    def getNonSmallConvex(self) -> "cLocalisedConvexShapeSet": ...
    def getSmallConvexPartitioned(self) -> "cMeshWithTrackedTransform<tMesh>": ...
    def refCircuitCombinationPartitioned(self) -> "cMeshWithTrackedTransform<tMesh>": ...
    def smallConvexWereSplit(self) -> "bool": ...

    def findShortestPath(self, qc, start, end, result, connectionIndices, queryCallBack) -> None: ...
    def findShortestPath(self, qc, start, end, cccp, cpp, result, connectionIndices, queryCallBack) -> None: ...

    def findPathAway(self, qc, start, awayFrom, radius, result, connectionIndices, queryCallBack) -> None: ...
    def findPathAway(self, qc, start, awayFrom, radius, cccp, cpp, result, connectionIndices, queryCallBack) -> None: ...

    def getPartitioned(self) -> "cMeshWithTrackedTransform<tMesh>":
        return _partitioned

    def majorVersion(self) -> "tSigned32": ...
    def minorVersion(self) -> "tSigned32": ...

# #endif
