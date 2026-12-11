# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cMeshFederation.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/cMeshFederation.cpp` (1067 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.cMeshFederation import *  # noqa: F403 (it is fine)
from interface.cPathEngine import *  # noqa: F403 (it is fine)
from interface.cContentChunkInstance import *  # noqa: F403 (it is fine)
from interface.Singletons import *  # noqa: F403 (it is fine)
from RepresentedRegionOverlaps import *  # noqa: F403 (it is fine)
from HorizontallyOffsetFVM import *  # noqa: F403 (it is fine)
from HorizontallyOffsetAnchorsAndShapes import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.Export import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.SaveSourceContent import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.CopyMesh3DPart import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.ValidateMesh_Import import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.PlaneEquation import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.FaceBounds import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Bounds import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseToSimpleDOM import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.SimpleDOM import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.StandardXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.TokenisedXMLOutputStream import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

class cTerrainStandinForRange(iFaceVertexMesh):
    self._range: "cHorizontalRange" = None

    # public:  (we are all consenting adults here)

    def __init__(self, range):
        def _range(self, range):
            pass  # TODO(snake): port the rest of this

    # interface for iFaceVertexMesh

    def faces(self) -> "tSigned32":
        return 2
    def vertices(self) -> "tSigned32":
        return 4
    def vertexIndex(self, face, vertexInFace) -> "tSigned32":
        if face == 0:
            return vertexInFace
        match vertexInFace:
            case 0:
                return 3
            case 1:
                return 2
            case _:
                return 1
    def vertexX(self, vertex) -> "tSigned32":
        if vertex > 1:
            return _range.maxX + 1
        return _range.minX - 1
    def vertexY(self, vertex) -> "tSigned32":
        if vertex & 1:
            return _range.maxY + 1
        return _range.minY - 1
    def vertexZ(self, vertex) -> "float":
        return 0.
    def faceAttribute(self, face, attributeIndex) -> "tSigned32":
        if attributeIndex == PE_FaceAttribute_SectionID:
            return 0  # mark all faces as sectionID == 0 (first terrain layer)
        return -1

void: "static" = None
def AddRange(addTo, toAdd):
    if toAdd.minX < addTo.minX:
        addTo.minX = toAdd.minX
    if toAdd.minY < addTo.minY:
        addTo.minY = toAdd.minY
    if toAdd.maxX > addTo.maxX:
        addTo.maxX = toAdd.maxX
    if toAdd.maxY > addTo.maxY:
        addTo.maxY = toAdd.maxY

void: "static" = None
def AdjustMeshForTileOrigin(mesh, centreX, centreY):
    v = mesh.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        v._x -= centreX
        v._y -= centreY
    while (v += 1).valid():
        pass  # TODO(snake): port the rest of this

    # the root postions for the resulting copied obstacles will need to be remapped later
    void: "static" = None
def CopyObstacles_AddFacesIfNecessary(obstacles, shapes, ids, minX, minY, maxX, maxY, worldMesh, mesh3DResult, faceRemap, copiedObstacles, copiedShapes, copiedIDs):
    tPoint rrMin(minX, minY, WORLD_RANGE)
    tPoint rrMax(maxX, maxY, WORLD_RANGE)
    assertD(obstacles.size() == shapes.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(obstacles)):
        p = obstacles[i]._position.p
        tPoint minimum, maximum
        shapes[i].getBounds(minimum, maximum)
        minimum += p
        maximum += p
        if not BoundsOverlap_Inclusive(rrMin, rrMax, minimum, maximum):
            continue

        # this obstacle overlaps represented range

        pos: "cPosition" = None
        worldMesh.convertPosition(obstacles[i]._position, pos)
        fIndex = worldMesh.get3DFaceAtPosition(pos)
        if faceRemap[fIndex] == -1:
            # face for obstacle root has not been copied yet
            # i.e. this face does not overlap the represented region
            # copy the face now so that we can root the obstacle at the same position on the copied mesh
            AddFaceToCopiedMesh3DPart(tMesh_3D&(worldMesh.ref3D()), fIndex, mesh3DResult, faceRemap)

        # copy entries

        copiedObstacles.push_back(obstacles[i])
        copiedShapes.push_back(shapes[i])
        if ids:
            assertD(copiedIDs)
            copiedIDs.push_back((*ids)[i])

