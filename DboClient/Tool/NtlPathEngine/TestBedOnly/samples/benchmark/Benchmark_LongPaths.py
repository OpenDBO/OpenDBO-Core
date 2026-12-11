# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_LongPaths.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_LongPaths.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from Benchmark_LongPaths import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
import time  # surely this is on PyPI
import vector  # surely this is on PyPI
import sstream  # surely this is on PyPI

void: "static" = None
def FindPaths(mesh, shape, points):
    i: "size_t" = None
    for i in range(0, points.size()):
        j: "size_t" = None
        for j in range(i + 1, points.size()):
            path = mesh.findShortestPath(shape, 0, points[i], points[j])
            del path

void
def GetPathStats(mesh, shape, points, totalPaths, totalPoints, numberFailed):
    totalPaths = 0
    totalPoints = 0
    numberFailed = 0
    i: "size_t" = None
    for i in range(0, points.size()):
        j: "size_t" = None
        for j in range(i + 1, points.size()):
            path = mesh.findShortestPath(shape, 0, points[i], points[j])
            if path:
                totalPoints += path.size()
                del path
            else:
                numberFailed += 1
            totalPaths += 1

void
def Benchmark_LongPaths(testBed, mesh, shape, os):
    clock_t start, finish
    duration: "double" = None
    text: "list" = None
    list points(60)

        i = 0
        while i < points.size():
            randomPoint = mesh.generateRandomPosition()
            if randomPoint.cell != -1 and not mesh.testPointCollision(shape, 0, randomPoint):
                points[i += 1] = randomPoint

    start = clock()
    FindPaths(mesh, shape, points)
    finish = clock()

    duration = double(finish - start) / CLOCKS_PER_SEC

    long totalPaths, totalPoints, numberFailed
    GetPathStats(mesh, shape, points, totalPaths, totalPoints, numberFailed)

        os: "std.ostringstream" = None
        os << "failed paths = " << numberFailed
        text.push_back(os.str())
    os << "(failed paths = " << numberFailed << ", total points = " << totalPoints << ")\n"
    successfulPaths = totalPaths - numberFailed
    if successfulPaths:
        os: "std.ostringstream" = None
        os << "successful paths = " << successfulPaths
        os << ", total points = " << totalPoints
        os << ", average points = " << double(totalPoints) / successfulPaths
        text.push_back(os.str())
        os: "std.ostringstream" = None
        os << "total time = " << duration << ", average time = " << duration / totalPaths
        text.push_back(os.str())
    os << "average long path query time: " << duration / totalPaths << '\n'
    testBed.setMesh(mesh)
    testBed.zoomExtents()

    point1 = 0
    point2 = 1

    while not testBed.getKeyState("_SPACE"):
        testBed.setColourRGB(0.0,0.0,0.85)
        testBed.drawMesh()
        testBed.setColour("blue")
        testBed.drawMeshEdges()
        testBed.setColour("white")
        testBed.drawBurntInObstacles()
        testBed.printTextLine(10, "press space for next benchmark, or to finish")
        testBed.printTextLine(15, "(see file 'benchmark_results.txt' for full benchmark results)")
            i = text.size()
            while i > 0:
                i -= 1
                testBed.printTextLine(15, text[i].c_str())
        testBed.printTextLine(10, "Long paths benchmark")

        testBed.setColour("green")
            i: "tSigned32" = None
            for i in range(0, 40):
                path = mesh.findShortestPath(shape, 0, points[point1], points[point2])
                testBed.drawPath(path)
                del path
                point2 += 1
                if point2 == tSigned32(points.size()):
                    point1 += 1
                    point2 = point1 + 1
                    if point2 == tSigned32(points.size()):
                        point1 = 0
                        point2 = point1 + 1

        testBed.update()

    testBed.releaseMesh()
