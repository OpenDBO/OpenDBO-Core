# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cMesh.cpp` (4407 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.cMesh import *  # noqa: F403 (it is fine)
from AnchorsLoader import *  # noqa: F403 (it is fine)
from ObstructionsLoader import *  # noqa: F403 (it is fine)
from ConnectionsLoader import *  # noqa: F403 (it is fine)
from InformationChannels3DLoader import *  # noqa: F403 (it is fine)
from InformationChannelsOutputStream import *  # noqa: F403 (it is fine)
from Pool import *  # noqa: F403 (it is fine)
from PositionIsValid import *  # noqa: F403 (it is fine)
from SurfaceTypeCosts import *  # noqa: F403 (it is fine)
from RepresentedRegionOverlaps import *  # noqa: F403 (it is fine)
from interface.PathSegmentInterpolator import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from interface.cShape import *  # noqa: F403 (it is fine)
from interface.cPath import *  # noqa: F403 (it is fine)
from interface.cAgent import *  # noqa: F403 (it is fine)
from interface.cCollisionContext import *  # noqa: F403 (it is fine)
from interface.cObstacleSet import *  # noqa: F403 (it is fine)
from interface.cCollisionInfo import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.Export import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OffMeshConnections import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CollisionQueries_NoPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CornerProvider import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ClosestUnobstructedPoint import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ObstacleInfo import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.PathfindPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ContextPathfindPreprocess import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CombinedCollisionTesters import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CornerProvider import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ManagedSoftObstacleExpansions import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.OverlappingPolygon.h_....._used_just_for_generating_old_style_base_circuits import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.SaveMappingTo2D import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.GenerateMapping import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.GeneratePartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCheckSum import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.SaveCircuits_XML import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.ValidateMesh2D import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.RandomPosition import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.Mesh3DPartitioning import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.DrawLineOnGround import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.SaveMesh3D import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.ValidateMesh_Import import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.GetClosestPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.GetPointInsideShapeEntry import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.FaceBounds import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Delaunay import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.JoinFacesAtVertex import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
##include "libs/Geometry/interface/ApproximatePointsAlongLine.h"
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InfinitessimallyOffset_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.DocumentHandler import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParallelHandler import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.TokenisedXMLInputStream import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.StandardXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.TokenisedXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.MemoryReport import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from common.Containers.SwapOut import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.iUserData import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.CRC32Generator import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class cRandomStream(iRandomStream):
    # public:  (we are all consenting adults here)
    def random15(self) -> "tSigned32":
        return nSingletons.pathEngine().random15()

void: "static" = None
def FindAdjacentPositionInFace(f, p, result):
    x: "int" = None
    for x in range(0, 3):
        y: "int" = None
        for y in range(0, 3):
            tPoint offset(x - 1, y - 1, 1)
            candidate = p + offset
            if PointIsInFace<tMesh>(f, candidate):
                result.x = candidate.getX()
                result.y = candidate.getY()
                result.cell = f.index()
                return
    result.cell = -1

void: "static" = None
saveCollisionShape(const cConvexPoly& shape, iXMLOutputStream& os)
    os.openElement("shape")
    os.addAttribute("vertices", shape.sides())
    i: "tSigned32" = None
    for i in range(0, shape.sides()):
        os.openElement("vertex")
        os.addAttribute("x", shape.vertex(i).getX())
        os.addAttribute("y", shape.vertex(i).getY())
        os.closeElement("vertex")
    os.closeElement("shape")
bool: "static" = None
savedCollisionShapeMatches(const cConvexPoly& shape, iXMLInputStream& is)
    const char *const* attributes = is.openElement("shape")
    vertices = ValueAsLong(attributes, "vertices")
    if vertices != shape.sides():
        is.closeElement()
        return False
    i: "tSigned32" = None
    for i in range(0, shape.sides()):
        attributes = is.openElement("vertex")
        is.closeElement()
        if ValueAsLong(attributes, "x") != shape.vertex(i).getX() or ValueAsLong(attributes, "y") != shape.vertex(i).getY():
            is.closeElement()
            return False
    is.closeElement()
    return True

void
def addElementCountRequirement(self, elementCount):
    cMutexLock lock(_queryContextsMutex)
    if elementCount > _maxElementCountRequirement:
        _maxElementCountRequirement = elementCount

void
def makeCheckSumValid(self):
    assertD(not _preprocessGenerationCompleted)  # checksum includes base circuits
    if _checkSumValid:
        return
    _checkSum = 0
    generator: "cCRC32Generator" = None
    GenerateMeshCheckSum(ref2D(), generator)
    #    GenerateCircuitsCheckSum(*_baseCircuits, generator);
    i: "tSigned32" = None
    for i in range(0, SizeL(_baseObstacles)):
        _baseObstacles[i].checksum(generator, _baseObstacleShapes[i])
    if not _baseSurfaceTypeCosts.empty():
        assertD(_surfaceTypes)
        generator << tSigned32(_surfaceTypes.size())
        for i in range(0, SizeL(*_surfaceTypes)):
            generator << (*_surfaceTypes)[i]
    for i in range(0, SizeL(_baseSurfaceTypeCosts)):
        _baseSurfaceTypeCosts[i].checksum(generator)
    _checkSum = generator.getResult()
    _checkSumValid = True

void
def buildAnythingRequiredForPathfindPreprocess(self):
    if _pathfindPreprocessHasBeenGenerated:
        return
    _pathfindPreprocessHasBeenGenerated = True
    _mesh3DCorners = cCornerProvider(ref2D())
    j: "tSigned32" = None
    for j in range(0, SizeL(_baseSurfaceTypeCosts)):
        assertD(not _baseSurfaceTypeCosts[j].empty())
        _mesh3DCostCalculators.push_back(0)
        _baseSurfaceTypeCosts[j].buildCornersAndCostCalculator(*_mesh3D, *_translation, _mesh3DCostCalculators.back(), *_mesh3DCorners)
    _mesh3DCorners.sort()

void
def releasePreprocessFor(self, i):
    assertD(i != -1)
    cMutexLock lock(_meshMutex)
    _collisionPreprocess.set(i, 0)
    _pathfindPreprocess.set(i, 0)


void: "static" = None
def SaveObstacles(infos, collisionShapes, ids, os):
    i: "tSigned32" = None
    for i in range(0, SizeL(infos)):
        os.openElement("obstacle")
        if ids:
            os.addAttribute("id", (*ids)[i].c_str())
        info = infos[i]
            oss: "std.ostringstream" = None
            oss << info._position.f.index() << ":" << info._position.p.getX() << "," << info._position.p.getY()
            os.addAttribute("position", oss.str().c_str())
                oss: "std.ostringstream" = None
                #                const cConvexPoly& cs = *info._shape;
                cs = collisionShapes[i]
                oss << cs.vertex(0).getX() << "," << cs.vertex(0).getY()
                j: "tSigned32" = None
                for j in range(1, cs.sides()):
                    oss << "," << cs.vertex(j).getX() << "," << cs.vertex(j).getY()
                os.addAttribute("vertices", oss.str().c_str())
            if info._costToTraverse != -1.:
                persistent = FloatToPersistent(info._costToTraverse)
                os.addAttribute("costToTraverse", persistent.c_str())
            if info._directionForCostToTraverse.getX() != 0:
                os.addAttribute("costDirectionX", info._directionForCostToTraverse.getX())
            if info._directionForCostToTraverse.getY() != 0:
                os.addAttribute("costDirectionY", info._directionForCostToTraverse.getY())
        os.closeElement("obstacle")

void
def doSaveGround(self, baseOS, include_mapping):
    cInformationChannelsOutputStream os(baseOS, _surfaceTypes, _sectionIDs, _userData)
    os.openElement("mesh")
    os.addAttribute("majorRelease", MajorRelease())
    os.addAttribute("minorRelease", MinorRelease())

    os.openElement("mesh3D")
    SaveMesh3D(*_mesh3D, os)
    os.closeElement("mesh3D")

    if include_mapping:
        SaveMappingTo2D(_mesh3D.vertices(), ref2D(), os)

    if _representedRegionOverlaps:
        os.openElement("representedRegionOverlaps")
        _representedRegionOverlaps.save(os)
        os.closeElement("representedRegionOverlaps")

    if not _offMeshConnections.empty():
        os.openElement("offMeshConnections")
        _offMeshConnections.save(os)
        os.closeElement("offMeshConnections")

    if not _baseObstacles.empty():
        os.openElement("baseObstacles")
        SaveObstacles(_baseObstacles, _baseObstacleShapes, 0, os)
        os.closeElement("baseObstacles")
    if not _baseSurfaceTypeCosts.empty():
        os.openElement("baseSurfaceTypeCosts")
        i: "tSigned32" = None
        for i in range(0, SizeL(_baseSurfaceTypeCosts)):
            os.openElement("costs")
            _baseSurfaceTypeCosts[i].save(os)
            os.closeElement("costs")
        os.closeElement("baseSurfaceTypeCosts")
    #    if(!_baseCircuits->empty())
    #    {
    #        SaveCircuits_XML(*_baseCircuits, os, false);
    #    }
    if not _anchorIDs.empty():
        os.openElement("anchors")
        i: "size_t" = None
        for i in range(0, _anchorIDs.size()):
            os.openElement("anchor")
            os.addAttribute("id", _anchorIDs[i].c_str())
            oss: "std.ostringstream" = None
            oss << _anchorPositions[i].cell << ":" << _anchorPositions[i].x << "," << _anchorPositions[i].y
            os.addAttribute("position", oss.str().c_str())
            if _anchorOrientations[i]:
                os.addAttribute("orientation", _anchorOrientations[i])
            os.closeElement("anchor")
        os.closeElement("anchors")
    if not _namedObstacleIDs.empty():
        os.openElement("namedObstacles")
        SaveObstacles(_namedObstacles, _namedObstacleShapes, _namedObstacleIDs, os)
        os.closeElement("namedObstacles")
    os.closeElement("mesh")

void
def doSavePathfindPreprocess(self, os, shape):
    i = shape.getPreprocessIndex()
    os.openElement("pathfindPreprocess")
    os.addAttribute("majorVersion", cPathfindPreprocess.majorVersion())
    os.addAttribute("minorVersion", cPathfindPreprocess.minorVersion())
    os.addAttribute("meshCheckSum", _checkSum)
    saveCollisionShape(shape.refCS(), os)
    os.openElement("attributes")
    os.addAttributes(_pathfindPreprocess.get(i).getAttributes())
    os.closeElement("attributes")
    os.openElement("preprocess")
    _pathfindPreprocess.get(i).save(os)
    os.closeElement("preprocess")
    os.closeElement("pathfindPreprocess")

void: "static" = None
def DoSaveCollisionPreprocess(cp, meshCheckSum, shape, os):
    cs = cShape(shape)
    i = cs.getPreprocessIndex()

    os.openElement("collisionPreprocess")
    os.addAttribute("majorVersion", cCollisionPreprocess.majorVersion())
    os.addAttribute("minorVersion", cCollisionPreprocess.minorVersion())
    os.addAttribute("meshCheckSum", meshCheckSum)

    saveCollisionShape(cs.refCS(), os)

    os.openElement("attributes")
    os.addAttributes(cp.getAttributes())
    os.closeElement("attributes")

    cp.save(os)

    os.closeElement("collisionPreprocess")

void
def swapInOrBuild2DMeshAndIndex(self, mesh, options):
    PROFILER_SCOPE("cMesh::swapInOrBuild2DMeshAndIndex")
    useIdentityMapping = ValueAsBoolWithDefault(options, "useIdentityMapping", False)
    if not mesh.empty():
        if useIdentityMapping:
            Error("Warning", "The 'useIdentityMapping' attribute has been set for mesh loading, but a mapping is already present. " "The attribute will be ignored.")
        _mesh2D = tMesh
        _mesh2D.swap(mesh)
    else:
        _mesh2D = GenerateIdentityMapping(*_mesh3D)
        if not useIdentityMapping:
            OptimiseMapping(*_mesh2D)

    PROFILER_CHANGES("cMesh::swapInOrBuild2DMeshAndIndex end section")

    # this ensures that external faces and edges occur in exactly the same order as when the mesh is subsequently saved and reloaded
    RemoveExternalFaces(*_mesh2D)
    AddExternalFaces(*_mesh2D)

    _mesh2D.consolidate()
    ValidateMesh2D(*_mesh2D)
    _mesh2DInternalFaces = CountInternalFaces(*_mesh2D)

void
def constructorCommon(self, options):
    _testBedUserData = 0
    _mesh3DCorners = 0
    _pathfindPreprocessHasBeenGenerated = False
    _wrapper = 0
    _unexpandedBaseObstacles = 0
    _allowCollisionWithoutPreprocess = ValueAsBoolWithDefault(options, "allowCollisionWithoutPreprocess", False)

    _hasInternalVertices = False
        v = _mesh2D.beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not VertexIsExternal(tMesh.firstEdge(v)):
                _hasInternalVertices = True
                break
            if ExternalVertexIsInLine(ExternalEdgeForVertex(tMesh.firstEdge(v))):
                _hasInternalVertices = True  #....... rename?
                break
        while (v += 1).valid():
            pass  # TODO(snake): port the rest of this

        _mesh2D_NoInternalVertices = 0
    if _hasInternalVertices:
        _mesh2D_NoInternalVertices = cMeshWithTrackedTransform<tMesh>(_mesh2D)

        v = _mesh2D_NoInternalVertices.beginVertex()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            candidateV = v
            v += 1
            if VertexIsExternal(tMesh.firstEdge(candidateV)):
                continue
            JoinFacesAtVertex_KeepConvex(*_mesh2D_NoInternalVertices, candidateV)
        while v.valid():

            RemoveInlineEdgeVertices(*_mesh2D_NoInternalVertices, cNullVertexFilter<tVertex>())

    _topSectionID = -1
    if _sectionIDs:
        i: "tSigned32" = None
        for i in range(0, SizeL(*_sectionIDs)):
            if (*_sectionIDs)[i] > _topSectionID:
                _topSectionID = (*_sectionIDs)[i]

        #        for(i = 0; i < SizeL(*_sectionIDs); ++i)
        #        {
        #            tSigned32 sectionID = (*_sectionIDs)[i];
        #            if(sectionID == -1)
        #            {
        #                continue;
        #            }
        #            tFace_3D f3D = _mesh3D->faceAt(i);
        #            tPoint bottomLeft, topRight;
        #
        #            tSigned32 encounteredIndex;
        #            for(encounteredIndex = 0; encounteredIndex != SizeL(_sectionsEncountered); ++encounteredIndex)
        #            {
        #                if(_sectionsEncountered[encounteredIndex] == sectionID)
        #                {
        #                    break;
        #                }
        #            }
        #
        #            GetFaceBounds<tMesh_3D>(f3D, bottomLeft, topRight);
        #
        #            if(encounteredIndex == SizeL(_sectionsEncountered))
        #            {
        #                _sectionsEncountered.push_back(sectionID);
        #                _sectionBounds.push_back(bottomLeft);
        #                _sectionBounds.push_back(topRight);
        #            }
        #            else
        #            {
        #                _sectionBounds[encounteredIndex * 2 + 0].updateAsMinimumBound(bottomLeft);
        #                _sectionBounds[encounteredIndex * 2 + 1].updateAsMaximumBound(topRight);
        #            }
        #        }

    _queryContexts.push_back(cQueryContext(ref2D(), _mesh2DInternalFaces, _hasInternalVertices, nSingletons.pathEngine().refHeapPool()))
    _maxElementCountRequirement = 0
    _checkSumValid = False
    _preprocessGenerated = False
    _preprocessGenerationCompleted = False
    _partitioning = cMesh3DPartitioning(ref3D())
    _partitioningResultsBuffer.resize(1 + _partitioning.maximumResultsSize())
    incRef()

    _topSurfaceType = -1
    if _surfaceTypes:
        i: "tSigned32" = None
        for i in range(0, SizeL(*_surfaceTypes)):
            if (*_surfaceTypes)[i] > _topSurfaceType:
                _topSurfaceType = (*_surfaceTypes)[i]

