# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_FromWorldMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/meshfederation/BuildFederation_FromWorldMesh.cpp` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from BuildFederation_FromWorldMesh import *  # noqa: F403 (it is fine)
from FileOutputStream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
import sstream  # surely this is on PyPI

class cSaveTileMeshesCallBack(iMeshFederationTileGeneratedCallBack):
    self._testBed: "iTestBed" = None

    # public:  (we are all consenting adults here)

    def __init__(self, testBed): ...
    def tileGenerated(self, tileIndex, tileMesh) -> None: ...

def __init__(self, testBed):
    _testBed(testBed)

void
def tileGenerated(self, tileIndex, tileMesh):
    fileName: "std.ostringstream" = None
    fileName << "federationTile" << tileIndex << ".tok"
    cFileOutputStream fos(fileName.str().c_str())
    tileMesh.saveGround("tok", True, fos)
    del tileMesh
    _testBed.printTextLine(5, fileName.str().c_str())
    _testBed.printTextLine(5, "finished generating content tile:")
    _testBed.printTextLine(5, "Generating Federation Tile Meshes")
    _testBed.update()

void
def BuildFederation(pathEngine, testBed, worldMesh, tileSize, overlap):
    cSaveTileMeshesCallBack callback(testBed)

    federation: "iMeshFederation" = None
    federation = pathEngine.buildMeshFederation_FromWorldMesh( worldMesh, tileSize, overlap, callback )

    fileName: "std.ostringstream" = None
    fileName << "federation.tok"
    cFileOutputStream fos(fileName.str().c_str())
    federation.save("tok", fos)
    del federation

void
def BuildFederation_FromWorldMesh(pathEngine, testBed, worldMeshName, tileSize, overlap):
    worldMesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        meshPath = "..\\resource\\meshes\\"
        meshPath.append(worldMeshName)
        meshPath.append(".tok")
        buffer = testBed.loadBinary(meshPath.c_str(), size)
        worldMesh = pathEngine.loadMeshFromBuffer("tok", buffer, size, 0)
        testBed.freeBuffer(buffer)
    BuildFederation(pathEngine, testBed, worldMesh, tileSize, overlap)
