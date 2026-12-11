# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Main.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from entrypoint import *  # noqa: F403 (it is fine)
from Benchmark_LongPaths import *  # noqa: F403 (it is fine)
from Benchmark_DynamicObstaclesPathfinding import *  # noqa: F403 (it is fine)
import time  # surely this is on PyPI
import fstream  # surely this is on PyPI
import string  # surely this is on PyPI
import vector  # surely this is on PyPI

static iMesh*
def LoadMeshAndGeneratePreprocess(pathEngine, testbed, shape, meshName, loadOptions, collisionPreprocessAttributes, os):
    os << "** benchmarks with mesh '" << meshName << "'\n"
    mesh: "iMesh" = None
    clock_t start, finish
    duration: "double" = None
        buffer: "char" = None
        size: "tUnsigned32" = None
        meshPath = "..\\resource\\meshes\\" + meshName + ".tok"
        buffer = testbed.loadBinary(meshPath.c_str(), size)
        start = clock()
        mesh = pathEngine.loadMeshFromBuffer("tok", buffer, size, loadOptions)
        finish = clock()
        testbed.freeBuffer(buffer)
        duration = double(finish - start) / CLOCKS_PER_SEC
        os << "loading mesh from buffer: " << duration << " seconds\n"
        message = "generating preprocess for: '" + meshName + "'"
        testbed.setColour("orange")
        testbed.printTextLine(10, message.c_str())
        testbed.update()
        start = clock()
        mesh.generateCollisionPreprocessFor(shape, collisionPreprocessAttributes)
        mesh.generatePathfindPreprocessFor(shape, 0)
        finish = clock()
        duration = double(finish - start) / CLOCKS_PER_SEC
        os << "generating preprocess: " << duration << " seconds\n"
    return mesh

void
demo(iPathEngine* pathEngine, iTestBed* testBed)
    std.ofstream os("benchmark_results.txt")
    shape: "iShape" = None
        tSigned32 array[]=
            -20, 20,
            20, 20,
            20, -20,
            -20, -20,
        shape = pathEngine.newShape(len(array)/len(*array)/2, array)
    bigShape: "iShape" = None
        tSigned32 array[]=
            -100, 100,
            100, 100,
            100, -100,
            -100, -100,
        bigShape = pathEngine.newShape(len(array)/len(*array)/2, array)
    mesh: "iMesh" = None
    mesh = LoadMeshAndGeneratePreprocess(pathEngine, testBed, shape, "mesh1", 0, 0, os)
    Benchmark_LongPaths(testBed, mesh, shape, os)
    del mesh
    mesh = LoadMeshAndGeneratePreprocess(pathEngine, testBed, shape, "flatshead_dungeon", 0, 0, os)
    Benchmark_LongPaths(testBed, mesh, shape, os)
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, shape, 5, 40, 10, 333, os )
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, shape, 10, 40, 10, 333, os )
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, shape, 20, 40, 10, 333, os )
    del mesh
        attributes = [None] * 3  # was char[3]
        attributes[0] = "split_with_circumference_below"
        attributes[1] = "2000"
        attributes[2] = 0
        mesh = LoadMeshAndGeneratePreprocess(pathEngine, testBed, shape, "thainesford", 0, attributes, os)
    Benchmark_LongPaths(testBed, mesh, shape, os)
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, bigShape, 5, 40, 10, 333, os )
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, bigShape, 10, 40, 10, 333, os )
    Benchmark_DynamicObstaclesPathfinding( pathEngine, testBed, mesh, shape, bigShape, 20, 40, 10, 333, os )
    del mesh