void
def shrinkStuffToFit(self):
    _mesh3D.shrinkToFit()
    _mesh2D.shrinkToFit()
    ShrinkToFit(_baseObstacleShapes)
    ShrinkToFit(_baseObstacles)
    ShrinkToFit(_anchorIDs)
    ShrinkToFit(_anchorPositions)
    ShrinkToFit(_anchorOrientations)
    ShrinkToFit(_namedObstacleIDs)
    ShrinkToFit(_namedObstacleShapes)
    ShrinkToFit(_namedObstacles)
    ShrinkToFit(_sectionBounds)

void: "static" = None
def CheckLoadedPositions(loadedPositions, mesh, message):
    i: "tSigned32" = None
    for i in range(0, SizeL(loadedPositions)):
        if not PositionIsValid(mesh, loadedPositions[i]):
            Error("NonFatal", message)
            loadedPositions[i].cell = -1
void: "static" = None
def CheckLoadedAnchors(infos, mesh):
    i: "tSigned32" = None
    for i in range(0, SizeL(infos)):
        if not PositionIsValid(mesh, infos[i]._position):
            Error("NonFatal", "The position for an anchor being loaded is not valid. The anchor will be skipped.")
            infos[i]._position.cell = -1
void: "static" = None
def RemapLoadedPositions(loadedPositions, mesh, oldTranslation, newTranslation):
    i: "tSigned32" = None
    for i in range(0, SizeL(loadedPositions)):
        pos = loadedPositions[i]
        if pos.cell == -1:
            continue
        p = tPoint(pos.x, pos.y, WORLD_RANGE)
        f = mesh.faceAt(pos.cell)
        f3D = oldTranslation.translate(f, p)
        f = newTranslation.translate(f3D, p)
        pos.cell = f.index()
void: "static" = None
def RemapLoadedAnchors(infos, mesh, oldTranslation, newTranslation):
    i: "tSigned32" = None
    for i in range(0, SizeL(infos)):
        pos = infos[i]._position
        if pos.cell == -1:
            continue
        p = tPoint(pos.x, pos.y, WORLD_RANGE)
        f = mesh.faceAt(pos.cell)
        f3D = oldTranslation.translate(f, p)
        f = newTranslation.translate(f3D, p)
        pos.cell = f.index()

def __init__(self, baseMesh, mappingAsMesh2D, format, dataBuffer, bufferSize, options, heldNode):
    PROFILER_SCOPE("cMesh::cMesh (with buffer) top")
    assertD(not baseMesh.hasDeadEntries())
    _mesh3DInternalFaces = CountInternalFaces(baseMesh)
    _mesh3D = tMesh_3D
    _mesh3D.swap(baseMesh)

    _offMeshConnections = cOffMeshConnections

    _heldNode = heldNode

    cInformationChannels3DLoader informationChannelsLoader( _mesh3DInternalFaces, _surfaceTypes, _sectionIDs, _userData )

    PROFILER_CHANGES("cMesh::cMesh (with buffer) swap in or build mesh 2d")
    swapInOrBuild2DMeshAndIndex(mappingAsMesh2D, options)

    PROFILER_CHANGES("cMesh::cMesh (with buffer) loading")

    cConnectionsLoader connectionsLoader(*_mesh2D, *_offMeshConnections)
    cNestedHandler nestedHandler5(connectionsLoader, "offMeshConnections")

    anchorsLoader: "cAnchorsLoader" = None
    cNestedHandler nestedHandler(anchorsLoader, "anchors")

    baseObstaclesLoader: "cObstructionsLoader" = None
    cNestedHandler nestedHandler2(baseObstaclesLoader, "baseObstacles")

    cSurfaceTypeCostsVectorLoader baseSurfaceTypeCostsLoader(_surfaceTypes, _baseSurfaceTypeCosts)
    cNestedHandler nestedHandler4(baseSurfaceTypeCostsLoader, "baseSurfaceTypeCosts")

    namedObstaclesLoader: "cObstructionsLoader" = None
    cNestedHandler nestedHandler3(namedObstaclesLoader, "namedObstacles")

    representedRegionOverlapsLoader: "cRepresentedRegionOverlapsLoader" = None
    cNestedHandler nestedHandler6(representedRegionOverlapsLoader, "representedRegionOverlaps")

    parallelHandler: "cParallelHandler" = None
    parallelHandler.addHandler(nestedHandler)
    parallelHandler.addHandler(nestedHandler2)
    parallelHandler.addHandler(nestedHandler3)
    parallelHandler.addHandler(nestedHandler4)
    parallelHandler.addHandler(nestedHandler5)
    parallelHandler.addHandler(nestedHandler6)
    parallelHandler.addHandler(informationChannelsLoader)

    cDocumentHandler documentHandler(parallelHandler, "mesh")
    ParseXML(format, dataBuffer, bufferSize, documentHandler)

    _representedRegionOverlaps = representedRegionOverlapsLoader.takeResult()

    PROFILER_CHANGES("cMesh::cMesh (with buffer) translation to overlapped")
        useBSPs = ValueAsBoolWithDefault(options, "partitionTranslationTo3D", False)
        _translation = cTranslationToOverlapped(*_mesh3D, *_mesh2D, useBSPs)

    PROFILER_CHANGES("cMesh::cMesh (with buffer) check loaded positions and anchors")

    CheckLoadedPositions(baseObstaclesLoader._loadedPositions, *_mesh2D, "The position for a base obstacle being loaded is not valid. The obstacle will be skipped.")
    CheckLoadedPositions(namedObstaclesLoader._loadedPositions, *_mesh2D, "The position for a named obstacle being loaded is not valid. The obstacle will be skipped.")
    CheckLoadedAnchors(anchorsLoader._infos, *_mesh2D)

    if ValueAsBoolWithDefault(options, "partitionByObstacleCentres", False):
        PROFILER_CHANGES("cMesh::cMesh (with buffer) partition by obstacle centres")
        loadedPositions = baseObstaclesLoader._loadedPositions
        list positions(loadedPositions.size())
        positions.clear()
        list vertexData(loadedPositions.size())
        vertexData.clear()

        i: "tSigned32" = None
        for i in range(0, SizeL(loadedPositions)):
            pos = loadedPositions[i]
            if pos.cell == -1:
                continue
            f2D = _mesh2D.faceAt(pos.cell)
            p = tPoint(pos.x, pos.y, WORLD_RANGE)
            positions.push_back(cInternalPosition(f2D, p))
            f3D = _translation.translate(f2D, p)
            el3D = ElementForPointInOverlappingFace<tMesh_3D>(f3D, p)
            vertexData.push_back(tMesh.tVertexData(p))
            vertexData.back().setElementOn3DIndex(IndexForElement(el3D))


        partitionedMesh: "tMesh" = None
            partitioned = GeneratePartitioned(*_mesh2D, positions, vertexData)
            partitionedMesh = partitioned.extractMesh()
            del partitioned
            Triangulate(*partitionedMesh)
            filter: "cDelaunayFilter_NoEdgesOnExternalFaces<tMesh>" = None
            Delaunay(*partitionedMesh, filter)
            SimplifyMesh(*partitionedMesh, filter)

        # the following added after switch to cVectorMesh,
        # because the above manipulations can now put internal faces after external faces
        RemoveExternalFaces(*partitionedMesh)
        AddExternalFaces(*partitionedMesh)

        partitionedMesh.consolidate()
        ValidateMesh2D(*partitionedMesh)

        partitionedTranslation = cTranslationToOverlapped(*_mesh3D, *partitionedMesh, False)

        RemapLoadedPositions(loadedPositions, *_mesh2D, *_translation, *partitionedTranslation)
        RemapLoadedPositions(namedObstaclesLoader._loadedPositions, *_mesh2D, *_translation, *partitionedTranslation)
        RemapLoadedAnchors(anchorsLoader._infos, *_mesh2D, *_translation, *partitionedTranslation)

        del _mesh2D
        del _translation
        _mesh2D = partitionedMesh
        _translation = partitionedTranslation

    PROFILER_CHANGES("cMesh::cMesh (with buffer) constructor common")

    constructorCommon(options)

    PROFILER_CHANGES("cMesh::cMesh (with buffer) burn in base obstacles")
        infos = baseObstaclesLoader._infos
        collisionShapes = baseObstaclesLoader._shapes
        loadedPositions = baseObstaclesLoader._loadedPositions
        baseObstaclesContext = newContext()
        i: "tSigned32" = None
        for i in range(0, SizeL(infos)):
            if loadedPositions[i].cell == -1:
                continue
            #            iShape* shape = nSingletons::pathEngine().newShape_Internal(*infos[i]._shape);
            shape = nSingletons.pathEngine().newShape_Internal(collisionShapes[i])
            agent = placeAgent(shape, loadedPositions[i])
            agent.setTraverseCost(infos[i]._costToTraverse)
            d = infos[i]._directionForCostToTraverse
            agent.setTraverseCostDirection(d.getX(), d.getY())
            baseObstaclesContext.addAgent(agent)
            del shape
        burnContextIntoMesh(baseObstaclesContext)
        while baseObstaclesContext.getNumberOfAgents():
            del baseObstaclesContext.getAgent(0)
        del baseObstaclesContext
    PROFILER_CHANGES("cMesh::cMesh (with buffer) store anchors and shapes")
        ids = namedObstaclesLoader._ids
        infos = namedObstaclesLoader._infos
        collisionShapes = namedObstaclesLoader._shapes
        loadedPositions = namedObstaclesLoader._loadedPositions
        i: "tSigned32" = None
        for i in range(0, SizeL(ids)):
            if loadedPositions[i].cell == -1:
                continue
            #            iShape* shape = nSingletons::pathEngine().newShape_Internal(*infos[i]._shape);
            shape = nSingletons.pathEngine().newShape_Internal(collisionShapes[i])
            agent = placeAgent(shape, loadedPositions[i])
            agent.setTraverseCost(infos[i]._costToTraverse)
            d = infos[i]._directionForCostToTraverse
            agent.setTraverseCostDirection(d.getX(), d.getY())
            storeNamedObstacle(ids[i].c_str(), agent)
            del agent
            del shape
        infos = anchorsLoader._infos
        i: "tSigned32" = None
        for i in range(0, SizeL(infos)):
            if infos[i]._position.cell == -1:
                continue
            storeAnchor(infos[i]._id.c_str(), infos[i]._position, infos[i]._orientation)

    PROFILER_CHANGES("cMesh::cMesh (with buffer) shrink to fit")
    shrinkStuffToFit()

def __init__(self, baseMesh, surfaceTypes, sectionIDs, userData, options, heldNode):
    assertD(not baseMesh.hasDeadEntries())
    _mesh3DInternalFaces = CountInternalFaces(baseMesh)
    _mesh3D = tMesh_3D
    _mesh3D.swap(baseMesh)

    _offMeshConnections = cOffMeshConnections
    _heldNode = heldNode
        nullMapping: "tMesh" = None
        swapInOrBuild2DMeshAndIndex(nullMapping, options)
            useBSPs = ValueAsBoolWithDefault(options, "partitionTranslationTo3D", False)
            _translation = cTranslationToOverlapped(*_mesh3D, *_mesh2D, useBSPs)

    _surfaceTypes = surfaceTypes
    _sectionIDs = sectionIDs
    _userData = userData

    _representedRegionOverlaps = 0

    constructorCommon(options)
    shrinkStuffToFit()

def __del__(self):
    assertD(not _heldNode.valid())
        MEMORY_REPORT_SCOPE("cMesh - testBed user data")
        del _testBedUserData
        MEMORY_REPORT_SCOPE("cMesh - RepresentedRegionOverlaps")
        del _representedRegionOverlaps
        MEMORY_REPORT_SCOPE("cMesh - Mesh 3D partitioning")
        del _partitioning
    i: "tSigned32" = None
        MEMORY_REPORT_SCOPE("cMesh - releasing preprocess")
        for i in range(0, nSingletons.pathEngine().numberOfPreprocessShapes()):
            releasePreprocessFor(i)
        MEMORY_REPORT_SCOPE("cMesh - held contexts")
        for i in range(0, _heldContexts.size()):
            if _heldContexts.indexIsInUse(i):
                _heldContexts[i].destroy()
        MEMORY_REPORT_SCOPE("cMesh - held obstacle sets")
        for i in range(0, _heldObstacleSets.size()):
            if _heldObstacleSets.indexIsInUse(i):
                _heldObstacleSets[i].destroy()
        MEMORY_REPORT_SCOPE("cMesh - held agents")
        for i in range(0, _heldAgents.size()):
            if _heldAgents.indexIsInUse(i):
                _heldAgents[i].destroy()
        MEMORY_REPORT_SCOPE("cMesh - held paths")
        while not _heldPaths.empty():
            _heldPaths.front().destroy()
        MEMORY_REPORT_SCOPE("cMesh - held collision infos")
        while not _heldCollisionInfos.empty():
            _heldCollisionInfos.front().destroy()

        MEMORY_REPORT_SCOPE("cMesh - mesh 2d no internal vertices")
        del _mesh2D_NoInternalVertices
        MEMORY_REPORT_SCOPE("cMesh - mesh 3D")
        del _mesh3D
        MEMORY_REPORT_SCOPE("cMesh - mesh 2D")
        del _mesh2D
        MEMORY_REPORT_SCOPE("cMesh - Translation to overlapped")
        del _translation

        MEMORY_REPORT_SCOPE("cMesh - query contexts")
        for i in range(0, SizeL(_queryContexts)):
            del _queryContexts[i]
        MEMORY_REPORT_SCOPE("cMesh - 3D face info channels")
        del _surfaceTypes
        del _sectionIDs
        del _userData

        MEMORY_REPORT_SCOPE("cMesh - base surface type costs")
        for i in range(0, SizeL(_baseSurfaceTypeCosts)):
            del _baseSurfaceTypeCosts[i]

        MEMORY_REPORT_SCOPE("cMesh - unexpanded base obstacles")
        if _unexpandedBaseObstacles:
            _unexpandedBaseObstacles.deleteAllAndClear()
            del _unexpandedBaseObstacles

        MEMORY_REPORT_SCOPE("cMesh - off mesh connections")
        del _offMeshConnections
        MEMORY_REPORT_SCOPE("cMesh - mesh 3d corners")
        del _mesh3DCorners


    # #ifdef MEMORY_REPORTS_ON  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        MEMORY_REPORT_SCOPE("cMesh - base obstacle infos")
        CompletelyClear(_baseObstacles)
        MEMORY_REPORT_SCOPE("cMesh - base obstacle shapes")
        CompletelyClear(_baseObstacleShapes)
        MEMORY_REPORT_SCOPE("cMesh - anchor info")
        CompletelyClear(_anchorIDs)
        CompletelyClear(_anchorPositions)
        CompletelyClear(_anchorOrientations)
        MEMORY_REPORT_SCOPE("cMesh - named obstacle info")
        CompletelyClear(_namedObstacleIDs)
        CompletelyClear(_namedObstacleShapes)
        CompletelyClear(_namedObstacles)
        MEMORY_REPORT_SCOPE("cMesh - partitioning results buffer")
        CompletelyClear(_partitioningResultsBuffer)
        MEMORY_REPORT_SCOPE("cMesh - section bounds")
        CompletelyClear(_sectionBounds)
        MEMORY_REPORT_SCOPE("cMesh - misc vectors")
        CompletelyClear(_mesh3DCostCalculators)
        CompletelyClear(_queryContexts)
        CompletelyClear(_terrainCallBacks)
        CompletelyClear(_baseSurfaceTypeCosts)
        _collisionPreprocess.completelyClear()
        _pathfindPreprocess.completelyClear()
        _heldContexts.completelyClear()
        _heldObstacleSets.completelyClear()
        _heldAgents.completelyClear()
    # #endif