# postions for the resulting copied anchors will need to be remapped later
void: "static" = None
def CopyAnchors(ids, positions, orientations, minX, minY, maxX, maxY, copiedIDs, copiedPositions, copiedOrientations):
    tPoint rrMin(minX, minY, WORLD_RANGE)
    tPoint rrMax(maxX, maxY, WORLD_RANGE)
    assertD(ids.size() == positions.size())
    assertD(ids.size() == orientations.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(ids)):
        p = tPoint(positions[i].x, positions[i].y, WORLD_RANGE)
        if not p.insideOrOnBounds(rrMin, rrMax):
            continue

        # this anchor is inside the represented range

        # copy entries

        copiedIDs.push_back(ids[i])
        copiedPositions.push_back(positions[i])
        copiedOrientations.push_back(orientations[i])


void: "static" = None
def AdjustAndRemapCopiedObstaclePositions(worldMesh, faceRemap, centreX, centreY, targetMesh, obstacles):
    i: "tSigned32" = None
    for i in range(0, SizeL(obstacles)):
        pos: "cPosition" = None
        worldMesh.convertPosition(obstacles[i]._position, pos)
        fIndex = worldMesh.get3DFaceAtPosition(pos)
        remappedFIndex = faceRemap[fIndex]
        assertD(remappedFIndex != -1)

        p = obstacles[i]._position.p
        x = p.getX() - centreX
        y = p.getY() - centreY
        p = tPoint(x, y, WORLD_RANGE)

        remappedPos = targetMesh.translateFrom3D(remappedFIndex, p.getX(), p.getY())
        targetMesh.convertPosition(remappedPos, obstacles[i]._position)

void: "static" = None
def AdjustAndRemapCopiedAnchorPositions(worldMesh, faceRemap, centreX, centreY, targetMesh, positions):
    i: "tSigned32" = None
    for i in range(0, SizeL(positions)):
        fIndex = worldMesh.get3DFaceAtPosition(positions[i])
        remappedFIndex = faceRemap[fIndex]
        assertD(remappedFIndex != -1)

        positions[i].x -= centreX
        positions[i].y -= centreY

        positions[i] = targetMesh.translateFrom3D(remappedFIndex, positions[i].x, positions[i].y)

void: "static" = None
def RepresentedRegionRange_OneAxis(start, tileSize, tilesAcross, overlap, testStart, testEnd, firstOverlapped, lastOverlapped):
    # test range must be completely within world range
    assertD(testStart >= start)
    assertD(testEnd < start + tileSize * tilesAcross)

    startOffset = testStart - start - overlap
    firstOverlapped = startOffset / tileSize
    if firstOverlapped >= tilesAcross - 1:
        firstOverlapped = tilesAcross - 1
        lastOverlapped = firstOverlapped
        return
    lastOverlapped = firstOverlapped
    while 1:
        if lastOverlapped + 1 == tilesAcross:
            return
        nextRepresentedRegionStart = start + (lastOverlapped + 1) * tileSize - overlap
        if testEnd <= nextRepresentedRegionStart:
            return
        lastOverlapped += 1

void
def pushBackSubsets(self, bottomLeft, topRight, result):
    tSigned32 xFirst, xLast, yFirst, yLast
    RepresentedRegionRange_OneAxis(_startX, _tileSize, _tilesInX, _overlap, bottomLeft.getX(), topRight.getX(), xFirst, xLast)
    RepresentedRegionRange_OneAxis(_startY, _tileSize, _tilesInY, _overlap, bottomLeft.getY(), topRight.getY(), yFirst, yLast)
    for y in range(yFirst, yLast + 1):
        for x in range(xFirst, xLast + 1):
            result.pushBackInLastSubVector(y * _tilesInX + x)
            result.pushBackInLastSubVector(-1)

