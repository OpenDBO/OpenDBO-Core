# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PathfindPreprocess.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PathfindPreprocess.cpp` (991 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# this didnt make any noticeable difference over default setting (in VC 6)
##pragma inline_depth(100)

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.PathfindPreprocess import *  # noqa: F403 (it is fine)
from CallBackGoalConditions import *  # noqa: F403 (it is fine)
from ElementInFaceLookup_Header import *  # noqa: F403 (it is fine)
from AStarHeap import *  # noqa: F403 (it is fine)
from SilhouetteRegion import *  # noqa: F403 (it is fine)
from PathAwayTargets import *  # noqa: F403 (it is fine)
from CombinedCornerProvider import *  # noqa: F403 (it is fine)
from VisibilityGraph import *  # noqa: F403 (it is fine)
from SmallConvexSplit import *  # noqa: F403 (it is fine)
from CombinedStaticCircuits import *  # noqa: F403 (it is fine)
from PushPathAroundObstacles import *  # noqa: F403 (it is fine)
from BoundedLineCollisionTester import *  # noqa: F403 (it is fine)
from ElementLookupCollisionTester import *  # noqa: F403 (it is fine)
from Graph_StaticComponent import *  # noqa: F403 (it is fine)
from Graph_NoContextDynamicComponent import *  # noqa: F403 (it is fine)
from Graph_DynamicComponent import *  # noqa: F403 (it is fine)
from Graph_SingleTarget import *  # noqa: F403 (it is fine)
from Graph import *  # noqa: F403 (it is fine)
from NullCornerProvider import *  # noqa: F403 (it is fine)
from StaticLineCollisionTester import *  # noqa: F403 (it is fine)
from interface.CombinedCollisionTesters import *  # noqa: F403 (it is fine)
from interface.CollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.LineCollision import *  # noqa: F403 (it is fine)
from interface.iCollisionTester import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from interface.AStarHeapPool import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from interface.CornerProvider import *  # noqa: F403 (it is fine)
from interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.ContextPathfindPreprocess import *  # noqa: F403 (it is fine)
from interface.ManagedSoftObstacleExpansions import *  # noqa: F403 (it is fine)
from interface.EdgeExpansion import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.AddInternalVertices import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.JoinFacesAtVertex import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.MemoryReport import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

void
def processAttributes(self, attributes, collisionPreprocessAttributes):
    _attributesBuilder = cAttributesBuilder
        value = GetValueForAttribute(attributes, "split_with_circumference_below")
        _smallConvexWereSplit = False
        if value:
            _smallConvexWereSplit = True
            _smallConvexMaximumCircumference = ValueAsLong(value)
            _attributesBuilder.addCopies("split_with_circumference_below", value)
        else:
            #            const char *const* cpAttributes = _cp->getAttributes();
            #            const char* value = GetValueForAttribute(cpAttributes, "split_with_circumference_below");
            value = GetValueForAttribute(collisionPreprocessAttributes, "split_with_circumference_below")
            if value:
                _smallConvexWereSplit = True
                _smallConvexMaximumCircumference = ValueAsLong(value)
                _attributesBuilder.addCopies("split_with_circumference_below", value)
    _attributesBuilder.finalise()

void
def buildSmallConvexSplitAndCombinedCircuits(self, qc, keepPartitioned, justGeneratePartitioned, combinedCircuits):
        MEMORY_REPORT_SCOPE("cPathfindPreprocess small convex split")
        _smallConvexSplit = 0
        if _smallConvexWereSplit:
            _smallConvexSplit = cSmallConvexSplit( qc, _baseObstacleExpansions.refShapeSet(), _edgeExpansion.refLineTester(), _smallConvexMaximumCircumference )
    if _smallConvexWereSplit:
        combinedCircuits = cCombinedStaticCircuits( qc, _edgeExpansion.refEdgeExpansion(), _smallConvexSplit.refNonSmallConvex(), keepPartitioned, justGeneratePartitioned )
    else:
        combinedCircuits = cCombinedStaticCircuits( qc, _edgeExpansion.refEdgeExpansion(), _baseObstacleExpansions.refShapeSet(), keepPartitioned, justGeneratePartitioned )