# iMesh

def destroy(self) -> None:
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    INTERFACE_ASSERT(_heldNode.valid())
    nSingletons.pathEngine().lockHeldMeshes()
    _heldNode.eraseAndSetInvalid()
    nSingletons.pathEngine().unlockHeldMeshes()
    decRef()

tSigned32
def getNumberOf3DFaces(self):
    cMutexLock lock(_meshMutex)
    return _mesh3DInternalFaces
tSigned32
def get3DFaceAtPosition(self, position):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::get3DFaceAtPosition() called with invalid position")
    p: "cInternalPosition" = None
    convertPosition(position, p)
    f = _translation.translate(p.f, p.p)
    return f.index()
void
def get3DFaceVertex(self, faceIndex, vertexIndexInFace, x, y, z):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(faceIndex >= 0 and faceIndex < getNumberOf3DFaces())
    INTERFACE_ASSERT(vertexIndexInFace >= 0 and vertexIndexInFace < 3)
    f = _mesh3D.faceAt(faceIndex)
    e = tMesh_3D.beginEdge(f)
    i: "tSigned32" = None
    for i in range(0, vertexIndexInFace):
        e += 1
    x = GetVertexPoint(e).getX()
    y = GetVertexPoint(e).getY()
    z = e.getZ()
tSigned32
def get3DFaceConnection(self, faceIndex, edgeIndexInFace):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(faceIndex >= 0 and faceIndex < getNumberOf3DFaces())
    INTERFACE_ASSERT(edgeIndexInFace >= 0 and edgeIndexInFace < 3)
    f = _mesh3D.faceAt(faceIndex)
    e = tMesh_3D.beginEdge(f)
    i: "tSigned32" = None
    for i in range(0, edgeIndexInFace):
        e += 1
    if e.twin().face().isExternal():
        return -1
    return e.twin().face().index()

void
def get3DFaceNormal(self, faceIndex, resultX, resultY, resultZ):
    cMutexLock lock(_meshMutex)
    f = _mesh3D.faceAt(faceIndex)
    f.getNormal(resultX, resultY, resultZ)

tSigned32
def get3DFaceAttribute(self, faceIndex, attributeIndex):
    cMutexLock lock(_meshMutex)
    match attributeIndex:
        case _:
            Error("Warning", "cMesh::get3DFaceAttribute() - unknown attribute index.")
        return -1
        case PE_FaceAttribute_SurfaceType:
            if _surfaceTypes == 0:
                return 0
        return (*_surfaceTypes)[faceIndex]
        case PE_FaceAttribute_SectionID:
            if _sectionIDs == 0:
                return 01
        return (*_sectionIDs)[faceIndex]
        case PE_FaceAttribute_MarksPortal:
            case PE_FaceAttribute_MarksTerrainPortal:
                case PE_FaceAttribute_MarksExternalShape:
                    case PE_FaceAttribute_MarksConnectingEdge:
                        Error("Warning", "cMesh::get3DFaceAttribute() - attribute used only during content processing.")
        return -1
        case PE_FaceAttribute_UserData:
            if _userData == 0:
                return 0
        return (*_userData)[faceIndex]

tSigned32
def getNumberOfSections(self):
    #    return SizeL(_terrainCallBacks);
    return _topSectionID

tSigned32
def getSurfaceType(self, position):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::getSurfaceType() called with invalid position")
    if _surfaceTypes == 0:
        return 0
    f3DIndex = get3DFaceAtPosition(position)
    return (*_surfaceTypes)[f3DIndex]
tSigned32
def getSectionID(self, position):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::getSectionID() called with invalid position")
    if _sectionIDs == 0:
        return -1
    f3DIndex = get3DFaceAtPosition(position)
    return (*_sectionIDs)[f3DIndex]

void
def storeAnchor(self, id, position, orientation):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::storeAnchor() called with invalid position")
    INTERFACE_ASSERT(id)
        retrieved: "cPosition" = None
        orientation_Ignored: "tSigned32" = None
        retrieveAnchor(id, orientation_Ignored)
        if retrieved.cell != -1:
            Error("NonFatal", "iMesh::storeAnchor() - id already used", 0)
            return
    _anchorIDs.push_back(id)
    _anchorPositions.push_back(position)
    _anchorOrientations.push_back(orientation)
cPosition
def retrieveAnchor(self, id, orientation):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(id)
    i: "size_t" = None
    for i in range(0, _anchorIDs.size()):
        if _anchorIDs[i] == id:
            orientation = _anchorOrientations[i]
            return _anchorPositions[i]
    return cPosition()

tSigned32
def getNumberOfAnchors(self):
    cMutexLock lock(_meshMutex)
    return tSigned32(_anchorIDs.size())
void
def retrieveAnchorByIndex(self, index, position, orientation, id):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(index >= 0 and index < getNumberOfAnchors())
    position = _anchorPositions[index]
    orientation = _anchorOrientations[index]
    id = _anchorIDs[index].c_str()

void
def storeNamedObstacle(self, id, agent):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(agent)
    INTERFACE_ASSERT(id)
    i: "size_t" = None
    for i in range(0, _namedObstacleIDs.size()):
        if _namedObstacleIDs[i] == id:
            break
    if i != _namedObstacleIDs.size():
        Error("NonFatal", "iMesh::storeObstruction() - id already used", 0)
        return

    agentC = FromI(agent)

    tSigned32 x, y
    agent.getTraverseCostDirection(x, y)

    cObstacleInfo info(agentC.getInternalPosition(), agent.getTraverseCost(), tPoint(x, y, DIRECTION_VECTOR_RANGE) )

    _namedObstacles.push_back(info)
    _namedObstacleIDs.push_back(id)
    if agent.isMoveable():
        _namedObstacleShapes.push_back(agentC.refShape().refCS())
    else:
        offsetShape = agentC.refPlacedShape()
        offsetShape -= agentC.getInternalPosition().p
        _namedObstacleShapes.push_back(offsetShape)
iAgent*
def retrieveNamedObstacle(self, id):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(id)
    i: "size_t" = None
    for i in range(0, _namedObstacleIDs.size()):
        if _namedObstacleIDs[i] == id:
            p: "cPosition" = None
            convertPosition(_namedObstacles[i]._position, p)
            result: "iAgent" = None
            if _namedObstacleShapes[i].getRangeUsed() > SHAPE_RANGE:
                placedShape: "cConvexPoly" = None
                _namedObstacleShapes[i].offset(_namedObstacles[i]._position.p, placedShape)
                placedShape.setRange(WORLD_RANGE)
                result = placeLargeStaticObstacle_Internal(placedShape, p)
            else:
                result = placeAgent(_namedObstacleShapes[i], p)
            result.setTraverseCost(_namedObstacles[i]._costToTraverse)
            v = _namedObstacles[i]._directionForCostToTraverse
            result.setTraverseCostDirection(v.getX(), v.getY())
            return result
    return 0

tSigned32
def getNumberOfNamedObstacles(self):
    cMutexLock lock(_meshMutex)
    return tSigned32(_namedObstacleIDs.size())
void
def retrieveNamedObstacleByIndex(self, index, agent, id):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(index >= 0 and index < getNumberOfNamedObstacles())
    id = _namedObstacleIDs[index].c_str()

    p: "cPosition" = None
    convertPosition(_namedObstacles[index]._position, p)

    if _namedObstacleShapes[index].getRangeUsed() > SHAPE_RANGE:
        placedShape: "cConvexPoly" = None
        _namedObstacleShapes[index].offset(_namedObstacles[index]._position.p, placedShape)
        placedShape.setRange(WORLD_RANGE)
        agent = placeLargeStaticObstacle_Internal(placedShape, p)
    else:
        agent = placeAgent(_namedObstacleShapes[index], p)

    agent.setTraverseCost(_namedObstacles[index]._costToTraverse)
    v = _namedObstacles[index]._directionForCostToTraverse
    agent.setTraverseCostDirection(v.getX(), v.getY())

cPosition
def positionFor3DPoint(self, point):
    return positionInSectionFor3DPoint(-1, point)
def positionFor3DPointF(self, point) -> "cPosition":
    lpoint = [None] * 3  # was tSigned32[3]
    lpoint[0]=tSigned32(point[0])
    lpoint[1]=tSigned32(point[1])
    lpoint[2]=tSigned32(point[2])
    return positionFor3DPoint(lpoint)

cPosition
def positionNear3DPoint(self, point, horizontalRange, verticalRange):
    return positionInSectionNear3DPoint(-1, point, horizontalRange, verticalRange)

cPosition
def positionInSection(self, sectionID, x, y):
    cMutexLock lock(_meshMutex)
    if sectionID != -1 and not _sectionIDs:
        return cPosition()
    tPoint p(x, y, WORLD_RANGE)
        segments = _partitioning.queryFacesPotentiallyStabbed(p, _partitioningResultsBuffer.front())
        i: "tSigned32" = None
        for i in range(0, segments):
            f3DIndex = _partitioningResultsBuffer[i]
            if sectionID != -1 and (*_sectionIDs)[f3DIndex] != sectionID:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)
            if not PointIsInFace<tMesh_3D>(f3D, p):
                continue
            f2D = _translation.translate(f3D, p)
            result: "cPosition" = None
            result.x = x
            result.y = y
            result.cell = f2D.index()
            return result
    return cPosition()

cPosition
def positionInSectionFor3DPoint(self, sectionID, point):
    cMutexLock lock(_meshMutex)
    if sectionID != -1 and not _sectionIDs:
        return cPosition()
    tPoint p(point[0], point[1], WORLD_RANGE)
    bestHeight: "float" = None
    bestFace: "tFace_3D" = None
    bestFace.clear()
        segments = _partitioning.queryFacesPotentiallyStabbed(p, _partitioningResultsBuffer.front())
        i: "tSigned32" = None
        for i in range(0, segments):
            f3DIndex = _partitioningResultsBuffer[i]
            if sectionID != -1 and (*_sectionIDs)[f3DIndex] != sectionID:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)
            if not PointIsInFace<tMesh_3D>(f3D, p):
                continue

            groundHeight = heightAtPointIn3DFace(f3DIndex, p)

            if groundHeight > float(point[2]):
                continue
            if bestFace.valid() and bestHeight >= groundHeight:
                continue
            bestFace = f3D
            bestHeight = groundHeight
    if not bestFace.valid():
        return cPosition()
    f2D = _translation.translate(bestFace, p)

    result: "cPosition" = None
    result.x = point[0]
    result.y = point[1]
    result.cell = f2D.index()
    return result
cPosition
def positionInSectionFor3DPointF(self, sectionID, point):
    lpoint = [None] * 3  # was tSigned32[3]
    lpoint[0]=tSigned32(point[0])
    lpoint[1]=tSigned32(point[1])
    lpoint[2]=tSigned32(point[2])
    return positionInSectionFor3DPoint(sectionID, lpoint)

cPosition
def positionInSectionNear3DPoint(self, sectionID, point, horizontalRange, verticalRange):
    INTERFACE_ASSERT(point[0] - horizontalRange >= -WORLD_RANGE)
    INTERFACE_ASSERT(point[1] - horizontalRange >= -WORLD_RANGE)
    INTERFACE_ASSERT(point[0] + horizontalRange <= WORLD_RANGE)
    INTERFACE_ASSERT(point[1] + horizontalRange <= WORLD_RANGE)
    cMutexLock lock(_meshMutex)
    if sectionID != -1 and not _sectionIDs:
        return cPosition()
    tPoint p(point[0], point[1], WORLD_RANGE)
    tPoint bottomLeft(point[0] - horizontalRange, point[1] - horizontalRange, WORLD_RANGE)
    tPoint topRight(point[0] + horizontalRange, point[1] + horizontalRange, WORLD_RANGE)

    bestDistance: "tPoint.tDistance" = None
    bestFace: "tFace_3D" = None
    bestFace.clear()
    bestP: "tPoint" = None

        i: "tSigned32" = None
        faces = _partitioning.queryFacesPotentiallyOverlapped( bottomLeft, topRight, _partitioningResultsBuffer.front())
        for i in range(0, faces):
            f3DIndex = _partitioningResultsBuffer[i]
            if sectionID != -1 and (*_sectionIDs)[f3DIndex] != sectionID:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)

            candidateP: "tPoint" = None
            if PointIsInFace<tMesh_3D>(f3D, p):
                candidateP = p
            else:
                if not GetClosestPointInFace(f3D, p, candidateP):
                    continue

            groundHeight = tSigned32(heightAtPointIn3DFace(f3DIndex, candidateP))

            if groundHeight < point[2] - verticalRange or groundHeight > point[2] + verticalRange:
                continue

            if p == candidateP:
                bestFace = f3D
                bestP = p
                break

            candidateDistance: "tPoint.tDistance" = None
            LengthSquared(candidateP - p, candidateDistance)
            if bestFace.valid() and CompareDistances(bestDistance, candidateDistance) != -1:
                continue

            bestFace = f3D
            bestDistance = candidateDistance
            bestP = candidateP

    if not bestFace.valid():
        return cPosition()

    f2D = _translation.translate(bestFace, bestP)

    result: "cPosition" = None
    result.x = bestP.getX()
    result.y = bestP.getY()
    result.cell = f2D.index()
    return result

cPosition
def positionFor3DPoint_ExcludeTerrain(self, point, numberOfTerrainLayers):
    cMutexLock lock(_meshMutex)
    tPoint p(point[0], point[1], WORLD_RANGE)
    bestHeight: "float" = None
    bestFace: "tFace_3D" = None
    bestFace.clear()
        segments = _partitioning.queryFacesPotentiallyStabbed(p, _partitioningResultsBuffer.front())
        i: "tSigned32" = None
        for i in range(0, segments):
            f3DIndex = _partitioningResultsBuffer[i]
            if _sectionIDs and (*_sectionIDs)[f3DIndex] >= 0 and (*_sectionIDs)[f3DIndex] < numberOfTerrainLayers:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)
            if not PointIsInFace<tMesh_3D>(f3D, p):
                continue

            groundHeight = heightAtPointIn3DFace(f3DIndex, p)

            if groundHeight > float(point[2]):
                continue
            if bestFace.valid() and bestHeight >= groundHeight:
                continue
            bestFace = f3D
            bestHeight = groundHeight
    if not bestFace.valid():
        return cPosition()
    f2D = _translation.translate(bestFace, p)

    result: "cPosition" = None
    result.x = point[0]
    result.y = point[1]
    result.cell = f2D.index()
    return result