void
def buildSubsetsLookup(self, worldMesh, result):
    PROFILER_CHANGES("cMeshFederation::buildSubsetsLookup")
    f = worldMesh.ref3D().beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result.pushBackSubVector()
        tPoint bottomLeft, topRight
        GetFaceBounds<tMesh_3D>(f, bottomLeft, topRight)
        pushBackSubsets(bottomLeft, topRight, result)
    while not (f += 1).isExternal():

        for i in range(0, _tiles):
            facesInTile = 0
            for j in range(0, result.size()):
                while True:  # was: for(tSigned32 k = 0; k != result.subVectorSize(j); k += 2)  TODO(snake): figure out what this loop does
                    if result[j][k] != i:
                        continue
                    result[j][k + 1] = facesInTile += 1

bool
def isInHandledRegion_Local(self, tileIndex, x, y):
    range: "cHorizontalRange" = None
    getHandledRegion_Local(tileIndex, range)
    return x >= range.minX and x <= range.maxX and y >= range.minY and y <= range.maxY

void
def doSave(self, xos):
    xos.openElement("federation")
    xos.addAttribute("majorRelease", MajorRelease())
    xos.addAttribute("minorRelease", MinorRelease())
    xos.addAttribute("startX", _startX)
    xos.addAttribute("startY", _startY)
    xos.addAttribute("width", _width)
    xos.addAttribute("height", _height)
    xos.addAttribute("tileSize", _tileSize)
    xos.addAttribute("overlap", _overlap)
    if _translatesBySectionID:
        xos.addAttribute("translatesBySectionID", "true")
    xos.closeElement("federation")

void
def constructorCommon(self):
    _wrapper = 0
    _translatesBySectionID = False
    _tilesInX = _width / _tileSize
    if _tilesInX * _tileSize != _width:
        _tilesInX += 1
    _tilesInY = _height / _tileSize
    if _tilesInY * _tileSize != _height:
        _tilesInY += 1
    _tiles = _tilesInX * _tilesInY


def __init__(self, worldRange, tileSize, overlap, heldNode):
    _tileSize(tileSize),
_overlap(overlap)
    _heldNode = heldNode
    _startX = worldRange.minX
    _startY = worldRange.minY
    _width = worldRange.maxX - _startX
    _height = worldRange.maxY - _startY
    assertD(_width >= 0)
    assertD(_height >= 0)
    if _width == 0:
        _width += 1
    if _height == 0:
        _height += 1
    assertD(_tileSize > 0)
    constructorCommon()
    _translatesBySectionID = True

def __init__(self, worldMesh, tileSize, overlap, tileGeneratedCallBack, heldNode):
    _tileSize(tileSize),
