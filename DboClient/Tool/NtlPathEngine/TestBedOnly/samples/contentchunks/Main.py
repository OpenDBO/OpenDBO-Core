# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/contentchunks/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/contentchunks/Main.cpp` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from entrypoint import *  # noqa: F403 (it is fine)
from FileOutputStream import *  # noqa: F403 (it is fine)
from LoadWhiteSpaceDelimited import *  # noqa: F403 (it is fine)
from LoadContentChunkPlacement import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI
import string  # surely this is on PyPI
import sstream  # surely this is on PyPI
import fstream  # surely this is on PyPI

class cPartitionedTerrain(iFaceVertexMesh):
    long _originX, _originY
    long _squareSize, _squaresAcross

    # public:  (we are all consenting adults here)

    def __init__(self, originX, originY, squareSize, squares):
        _originX(originX),
    _originY(originY),
    _squareSize(squareSize),
    def _squaresAcross(self, squares):
        pass  # TODO(snake): port the rest of this

    # iFaceVertexMesh interface

    def faces(self) -> "long":
        return _squaresAcross * _squaresAcross * 2
    def vertices(self) -> "long":
        return (_squaresAcross + 1) * (_squaresAcross + 1)
    def vertexIndex(self, face, vertexInFace) -> "long":
        baseVertex = face / 2 + face / 2 / _squaresAcross
        if face & 1:
            match vertexInFace:
                case _:
                    #                invalid
                    case 0:
                        return baseVertex
                case 1:
                    return baseVertex + 1
                case 2:
                    return baseVertex + (_squaresAcross + 1) + 1
        match vertexInFace:
            case _:
                #            invalid
                case 0:
                    return baseVertex
            case 1:
                return baseVertex + (_squaresAcross + 1) + 1
            case 2:
                return baseVertex + (_squaresAcross + 1)
    def vertexX(self, vertex) -> "long":
        return _originX + vertex / (_squaresAcross + 1) * _squareSize
    def vertexY(self, vertex) -> "long":
        return _originY + (vertex % (_squaresAcross + 1)) * _squareSize
    def vertexZ(self, vertex) -> "float":
        return 0.0
    def faceAttribute(self, face, attributeIndex) -> "long":
        if attributeIndex == PE_FaceAttribute_SectionID:
            return 0  # mark all faces as sectionID == 0 (first terrain layer)
        return -1


def demo(pathEngine, testBed) -> None:
    placementScript: "cSimpleDOM" = None
        std.ifstream is("..\\resource\\contentChunkPlacement\\contentchunks_example.txt")
        if not is.good():
            Error("Fatal", "Could not open content chunk placement script('resource\\contentChunkPlacement\\contentchunks_example.txt').")
            return
        LoadWhiteSpaceDelimited(is, placementScript)

    list loadedChunks
    list placedInstances
    LoadContentChunkPlacement(pathEngine, testBed, placementScript, loadedChunks, placedInstances, False)

    # generate terrain stand-in geometry for the range -100000,-100000 -> 100000,100000
    # world coordinates are in millimetres, so this corresponds to a 200 metres by 200 metres region centred on the origin
    cPartitionedTerrain terrain(-100000, -100000, 20000, 10)

    list groundParts

    groundParts.push_back(terrain)
    for i in range(0, placedInstances.size()):
        if placedInstances[i].getContentChunk().hasGroundComponent():
            groundParts.push_back(placedInstances[i].getGroundPointer())

    # the following lines can be uncommented to write a file containing a snapshot of the data being passed into content processing
    # this can be imported into 3DS Max, and is useful for troubleshooting any problems with the content processing
    #    {
    #        cFileOutputStream fos("contentSnapshot.tok");
    #        pathEngine->saveContentData(&groundParts.front(), groundParts.size(), "tok", &fos);
    #    }

    mesh = pathEngine.buildMeshFromContent(groundParts.front(), groundParts.size(), 0)

    if mesh:
        for i in range(0, placedInstances.size()):
            prefix: "std.ostringstream" = None
            prefix << i << ':'
            placedInstances[i].addAnchorsAndShapes(mesh, prefix.str().c_str(), 1)
    for i in range(0, loadedChunks.size()):
        del loadedChunks[i]
    loadedChunks.clear()

    if mesh == 0:
        return

    testBed.setMesh(mesh)
    testBed.zoomExtents()

    while not testBed.getKeyState("_SPACE"):
        testBed.setColourRGB(0.0,0.0,0.85)
        testBed.drawMesh()
        testBed.setColour("blue")
        testBed.drawMeshEdges()
        testBed.setColour("white")
        testBed.drawBurntInObstacles()
        testBed.printTextLine(10, "press space to quit..")
        testBed.printTextLine(10, "result of buildMeshFromContent()")
        testBed.update()