cPosition
def generateRandomPosition(self):
    cMutexLock lock(_meshMutex)
    randomSequence = nSingletons.pathEngine().lockRandomSequence()
    ip = RandomPosition(ref2D(), _mesh2DInternalFaces, randomSequence)
    nSingletons.pathEngine().releaseRandomSequence()
    result: "cPosition" = None
    convertPosition(ip, result)
    return result

cPosition
def generateRandomPositionLocally(self, centre, range):
    cMutexLock lock(_meshMutex)
    centreIP: "cInternalPosition" = None
    convertPosition(centre, centreIP)
    qc = enterQuery()

    INTERFACE_ASSERT(range > 0)
    cConvexPoly clippedBoundsShape(centreIP.p, range, WORLD_RANGE + 1)
    cLocalisedConvexShape bounds(qc, clippedBoundsShape, centreIP)
    boundsBottomLeft = centreIP.p - tPoint(range, range, WORLD_RANGE)
    boundsTopRight = centreIP.p + tPoint(range, range, WORLD_RANGE)

    exitQuery(qc)
    facesOverlapped = bounds.refFacesOverlapped()
    assertD(not facesOverlapped.empty())
    while 1:
        r = nSingletons.pathEngine().random31()
        rX = nSingletons.pathEngine().random31()
        rY = nSingletons.pathEngine().random31()

        faceIndex = facesOverlapped[r % facesOverlapped.size()]

        f = ref2D().faceAt(faceIndex)

        tPoint bottomLeft, topRight
        GetFaceBounds<tMesh>(f, bottomLeft, topRight)

        bottomLeft.updateAsMaximumBound(boundsBottomLeft)
        topRight.updateAsMinimumBound(boundsTopRight)

        range = topRight - bottomLeft

        if range.getX() == 0 or range.getY() == 0:
            continue

        tPoint p(bottomLeft.getX() + rX % range.getX(), bottomLeft.getY() + rY % range.getY(), WORLD_RANGE)

        if PointIsInFace<tMesh>(f, p):
            if not bounds.poly().pointCollides2D_Inverted(p):
                result: "cPosition" = None
                result.x = p.getX()
                result.y = p.getY()
                result.cell = f.index()
                return result


cPosition
def generateRandomPositionInSection(self, sectionID):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(sectionID != -1)
    i: "tSigned32" = None

    # first, generate or retrieve cached bounds for this section

    for i in range(0, SizeL(_sectionsWithBounds)):
        if _sectionsWithBounds[i] == sectionID:
            break
    if i == SizeL(_sectionsWithBounds):
        # not cached, so generate
        _sectionsWithBounds.push_back(sectionID)
        _sectionBoundsValid.push_back(False)
        _sectionBounds.push_back(tPoint())
        _sectionBounds.push_back(tPoint())
        for j in range(0, SizeL(*_sectionIDs)):
            sectionID = (*_sectionIDs)[j]
            if sectionID == -1:
                continue
            f3D = _mesh3D.faceAt(j)
            tPoint bottomLeft, topRight
            GetFaceBounds<tMesh_3D>(f3D, bottomLeft, topRight)
            if _sectionBoundsValid[i]:
                _sectionBounds[i * 2 + 0].updateAsMinimumBound(bottomLeft)
                _sectionBounds[i * 2 + 1].updateAsMaximumBound(topRight)
            else:
                _sectionBounds[i * 2 + 0] = bottomLeft
                _sectionBounds[i * 2 + 1] = topRight
                _sectionBoundsValid.setBit(i, True)

    # --

    if not _sectionBoundsValid[i]:
        # there are no faces in this mesh with the given section ID
        return cPosition()

    bottomLeft = _sectionBounds[i * 2 + 0]
    topRight = _sectionBounds[i * 2 + 1]
    range = topRight - bottomLeft
    result: "cPosition" = None
    for i in range(0, 10):
        rX = nSingletons.pathEngine().random31()
        rY = nSingletons.pathEngine().random31()
        result = positionInSection(sectionID, bottomLeft.getX() + rX % range.getX(), bottomLeft.getY() + rY % range.getY())
        if result.cell != -1:
            return result
    return result

def heightAtPosition(self, position) -> "tSigned32":
    cMutexLock lock(_meshMutex)
    return tSigned32(heightAtPositionF(position))

float
def heightAtPositionF(self, position):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::heightAtPositionF() called with invalid position")
    p: "cInternalPosition" = None
    convertPosition(position, p)
    f = _translation.translate(p.f, p.p)
    fIndex = f.index()
    if _sectionIDs:
        terrainLayer = (*_sectionIDs)[fIndex]
        if terrainLayer >= 0 and terrainLayer < SizeL(_terrainCallBacks) and _terrainCallBacks[terrainLayer]:
            return _terrainCallBacks[terrainLayer].getHeightAt(position.x, position.y)
    return f.heightForF(p.p)

float
def heightAtPositionWithPrecision(self, position, precisionX, precisionY):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::heightAtPositionWithPrecision() called with invalid position")
    p: "cInternalPosition" = None
    convertPosition(position, p)
    f = _translation.translate(p.f, p.p)
    fIndex = f.index()
    if _sectionIDs:
        terrainLayer = (*_sectionIDs)[fIndex]
        if terrainLayer >= 0 and terrainLayer < SizeL(_terrainCallBacks) and _terrainCallBacks[terrainLayer]:
            return _terrainCallBacks[terrainLayer].getHeightAtWithPrecision(position.x, position.y, precisionX, precisionY)
    return f.heightForF(p.p.getX() + precisionX, p.p.getY() + precisionY)

tSigned32
def getCellForEndOfLine(self, start, x, y):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(start), "iMesh::getCellForEndOfLine() called with invalid position")
    if start.x == x and start.y == y:
        return start.cell
    p: "cInternalPosition" = None
    convertPosition(start, p)

    endF = p.f
    tLine line(p.p, tPoint(x, y, WORLD_RANGE))
    crossed: "tEdge" = None
    while TraverseTowardsTarget_SI<tMesh>(endF, line, line.end(), crossed):
        pass  # TODO(snake): port the rest of this
    if endF.isExternal():
        return -1
    return endF.index()

bool
def positionIsValid(self, p):
    cMutexLock lock(_meshMutex)
    return PositionIsValid(ref2D(), p)

void
def burnContextIntoMesh(self, contextI):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerated)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    if not contextI:
        return
    _checkSumValid = False
    context = FromI(contextI)
    INTERFACE_ASSERT(context.refMesh() == self)

    qc = enterQuery()

    if context.getNumberOfObstacleSets():
        Error("Warning", "iMesh::burnContextIntoMesh called for a context with obstacle sets added. These obstacle sets will be ignored.")

    i: "tSigned32" = None
    for i in range(0, context.getNumberOfAgents()):
        agent = FromI(context.getAgent(i))

        tSigned32 x, y
        agent.getTraverseCostDirection(x, y)

        cObstacleInfo info(agent.getInternalPosition(), agent.getCostToTraverse(), tPoint(x, y, DIRECTION_VECTOR_RANGE) )

        if agent.isMoveable():
            _baseObstacleShapes.push_back(agent.refShape().refCS())
        else:
            offsetShape = agent.refPlacedShape()
            offsetShape -= agent.getInternalPosition().p
            _baseObstacleShapes.push_back(offsetShape)
        _baseObstacles.push_back(info)

        if _allowCollisionWithoutPreprocess and agent.getCostToTraverse() == -1.:
            if not _unexpandedBaseObstacles:
                _unexpandedBaseObstacles = cLocalisedConvexShapeSet(_mesh2DInternalFaces)
            lcs: "cLocalisedConvexShape" = None
            lcs = cLocalisedConvexShape(qc, agent.refPlacedShape(), agent.getInternalPosition())
            _unexpandedBaseObstacles.push_back(lcs)  # this shape must then be deleted on destruction of the set
    if _unexpandedBaseObstacles:
        _unexpandedBaseObstacles.setCompleted()

    exitQuery(qc)

    if not context.surfaceTypeCostsEmpty():
        _baseSurfaceTypeCosts.push_back(context.cloneSurfaceTypeCosts())

void
def saveGround(self, format, include_mapping, output_stream):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(not _preprocessGenerationCompleted, "iMesh::saveGround() cannot be called after iMesh::preprocessGenerationCompleted(). Returning with no effect.")
    if _preprocessGenerationCompleted:
        return
    INTERFACE_ASSERT(output_stream)
    if strcmp(format,"xml") == 0:
        cStandardXMLOutputStream os(*output_stream)
        doSaveGround(os, include_mapping)
    else:
        INTERFACE_ASSERT(strcmp(format,"tok") == 0)
        enumerator: "cElementAndAttributeEnumerator" = None
        doSaveGround(enumerator, include_mapping)
        enumerator.writeTo(*output_stream)
        cTokenisedXMLOutputStream os(enumerator, *output_stream)
        doSaveGround(os, include_mapping)

void
def setTerrainCallBack(self, terrainLayer, callBack):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerated)
    INTERFACE_CHECK(terrainLayer >= 0 and terrainLayer <= _topSectionID, "iMesh::setTerrainCallBack() called with invalid terrain layer")
    if terrainLayer >= SizeL(_terrainCallBacks):
        _terrainCallBacks.resize(terrainLayer + 1, 0)
    _terrainCallBacks[terrainLayer] = callBack

tSigned32
def addEndPoint(self, position):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(positionIsValid(position))
    INTERFACE_ASSERT(not _preprocessGenerated)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    ip: "cInternalPosition" = None
    convertPosition(position, ip)
    return _offMeshConnections.addEndPoint(ip)

tSigned32
def addOffMeshConnection(self, fromEndPoint, toEndPoint, penalty):
    INTERFACE_CHECK(penalty >= 0 and penalty <= 10000, "iMesh::addMeshConnection() - penalty must be in the range 0 to 10000.")
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerated)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    INTERFACE_ASSERT(fromEndPoint >= 0 and fromEndPoint < _offMeshConnections.numberOfEndPoints())
    INTERFACE_ASSERT(toEndPoint >= 0 and toEndPoint < _offMeshConnections.numberOfEndPoints())
    return _offMeshConnections.addConnection(fromEndPoint, toEndPoint, penalty)

tSigned32
def getNumberOfEndPoints(self):
    cMutexLock lock(_meshMutex)
    return _offMeshConnections.numberOfEndPoints()
cPosition
def getEndPoint(self, index):
    cMutexLock lock(_meshMutex)
    ip = _offMeshConnections.refEndPoint(index)
    result: "cPosition" = None
    convertPosition(ip, result)
    return result
tSigned32
def getNumberOfOffMeshConnections(self):
    cMutexLock lock(_meshMutex)
    return _offMeshConnections.numberOfConnections()
void
def getOffMeshConnectionInfo(self, index, fromEndPoint, toEndPoint, penalty):
    cMutexLock lock(_meshMutex)
    fromEndPoint = _offMeshConnections.refConnection(index).fromEndPoint
    toEndPoint = _offMeshConnections.refConnection(index).toEndPoint
    penalty = _offMeshConnections.refConnection(index).penalty

void
def clearOffMeshConnectionsAndEndPoints(self):
    INTERFACE_ASSERT(not _preprocessGenerated)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    _offMeshConnections.clear()

void
def generateCollisionPreprocessFor(self, shape, attributes):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    INTERFACE_ASSERT(shapeCanCollide(shape) == False)
    _preprocessGenerated = True
    cs = cShape(shape)
    cs.declareWillBePreprocessed()
        i = cs.getPreprocessIndex()
        qc = enterQuery()
        cp: "cCollisionPreprocess" = None
        cp = cCollisionPreprocess( qc, _mesh2D_NoInternalVertices, _baseObstacles, _baseObstacleShapes, cs.refCS(), attributes )
        _collisionPreprocess.set(i, cp)
        exitQuery(qc)
        addElementCountRequirement(_collisionPreprocess.get(i).getElementCountRequirement())

void
def generatePathfindPreprocessFor(self, shape, attributes):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    INTERFACE_ASSERT(shapeCanCollide(shape) == True)
    INTERFACE_ASSERT(shapeCanPathfind(shape) == False)
    cs = cShape(shape)
    i = cs.getPreprocessIndex()

    bool keepPartitioned =
    (GetValueForAttribute(attributes, "keep_silhouette_regions_partitioned") != 0)
    bool justGeneratePartitioned =
    (GetValueForAttribute(attributes, "just_generate_partitioned") != 0)

    qc = enterQuery()

    pp: "cPathfindPreprocess" = None

    buildAnythingRequiredForPathfindPreprocess()

    softObstacleExpansions = cManagedSoftObstacleExpansions()
    softObstacleExpansions.add(qc, _baseObstacles, _baseObstacleShapes, cs.refCS())
    softObstacleExpansions.setCompleted()

    pp = cPathfindPreprocess( qc, _collisionPreprocess.get(i).getEdgeExpansion(), _collisionPreprocess.get(i).getBaseObstacleExpansions(), _collisionPreprocess.get(i).getAttributes(), *_offMeshConnections, softObstacleExpansions, *_mesh3DCorners, _mesh3DCostCalculators, attributes, keepPartitioned, justGeneratePartitioned )

    _pathfindPreprocess.set(i, pp)

    exitQuery(qc)
    #    addElementCountRequirement(_pathfindPreprocess.get(i)->getElementCountRequirement());

void
def releaseAllPreprocessFor(self, shape):
    cMutexLock lock(_meshMutex)
    if not shapeCanCollide(shape):
        return
    cs = cShape(shape)
    i = cs.getPreprocessIndex()
    assertD(i != -1)
    releasePreprocessFor(i)

void
def releasePathfindPreprocessFor(self, shape):
    cMutexLock lock(_meshMutex)
    if not shapeCanPathfind(shape):
        return
    cs = cShape(shape)
    i = cs.getPreprocessIndex()
    _pathfindPreprocess.set(i, 0)

void
def preprocessGenerationCompleted(self):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    _preprocessGenerationCompleted = True
    del _mesh2D_NoInternalVertices
    _mesh2D_NoInternalVertices = 0

bool
def shapeCanCollide(self, shape):
    cMutexLock lock(_meshMutex)
    cs = cShape(shape)
    index = cs.getPreprocessIndex()
    if index == -1:
        return False
    return _collisionPreprocess.get(index).isSet()
bool
def shapeCanPathfind(self, shape):
    cMutexLock lock(_meshMutex)
    cs = cShape(shape)
    index = cs.getPreprocessIndex()
    if index == -1:
        return False
    return _pathfindPreprocess.get(index).isSet()

const char *const*
def getCollisionPreprocessAttributes(self, shape):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(shapeCanCollide(shape))
    cs = cShape(shape)
    i = cs.getPreprocessIndex()
    return _collisionPreprocess.get(i).getAttributes()
const char *const*
def getPathfindPreprocessAttributes(self, shape):
    INTERFACE_ASSERT(shapeCanPathfind(shape))
    return 0

void
def saveCollisionPreprocessFor(self, shape, os):
    cMutexLock lock(_meshMutex)

    INTERFACE_CHECK(not _preprocessGenerationCompleted, "iMesh::saveCollisionPreprocessFor() cannot be called after iMesh::preprocessGenerationCompleted(). Returning with no effect.")
    if _preprocessGenerationCompleted:
        return
    INTERFACE_ASSERT(shapeCanCollide(shape))
    cs = cShape(shape)
    i = cs.getPreprocessIndex()

    makeCheckSumValid()

    enumerator: "cElementAndAttributeEnumerator" = None

    DoSaveCollisionPreprocess(*_collisionPreprocess.get(i), _checkSum, shape, enumerator)

    enumerator.writeTo(*os)

    cTokenisedXMLOutputStream xos(enumerator, *os)

    DoSaveCollisionPreprocess(*_collisionPreprocess.get(i), _checkSum, shape, xos)