void
def loadSmallConvexSplit(self, qc, is):
    nextElement = is.peekNextElement()
    _smallConvexSplit = 0
    if strcmp(nextElement, "smallConvexSplit") == 0:
        assertD(_smallConvexWereSplit)
        is.openNextElement()
        #        _smallConvexSplit = new cSmallConvexSplit(is, qc, _baseObstacleExpansions->refShapeSet());
        _smallConvexSplit = cSmallConvexSplit(is, qc, _baseObstacleExpansions.refShapeSet())
        is.closeElement()
    else:
        assertD(not _smallConvexWereSplit)

void
def setupCollisionTesters(self, qc):
    if _smallConvexWereSplit:
        _baseLineTester_NonSmallConvex = cStaticLineCollisionTester( _edgeExpansion.refLineTester(), _smallConvexSplit.refNonSmallConvex() )
    else:
        _baseLineTester_NonSmallConvex = cStaticLineCollisionTester( _edgeExpansion.refLineTester(), _baseObstacleExpansions.refShapeSet() )
    if _smallConvexWereSplit:
        _basePointTester_NonSmallConvex = cCombinedPointCollisionTester(_edgeExpansion.refPointTester(), _smallConvexSplit.refNonSmallConvex())
    else:
        _basePointTester_NonSmallConvex = cCombinedPointCollisionTester(_edgeExpansion.refPointTester(), _baseObstacleExpansions.refShapeSet())

cMeshWithTrackedTransform<tMesh>*
def generateSilhouetteRegionsPartition(self, qc, combinedCircuits):
    circuits = *combinedCircuits.getCircuits_NotThreadSafe()

    mesh = qc.refMesh()

    partitioned = cMeshWithTrackedTransform<tMesh>(mesh)
    if qc.meshHasInternalVertices():
        toRemove: "list" = None
        v = partitioned.beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if VertexIsExternal(tMesh.firstEdge(v)):
                continue
            p = GetVertexPoint(v)
            f = TranslateToOwned_SI<tMesh>(v, p)
            f = mesh.faceAt(f.index())
            if refPointTester_NonSmallConvex().testPointCollision(qc, f, p):
                continue
            toRemove.push_back(v)
        while (v += 1).valid():

            i: "tSigned32" = None
        for i in range(0, SizeL(toRemove)):
            JoinFacesAtVertex_KeepConvex(*partitioned, toRemove[i])
    else:
        AddInternalVerticesInsideObstructions(*partitioned, circuits, 30)
    partitioned.consolidate()

    return partitioned

void
def createCostCalculator(self):
    _staticCostCalculator.setTarget1(_softObstacleExpansions.refCostCalculator())
    _staticCostCalculator.setTarget2Vector(_staticMesh3DCostCalculators)

void
def createStaticCorners(self, qc, mesh3DCorners, combinedCircuits):
    i: "tSigned32" = None
    _staticCorners = cCornerProvider(qc.refMesh())
    for i in range(0, combinedCircuits.numberOfCornerElements()):
        el = combinedCircuits.refCornerElement(i)
        _staticCorners.push_back( el.faceCrossed(0), el.cornerPoint(), el.getPrev().refLine().axis(), el.refLine().axis())
    _numberOfHardCorners = _staticCorners.size()
    _softObstacleExpansions.addCornersTo(qc, *_staticCorners)

    _staticCorners.add(mesh3DCorners)
    _staticCorners.shrinkToFit()

void
def saveElementCorners(self, os):
    _staticCorners.save(_numberOfHardCorners, os)

void
def createStaticCornersFromPersistence(self, qc, is, mesh3DCorners):
    _staticCorners = cCornerProvider(qc.refMesh())
    is.openElement("elementCorners")
    _staticCorners.load(is)
    is.closeElement()
    _numberOfHardCorners = _staticCorners.size()
    _softObstacleExpansions.addCornersTo(qc, *_staticCorners)
    _staticCorners.add(mesh3DCorners)
    _staticCorners.shrinkToFit()

void
def buildEndPointObstructed(self, qc):
    assertD(SizeL(_endPointObstructed) == _offMeshConnections.numberOfEndPoints())
    i: "tSigned32" = None
    for i in range(0, _offMeshConnections.numberOfEndPoints()):
        endPointOnOriginal = _offMeshConnections.refEndPoints()[i]
        _endPointObstructed.setBit( i, _edgeExpansion.refPointTester().testPointCollision(qc, endPointOnOriginal.f, endPointOnOriginal.p) or _baseObstacleExpansions.refShapeSet().testPointCollision(qc, endPointOnOriginal.f, endPointOnOriginal.p) )

