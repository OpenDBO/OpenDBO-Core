# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/Export.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/Export.cpp` (389 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Export import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from ResolveAnchors import *  # noqa: F403 (it is fine)
from AddShapes import *  # noqa: F403 (it is fine)
from FaceVertexToMesh3D import *  # noqa: F403 (it is fine)
from ConnectConnectingEdges import *  # noqa: F403 (it is fine)
from ConnectConnectingEdges_Exact import *  # noqa: F403 (it is fine)
from ConnectingEdgeInfo import *  # noqa: F403 (it is fine)
from CutExternalShape import *  # noqa: F403 (it is fine)
from RemoveInlineExternalVertices import *  # noqa: F403 (it is fine)
from ConnectPortals import *  # noqa: F403 (it is fine)
from ExternalShapeInfo import *  # noqa: F403 (it is fine)
from iFaceIsOnTerrainCallBack import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.ValidateMesh_Import import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.PlaneEquation import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

using list

class cMappedAttributesEqualCallBack(iFacesCanBeJoinedCallBack):
    const vector<const iFaceVertexMesh*>& _meshes
    const vector<std.pair<tSigned32, tSigned32> >& _faceMappings

    # public:  (we are all consenting adults here)

    def __init__(self, meshes, faceMappings):
        _meshes(meshes),
    def _faceMappings(self, faceMappings):
        pass  # TODO(snake): port the rest of this

    def facesCanBeJoined(self, e) -> "bool":
        assertD(not e.face().isExternal())
        assertD(not e.twin().face().isExternal())
        tSigned32 part1, faceInPart1
        part1 = _faceMappings[e.face()._originalIndex].first
        faceInPart1 = _faceMappings[e.face()._originalIndex].second
        tSigned32 part2, faceInPart2
        part2 = _faceMappings[e.twin().face()._originalIndex].first
        faceInPart2 = _faceMappings[e.twin().face()._originalIndex].second
        i: "tSigned32" = None
        for i in range(0, PE_FaceAttribute_Top + 1):
            if _meshes[part1].faceAttribute(faceInPart1, i) != _meshes[part2].faceAttribute(faceInPart2, i):
                return False
        return True

class cFaceIsOnTerrainCallBack(iFaceIsOnTerrainCallBack):
    const vector<const iFaceVertexMesh*>& _meshes
    const vector<std.pair<tSigned32, tSigned32> >& _faceMappings
    self._terrainLayers: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, meshes, faceMappings, terrainLayers):
        _meshes(meshes),
    _faceMappings(faceMappings),
    def _terrainLayers(self, terrainLayers):
        pass  # TODO(snake): port the rest of this

    # iFaceIsOnTerrainCallBack

    def faceIsOnTerrain(self, f) -> "bool":
        part = _faceMappings[f._originalIndex].first
        faceInPart = _faceMappings[f._originalIndex].second
        sectionID = _meshes[part].faceAttribute(faceInPart, PE_FaceAttribute_SectionID)
        return sectionID >= 0 and sectionID < _terrainLayers