void
def savePathfindPreprocessFor(self, shape, os):
    cMutexLock lock(_meshMutex)

    INTERFACE_CHECK(not _preprocessGenerationCompleted, "iMesh::savePathfindPreprocessFor() cannot be called after iMesh::preprocessGenerationCompleted(). Returning with no effect.")
    if _preprocessGenerationCompleted:
        return

    INTERFACE_ASSERT(shapeCanPathfind(shape))
    cs = cShape(shape)
    i = cs.getPreprocessIndex()

    makeCheckSumValid()

    enumerator: "cElementAndAttributeEnumerator" = None
    doSavePathfindPreprocess(enumerator, cs)
    enumerator.writeTo(*os)
    cTokenisedXMLOutputStream xos(enumerator, *os)
    doSavePathfindPreprocess(xos, cs)
void
def loadCollisionPreprocessFor(self, shape, dataBuffer, bufferSize):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    INTERFACE_ASSERT(shapeCanCollide(shape) == False)
    _preprocessGenerated = True
    cs = cShape(shape)
    cs.declareWillBePreprocessed()
    i = cs.getPreprocessIndex()

    tSigned32 majorVersion, minorVersion, meshCheckSum

    cTokenisedXMLInputStream is(dataBuffer, bufferSize)
        const char *const* attributes
        attributes = is.openElement("collisionPreprocess")
        majorVersion = ValueAsLong(attributes, "majorVersion")
        minorVersion = ValueAsLong(attributes, "minorVersion")
        meshCheckSum = ValueAsLong(attributes, "meshCheckSum")

    makeCheckSumValid()
    if meshCheckSum != _checkSum:
        Error("Fatal", "cMesh::loadCollisionPreprocessFor() - mesh checksum does not match saved checksum.")
        PathEngine_Abort()
    if not savedCollisionShapeMatches(cs.refCS(), is):
        Error("Fatal", "cMesh::loadCollisionPreprocessFor() - shape does not match saved shape.")
        PathEngine_Abort()

    attributesBuilder: "cAttributesBuilder" = None
        const char *const* attributes
        attributes = is.openElement("attributes")
        attributesBuilder.addCopies(attributes)
        is.closeElement()

    qc = enterQuery()
    cp: "cCollisionPreprocess" = None
    if majorVersion != cCollisionPreprocess.majorVersion() or minorVersion < cCollisionPreprocess.minorVersion():
        Error("Warning", "Collision preprocess persistent data version is incompatible. Building from scratch.")
        cp = cCollisionPreprocess( qc, _mesh2D_NoInternalVertices, _baseObstacles, _baseObstacleShapes, cs.refCS(), attributesBuilder.get())
    else:
        cp = cCollisionPreprocess(qc, is, _baseObstacles, _baseObstacleShapes, cs.refCS(), attributesBuilder.get())
    _collisionPreprocess.set(i, cp)
    addElementCountRequirement(_collisionPreprocess.get(i).getElementCountRequirement())
    exitQuery(qc)

    is.closeElement()
void
def loadPathfindPreprocessFor(self, shape, dataBuffer, bufferSize):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(not _preprocessGenerationCompleted)
    INTERFACE_ASSERT(shapeCanCollide(shape) == True)
    INTERFACE_ASSERT(shapeCanPathfind(shape) == False)
    cs = cShape(shape)
    i = cs.getPreprocessIndex()

    cTokenisedXMLInputStream is(dataBuffer, bufferSize)
    const char *const* attributes = is.openElement("pathfindPreprocess")
    majorVersion = ValueAsLong(attributes, "majorVersion")
    minorVersion = ValueAsLong(attributes, "minorVersion")

        meshCheckSum = ValueAsLong(attributes, "meshCheckSum")
        makeCheckSumValid()
        if meshCheckSum != _checkSum:
            Error("Fatal", "cMesh::loadPathfindPreprocessFor() - mesh checksum does not match saved checksum.")
            PathEngine_Abort()
    if not savedCollisionShapeMatches(cs.refCS(), is):
        Error("Fatal", "cMesh::loadPathfindPreprocessFor() - shape does not match saved shape.")
        PathEngine_Abort()

    qc = enterQuery()

    pp: "cPathfindPreprocess" = None

    buildAnythingRequiredForPathfindPreprocess()

    attributesBuilder: "cAttributesBuilder" = None
        nextElement = is.peekNextElement()
        if strcmp(nextElement, "attributes") == 0:
            const char *const* attributes
            attributes = is.openNextElement()
            attributesBuilder.addCopies(attributes)
            is.closeElement()

    softObstacleExpansions = cManagedSoftObstacleExpansions()
    softObstacleExpansions.add(qc, _baseObstacles, _baseObstacleShapes, cs.refCS())
    softObstacleExpansions.setCompleted()

    if majorVersion != cPathfindPreprocess.majorVersion() or minorVersion < cPathfindPreprocess.minorVersion():
        Error("Warning", "Pathfind preprocess persistent data version is incompatible. Building from scratch.")
        pp = cPathfindPreprocess( qc, _collisionPreprocess.get(i).getEdgeExpansion(), _collisionPreprocess.get(i).getBaseObstacleExpansions(), _collisionPreprocess.get(i).getAttributes(), *_offMeshConnections, softObstacleExpansions, *_mesh3DCorners, _mesh3DCostCalculators, attributesBuilder.get(), False)
    else:
        is.openElement("preprocess")
        pp = cPathfindPreprocess(qc, _collisionPreprocess.get(i).getEdgeExpansion(), _collisionPreprocess.get(i).getBaseObstacleExpansions(), _collisionPreprocess.get(i).getAttributes(), *_offMeshConnections, softObstacleExpansions, *_mesh3DCorners, _mesh3DCostCalculators, is, attributesBuilder.get() )
        is.closeElement()
    is.closeElement()

    _pathfindPreprocess.set(i, pp)

    exitQuery(qc)

iAgent*
def placeAgent(self, shape, position):
    INTERFACE_CHECK(positionIsValid(position), "iMesh::placeAgent() called with invalid position")
    cs = cShape(shape)
    a = cAgent(cMesh(self), cs, position)
    cMutexLock lock(_heldAgentsMutex)
    a.setIndexInMesh(_heldAgents.reuseOrPushBack(a))
    return a

iCollisionContext*
def newContext(self):
    cMutexLock lock(_meshMutex)
    c = cCollisionContext(cMesh(self))
    c.setIndexInMesh(_heldContexts.reuseOrPushBack(c))
    return c

iObstacleSet*
def newObstacleSet(self):
    return newObstacleSet_WithAttributes(0)

bool
def testPointCollision(self, shape, context, position):
    INTERFACE_CHECK(positionIsValid(position), "iMesh::testPointCollision() - invalid position")
    return testPointCollision_IgnoreOneAgent(shape, context, position, 0)

bool
def testLineCollision(self, shape, context, start, end):
    INTERFACE_CHECK(positionIsValid(start), "iMesh::testLineCollision() - invalid position")
    INTERFACE_CHECK(positionIsValid(end), "iMesh::testLineCollision() - invalid position")
    return testLineCollision_IgnoreOneAgent(shape, context, start, end, 0)
bool
def testLineCollision_XY(self, shape, context, start, x, y, cell):
    INTERFACE_CHECK(positionIsValid(start), "iMesh::testLineCollision_XY() - invalid position")
    return testLineCollision_XY_IgnoreOneAgent(shape, context, start, x, y, cell, 0)

iCollisionInfo*
def firstCollision(self, shape, context, start, x, y, cell):
    INTERFACE_CHECK(positionIsValid(start), "iMesh::firstCollision() - invalid position")
    INTERFACE_CHECK(shapeCanCollide(shape), "iMesh::firstCollision() - no preprocess for this shape")
    if start.x == x and start.y == y:
        cell=start.cell
        return 0
    cs = cShape(shape)
    index = cs.getPreprocessIndex()

    startF = ref2D().faceAt(start.cell)

    collided = False
    distanceAlong: "cAxisFraction" = None
    collidingLine: "tLine" = None

    tLine testLine(tPoint(start.x, start.y, WORLD_RANGE), tPoint(x, y, WORLD_RANGE))

    qc = enterQuery()

        cp = getCollisionPreprocessFor(index)
        cp.firstCollision(qc, startF, testLine, collided, distanceAlong, collidingLine)

    collidingAgent = 0

    if context:
        cc = cCollisionContext&(*context)
        INTERFACE_ASSERT(cc.refMesh() == self)
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addCollisionPreprocessFor(qc, index, cccp)
        collidingAgentC = 0
        cccp.firstCollision(startF, testLine, collided, distanceAlong, collidingLine, collidingAgentC)
        if collidingAgentC:
            collidingAgent = collidingAgentC

    exitQuery(qc)

    if collided:
        cMutexLock lock(_meshMutex)
        _heldCollisionInfos.push_front(0)
        ci = nSingletons.pathEngine().refCollisionInfoPool().get()
        ci.init(cMesh(self), collidingLine, collidingAgent, _heldCollisionInfos.begin())
        _heldCollisionInfos.front() = ci
        return ci

    #.. optimise - use end_face
    cell = getCellForEndOfLine(start, x, y)
    return 0

cPosition
def findClosestUnobstructedPosition(self, shape, context, position, maximumDistance):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(maximumDistance > 0)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::findClosestUnobstructedPoint() - invalid position")
    INTERFACE_CHECK(shapeCanCollide(shape), "iMesh::findClosestUnobstructedPoint() - no preprocess for this shape")

    centreP: "cInternalPosition" = None
    convertPosition(position, centreP)

    cs = cShape(shape)
    index = cs.getPreprocessIndex()

    cc = cCollisionContext(context)

    qc = enterQuery()

    resultIP: "cInternalPosition" = None
    if context:
        INTERFACE_ASSERT(cc.refMesh() == self)
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addCollisionPreprocessFor(qc, index, cccp)
        resultIP = nClosestUnobstructedPoint.find( qc, centreP, maximumDistance, *_collisionPreprocess.get(index).getEdgeExpansion(), _collisionPreprocess.get(index).refBaseObstacleExpansions(), cccp )
    else:
        resultIP = nClosestUnobstructedPoint.find( qc, centreP, maximumDistance, *_collisionPreprocess.get(index).getEdgeExpansion(), _collisionPreprocess.get(index).refBaseObstacleExpansions(), 0 )
    exitQuery(qc)

    result: "cPosition" = None
    if resultIP.f.valid():
        convertPosition(resultIP, result)
    return result

void
def getAllAgentsOverlapped(self, shape, context, position, resultsBuffer, numberOverlapped):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(position), "iMesh::getAllAgentsOverlapped() - invalid position")
    INTERFACE_CHECK(shapeCanCollide(shape), "iMesh::getAllAgentsOverlapped() - no preprocess for this shape")
    cs = cShape(shape)
    index = cs.getPreprocessIndex()
    p: "cInternalPosition" = None
    convertPosition(position, p)
    numberOverlapped = 0
    if context:
        cc = cCollisionContext&(*context)
        INTERFACE_ASSERT(cc.refMesh() == self)

        cMutexLock lock(_agentsAndObstacleSetsMutex)

        qc = enterQuery()
        #        cHandle<cContextCollisionPreprocess> ccp = cc.getCollisionPreprocessFor(qc, index);
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addCollisionPreprocessFor(qc, index, cccp)
        exitQuery(qc)

        #... hacky pointer casting to avoid allocating a separate buffer
        numberOverlapped = cccp.getAllAgentsOverlapped(p, resultsBuffer)
        i: "tSigned32" = None
        for i in range(0, numberOverlapped):
            resultsBuffer[i] = iAgent((resultsBuffer)[i])

iPath*
def findShortestPath(self, shape, context, start, end):
    return findShortestPath_WithQueryCallBack(shape, context, start, end, 0)

iPath*
def findShortestPath_WithQueryCallBack(self, shape, context, start, end, queryCallBack):
    PROFILER_SCOPE("cMesh::findShortestPath")
    INTERFACE_CHECK(positionIsValid(start), "iMesh::findShortestPath() - invalid position")
    INTERFACE_CHECK(positionIsValid(end), "iMesh::findShortestPath() - invalid position")
    INTERFACE_CHECK(shapeCanPathfind(shape), "iMesh::findShortestPath() - no preprocess for this shape")

    pathVector: "list" = None
    connectionIndices = 0

        cs = cShape(shape)

        cInternalPosition startIP, endIP
        convertPosition(start, startIP)
        convertPosition(end, endIP)

        qc = enterQuery()
        findShortestPath_Internal( qc, *cs, cCollisionContext(context), startIP, endIP, pathVector, connectionIndices, queryCallBack)
        exitQuery(qc)

    if pathVector.empty():
        return 0

    result: "cPath" = None
        cMutexLock lock(_meshMutex)
        result = nSingletons.pathEngine().refPathPool().get()
        _heldPaths.push_front(result)
        result.attachToMesh(cMesh(self), _heldPaths.begin())
        result.init(pathVector, connectionIndices)

    return result

iPath*
def findPathAway(self, shape, context, start, awayFrom, distanceAway):
    return findPathAway_WithQueryCallBack(shape, context, start, awayFrom, distanceAway, 0)