def __init__(self, qc, edgeExpansion, baseObstacleExpansions, collisionPreprocessAttributes, offMeshConnections, softObstacleExpansions, mesh3DCorners, mesh3DCostCalculators, attributes, keepPartitioned, justGeneratePartitioned):
    _edgeExpansion(edgeExpansion),
_baseObstacleExpansions(baseObstacleExpansions),
_staticMesh3DCostCalculators(mesh3DCostCalculators),
_offMeshConnections(offMeshConnections),
_endPointObstructed(offMeshConnections.numberOfEndPoints())
    _softObstacleExpansions = softObstacleExpansions

    buildEndPointObstructed(qc)
    _keptCombinedCircuits = 0

    processAttributes(attributes, collisionPreprocessAttributes)
    keepCircuitCombinationPartitioned = (GetValueForAttribute(attributes, "keep_circuit_combination_partitioned") != 0)
    justGenerateCircuitCombinationPartitioned = (GetValueForAttribute(attributes, "just_generate_circuit_combination_partitioned") != 0)

    buildSmallConvexSplitAndCombinedCircuits(qc, keepCircuitCombinationPartitioned, justGenerateCircuitCombinationPartitioned, _keptCombinedCircuits)
    if justGenerateCircuitCombinationPartitioned:
        assertD(keepCircuitCombinationPartitioned)
        _graphStaticComponent = 0
        return
    setupCollisionTesters(qc)

    qc.addElementCountRequirement(_keptCombinedCircuits.elementCount())

    createCostCalculator()
    createStaticCorners(qc, mesh3DCorners, *_keptCombinedCircuits)

    _partitioned = generateSilhouetteRegionsPartition(qc, *_keptCombinedCircuits)

    if justGeneratePartitioned:
        if not keepCircuitCombinationPartitioned:
            del _keptCombinedCircuits
            _keptCombinedCircuits = 0
        assertD(keepPartitioned)
        _graphStaticComponent = 0
        return

    _graphStaticComponent = cGraph_StaticComponent( qc, _offMeshConnections, *_staticCorners, _numberOfHardCorners, *_baseLineTester_NonSmallConvex, refPointTester_NonSmallConvex(), _staticCostCalculator )
    assertR(_partitioned)
    assertR(_keptCombinedCircuits)
    cSilhouetteLookup silhouetteLookup( qc, *_partitioned, *_keptCombinedCircuits, *_graphStaticComponent, _numberOfHardCorners )
    if not keepCircuitCombinationPartitioned:
        del _keptCombinedCircuits
        _keptCombinedCircuits = 0
    if not keepPartitioned:
        del _partitioned
        _partitioned = 0
    _graphStaticComponent.buildVisibilityGraph(qc, silhouetteLookup)

def __init__(self, qc, edgeExpansion, baseObstacleExpansions, collisionPreprocessAttributes, offMeshConnections, softObstacleExpansions, mesh3DCorners, mesh3DCostCalculators, is, attributes):
    _edgeExpansion(edgeExpansion),
_baseObstacleExpansions(baseObstacleExpansions),
_staticMesh3DCostCalculators(mesh3DCostCalculators),
_offMeshConnections(offMeshConnections),
_endPointObstructed(offMeshConnections.numberOfEndPoints())
    _softObstacleExpansions = softObstacleExpansions

    buildEndPointObstructed(qc)
    _keptCombinedCircuits = 0

    processAttributes(attributes, collisionPreprocessAttributes)
    loadSmallConvexSplit(qc, is)
    setupCollisionTesters(qc)

    createCostCalculator()
    createStaticCornersFromPersistence(qc, is, mesh3DCorners)

    _partitioned = 0

    _graphStaticComponent = cGraph_StaticComponent( qc, _offMeshConnections, *_staticCorners, _numberOfHardCorners, *_baseLineTester_NonSmallConvex, refPointTester_NonSmallConvex(), _staticCostCalculator, is )