_overlap(overlap)
    PROFILER_SCOPE("cMeshFederation::cMeshFederation (from world mesh) top")
    if worldMesh.hasOffMeshConnections():
        Error("NonFatal", "buildMeshFederation_FromWorldMesh() called with a world mesh with off-mesh connections." "  These are not currently supported by the tile mesh generation process, and will not be copied through to the generated tile meshes.")
    if worldMesh.hasBaseSurfaceTypeCosts():
        Error("NonFatal", "buildMeshFederation_FromWorldMesh() called with a world mesh with burnt-in 'surface-type traversal costs'." "  These are not currently supported by the tile mesh generation process, and will not be copied through to the generated tile meshes.")

    # construct the mesh federation object itself

    _heldNode = heldNode
    tPoint bottomLeft, topRight
    worldMesh.getRange(bottomLeft, topRight)
    _startX = bottomLeft.getX()
    _startY = bottomLeft.getY()
    _width = topRight.getX() - _startX
    _height = topRight.getY() - _startY
    assertD(_width > 0)
    assertD(_height > 0)
    assertD(_tileSize > 0)
    constructorCommon()

    # build the tile meshes

    subsetsLookup: "cCollapsedVectorVector<tSigned32>" = None
    buildSubsetsLookup(worldMesh, subsetsLookup)

    list faceRemap(worldMesh.getNumberOf3DFaces())
    copiedBaseObstacles: "list" = None
    copiedBaseObstacleShapes: "list" = None
    copiedNamedObstacles: "list" = None
    copiedNamedObstacleShapes: "list" = None
    copiedNamedObstacleIDs: "list" = None
    copiedAnchorIDs: "list" = None
    copiedAnchorPositions: "list" = None
    copiedAnchorOrientations: "list" = None

    for tileIndex in range(0, size()):
        PROFILER_SCOPE("cMeshFederation::cMeshFederation tile loop, copy mesh 3d part")

        tileMesh: "iMesh" = None

        mesh3D: "tMesh_3D" = None
        CopyMesh3DPart(tMesh_3D&(worldMesh.ref3D()), subsetsLookup, tileIndex, mesh3D, faceRemap)
        if mesh3D.empty():
            continue

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, copy obstacles and anchors")
            rr: "cHorizontalRange" = None
            getRepresentedRegion_World(tileIndex, rr)

            copiedBaseObstacles.resize(0)
            copiedBaseObstacleShapes.resize(0)
            CopyObstacles_AddFacesIfNecessary( worldMesh.refBaseObstacles(), worldMesh.refBaseObstacleShapes(), 0, rr.minX, rr.minY, rr.maxX, rr.maxY, worldMesh, mesh3D, faceRemap, copiedBaseObstacles, copiedBaseObstacleShapes, 0 )

            copiedNamedObstacles.resize(0)
            copiedNamedObstacleShapes.resize(0)
            copiedNamedObstacleIDs.resize(0)
            CopyObstacles_AddFacesIfNecessary( worldMesh.refNamedObstacles(), worldMesh.refNamedObstacleShapes(), worldMesh.refNamedObstacleIDs(), rr.minX, rr.minY, rr.maxX, rr.maxY, worldMesh, mesh3D, faceRemap, copiedNamedObstacles, copiedNamedObstacleShapes, copiedNamedObstacleIDs )

            copiedAnchorIDs.resize(0)
            copiedAnchorPositions.resize(0)
            copiedAnchorOrientations.resize(0)
            CopyAnchors( worldMesh.refAnchorIDs(), worldMesh.refAnchorPositions(), worldMesh.refAnchorOrientations(), rr.minX, rr.minY, rr.maxX, rr.maxY, copiedAnchorIDs, copiedAnchorPositions, copiedAnchorOrientations )

        # generate 3d face data channels as necessary

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, generate data channels")

        surfaceTypes = 0
        sectionIDs = 0
        userData = 0
        for i in range(0, SizeL(faceRemap)):
            remappedF = faceRemap[i]
            if remappedF == -1:
                continue
            surfaceType = worldMesh.get3DFaceAttribute(i, PE_FaceAttribute_SurfaceType)
            if surfaceType != 0:
                if not surfaceTypes:
                    surfaceTypes = list(mesh3D.faces(), 0)
                (*surfaceTypes)[remappedF] = surfaceType
            sectionID = worldMesh.get3DFaceAttribute(i, PE_FaceAttribute_SectionID)
            if sectionID != -1:
                if not sectionIDs:
                    sectionIDs = list(mesh3D.faces(), -1)
                (*sectionIDs)[remappedF] = sectionID
            userDataValue = worldMesh.get3DFaceAttribute(i, PE_FaceAttribute_UserData)
            if userDataValue != 0:
                if not userData:
                    userData = list(mesh3D.faces(), 0)
                (*userData)[remappedF] = userDataValue

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, adjust mesh")

        tSigned32 centreX, centreY
        getTileCentre(tileIndex, centreX, centreY)
        AdjustMeshForTileOrigin(mesh3D, centreX, centreY)

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, finalise tile mesh")

        AddExternalFaces(mesh3D)
        mesh3D.consolidate()
        assertD(ValidateMesh_Import(mesh3D))
        CalculatePlaneEquations(mesh3D)

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, constructMeshFrom3D")

        tileMesh = nSingletons.pathEngine().constructMeshFrom3D(mesh3D, surfaceTypes, sectionIDs, userData, 0)
        tileMeshC = cMesh(tileMesh)

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, adjust, remap attach")

        AdjustAndRemapCopiedObstaclePositions(worldMesh, faceRemap, centreX, centreY, *tileMeshC, copiedBaseObstacles)
        AdjustAndRemapCopiedObstaclePositions(worldMesh, faceRemap, centreX, centreY, *tileMeshC, copiedNamedObstacles)
        AdjustAndRemapCopiedAnchorPositions(worldMesh, faceRemap, centreX, centreY, *tileMeshC, copiedAnchorPositions)
        tileMeshC.attachBaseObstacles(copiedBaseObstacleShapes, copiedBaseObstacles)
        tileMeshC.attachNamedObstacles(copiedNamedObstacleIDs, copiedNamedObstacleShapes, copiedNamedObstacles)
        tileMeshC.attachAnchors(copiedAnchorIDs, copiedAnchorPositions, copiedAnchorOrientations)

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, construct represented region overlaps")

        overlaps = cRepresentedRegionOverlaps(subsetsLookup, tileIndex)
        tileMeshC.attachRepresentedRegionOverlaps(overlaps)

        PROFILER_CHANGES("cMeshFederation::cMeshFederation tile loop, callback")
        tileGeneratedCallBack.tileGenerated(tileIndex, tileMesh)

