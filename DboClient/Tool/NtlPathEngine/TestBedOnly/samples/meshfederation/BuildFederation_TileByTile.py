# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_TileByTile.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_TileByTile.cpp` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from BuildFederation_FromWorldMesh import *  # noqa: F403 (it is fine)
from FileOutputStream import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from LoadWhiteSpaceDelimited import *  # noqa: F403 (it is fine)
from LoadContentChunkPlacement import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import fstream  # surely this is on PyPI
import sstream  # surely this is on PyPI


void: "static" = None
def GetWorldRange(placedInstances, result):
    assertD(not placedInstances.empty())
    placedInstances[0].getHorizontalRange(result)
    i: "long" = None
    for i in range(1, long(placedInstances.size())):
        instanceRange: "cHorizontalRange" = None
        placedInstances[i].getHorizontalRange(instanceRange)
        if instanceRange.minX < result.minX:
            result.minX = instanceRange.minX
        elif instanceRange.maxX > result.maxX:
            result.maxX = instanceRange.maxX
        if instanceRange.minY < result.minY:
            result.minY = instanceRange.minY
        elif instanceRange.maxY > result.maxY:
            result.maxY = instanceRange.maxY

bool: "static" = None
def RangesOverlap(r1, r2):
    if r1.minX > r2.maxX:
        return False
    if r1.maxX < r2.minX:
        return False
    if r1.minY > r2.maxY:
        return False
    if r1.maxY < r2.minY:
        return False
    return True

void: "static" = None
def BuildTile(testBed, federation, tileIndex, placedInstances):
    list overlappingInstances

    representedRegion: "cHorizontalRange" = None
    federation.getRepresentedRegion_World(tileIndex, representedRegion)

    i: "long" = None
    for i in range(0, long(placedInstances.size())):
        instanceRange: "cHorizontalRange" = None
        placedInstances[i].getHorizontalRange(instanceRange)
        if RangesOverlap(instanceRange, representedRegion):
            overlappingInstances.push_back(placedInstances[i])

    instancesBuffer = 0
    if not overlappingInstances.empty():
        instancesBuffer = overlappingInstances[0]

    snapshotOSPtr = 0

    # the following lines can be uncommented to write a file containing a snapshot of the data being passed into content processing
    # this can be imported into 3DS Max, and is useful for troubleshooting any problems with the content processing
    #    std::ostringstream snapshotFileName;
    #    snapshotFileName << "..\\resource\\meshes\\federationTile" << tileIndex << ".sourceContent.tok";
    #    cFileOutputStream snapshotFOS(snapshotFileName.str().c_str());
    #    snapshotOSPtr = &snapshotFOS;

    tileMesh = federation.buildTileMeshFromContent( tileIndex, instancesBuffer, long(overlappingInstances.size()), 0, snapshotOSPtr )

    fileName: "std.ostringstream" = None
    fileName << "federationTile" << tileIndex << ".tok"
    cFileOutputStream fos(fileName.str().c_str())
    tileMesh.saveGround("tok", True, fos)
    del tileMesh
    testBed.printTextLine(5, fileName.str().c_str())
    testBed.printTextLine(5, "finished generating content tile:")
    testBed.printTextLine(5, "Generating Federation Tile Meshes")
    testBed.update()

void
def BuildFederation_TileByTile(pathEngine, testBed, placementFileName, tileSize, overlap):
    placementScript: "cSimpleDOM" = None
        str fileName("..\\resource\\contentChunkPlacement\\")
        fileName.append(placementFileName)
        fileName.append(".txt")
        std.ifstream is(fileName.c_str())
        if not is.good():
            Error("Fatal", "Could not open content chunk placement script.")
            return
        LoadWhiteSpaceDelimited(is, placementScript)

    list loadedChunks
    list placedInstances
    LoadContentChunkPlacement(pathEngine, testBed, placementScript, loadedChunks, placedInstances, True)
    if placedInstances.empty():
        Error("Fatal", "No content chunk instances placed.")
        return

    worldRange: "cHorizontalRange" = None
    GetWorldRange(placedInstances, worldRange)

    federation = pathEngine.buildMeshFederation_TilingOnly(worldRange, tileSize, overlap)

    i: "long" = None
    for i in range(0, federation.size()):
        BuildTile(testBed, federation, i, placedInstances)

    fileName: "std.ostringstream" = None
    fileName << "federation.tok"
    cFileOutputStream fos(fileName.str().c_str())
    federation.save("tok", fos)
    del federation

    for i in range(0, loadedChunks.size()):
        del loadedChunks[i]