bool
def PerformContentProcessing(meshes, exportOptions, optimise, horizontalThreshold, verticalThreshold, numberOfTerrainLayers, options, result, surfaceTypes, sectionIDs, userData):
    assertD(result.faces() == 0)
    assertD(result.vertices() == 0)
    i: "tSigned32" = None
    for i in range(0, SizeL(meshes)):
        fv = *meshes[i]
        j: "tSigned32" = None
        for j in range(0, fv.vertices()):
            x = fv.vertexX(j)
            y = fv.vertexY(j)
            if x < -WORLD_RANGE or x > WORLD_RANGE or y < -WORLD_RANGE or y > WORLD_RANGE:
                attributes: "cAttributesBuilder" = None
                attributes.add("meshPart", i)
                attributes.add("vertexIndex", j)
                attributes.add("x", x)
                attributes.add("y", y)
                attributes.add("allowedRange", WORLD_RANGE)
                Error("NonFatal", "Building mesh from content: Vertex is outside allowed range. Failed to build, returning null pointer.", attributes.get())
                return False

    baseMesh: "tMesh_3D_FaceTracked" = None
    vector<cExternalShapeInfo*> externalShapes
    vector<cConnectingEdgeInfo*> connectingEdges

    vector<std.pair<tSigned32, tSigned32> > faceMappings

    for i in range(0, SizeL(meshes)):
        errorAttributes: "cAttributesBuilder" = None
        errorAttributes.add("meshPart", i)

        FaceVertexToMesh3D(*meshes[i], exportOptions.filterFacesBySlope, exportOptions.maxSlope, baseMesh, i, faceMappings, externalShapes, connectingEdges, errorAttributes.get())

    if baseMesh.empty():
        for i in range(0, SizeL(externalShapes)):
            del externalShapes[i]
        for i in range(0, SizeL(connectingEdges)):
            del connectingEdges[i]
        Error("NonFatal", "Building mesh from content: Resulting mesh would be empty. Failed to build, returning null pointer.")
        return 0

    AddExternalFaces(baseMesh)

    f: "tFace_3D_FaceTracked" = None
    i = 0
    for f in range(baseMesh.beginFace(), baseMesh.endFace()):
        f._originalIndex = i += 1

    if not ValidateMesh_Import_AllowDeadEntries(baseMesh, faceMappings):
        for i in range(0, SizeL(externalShapes)):
            del externalShapes[i]
        for i in range(0, SizeL(connectingEdges)):
            del connectingEdges[i]
        return False

    cFaceIsOnTerrainCallBack terrain0CallBack(meshes, faceMappings, 1)
    cFaceIsOnTerrainCallBack terrainCallBack(meshes, faceMappings, numberOfTerrainLayers)

        RemoveExternalFaces(baseMesh)
        processConnections = ValueAsBoolWithDefault(options, "processConnections", True)
        if processConnections:
            if exportOptions.explicitlyManagedEdgeConnections:
                ConnectConnectingEdges_Exact(baseMesh, connectingEdges)
            else:
                ConnectConnectingEdges(baseMesh, connectingEdges)
        for i in range(0, SizeL(connectingEdges)):
            del connectingEdges[i]
        AddExternalFaces(baseMesh)

        if not externalShapes.empty() and processConnections:
            CalculatePlaneEquations(baseMesh)
            ConnectPortals(baseMesh, terrain0CallBack, terrainCallBack, externalShapes)

    assertD(ValidateMesh_Import_AllowDeadEntries(baseMesh))
    CalculatePlaneEquations(baseMesh)

    for i in range(0, SizeL(externalShapes)):
        shape = *externalShapes[i]
        shape._behindPortalEdgePoints.resize(shape._behindPortalEdges.size() * 2)
        j: "tSigned32" = None
        for j in range(0, SizeL(shape._behindPortalEdges)):
            if shape._behindPortalEdges[j].valid():
                shape._behindPortalEdgePoints[j * 2] = GetVertexPoint(shape._behindPortalEdges[j])
                shape._behindPortalEdgePoints[j * 2 + 1] = GetVertexPoint(shape._behindPortalEdges[j].next())

    assertF(ValidateMeshConnections(baseMesh))
    assertF(ValidateMesh_Import_AllowDeadEntries(baseMesh))

    for i in range(0, SizeL(externalShapes)):
        shape = *externalShapes[i]
        portalsAffected = CutExternalShape(baseMesh, shape, terrain0CallBack)
        assertF(ValidateMeshConnections(baseMesh))
        assertF(ValidateMesh_Import_AllowDeadEntries(baseMesh))
        if portalsAffected:
            attributes: "cAttributesBuilder" = None
            attributes.add(shape._errorAttributes.get())
            attributes.add("faceIndex", shape._shapeFaceIndex)
            Error("NonFatal", "One or more portals on this external shape were cut by previously applied external shapes." " The shape will not be applied at affected portals.", attributes.get())
        del externalShapes[i]

    if optimise:
        baseMesh.consolidate()
        assertD(ValidateMesh_Import(baseMesh))

        cMappedAttributesEqualCallBack callBack(meshes, faceMappings)
        RemoveInlineExternalVertices(baseMesh, horizontalThreshold, verticalThreshold, callBack)

    assertD(ValidateMeshConnections(baseMesh))

    # consolidate and standardise connectivity to external faces
    RemoveExternalFaces(baseMesh)
    baseMesh.consolidate()
    baseMesh.normaliseInternalVertices()
    AddExternalFaces(baseMesh)
    baseMesh.consolidate()

    assertD(ValidateMesh_Import(baseMesh))

    surfaceTypes = 0
    sectionIDs = 0
    userData = 0
    internalFacesInBaseMesh = 0
    f = baseMesh.beginFace()
    while True:  # was: for(i = 0; i < baseMesh.faces(); ++i, ++f)  TODO(snake): figure out what this loop does
        if f.isExternal():
            break
        internalFacesInBaseMesh += 1
    f = baseMesh.beginFace()
    while True:  # was: for(i = 0; i < baseMesh.faces(); ++i, ++f)  TODO(snake): figure out what this loop does
        if f.isExternal():
            break
        part = faceMappings[f._originalIndex].first
        faceInPart = faceMappings[f._originalIndex].second
        surfaceType = meshes[part].faceAttribute(faceInPart, PE_FaceAttribute_SurfaceType)
        if surfaceType != 0:
            if not surfaceTypes:
                surfaceTypes = list(internalFacesInBaseMesh, 0)
            (*surfaceTypes)[i] = surfaceType
        sectionID = meshes[part].faceAttribute(faceInPart, PE_FaceAttribute_SectionID)
        if sectionID != -1:
            if not sectionIDs:
                sectionIDs = list(internalFacesInBaseMesh, -1)
            (*sectionIDs)[i] = sectionID
        userDataValue = meshes[part].faceAttribute(faceInPart, PE_FaceAttribute_UserData)
        if userDataValue != 0:
            if not userData:
                userData = list(internalFacesInBaseMesh, 0)
            (*userData)[i] = userDataValue

    CalculatePlaneEquations(baseMesh)

    result.copy(baseMesh)

    return True