def __init__(self, format, dataBuffer, bufferSize, heldNode):
    _heldNode = heldNode
    doc: "cSimpleDOM" = None
    ParseToSimpleDOM(format, dataBuffer, bufferSize, doc)
    assertD(doc.name() == "federation")
    _startX = doc.attributeAsLong("startX")
    _startY = doc.attributeAsLong("startY")
    _width = doc.attributeAsLong("width")
    _height = doc.attributeAsLong("height")
    _tileSize = doc.attributeAsLong("tileSize")
    _overlap = doc.attributeAsLong("overlap")
    constructorCommon()
    _translatesBySectionID = doc.attributeAsBoolWithDefault("translatesBySectionID", False)

def __del__(self):
    assertD(not _heldNode.valid())


# iMeshFederation

void
def destroy(self):
    INTERFACE_ASSERT(_heldNode.valid())
    if _wrapper:
        _wrapper.destroy_APIObjectWrapper()
    nSingletons.pathEngine().lockHeldFederations()
    _heldNode.eraseAndSetInvalid()
    nSingletons.pathEngine().unlockHeldFederations()
    del self

void
def save(self, format, outputStream):
    INTERFACE_ASSERT(strcmp(format, "tok") == 0 or strcmp(format, "xml") == 0)
    if strcmp(format, "tok") == 0:
        enumerator: "cElementAndAttributeEnumerator" = None
        doSave(enumerator)
        enumerator.writeTo(*outputStream)
        cTokenisedXMLOutputStream xos(enumerator, *outputStream)
        doSave(xos)
        return
    cStandardXMLOutputStream os(*outputStream)
    doSave(os)

tSigned32
def size(self):
    return _tiles

bool
def coordinatesAreInsideRange(self, x, y):
    return x >= _startX and (x - _startX) < _width and y >= _startY and (y - _startY) < _height
tSigned32
def tileForQuery(self, queryStartX, queryStartY):
    INTERFACE_ASSERT(coordinatesAreInsideRange(queryStartX, queryStartY))
    tileX = (queryStartX - _startX) / _tileSize
    tileY = (queryStartY - _startY) / _tileSize
    return tileY * _tilesInX + tileX

void
def getTileCentre(self, tileIndex, centreX, centreY):
    assertD(tileIndex >= 0 and tileIndex < _tiles)
    tileY = tileIndex / _tilesInX
    tileX = tileIndex - (tileY * _tilesInX)
    centreX = _startX + tileX * _tileSize + _tileSize / 2
    centreY = _startY + tileY * _tileSize + _tileSize / 2
void
def getHandledRegion_World(self, tileIndex, result):
    assertD(tileIndex >= 0 and tileIndex < _tiles)
    tileY = tileIndex / _tilesInX
    tileX = tileIndex - (tileY * _tilesInX)
    result.minX = _startX + tileX * _tileSize
    result.minY = _startY + tileY * _tileSize
    # region x and y end are last integer value in the region
    result.maxX = _startX + (tileX + 1) * _tileSize - 1
    result.maxY = _startY + (tileY + 1) * _tileSize - 1