iPath*
def findPathAway_WithQueryCallBack(self, shape, context, start, awayFrom, distanceAway, queryCallBack):
    cMutexLock lock(_meshMutex)
    INTERFACE_CHECK(positionIsValid(start), "iMesh::findPathAway() - invalid position")
    INTERFACE_CHECK(positionIsValid(awayFrom), "iMesh::findPathAway() - invalid position")
    INTERFACE_CHECK(shapeCanPathfind(shape), "iMesh::findPathAway() - no preprocess for this shape")

    INTERFACE_ASSERT(distanceAway > 0)


    cs = cShape(shape)
    index = cs.getPreprocessIndex()
    cInternalPosition startP, awayFromP
    convertPosition(start, startP)
    convertPosition(awayFrom, awayFromP)

    cc = cCollisionContext(context)

    qc = enterQuery()

    pathPoints: "list" = None
    connectionIndices = 0

    cpp: "cHandle<cContextPathfindPreprocess>" = None

    if cc:
        INTERFACE_ASSERT(cc.refMesh() == self)
        cccp: "cCompoundContextCollisionPreprocess" = None
        pp: "cHandle<cPathfindPreprocess>" = None
        cc.getPathfindingPreprocessesFor(qc, index, cccp, pp, cpp)
        pp.findPathAway( qc, startP, awayFromP, distanceAway, cccp, *cpp, pathPoints, connectionIndices, queryCallBack )
    else:
        _pathfindPreprocess.get(index).findPathAway( qc, startP, awayFromP, distanceAway, pathPoints, connectionIndices, queryCallBack )

    if pathPoints.size() > 1 and _pathfindPreprocess.get(index).testPointCollision_SmallConvex(qc, pathPoints.back().f, pathPoints.back().p):
        # shorten the path to before the last collision

        sectionStartF: "tFace" = None
        beforeLast = SizeL(pathPoints) - 2
        sectionStartF = pathPoints[beforeLast].f
        tLine sectionLine(pathPoints[beforeLast].p, pathPoints.back().p)

        collides = False
        distanceAlong: "cAxisFraction" = None

        LastCollision_AgainstShapeSet( *_pathfindPreprocess.get(index).getSmallConvexOnOriginal(), sectionStartF, sectionLine, collides, distanceAlong )
        assertD(collides)

        tPoint p1, p2
        exactlyOnLine: "bool" = None
        #        ApproximatePointsAlongLine(sectionLine, static_cast<float>(distanceAlong.asDistance(sectionLine)), exactlyOnLine, p1, p2);
        if True:  # scoped block (python does not have those, so here is an if)
            segmentInterpolator: "cPathSegmentInterpolator" = None
            segmentInterpolator.initOrReinit(sectionLine.start(), sectionLine.end())
            iv = distanceAlong.multiplyLongByThis(segmentInterpolator.interpolatorMax())
            segmentInterpolator.interpolate(sectionLine.start(), iv, exactlyOnLine, p1, p2)

        cInternalPosition sectionStart(sectionStartF, sectionLine.start())
        sectionEndF: "tFace" = None
        if exactlyOnLine:
            sectionEndF = getFaceForEndOfLine(sectionStart, p1)
        else:
            collides = testLineCollision_XY_Internal_ExceptSmallConvex(qc, index, cc, sectionStart, p1, sectionEndF)
            if collides:
                p1 = p2
                collides = testLineCollision_XY_Internal_ExceptSmallConvex(qc, index, cc, sectionStart, p1, sectionEndF)
                if collides:
                    sectionEndF = tMesh.endFace()

        if sectionEndF.valid():
            # successfully shortened the path
            pathPoints.back() = cInternalPosition(sectionEndF, p1)
        else:
            # pathological situation - just remove the whole last section
            pathPoints.pop_back()
            if connectionIndices:
                connectionIndices.pop_back()

    pushedPath: "list" = None
    pushedIndices: "list" = None
    if _pathfindPreprocess.get(index).smallConvexWereSplit():
        pushedIndices = 0
        if connectionIndices:
            pushedIndices = list
        if context:
            _pathfindPreprocess.get(index).pushPathAroundSmallConvex(pathPoints, connectionIndices, pushedPath, pushedIndices, cpp.refObstaclesAndSmallConvexOverlapped())
        else:
            _pathfindPreprocess.get(index).pushPathAroundSmallConvex(pathPoints, connectionIndices, pushedPath, pushedIndices)
        del connectionIndices
    else:
        pathPoints.swap(pushedPath)
        pushedIndices = connectionIndices

    result: "cPath" = None
    if pushedPath.empty():
        result = 0
    else:
        result = nSingletons.pathEngine().refPathPool().get()
        _heldPaths.push_front(result)
        result.attachToMesh(cMesh(self), _heldPaths.begin())
        result.init(pushedPath, pushedIndices)

    exitQuery(qc)
    return result

iPath*
def generateCurvedPath(self, shape, basePath, context, startVectorX, startVectorY, sectionLength, turnRatio1, turnRatio2):
    return generateCurvedPath_WithEndVector(shape, basePath, context, startVectorX, startVectorY, 0, 0, sectionLength, turnRatio2, turnRatio2)

iPath*
def constructPath(self, positionsBuffer, connectionIndicesBuffer, pathLength):
    INTERFACE_ASSERT(pathLength > 0)
    result = nSingletons.pathEngine().refPathPool().get()
    _heldPaths.push_front(result)
    result.attachToMesh(cMesh(self), _heldPaths.begin())
    result.init(positionsBuffer, connectionIndicesBuffer, pathLength)
    return result
iPath*
def constructPath_Reversed(self, positionsBuffer, connectionIndicesBuffer, pathLength):
    INTERFACE_ASSERT(pathLength > 0)
    result = nSingletons.pathEngine().refPathPool().get()
    _heldPaths.push_front(result)
    result.attachToMesh(cMesh(self), _heldPaths.begin())
    result.init_Reversed(positionsBuffer, connectionIndicesBuffer, pathLength)
    return result

void
def savePath(self, path, os):
    if path == 0:
        return
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(path)
    cp = cPath(path)

    makeCheckSumValid()

    enumerator: "cElementAndAttributeEnumerator" = None

    enumerator.openElement("path")
    enumerator.addAttribute("majorVersion", cPath.majorVersion())
    enumerator.addAttribute("minorVersion", cPath.minorVersion())
    enumerator.addAttribute("meshCheckSum", _checkSum)
    cp.save(enumerator)
    enumerator.closeElement("path")

    enumerator.writeTo(*os)

    cTokenisedXMLOutputStream xos(enumerator, *os)

    xos.openElement("path")
    xos.addAttribute("majorVersion", cPath.majorVersion())
    xos.addAttribute("minorVersion", cPath.minorVersion())
    xos.addAttribute("meshCheckSum", _checkSum)
    cp.save(xos)
    xos.closeElement("path")
iPath*
def loadPath(self, dataBuffer, bufferSize):
    if bufferSize == 0:
        return 0
    cMutexLock lock(_meshMutex)

    cTokenisedXMLInputStream is(dataBuffer, bufferSize)
    const char *const* attributes = is.openElement("path")
    majorVersion = ValueAsLong(attributes, "majorVersion")
    minorVersion = ValueAsLong(attributes, "minorVersion")

        meshCheckSum = ValueAsLong(attributes, "meshCheckSum")
        makeCheckSumValid()
        if meshCheckSum != _checkSum:
            Error("Fatal", "cMesh::loadPath() - mesh checksum does not match saved checksum.")
            PathEngine_Abort()

    result = nSingletons.pathEngine().refPathPool().get()
    _heldPaths.push_front(result)
    result.attachToMesh(cMesh(self), _heldPaths.begin())

    if majorVersion != cPath.majorVersion() or minorVersion < cPath.minorVersion():
        Error("Warning", "Saved path data version is incompatible. Returning failed path.")
        points: "list" = None
        result.init(points, 0)
    else:
        result.load(is, attributes)
    is.closeElement()
    return result

void
def renderLineOnGround(self, start, endX, endY, originX, originY, callBack):
    INTERFACE_ASSERT(positionIsValid(start))
    INTERFACE_ASSERT(endX >= -WORLD_RANGE and endY <= WORLD_RANGE)
    INTERFACE_ASSERT(originX >= -WORLD_RANGE and originY <= WORLD_RANGE)
    if endX == start.x and endY == start.y:
        return
    tPoint startP(start.x, start.y, WORLD_RANGE)
    tPoint endP(endX, endY, WORLD_RANGE)
    tPoint origin(originX, originY, WORLD_RANGE)

    startIP: "cInternalPosition" = None
    convertPosition(start, startIP)
    f3D = _translation.translate(startIP.f, startIP.p)

    DrawLineOnGround(f3D, tLine(startP, endP), SIDE_RIGHT, origin, False, callBack)

iObstacleSet*
def newObstacleSet_WithAttributes(self, attributes):
    result = cObstacleSet(cMesh(self), attributes)
    cMutexLock lock(_heldObstacleSetsMutex)
    result.setIndexInMesh(_heldObstacleSets.reuseOrPushBack(result))
    return result

cPosition
def positionInSectionInShape(self, sectionID, shapeOriginX, shapeOriginY, numberOfPoints, coordinateData):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(nSingletons.pathEngine().shapeIsValid(numberOfPoints, coordinateData))
    if sectionID != -1 and not _sectionIDs:
        return cPosition()
    result = positionInSection(sectionID, shapeOriginX, shapeOriginY)
    if result.cell != -1:
        return result
    tPoint origin(shapeOriginX, shapeOriginY, WORLD_RANGE)

    pointArray = tPoint[numberOfPoints]
    i: "tSigned32" = None
    for i in range(0, numberOfPoints):
        pointArray[i] = tPoint(coordinateData[i * 2], coordinateData[i * 2 + 1], SHAPE_RANGE)
    cConvexPoly cs(numberOfPoints, pointArray)

    tPoint bottomLeft, topRight
    cs.getBounds(bottomLeft, topRight)
    bottomLeft += origin
    topRight += origin
        faces = _partitioning.queryFacesPotentiallyOverlapped( bottomLeft, topRight, _partitioningResultsBuffer.front())
        for i in range(0, faces):
            f3DIndex = _partitioningResultsBuffer[i]
            if sectionID != -1 and (*_sectionIDs)[f3DIndex] != sectionID:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)
            assertD(not f3D.isExternal())
            e3D = tMesh_3D.beginEdge(f3D)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                p: "tPoint" = None
                if GetPointInsideShapeEntry(e3D, origin, cs, p):
                    f2D = _translation.translate(f3D, p)
                    result: "cPosition" = None
                    result.x = p.getX()
                    result.y = p.getY()
                    result.cell = f2D.index()
                    return result
            while e3D.toNextInFace():
                pass  # TODO(snake): port the rest of this
        return cPosition()

iPath*
def generateCurvedPath_WithEndVector(self, shape, basePath, context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2):
    if basePath == 0:
        return 0
    _path = FromI(basePath)
    _shape = FromI(shape)
    _context = FromI(context)
    result: "cPath" = None
        cMutexLock lock(_meshMutex)
        result = nSingletons.pathEngine().refPathPool().get()
        registerPath(result)
    _path.curved( _shape,_context, startVectorX, startVectorY, endVectorX, endVectorY, sectionLength, turnRatio1, turnRatio2, result )
    return result

iAgent*
def placeLargeStaticObstacle(self, numberOfPoints, coordinateData, position):
    INTERFACE_ASSERT(positionIsValid(position))
    INTERFACE_ASSERT(nSingletons.pathEngine().largeStaticObstacleShapeIsValid(numberOfPoints, coordinateData, position.x, position.y))
    pointArray = tPoint[numberOfPoints]
    i: "tSigned32" = None
    for i in range(0, numberOfPoints):
        pointArray[i] = tPoint(coordinateData[i * 2], coordinateData[i * 2 + 1], WORLD_RANGE)
    cConvexPoly placedShape(numberOfPoints, pointArray)
    return placeLargeStaticObstacle_Internal(placedShape, position)

void
def addAnchorsAndShapes(self, anchorsAndShapes, idPrefix, numberOfTerrainLayers):
    INTERFACE_ASSERT(anchorsAndShapes)
    INTERFACE_ASSERT(numberOfTerrainLayers >= 0)
    AddAnchorsAndPinnedShapes(nSingletons.pathEngine(), self, *anchorsAndShapes, idPrefix, numberOfTerrainLayers)

#====================== not provided through iMesh

#iPath*
#cMesh::findShortestPath_Incremental(
#        iShape* shape,
#        iCollisionContext* context,
#        const cPosition& start, const cPosition& end
#        )
#{
#	INTERFACE_ASSERT(!testPointCollision(shape, context, start));
#	if(testPointCollision(shape, context, end))
#    {
#        std::vector<cInternalPosition> pathVector;
#        cPath* result;
#        {
#            cMutexLock lock(_meshMutex);
#            result = nSingletons::pathEngine().refPathPool().get();
#            _heldPaths.push_front(result);
#            result->attachToMesh(this, _heldPaths.begin());
#            result->init(pathVector);
#        }
#        return result;
#    }
#    if(start == end)
#    {
#        return findShortestPath(shape, 0, start, end);
#    }
#    iCollisionContext* pathfindContext = newContext();
#    while(1)
#    {
#        iPath* path = findShortestPath(shape, pathfindContext, start, end);
#        if(path->size() == 0)
#        {
#            return path;
#        }
#        const cPosition* positions = path->getPositionArray();
#        tSigned32 i;
#        for(i = 0; i + 1 != path->size(); ++i)
#        {
#            tSigned32 cell;
#            iCollisionInfo* info = firstCollision(
#                    shape, context,
#                    positions[i],
#                    positions[i + 1].x, positions[i + 1].y,
#                    cell
#                    );
#            if(info)
#            {
#                iAgent* agent = info->getCollidingAgent();
#                assertD(agent);
#                pathfindContext->addAgent(agent);
#                delete info;
#                break;
#            }
#            assertD(cell == positions[i + 1].cell);
#        }
#        if(i + 1 == path->size())
#        {
#            return path;
#        }
#        delete path;
#    }
#}

cPosition
def findClosestUnobstructedPoint_Reference(self, shape, context, position, maximumDistance):
    cMutexLock lock(_meshMutex)
    INTERFACE_ASSERT(maximumDistance > 0)
    INTERFACE_ASSERT(positionIsValid(position))
    INTERFACE_ASSERT(shapeCanCollide(shape))

    centreIP: "cInternalPosition" = None
    convertPosition(position, centreIP)

    cs = cShape(shape)
    index = cs.getPreprocessIndex()

    cc = cCollisionContext(context)
    INTERFACE_ASSERT(cc.refMesh() == self)

    qc = enterQuery()

    resultIP: "cInternalPosition" = None
    if context:
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addCollisionPreprocessFor(qc, index, cccp)
        #        cHandle<cContextCollisionPreprocess> ccp = cc->getCollisionPreprocessFor(qc, index);
        resultIP = nClosestUnobstructedPoint.find_Reference( qc, centreIP, maximumDistance, *_collisionPreprocess.get(index).getEdgeExpansion(), _collisionPreprocess.get(index).refBaseObstacleExpansions(), cccp )
    else:
        resultIP = nClosestUnobstructedPoint.find_Reference( qc, centreIP, maximumDistance, *_collisionPreprocess.get(index).getEdgeExpansion(), _collisionPreprocess.get(index).refBaseObstacleExpansions(), 0 )

    exitQuery(qc)

    result: "cPosition" = None
    convertPosition(resultIP, result)
    return result