bool
def PrevalidateAnchorsAndPinnedShapes(pathEngine, anchorsAndShapes):
    #.. could also check that anchor ids are not repeated
    return PrevalidatePinnedShapes(pathEngine, anchorsAndShapes)

void
def AddAnchorsAndPinnedShapes(pathEngine, mesh, anchorsAndShapes, idPrefix, numberOfTerrainLayers):
    anchorPositions: "vector<cPosition>" = None
    ResolveAnchors(*mesh, anchorsAndShapes, numberOfTerrainLayers, anchorPositions)
    AddPinnedShapes(pathEngine, anchorsAndShapes, anchorPositions, mesh)
    i: "tSigned32" = None
    for i in range(0, SizeL(anchorPositions)):
        if anchorPositions[i].cell == -1:
            # already emitted an error when resolving anchors
            continue
        id = anchorsAndShapes.anchor_Name(i)
        if id[0] and id[0] != '#':
            str fullID(idPrefix)
            fullID.append(id)
            retrieved: "cPosition" = None
                orientation_ignored: "tSigned32" = None
                retrieved = mesh.retrieveAnchor(fullID.c_str(), orientation_ignored)
            if retrieved.cell != -1:
                attributes: "cAttributesBuilder" = None
                attributes.add("id", fullID.c_str())
                Error("NonFatal", "Anchor id already used. Anchor will not be placed.", attributes.get())
                continue
            mesh.storeAnchor(fullID.c_str(), anchorPositions[i], anchorsAndShapes.anchor_Orientation(i))