def __del__(self):
    MEMORY_REPORT_SCOPE("cPathfindPreprocess - destructor")
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - graph static component")
        del _graphStaticComponent
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - attributes builder")
        del _attributesBuilder
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - small convex split")
        del _smallConvexSplit
    del _keptCombinedCircuits
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - base collision testers")
        del _baseLineTester_NonSmallConvex
        del _basePointTester_NonSmallConvex
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - partition")
        del _partitioned
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - static corners")
        del _staticCorners
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - static cost calculators")
        i: "tSigned32" = None
        for i in range(0, SizeL(_staticMesh3DCostCalculators)):
            del _staticMesh3DCostCalculators[i]
    # #ifdef MEMORY_REPORTS_ON  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - edge expansion")
        _edgeExpansion = 0
        MEMORY_REPORT_SCOPE("cPathfindPreprocess - base obstacle expansions")
        _baseObstacleExpansions = 0
    _softObstacleExpansions = 0
    _endPointObstructed.completelyClear()
    # #endif

void
def save(self, os):
    if _smallConvexSplit:
        os.openElement("smallConvexSplit")
        _smallConvexSplit.save(os)
        os.closeElement("smallConvexSplit")
    #    os.openElement("combinedStaticCircuits");
    #    _combinedCircuits->save(os);
    #    os.closeElement("combinedStaticCircuits");

    os.openElement("elementCorners")
    saveElementCorners(os)
    os.closeElement("elementCorners")

    _graphStaticComponent.save(os)

const char *const*
def getAttributes(self):
    return _attributesBuilder.get()

bool
def testCollision_SmallConvex(self, qc, from, to):
    if from == to:
        return False
    if not _smallConvexWereSplit:
        return False
    PROFILER_SCOPE("cPathfindPreprocess::testCollision_SmallConvex")
    startF = _smallConvexSplit.translateToPartitioned(from.f, from.p)
    endF = _smallConvexSplit.translateToPartitioned(to.f, to.p)
    return _smallConvexSplit.refSmallConvexOnPartitioned().testCollision(qc, cInternalPosition(startF, from.p), cInternalPosition(endF, to.p))
bool
def testPointCollision_SmallConvex(self, qc, face, point):
    if not _smallConvexWereSplit:
        return False
    faceOnPartitioned = _smallConvexSplit.translateToPartitioned(face, point)
    return PointCollision_AgainstShapeSet(_smallConvexSplit.refSmallConvexOnPartitioned(), cInternalPosition(faceOnPartitioned, point))

const iLineCollisionTester&
def refLineTester_NonSmallConvex(self):
    return *_baseLineTester_NonSmallConvex
const cCombinedPointCollisionTester&
def refPointTester_NonSmallConvex(self):
    return *_basePointTester_NonSmallConvex

void
def pushPathAroundSmallConvex(self, path, connectionIndices, result, connectionIndicesResult):
    assertD(_smallConvexWereSplit)
    nPushPathAroundObstacles.pushPathAroundSmallConvex( *_edgeExpansion, _smallConvexSplit.refNonSmallConvex(), _smallConvexSplit.getPartitioned(), _smallConvexSplit.refSmallConvexOnPartitioned(), 0, path, connectionIndices, result, connectionIndicesResult )

void
def pushPathAroundSmallConvex(self, path, connectionIndices, result, connectionIndicesResult, dynamicExpansions):
    assertD(_smallConvexWereSplit)
    nPushPathAroundObstacles.pushPathAroundSmallConvex( *_edgeExpansion, _smallConvexSplit.refNonSmallConvex(), _smallConvexSplit.getPartitioned(), _smallConvexSplit.refSmallConvexOnPartitioned(), dynamicExpansions, path, connectionIndices, result, connectionIndicesResult )

void
def getSmallConvexPotentiallyOverlapped(self, shape, appendTo):
    if not _smallConvexWereSplit:
        return
    GetShapesPotentiallyOverlappedBy(_smallConvexSplit.refSmallConvexOnOriginal(), shape, appendTo)


const cLocalisedConvexShapeSet*
def getSmallConvexOnOriginal(self):
    return &_smallConvexSplit.refSmallConvexOnOriginal()
const cLocalisedConvexShapeSet*
def getNonSmallConvex(self):
    return &_smallConvexSplit.refNonSmallConvex()