#void
#cMesh::extendPathEnd(cPath& path, cShape& shape, cCollisionContext* context, const cInternalPosition& newEndPosition)
#{
#    if(path.getNumberOfPositions() == 0)
#    {
#        return;
#    }
#    cInternalPosition oldEndPosition(path.getPositionInPath_Internal(path.getNumberOfPositions() - 1));
#    if(newEndPosition == oldEndPosition)
#    {
#        return;
#    }
#
#    tSigned32 shapeIndex = shape.getPreprocessIndex();
#
##ifdef INTERFACE_CHECKING
#    {
#        bool collides = testLineCollision_Internal(shapeIndex, context, oldEndPosition, newEndPosition);
#        INTERFACE_ASSERT(!collides);
#    }
##endif
#
#    if(path.getNumberOfPositions() == 1)
#    {
#    // path with single point indicates agent has reached end of path or no movement was required
#    // just add the new point at end to create a new single section path
#        path.append(newEndPosition);
#        return;
#    }
#    tSigned32 unwindTo = path.getIndexForEndUnwind(newEndPosition.p);
#
##ifdef INTERFACE_CHECKING
#    {
#        tSigned32 i;
#        for(i = unwindTo; i + 1 < path.getNumberOfPositions(); ++i)
#        {
#            bool collides = testLineCollision_Internal(shapeIndex, context, path.getPositionInPath_Internal(i), path.getPositionInPath_Internal(i + 1));
#            INTERFACE_ASSERT(!collides);
#        }
#    }
##endif
#
#    cInternalPosition unwindPointPosition(path.getPositionInPath_Internal(unwindTo));
#    eSide unwindDirection;
#    {
#        tLine lineAfterUnwindPoint(unwindPointPosition.p, path.getPositionInPath_Internal(unwindTo + 1).p);
#        unwindDirection = SideOfLine(lineAfterUnwindPoint, newEndPosition.p);
#    }
#    if(unwindDirection == SIDE_CENTRE)
#    {
#        unwindDirection = SIDE_LEFT; // chosen arbitrarily
#    }
#
#    std::list<std::pair<tFace, tPoint> > pathToAppend;
#    pathToAppend.push_back(std::pair<tFace, tPoint>(unwindPointPosition.f, unwindPointPosition.p));
#    pathToAppend.push_back(std::pair<tFace, tPoint>(newEndPosition.f, newEndPosition.p));
#
#    eSide pushDirection = OtherSide(unwindDirection);
#
#    if(context)
#    {
#        cContextPathfindPreprocess& cp = context->getPathfindPreprocessFor(shapeIndex);
#        _collisionPreprocess.get(shapeIndex)->pushPathSectionAroundAll(pathToAppend, pathToAppend.begin(),
#                                                                   pushDirection,
#                                                                   cp.refObstaclesAndSmallConvexOverlappedTester());
#    }
#    else
#    {
#        _collisionPreprocess.get(shapeIndex)->pushPathSectionAroundAll(pathToAppend, pathToAppend.begin(), pushDirection);
#    }
#
#    path.replaceEnd(unwindTo + 1, pathToAppend);
#}
#
#void
#cMesh::extendPathStart(cPath& path, cShape& shape, cCollisionContext* context, const cInternalPosition& newStartPosition)
#{
#    if(path.getNumberOfPositions() == 0)
#    {
#        return;
#    }
#    cInternalPosition oldStartPosition(path.getPositionInPath_Internal(0));
#    if(newStartPosition == oldStartPosition)
#    {
#        return;
#    }
#
#    tSigned32 shapeIndex = shape.getPreprocessIndex();
#
##ifdef INTERFACE_CHECKING
#    {
#        bool collides = testLineCollision_Internal(shapeIndex, context, oldStartPosition, newStartPosition);
#        INTERFACE_ASSERT(!collides);
#    }
##endif
#
#    if(path.getNumberOfPositions() == 1)
#    {
#    // path with single point indicates agent has reached end of path or no movement was required
#    // just add the new point at start to create a new single section path
#        std::vector<cInternalPosition> newPath(2);
#        newPath[0] = newStartPosition;
#        newPath[1] = oldStartPosition;
#        path.init(newPath);
#        return;
#    }
#    tSigned32 unwindTo = path.getIndexForStartUnwind(newStartPosition.p);
#
##ifdef INTERFACE_CHECKING
#    {
#        tSigned32 i;
#        for(i = 0; i + 1 <= unwindTo; ++i)
#        {
#            bool collides = testLineCollision_Internal(shapeIndex, context, path.getPositionInPath_Internal(i), path.getPositionInPath_Internal(i + 1));
#            INTERFACE_ASSERT(!collides);
#        }
#    }
##endif
#
#    cInternalPosition unwindPointPosition(path.getPositionInPath_Internal(unwindTo));
#    eSide unwindDirection;
#    {
#        tLine lineAfterUnwindPoint(unwindPointPosition.p, path.getPositionInPath_Internal(unwindTo - 1).p);
#        unwindDirection = SideOfLine(lineAfterUnwindPoint, newStartPosition.p);
#    }
#    if(unwindDirection == SIDE_CENTRE)
#    {
#        unwindDirection = SIDE_LEFT; // chosen arbitrarily
#    }
#
#    std::list<std::pair<tFace, tPoint> > pathToPrepend;
#    pathToPrepend.push_back(std::pair<tFace, tPoint>(newStartPosition.f, newStartPosition.p));
#    pathToPrepend.push_back(std::pair<tFace, tPoint>(unwindPointPosition.f, unwindPointPosition.p));
#
#    eSide pushDirection = unwindDirection;
#
#    if(context)
#    {
#        cContextPathfindPreprocess& cp = context->getPathfindPreprocessFor(shapeIndex);
#        _collisionPreprocess.get(shapeIndex)->pushPathSectionAroundAll(pathToPrepend, pathToPrepend.begin(),
#                                                                   pushDirection,
#                                                                   cp.refObstaclesAndSmallConvexOverlappedTester());
#    }
#    else
#    {
#        _collisionPreprocess.get(shapeIndex)->pushPathSectionAroundAll(pathToPrepend, pathToPrepend.begin(), pushDirection);
#    }
#
#    path.replaceStart(unwindTo - 1, pathToPrepend);
#}


#====================== internal

iCollisionInfo*
def firstCollision_Internal(self, shape, context, startF, testLine, startFraction, endFraction, endF):
    assertD(testLine.start() != testLine.end())
    cs = cShape(shape)
    index = cs.getPreprocessIndex()

    collided = False
    distanceAlong: "cAxisFraction" = None
    collidingLine: "tLine" = None

    qc = enterQuery()

    #..... optimise - when a collision has already been found, dont need to test against both endFraction and distanceAlong

    if True:  # scoped block (python does not have those, so here is an if)
        cp = getCollisionPreprocessFor(index)
        cp.firstCollision(qc, startF, testLine, startFraction, endFraction, collided, distanceAlong, collidingLine)

    collidingAgent = 0

    if context:
        cc = cCollisionContext&(*context)

        cMutexLock lock(_agentsAndObstacleSetsMutex)

        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addCollisionPreprocessFor(qc, index, cccp)
        collidingAgentC = 0
        cccp.firstCollision(startF, testLine, startFraction, endFraction, collided, distanceAlong, collidingLine, collidingAgentC)
        if collidingAgentC:
            collidingAgent = collidingAgentC

    exitQuery(qc)

    if collided:
        cMutexLock lock(_meshMutex)
        _heldCollisionInfos.push_front(0)
        ci = nSingletons.pathEngine().refCollisionInfoPool().get()
        ci.init(cMesh(self), collidingLine, collidingAgent, _heldCollisionInfos.begin())
        _heldCollisionInfos.front() = ci
        return ci

    # get the face at endFraction along

    tIntersection endIntersection(testLine, endFraction.n, endFraction.d)
    cIntersection_PointLike target(endIntersection)
    crossed: "tEdge" = None
    endF = startF
    while TraverseTowardsTarget_SI<tMesh>(endF, testLine, target, crossed):
        pass  # TODO(snake): port the rest of this

    return 0

bool
def testPointCollision_IgnoreOneAgent(self, shape, context, position, agentToIgnore):
    cs = cShape(shape)
    p: "cInternalPosition" = None
    convertPosition(position, p)

    if shapeCanCollide(shape):
        index = cs.getPreprocessIndex()
        cp = getCollisionPreprocessFor(index)

        qc = enterQuery()
        result = cp.refPointTester_All().testPointCollision(qc, p.f, p.p)
        if not result and context:
            cc = cCollisionContext&(*context)
            INTERFACE_ASSERT(cc.refMesh() == self)
            #            cHandle<cContextCollisionPreprocess> cp = cc.getCollisionPreprocessFor(qc, index);
            cccp: "cCompoundContextCollisionPreprocess" = None
            cc.addCollisionPreprocessFor(qc, index, cccp)
            exitQuery(qc)
            result = cccp.testPointCollision_IgnoringOneAgent(p, agentToIgnore)
            #            result = PointCollision_AgainstShapeSet_IgnoringOneAgent(cp->refShapeSet(), p, agentToIgnore);
        else:
            exitQuery(qc)
        return result

    INTERFACE_ASSERT(_allowCollisionWithoutPreprocess)

    #    cHandle<cContextCollisionPreprocess> ccp;
    if context:
        cc = cCollisionContext&(*context)
        INTERFACE_ASSERT(cc.refMesh() == self)
        qc = enterQuery()
        #        ccp = cc.getUnexpandedPreprocess(qc);
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addUnexpandedPreprocess(qc, cccp)
        cMutexLock lock(_meshMutex)
        result = TestPointCollision_NoPreprocess(qc, cs.refCS(), _unexpandedBaseObstacles, cccp, p, agentToIgnore)
        exitQuery(qc)
        return result
    else:
        cMutexLock lock(_meshMutex)
        qc = enterQuery()
        result = TestPointCollision_NoPreprocess(qc, cs.refCS(), _unexpandedBaseObstacles, 0, p, agentToIgnore)
        exitQuery(qc)
        return result

# if preprocess is present then this doesnt actually ignore the agent currently
# this doesnt matter for the case where the agent is at the start of the line
bool
def testLineCollision_IgnoreOneAgent(self, shape, context, start, end, agentToIgnore):
    cs = cShape(shape)
    cInternalPosition startP, endP
    convertPosition(start, startP)
    convertPosition(end, endP)

    if shapeCanCollide(shape):
        index = cs.getPreprocessIndex()
        cc = cCollisionContext(context)
        qc = enterQuery()
        result = testLineCollision_Internal(qc, index, cc, startP, endP)
        exitQuery(qc)
        return result

    INTERFACE_ASSERT(_allowCollisionWithoutPreprocess)

    #    cHandle<cContextCollisionPreprocess> ccp;
    if context:
        cc = cCollisionContext&(*context)
        INTERFACE_ASSERT(cc.refMesh() == self)
        qc = enterQuery()
        #        ccp = cc.getUnexpandedPreprocess(qc);
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addUnexpandedPreprocess(qc, cccp)
        cMutexLock lock(_meshMutex)
        result = TestLineCollision_NoPreprocess( qc, cs.refCS(), _unexpandedBaseObstacles, cccp, startP, endP, agentToIgnore )
        exitQuery(qc)
        return result
    else:
        cMutexLock lock(_meshMutex)
        qc = enterQuery()
        result = TestLineCollision_NoPreprocess( qc, cs.refCS(), _unexpandedBaseObstacles, 0, startP, endP, agentToIgnore )
        exitQuery(qc)
        return result

# if preprocess is present then this doesnt actually ignore the agent currently
# this doesnt matter for the case where the agent is at the start of the line
bool
def testLineCollision_XY_IgnoreOneAgent(self, shape, context, start, x, y, cell, agentToIgnore):
    if x == start.x and y == start.y:
        cell = start.cell
        return False
    cs = cShape(shape)
    startP: "cInternalPosition" = None
    convertPosition(start, startP)
    cc = cCollisionContext(context)
    endF: "tFace" = None

    if shapeCanCollide(shape):
        index = cs.getPreprocessIndex()
        qc = enterQuery()
        result = testLineCollision_XY_Internal(qc, index, cc, startP, tPoint(x, y, WORLD_RANGE), endF)
        exitQuery(qc)
        if not result:
            cell = endF.index()
        return result

    INTERFACE_ASSERT(_allowCollisionWithoutPreprocess)

    #    cHandle<cContextCollisionPreprocess> ccp;
    if context:
        cc = cCollisionContext&(*context)
        INTERFACE_ASSERT(cc.refMesh() == self)
        qc = enterQuery()
        #        ccp = cc.getUnexpandedPreprocess(qc);
        cccp: "cCompoundContextCollisionPreprocess" = None
        cc.addUnexpandedPreprocess(qc, cccp)
        cMutexLock lock(_meshMutex)
        result = TestLineCollision_XY_NoPreprocess( qc, cs.refCS(), _unexpandedBaseObstacles, cccp, startP, tPoint(x, y, WORLD_RANGE), endF, agentToIgnore )
        exitQuery(qc)
        if not result:
            cell = endF.index()
        return result
    else:
        cMutexLock lock(_meshMutex)
        qc = enterQuery()
        result = TestLineCollision_XY_NoPreprocess( qc, cs.refCS(), _unexpandedBaseObstacles, 0, startP, tPoint(x, y, WORLD_RANGE), endF, agentToIgnore )
        exitQuery(qc)
        if not result:
            cell = endF.index()
        return result


void
def lockAgentsAndObstacleSets(self):
    _agentsAndObstacleSetsMutex.lock()
void
def unlockAgentsAndObstacleSets(self):
    _agentsAndObstacleSetsMutex.unlock()

cQueryContext&
def enterQuery(self):
    cMutexLock lock(_queryContextsMutex)
    i: "tSigned32" = None
    for i in range(0, SizeL(_queryContexts)):
        if not _queryContexts[i].insideQuery():
            break
    if i == _queryContexts.size():
        _queryContexts.push_back(cQueryContext(ref2D(), _mesh2DInternalFaces, _hasInternalVertices, nSingletons.pathEngine().refHeapPool()))
    _queryContexts[i].addElementCountRequirement(_maxElementCountRequirement)
    _queryContexts[i].enter()
    return *_queryContexts[i]
void
def exitQuery(self, qc):
    cMutexLock lock(_queryContextsMutex)
    i: "tSigned32" = None
    for i in range(0, SizeL(_queryContexts)):
        if _queryContexts[i] == qc:
            break
    assertR(i < SizeL(_queryContexts))
    _queryContexts[i].exit()

void
def notifyContextDestroyed(self, index):
    cMutexLock lock(_heldContextsMutex)
    _heldContexts.release(index)
void
def notifyAgentDestroyed(self, index):
    cMutexLock lock(_heldAgentsMutex)
    _heldAgents.release(index)
void
def notifyObstacleSetDestroyed(self, index):
    cMutexLock lock(_heldObstacleSetsMutex)
    _heldObstacleSets[index] = 0
    _heldObstacleSets.release(index)

bool
def shapeCanCollide(self, cs):
    index = cs.getPreprocessIndex()
    if index==-1:
        return False
    return _collisionPreprocess.get(index).isSet()
bool
def shapeCanPathfind(self, cs):
    index = cs.getPreprocessIndex()
    if index==-1:
        return False
    return _pathfindPreprocess.get(index).isSet()
bool
def shapeCanCollide(self, index):
    assertD(index != -1)
    return _collisionPreprocess.get(index).isSet()
bool
def shapeCanPathfind(self, index):
    assertD(index != -1)
    return _pathfindPreprocess.get(index).isSet()

void
def convertPosition(self, p, result):
    if p.cell >= 0:
        result = cInternalPosition(ref2D().faceAt(p.cell), tPoint(p.x, p.y, WORLD_RANGE))
    else:
        result.f.clear()
void
def convertPosition(self, p, result):
    if p.f.valid():
        result.x = p.p.getX()
        result.y = p.p.getY()
        result.cell = p.cell()
    else:
        result.cell = -1

def lookupEdge(self, index) -> "tEdge":
    return ref2D().edgeAt(index)

const tMeshCutSequence&
def refEdgeExpansion(self, shape):
    return _collisionPreprocess.get(shape.getPreprocessIndex()).refEdgeExpansion()

#const tMeshCircuits&
#cMesh::refSmallConvexExpansion(cShape* shape) const
#{
#    return _collisionPreprocess.get(shape->getPreprocessIndex())->refSmallConvexOnOriginalMesh_NotThreadSafe();
#}

def size(self) -> "tSigned32":
    return ref2D().faces()

cHandle<cCollisionPreprocess>
def getCollisionPreprocessFor(self, index):
    cMutexLock lock(_meshMutex)
    assertD(index < _collisionPreprocess.size())
    assertD(_collisionPreprocess.get(index).isSet())
    return _collisionPreprocess.get(index)
cHandle<cPathfindPreprocess>
def getPathfindPreprocessFor(self, index):
    cMutexLock lock(_meshMutex)
    assertD(index < _pathfindPreprocess.size())
    assertD(_pathfindPreprocess.get(index).isSet())
    return _pathfindPreprocess.get(index)