void
def getRepresentedRegion_World(self, tileIndex, result):
    assertD(tileIndex >= 0 and tileIndex < _tiles)
    tileY = tileIndex / _tilesInX
    tileX = tileIndex - (tileY * _tilesInX)
    result.minX = _startX + tileX * _tileSize - _overlap
    result.minY = _startY + tileY * _tileSize - _overlap
    # region x and y end are last integer value in the region
    result.maxX = _startX + (tileX + 1) * _tileSize + _overlap - 1
    result.maxY = _startY + (tileY + 1) * _tileSize + _overlap - 1
    # resulting overlapping region is then clipped to world bounds
    if result.minX < _startX:
        result.minX = _startX
    if result.maxX > _startX + _width:
        result.maxX = _startX + _width
    if result.minY < _startY:
        result.minY = _startY
    if result.maxY > _startY + _height:
        result.maxY = _startY + _height

void
def getHandledRegion_Local(self, tileIndex, result):
    getHandledRegion_World(tileIndex, result)
    tSigned32 centreX, centreY
    getTileCentre(tileIndex, centreX, centreY)
    result.minX -= centreX
    result.minY -= centreY
    result.maxX -= centreX
    result.maxY -= centreY
void
def getRepresentedRegion_Local(self, tileIndex, result):
    getRepresentedRegion_World(tileIndex, result)
    tSigned32 centreX, centreY
    getTileCentre(tileIndex, centreX, centreY)
    result.minX -= centreX
    result.minY -= centreY
    result.maxX -= centreX
    result.maxY -= centreY

cPosition
def translatePosition(self, fromMeshIndex, fromMesh, toMeshIndex, toMesh, fromPosition):
    INTERFACE_ASSERT(fromMesh)
    INTERFACE_ASSERT(toMesh)
    INTERFACE_ASSERT(fromMeshIndex >= 0 and fromMeshIndex < _tiles)
    INTERFACE_ASSERT(toMeshIndex >= 0 and toMeshIndex < _tiles)
    INTERFACE_ASSERT(fromMesh.positionIsValid(fromPosition))
    #.... also check somehow that from and to meshes actually match the meshes generated at the corresponding indices in this federation

    if toMeshIndex == fromMeshIndex:
        return fromPosition
    tSigned32 fromCentreX, fromCentreY
    tSigned32 toCentreX, toCentreY
    getTileCentre(fromMeshIndex, fromCentreX, fromCentreY)
    getTileCentre(toMeshIndex, toCentreX, toCentreY)
    translatedX = fromPosition.x + fromCentreX - toCentreX
    translatedY = fromPosition.y + fromCentreY - toCentreY

    INTERFACE_ASSERT(isInHandledRegion_Local(toMeshIndex, translatedX, translatedY))

    fromMeshC = cMesh(fromMesh)
    fromFace3D = fromMesh.get3DFaceAtPosition(fromPosition)

    toFace3D: "tSigned32" = None
    if _translatesBySectionID:
        section = fromMesh.get3DFaceAttribute(fromFace3D, PE_FaceAttribute_SectionID)
        INTERFACE_CHECK(section != -1, "The mesh passed into iMeshFederation::translatePosition() doesn't look it was generated as a federation tile mesh.")
        if section == 0:
            result = toMesh.positionInSection(0, translatedX, translatedY)
            if result.cell == -1:
                Error("NonFatal", "iMeshFederation::translatePosition() - Bad overlap. Translation failed. Returning an explicitly invalid position.")
            return result
        translatedHorizontalCoords = [None] * 6  # was tSigned32[6]
        verticalCoords = [None] * 3  # was float[3]
        v: "tSigned32" = None
        for v in range(0, 3):
            fromMesh.get3DFaceVertex(fromFace3D, v, translatedHorizontalCoords[v * 2], translatedHorizontalCoords[v * 2 + 1], verticalCoords[v])
            translatedHorizontalCoords[v * 2] += fromCentreX - toCentreX
            translatedHorizontalCoords[v * 2 + 1] += fromCentreY - toCentreY
        toMeshC = FromI(toMesh)
        toFace3D = toMeshC.lookup3DFaceInSectionWithCoords(section, translatedHorizontalCoords, verticalCoords)
    else:
        overlaps = fromMeshC.getRepresentedRegionOverlaps()
        INTERFACE_CHECK(overlaps, "iMeshFederation::translatePosition() called with a mesh instance not generated for a mesh federation")
        toFace3D = overlaps.lookupOverlappedFace(fromFace3D, toMeshIndex)
    if toFace3D == -1:
        Error("NonFatal", "iMeshFederation::translatePosition() - Bad overlap. Translation failed. Returning an explicitly invalid position.")
        return cPosition()
    return cMesh(toMesh).translateFrom3D(toFace3D, translatedX, translatedY)