const cMeshWithTrackedTransform<tMesh>*
def getSmallConvexPartitioned(self):
    return _smallConvexSplit.getPartitioned()
const cMeshWithTrackedTransform<tMesh>&
def refCircuitCombinationPartitioned(self):
    assertD(_keptCombinedCircuits)
    return _keptCombinedCircuits.refCircuitCombinationPartitioned()
bool
def smallConvexWereSplit(self):
    return _smallConvexWereSplit

void: "static" = None
def FilterZeroLengthPathSegments(result, connectionIndices):
    if not connectionIndices:
        # note that this early out means that zero length connection from start to goal would not be filtered
        return
    indices = *connectionIndices
    i: "tSigned32" = None
    while True:  # was: for(i = 0; i + 1 < SizeL(result); ++i)  TODO(snake): figure out what this loop does
        if result[i] == result[i + 1] and indices[i] == -1:
            break
    if i + 1 == result.size():
        # no segments need to be filtered
        return
    copyTo = i
    # skip first filtered segment
    i += 1
    # scan for any further segments to be skipped
    while True:  # was: for(; i + 1 < SizeL(result); ++i)  TODO(snake): figure out what this loop does
        if result[i] == result[i + 1] and indices[i] == -1:
            pass  # TODO(snake): port the rest of this
            # filter this segment
        else:
            result[copyTo] = result[i]
            indices[copyTo] = indices[i]
            copyTo += 1
    # end point of path
    result[copyTo] = result[i]
    indices.resize(copyTo)
    copyTo += 1
    result.resize(copyTo)

# template <class STATESPACE, class ASTAR> void  (duck typing has entered the chat)
def PathFromAStar(graph, searchHeap, goalState, result, connectionIndices):
    assertD(connectionIndices == 0)
    if not goalState.valid():
        result.resize(0)
        return
    points = searchHeap.getNumberOfPathPointsTo(goalState)
    result.resize(points)

    # fill in connection indices and all but last point

    state = goalState
    parent = searchHeap.getParentState(state)
    i = points - 2
    while parent.valid():
        connectionIndex = graph.getConnectionIndex(parent, state)
        state = parent
        if connectionIndex != -1:
            if not connectionIndices:
                connectionIndices = list(points - 1, -1)
            (*connectionIndices)[i] = connectionIndex
        result[i] = graph.position(state.pointIndex())
        i -= 1
        parent = searchHeap.getParentState(state)

    # fill in last point

    if points > 1:
        result[points - 1] = graph.position(goalState.pointIndex(), result[points - 2])
    else:
        result[points - 1] = graph.position(goalState.pointIndex())

    # filter zero length segments

    FilterZeroLengthPathSegments(result, connectionIndices)

tNoContextGraph = cGraph<cGraph_NoContextDynamicComponent, cGraph_SingleTarget>
tWithContextGraph = cGraph<cGraph_DynamicComponent, cGraph_SingleTarget>
tNoContextGraphAway = cGraph<cGraph_NoContextDynamicComponent, cPathAwayTargets>
tWithContextGraphAway = cGraph<cGraph_DynamicComponent, cPathAwayTargets>

void
def findShortestPath(self, qc, start, end, result, connectionIndices, queryCallBack):
    assertD(result.empty())
    assertD(connectionIndices == 0)
    if start == end:
        result.push_back(start)
        return
    PROFILER_SCOPE("cPathfindPreprocess::findShortestPath no obstacles, vector")

    dynamicComponent: "cGraph_NoContextDynamicComponent" = None

    tNoContextGraph graph( qc, *_graphStaticComponent, dynamicComponent, start, cGraph_SingleTarget.cInitParams(*_graphStaticComponent, end) )

    cAStarLock lock(qc._heapPool)
    endState: "cPointsOfVisibilityState" = None
    if queryCallBack:
        cCallBackGoalConditions<tNoContextGraph> goalConditions(graph, *queryCallBack)
        endState = lock._heap.search(graph, goalConditions, graph.startState())
    else:
        endState = lock._heap.search(graph, graph, graph.startState())
    PathFromAStar(graph, lock._heap, endState, result, connectionIndices)