const cMeshWithTrackedTransform<tMesh>*
def getSilhouetteRegionPartitioned(self, shape):
    index = shape.getPreprocessIndex()
    return _pathfindPreprocess.get(index).getPartitioned()
const cMeshWithTrackedTransform<tMesh>&
def refCircuitCombinationPartitioned(self, shape):
    index = shape.getPreprocessIndex()
    return _pathfindPreprocess.get(index).refCircuitCombinationPartitioned()
const cMeshWithTrackedTransform<tMesh>&
def refSmallConvexPartitioned(self, shape):
    index = shape.getPreprocessIndex()
    return *_pathfindPreprocess.get(index).getSmallConvexPartitioned()

void
def registerPath(self, path):
    cMutexLock lock(_meshMutex)
    _heldPaths.push_front(path)
    path.attachToMesh(cMesh(self), _heldPaths.begin())
void
def detachPath(self, heldNode):
    cMutexLock lock(_meshMutex)
    heldNode.erase()
void
def detachCollisionInfo(self, heldNode):
    cMutexLock lock(_meshMutex)
    heldNode.erase()


#bool
#cMesh::testPointCollision_Internal(
#                cQueryContext& qc,
#                iShape* shape,
#                iCollisionContext* context,
#                const cPosition &position,
#                tSigned32 agentToIgnore,
#                tSigned32& collidingAgent
#                )
#{
#    cShape* cs = static_cast<cShape*>(shape);
#    tSigned32 index = cs->getPreprocessIndex();
#    cInternalPosition p;
#    convertPosition(position, p);
#    if(_collisionPreprocess.get(index)->testPointCollision(p.f, p.p))
#    {
#        collidingAgent = -1;
#        return true;
#    }
#    if(_collisionPreprocess.get(index)->testPointCollision_SmallConvex(p.f, p.p))
#    {
#        collidingAgent = -1;
#        return true;
#    }
#
#    if(context)
#    {
#        cCollisionContext &cc=static_cast<cCollisionContext&>(*context);
#        cLocalisedConvexShapeSet &cp=cc.getCollisionPreprocessFor(qc, index);
#        if(agentToIgnore != -1)
#        {
#            return cp.testPointCollision_IgnoringOneAgent(p, agentToIgnore, collidingAgent);
#        }
#        else
#        {
#            return cp.testPointCollision(p, collidingAgent);
#        }
#    }
#    return false;
#}

bool
def testLineCollision_Internal(self, qc, shapeIndex, context, start, end):
    PROFILER_SCOPE("cMesh::testLineCollision_Internal")
    if _collisionPreprocess.get(shapeIndex).refLineTester_All().testCollision(qc, start, end):
        return True
    if context:
        INTERFACE_ASSERT(context.refMesh() == self)
        #        cHandle<cContextCollisionPreprocess> ccp = context->getCollisionPreprocessFor(qc, shapeIndex);
        cccp: "cCompoundContextCollisionPreprocess" = None
        context.addCollisionPreprocessFor(qc, shapeIndex, cccp)
        if cccp.testCollision(qc, start, end):
            return True
    return False

bool
def testLineCollision_Internal_ExceptSmallConvex(self, qc, shapeIndex, context, start, end):
    if _pathfindPreprocess.get(shapeIndex).refLineTester_NonSmallConvex().testCollision(qc, start, end):
        return True
    if context:
        INTERFACE_ASSERT(context.refMesh() == self)
        #        cHandle<cContextCollisionPreprocess> ccp = context->getCollisionPreprocessFor(qc, shapeIndex);
        cccp: "cCompoundContextCollisionPreprocess" = None
        context.addCollisionPreprocessFor(qc, shapeIndex, cccp)
        if cccp.testCollision(qc, start, end):
            return True
    return False

bool
def testLineCollision_XY_Internal(self, qc, shapeIndex, context, start, endP, endF):
    endF = getFaceForEndOfLine(start, endP)
    if not endF.valid():
        return True
    cInternalPosition end(endF, endP)
    if testLineCollision_Internal(qc, shapeIndex, context, start, end):
        return True
    return False
bool
def testLineCollision_XY_Internal_ExceptSmallConvex(self, qc, shapeIndex, context, start, endP, endF):
    endF = getFaceForEndOfLine(start, endP)
    if not endF.valid():
        return True
    cInternalPosition end(endF, endP)
    if testLineCollision_Internal_ExceptSmallConvex(qc, shapeIndex, context, start, end):
        return True
    return False

bool
def testForSnagsToSegmentEnd(self, qc, shapeIndex, context, segmentLine, approximation):
    if _pathfindPreprocess.get(shapeIndex).refLineTester_NonSmallConvex().testForSnagsToSegmentEnd(qc, segmentLine, approximation):
        return True
    if context:
        assertD(context.refMesh() == self)
        cccp: "cCompoundContextCollisionPreprocess" = None
        context.addCollisionPreprocessFor(qc, shapeIndex, cccp)
        if cccp.testForSnagsToSegmentEnd(qc, segmentLine, approximation):
            return True
    return False

bool
def testForSnagsToSegmentEnd(self, shape, context, segmentLine, approximation):
    shapeIndex = FromI(shape).getPreprocessIndex()
    ip: "cInternalPosition" = None
    convertPosition(approximation, ip)
    qc = enterQuery()
    result = testForSnagsToSegmentEnd( qc, shapeIndex, FromI(context), segmentLine, ip )
    exitQuery(qc)
    return result

void
def findShortestPath_Internal(self, qc, shape, context, start, goal, resultPath, resultIndices, queryCallBack):
    PROFILER_SCOPE("cMesh::findShortestPath_Internal")
    shapeIndex = shape.getPreprocessIndex()

    cccp: "cCompoundContextCollisionPreprocess" = None
    pp: "cHandle<cPathfindPreprocess>" = None
    cpp: "cHandle<cContextPathfindPreprocess>" = None

    if context:
        INTERFACE_ASSERT(context.refMesh() == self)
        context.getPathfindingPreprocessesFor(qc, shapeIndex, cccp, pp, cpp)
    else:
        pp = _pathfindPreprocess.get(shapeIndex)

    if pp.smallConvexWereSplit():
        beforePath: "list" = None
        beforeIndices = 0
        if context:
            pp.findShortestPath(qc, start, goal, cccp, *cpp, beforePath, beforeIndices, queryCallBack)
        else:
            pp.findShortestPath(qc, start, goal, beforePath, beforeIndices, queryCallBack)

        if beforePath.size() > 1 and pp.testPointCollision_SmallConvex(qc, beforePath.back().f, beforePath.back().p):
            beforePath.clear()
            if beforeIndices:
                del beforeIndices
                beforeIndices = 0

        resultIndices = 0
        if beforeIndices:
            resultIndices = list
        if context:
            pp.pushPathAroundSmallConvex(beforePath, beforeIndices, resultPath, resultIndices, cpp.refObstaclesAndSmallConvexOverlapped())
        else:
            pp.pushPathAroundSmallConvex(beforePath, beforeIndices, resultPath, resultIndices)
        del beforeIndices
    else:
        if context:
            INTERFACE_ASSERT(context.refMesh() == self)
            pp.findShortestPath( qc, start, goal, cccp, *cpp, resultPath, resultIndices, queryCallBack )
        else:
            pp.findShortestPath(qc, start, goal, resultPath, resultIndices, queryCallBack)

cCollisionInfo*
def newCollisionInfo(self, collidingAgent):
    cMutexLock lock(_meshMutex)
    _heldCollisionInfos.push_front(0)
    info = nSingletons.pathEngine().refCollisionInfoPool().get()
    info.init(cMesh(self), collidingAgent, _heldCollisionInfos.begin())
    _heldCollisionInfos.front() = info
    return info

float
def heightAtPointIn3DFace(self, f3DIndex, p):
    if _sectionIDs:
        terrainLayer = (*_sectionIDs)[f3DIndex]
        if terrainLayer >= 0 and terrainLayer < SizeL(_terrainCallBacks) and _terrainCallBacks[terrainLayer]:
            return _terrainCallBacks[terrainLayer].getHeightAt(p.getX(), p.getY())
    f3D = _mesh3D.faceAt(f3DIndex)
    return f3D.heightForF(p)
float
def heightAtPointIn3DFace(self, f3DIndex, x, y):
    if _sectionIDs:
        terrainLayer = (*_sectionIDs)[f3DIndex]
        if terrainLayer >= 0 and terrainLayer < SizeL(_terrainCallBacks) and _terrainCallBacks[terrainLayer]:
            xRounded = tSigned32(x)
            yRounded = tSigned32(y)
            x -= float(xRounded)
            y -= float(yRounded)
            return _terrainCallBacks[terrainLayer].getHeightAtWithPrecision(xRounded, yRounded, x, y)
    f3D = _mesh3D.faceAt(f3DIndex)
    return f3D.heightForF(x, y)


cHandle<tMeshCircuits>
def generateOldStyleBaseCircuitsForBaseObstacles(self):
    result = tMeshCircuits
    i: "tSigned32" = None
    for i in range(0, SizeL(_baseObstacles)):
        info = _baseObstacles[i]
        if info._costToTraverse != -1.:
            continue
        containedExternalFaces: "list" = None
        #        CircuitsForOverlappingPolygon(info._position, *info._shape, containedExternalFaces, *result);
        placedShape: "cConvexPoly" = None
        _baseObstacleShapes[i].offset(info._position.p, placedShape)
        CircuitsForOverlappingPolygon(info._position.f, placedShape, containedExternalFaces, *result)
        assertD(containedExternalFaces.empty())  #..... should be able to follow through to support this now
    return result

const cCollisionPreprocess&
def refCollisionPreprocess(self, index):
    return *_collisionPreprocess.get(index)
const cPathfindPreprocess&
def refPathfindPreprocess(self, index):
    return *_pathfindPreprocess.get(index)

tFace
def getFaceForEndOfLine(self, start, end):
    endF = start.f
    tLine line(start.p, end)
    crossed: "tEdge" = None
    while TraverseTowardsTarget_SI<tMesh>(endF, line, line.end(), crossed):
        pass  # TODO(snake): port the rest of this
    if endF.isExternal():
        endF.clear()
    return endF

tFace_3D
def getOverlappingFaceOn3DJustAfterStartOfEdge(self, e):
    cInfinitessimallyOffset_PointLike<tPoint> p(GetVertexPoint(e), GetEdgeAxis(e))
    cMeshElement<tMesh> on2D(e)
    on3D = _translation.translateElement(on2D, p)
    return on3D.getOverlappingFace()

const cOffMeshConnections&
def refOffMeshConnections(self):
    assertD(_offMeshConnections)
    return *_offMeshConnections
tUnsigned32
def lookupPenaltyForOffMeshConnection(self, index):
    assertD(_offMeshConnections)
    return _offMeshConnections.refConnection(index).penalty


cPosition
def translateFrom3D(self, f3D, x, y):
    tPoint p(x, y, WORLD_RANGE)
    f2D = _translation.translate(_mesh3D.faceAt(f3D), p)
    result: "cPosition" = None
    result.x = x
    result.y = y
    result.cell = f2D.index()
    return result

tSigned32
def getNumberOfInternalFacesIn2D(self):
    cMutexLock lock(_meshMutex)
    return _mesh2DInternalFaces

iAgent*
def placeAgent(self, cs, position):
    shape = nSingletons.pathEngine().newShape_Internal(cs)
    result = placeAgent(shape, position)
    del shape
    return result
iAgent*
def placeLargeStaticObstacle_Internal(self, placedShape, position):
    normalised: "cConvexPoly" = None
    placedShape.normalise(normalised)
    a = cAgent(cMesh(self), normalised, position)
    cMutexLock lock(_heldAgentsMutex)
    a.setIndexInMesh(_heldAgents.reuseOrPushBack(a))
    return a

void
def getRange(self, bottomLeft, topRight):
    cMutexLock lock(_meshMutex)
    v = _mesh2D.beginVertex()
    bottomLeft = GetVertexPoint(v)
    topRight = bottomLeft
    while (v += 1).valid():
        p = GetVertexPoint(v)
        bottomLeft.updateAsMinimumBound(p)
        topRight.updateAsMaximumBound(p)

void
def attachBaseObstacles(self, baseObstacleShapes, baseObstacleInfos):
    assertD(_baseObstacleShapes.empty())
    assertD(_baseObstacles.empty())
    _baseObstacleShapes.swap(baseObstacleShapes)
    _baseObstacles.swap(baseObstacleInfos)
    ShrinkToFit(_baseObstacleShapes)
    ShrinkToFit(_baseObstacles)

void
def attachNamedObstacles(self, namedObstacleIDs, namedObstacleShapes, namedObstacleInfos):
    assertD(_namedObstacleIDs.empty())
    assertD(_namedObstacleShapes.empty())
    assertD(_namedObstacles.empty())
    _namedObstacleIDs.swap(namedObstacleIDs)
    _namedObstacleShapes.swap(namedObstacleShapes)
    _namedObstacles.swap(namedObstacleInfos)
    ShrinkToFit(_namedObstacleIDs)
    ShrinkToFit(_namedObstacleShapes)
    ShrinkToFit(_namedObstacles)

void
def attachAnchors(self, anchorIDs, anchorPositions, anchorOrientations):
    assertD(_anchorIDs.empty())
    assertD(_anchorPositions.empty())
    assertD(_anchorOrientations.empty())
    _anchorIDs.swap(anchorIDs)
    _anchorPositions.swap(anchorPositions)
    _anchorOrientations.swap(anchorOrientations)
    ShrinkToFit(_anchorIDs)
    ShrinkToFit(_anchorPositions)
    ShrinkToFit(_anchorOrientations)

bool
def hasOffMeshConnections(self):
    cMutexLock lock(_meshMutex)
    return not _offMeshConnections.empty()

bool
def hasBaseSurfaceTypeCosts(self):
    cMutexLock lock(_meshMutex)
    return not _baseSurfaceTypeCosts.empty()

tSigned32
def lookup3DFaceInSectionWithCoords(self, sectionID, horizontalCoords, verticalCoords):
    cMutexLock lock(_meshMutex)
    if sectionID != -1 and not _sectionIDs:
        return -1
    tPoint p0(horizontalCoords[0], horizontalCoords[1], WORLD_RANGE)
        segments = _partitioning.queryFacesPotentiallyStabbed(p0, _partitioningResultsBuffer.front())
        i: "tSigned32" = None
        for i in range(0, segments):
            f3DIndex = _partitioningResultsBuffer[i]
            if sectionID != -1 and (*_sectionIDs)[f3DIndex] != sectionID:
                continue
            f3D = _mesh3D.faceAt(f3DIndex)
            e = tMesh_3D.beginEdge(f3D)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if GetVertexPoint(e) != p0:
                    continue
                if e._z != verticalCoords[0]:
                    continue
                # matched first vertex
                # check remaining two
                tPoint p1(horizontalCoords[2], horizontalCoords[3], WORLD_RANGE)
                e += 1
                if GetVertexPoint(e) != p1:
                    break
                if e._z != verticalCoords[1]:
                    break
                tPoint p2(horizontalCoords[4], horizontalCoords[5], WORLD_RANGE)
                e += 1
                if GetVertexPoint(e) != p2:
                    break
                if e._z != verticalCoords[2]:
                    break
                # found matching tri
                return f3DIndex
            while e.toNextInFace():
                pass  # TODO(snake): port the rest of this
        return -1