void
def getRepresentedRegionsOverlapped(self, queryRange, resultsBuffer, numberOverlapped):
    clippedRange = queryRange
    if clippedRange.minX < _startX:
        clippedRange.minX = _startX
    if clippedRange.minY < _startY:
        clippedRange.minY = _startY
    if clippedRange.maxX > _startX + _width:
        clippedRange.maxX = _startX + _width
    if clippedRange.maxY > _startY + _height:
        clippedRange.maxY = _startY + _height
    numberOverlapped = 0
    tSigned32 xFirst, xLast, yFirst, yLast
    RepresentedRegionRange_OneAxis(_startX, _tileSize, _tilesInX, _overlap, clippedRange.minX, clippedRange.maxX, xFirst, xLast)
    RepresentedRegionRange_OneAxis(_startY, _tileSize, _tilesInY, _overlap, clippedRange.minY, clippedRange.maxY, yFirst, yLast)
    for y in range(yFirst, yLast + 1):
        for x in range(xFirst, xLast + 1):
            resultsBuffer[numberOverlapped += 1] = y * _tilesInX + x

iMesh*
def buildTileMeshFromContent(self, tileIndex, instancePointers, numberOfInstances, options, os):
    # #ifndef PATHENGINE_FULL_RELEASE  (preprocessor? i barely know her)
    if True:  # scoped block (python does not have those, so here is an if)
        i: "tSigned32" = None
        for i in range(0, numberOfInstances):
            if not instancePointers[i].getContentChunk().hasGroundComponent():
                continue
            mesh = *instancePointers[i].getGroundPointer()
            f: "tSigned32" = None
            for f in range(0, mesh.faces()):
                if mesh.faceAttribute(f, PE_FaceAttribute_MarksPortal) == 1:
                    Error("NonFatal", "buildTileMeshFromContent() - Non-terrain portals are not allowed. Aborting, returning zero.")
                    return 0
                if mesh.faceAttribute(f, PE_FaceAttribute_SectionID) == 0:
                    Error("NonFatal", "buildTileMeshFromContent() - Terrain stand-in geometry is generated by this method, and should not be passed in. Aborting, returning zero.")
                    return 0
        dict sectionIDCount
        for i in range(0, numberOfInstances):
            if not instancePointers[i].getContentChunk().hasGroundComponent():
                continue
            sectionID = FromI(instancePointers[i]).getSectionID()
            if sectionID == -1:
                Error("NonFatal", "buildTileMeshFromContent() - Content chunk instance encountered with sectionID set to -1. Aborting, returning zero.")
                return 0
            if sectionID == 0:
                Error("NonFatal", "buildTileMeshFromContent() - Content chunk instance encountered with sectionID set to 0. This value is reserved for terrain stand-in geometry. Aborting, returning zero.")
                return 0
            if sectionIDCount[sectionID] > 0:
                Error("NonFatal", "buildTileMeshFromContent() - Content chunk instance sectionID values are not unique. Aborting, returning zero.")
                return 0
            sectionIDCount += 1[sectionID]
    # #endif

    representedRegion: "cHorizontalRange" = None
    getRepresentedRegion_World(tileIndex, representedRegion)

    footprintsRange = representedRegion

    i: "tSigned32" = None
    for i in range(0, numberOfInstances):
        if FromI(instancePointers[i]).hasGroundFootprint():
            footprintRange: "cHorizontalRange" = None
            FromI(instancePointers[i]).getGroundFootprintRange(footprintRange)
            AddRange(footprintsRange, footprintRange)

    cTerrainStandinForRange terrain(footprintsRange)

    list offsetGeometryObjects

    tSigned32 centreX, centreY
    getTileCentre(tileIndex, centreX, centreY)
    for i in range(0, numberOfInstances):
        if instancePointers[i].getContentChunk().hasGroundComponent():
            offsetGeometryObjects.push_back(cHorizontallyOffsetFVM(instancePointers[i].getGroundPointer(), -centreX, -centreY))
    offsetGeometryObjects.push_back(cHorizontallyOffsetFVM(terrain, -centreX, -centreY))

    mesh3D: "tMesh_3D" = None
    surfaceTypes: "list" = None
    sectionIDs: "list" = None
    userData: "list" = None
    exportOptions: "cExportOptions" = None

        value: "char" = None
        value = GetValueForAttribute(options, "filterFacesWithSlopeAbove")
        if value:
            Error("Warning", "'filterFacesWithSlopeAbove' attribute ignored in iMeshFederation::buildTileMeshFromContent()")
        value = GetValueForAttribute(options, "optimiseWithThreshold")
        if value:
            Error("Warning", "'optimiseWithThreshold' attribute ignored in iMeshFederation::buildTileMeshFromContent()")
        layers = ValueAsLongWithDefault(options, "numberOfTerrainLayers", 1)
        if layers != 1:
            Error("Warning", "'numberOfTerrainLayers' attribute forced to 1 iMeshFederation::buildTileMeshFromContent()")
        value = ValueAsBoolWithDefault(options, "explicitlyManagedEdgeConnections", True)
        if value != True:
            Error("Warning", "'explicitlyManagedEdgeConnections' attribute forced to true iMeshFederation::buildTileMeshFromContent()")
        exportOptions.explicitlyManagedEdgeConnections = True

    if os:
        list offsetAnchorsAndShapes
        for i in range(0, numberOfInstances):
            if not instancePointers[i].getContentChunk().hasAnchorsAndShapesComponent():
                continue
            sectionID = FromI(instancePointers[i]).getSectionID()
            prefix: "std.ostringstream" = None
            prefix << sectionID << ':'
            offsetAnchorsAndShapes.push_back(cHorizontallyOffsetAnchorsAndShapes(instancePointers[i].getAnchorsAndShapesPointer(), -centreX, -centreY))

        enumerator: "cElementAndAttributeEnumerator" = None
        SaveSourceContent(offsetGeometryObjects, offsetAnchorsAndShapes, enumerator)
        enumerator.writeTo(*os)
        cTokenisedXMLOutputStream xos(enumerator, *os)
        SaveSourceContent(offsetGeometryObjects, offsetAnchorsAndShapes, xos)

        for i in range(0, SizeL(offsetAnchorsAndShapes)):
            del offsetAnchorsAndShapes[i]

    completedSuccessfully = PerformContentProcessing( offsetGeometryObjects, exportOptions, False, 0., 0., 1, options, mesh3D, surfaceTypes, sectionIDs, userData )

    for i in range(0, SizeL(offsetGeometryObjects)):
        del offsetGeometryObjects[i]

    if not completedSuccessfully:
        return 0

    tileMesh = nSingletons.pathEngine().constructMeshFrom3D(mesh3D, surfaceTypes, sectionIDs, userData, options)

    for i in range(0, numberOfInstances):
        if not instancePointers[i].getContentChunk().hasAnchorsAndShapesComponent():
            continue
        sectionID = FromI(instancePointers[i]).getSectionID()
        prefix: "std.ostringstream" = None
        prefix << sectionID << ':'
        cHorizontallyOffsetAnchorsAndShapes offsetAnchorsAndShapes(instancePointers[i].getAnchorsAndShapesPointer(), -centreX, -centreY)
        AddAnchorsAndPinnedShapes(nSingletons.pathEngine(), tileMesh, offsetAnchorsAndShapes, prefix.str().c_str(), 1)

    return tileMesh