void
def findShortestPath(self, qc, start, end, cccp, cpp, result, connectionIndices, queryCallBack):
    assertD(result.empty())
    if start == end:
        result.push_back(start)
        return
    if cpp.boundsValid() and not start.p.insideOrOnBounds(cpp.boundsMin(), cpp.boundsMax()):
        result.push_back(start)
        return
    PROFILER_SCOPE("cPathfindPreprocess::findShortestPath obstacles, vector")

    cGraph_DynamicComponent dynamicComponent(cpp, False)

    tWithContextGraph graph( qc, *_graphStaticComponent, dynamicComponent, start, cGraph_SingleTarget.cInitParams(*_graphStaticComponent, end) )

    cAStarLock lock(qc._heapPool)
    endState: "cPointsOfVisibilityState" = None
    if queryCallBack:
        cCallBackGoalConditions<tWithContextGraph> goalConditions(graph, *queryCallBack)
        endState = lock._heap.search(graph, goalConditions, graph.startState())
    else:
        endState = lock._heap.search(graph, graph, graph.startState())
    PathFromAStar(graph, lock._heap, endState, result, connectionIndices)

void
def findPathAway(self, qc, start, awayFrom, radius, result, connectionIndices, queryCallBack):
    assertD(result.empty())
        p = start.p
        if p.getX() <= awayFrom.p.getX() - radius or p.getX() >= awayFrom.p.getX() + radius or p.getY() <= awayFrom.p.getY() - radius or p.getY() >= awayFrom.p.getY() + radius:
            result.push_back(start)
            return

    cPathAwayTargets pathAwayTargets(cPathAwayTargets.cInitParams( qc, awayFrom, radius, *_edgeExpansion, _baseObstacleExpansions.refShapeSet() ))

    if not pathAwayTargets.positionIsInside(start):
        result.push_back(start)
        return

    dynamicComponent: "cGraph_NoContextDynamicComponent" = None

    tNoContextGraphAway graph( qc, *_graphStaticComponent, dynamicComponent, start, cPathAwayTargets.cInitParams( qc, awayFrom, radius, *_edgeExpansion, _baseObstacleExpansions.refShapeSet() ) )

    cAStarLock lock(qc._heapPool)
    endState: "cPointsOfVisibilityState" = None
    if queryCallBack:
        cCallBackGoalConditions<tNoContextGraphAway> goalConditions(graph, *queryCallBack)
        endState = lock._heap.search(graph, goalConditions, graph.startState())
    else:
        endState = lock._heap.search(graph, graph, graph.startState())
    PathFromAStar(graph, lock._heap, endState, result, connectionIndices)


void
def findPathAway(self, qc, start, awayFrom, radius, cccp, cpp, result, connectionIndices, queryCallBack):
    assertD(result.empty())
        p = start.p
        if p.getX() <= awayFrom.p.getX() - radius or p.getX() >= awayFrom.p.getX() + radius or p.getY() <= awayFrom.p.getY() - radius or p.getY() >= awayFrom.p.getY() + radius:
            result.push_back(start)
            return
    if cpp.boundsValid() and not start.p.insideOrOnBounds(cpp.boundsMin(), cpp.boundsMax()):
        result.push_back(start)
        return

    cPathAwayTargets pathAwayTargets(cPathAwayTargets.cInitParams( qc, awayFrom, radius, *_edgeExpansion, _baseObstacleExpansions.refShapeSet() ))

    if not pathAwayTargets.positionIsInside(start):
        result.push_back(start)
        return

    cGraph_DynamicComponent dynamicComponent(cpp, False)

    tWithContextGraphAway graph( qc, *_graphStaticComponent, dynamicComponent, start, cPathAwayTargets.cInitParams( qc, awayFrom, radius, *_edgeExpansion, _baseObstacleExpansions.refShapeSet() ) )

    cAStarLock lock(qc._heapPool)
    endState: "cPointsOfVisibilityState" = None
    if queryCallBack:
        cCallBackGoalConditions<tWithContextGraphAway> goalConditions(graph, *queryCallBack)
        endState = lock._heap.search(graph, goalConditions, graph.startState())
    else:
        endState = lock._heap.search(graph, graph, graph.startState())
    PathFromAStar(graph, lock._heap, endState, result, connectionIndices)

tSigned32
def majorVersion(self):
    return 4
tSigned32
def minorVersion(self):
    return 0
