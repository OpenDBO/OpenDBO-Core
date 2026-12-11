# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_DynamicObstaclesPathfinding.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/benchmark/Benchmark_DynamicObstaclesPathfinding.cpp` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from Benchmark_DynamicObstaclesPathfinding import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
import time  # surely this is on PyPI
import vector  # surely this is on PyPI
import sstream  # surely this is on PyPI

void: "static" = None
def GeneratePositions(mesh, agentShape, startPosition, obstaclePositions, queryPositions):
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        startPosition = mesh.generateRandomPosition()
    while mesh.testPointCollision(agentShape, 0, startPosition):
        j: "tSigned32" = None
    for j in range(0, tSigned32(obstaclePositions.size())):
        obstaclePositions[j] = mesh.generateRandomPosition()
    for j in range(0, tSigned32(queryPositions.size())):
        queryPositions[j] = mesh.generateRandomPosition()

double: "static" = None
def AddObstacles(mesh, obstacleShape, obstaclePositions, context):
    clock_t start, finish
    j: "tSigned32" = None
    start = clock()
    for j in range(0, tSigned32(obstaclePositions.size())):
        agent = mesh.placeAgent(obstacleShape, obstaclePositions[j])
        context.addAgent(agent)
    finish = clock()
    return double(finish - start) / CLOCKS_PER_SEC

double: "static" = None
def GenerateQueryPositions(mesh, agentShape, context, queryPositions):
    clock_t start, finish
    j: "tSigned32" = None
    start = clock()
    for j in range(0, tSigned32(queryPositions.size())):
        blocked = mesh.testPointCollision(agentShape, context, queryPositions[j])
        if blocked:
            queryPositions[j].cell = -1
    finish = clock()
    return double(finish - start) / CLOCKS_PER_SEC

double: "static" = None
def FindPaths(mesh, agentShape, context, startPosition, queryPositions, pathResults):
    clock_t start, finish
    j: "tSigned32" = None
    start = clock()
    for j in range(0, tSigned32(queryPositions.size())):
        if queryPositions[j].cell == -1:
            pathResults[j] = 0
            continue
        pathResults[j] = mesh.findShortestPath(agentShape, context, startPosition, queryPositions[j])
    finish = clock()
    return double(finish - start) / CLOCKS_PER_SEC

void: "static" = None
def CleanUp(context, pathResults):
    while context.getNumberOfAgents():
        del context.getAgent(0)
    del context
    j: "tSigned32" = None
    for j in range(0, tSigned32(pathResults.size())):
        del pathResults[j]

void
def Benchmark_DynamicObstaclesPathfinding(pathEngine, testBed, mesh, agentShape, obstacleShape, obstacles, obstacleIterations, pathIterations, randomSeed, os):
    text: "list" = None
    clock_t start, finish

    timeToPlace = 0.0
    timeUpdateCollisionPreprocess = 0.0
    timeUpdatePathfindPreprocess = 0.0
    timePointCollision = 0.0
    timeFindPath = 0.0
    totalPathQueries = 0
    totalPathPoints = 0
    totalUnreachableTargets = 0

    list obstaclePositions(obstacles)
    list queryPositions(pathIterations)
    list pathResults(pathIterations)

    pathEngine.setRandomSeed(randomSeed)
    i: "tSigned32" = None
    for i in range(0, obstacleIterations):
        startPosition: "cPosition" = None
        GeneratePositions(mesh, agentShape, startPosition, obstaclePositions, queryPositions)
        context = mesh.newContext()
        timeToPlace += AddObstacles(mesh, obstacleShape, obstaclePositions, context)

        start = clock()
        context.updateCollisionPreprocessFor(agentShape)
        finish = clock()
        timeUpdateCollisionPreprocess += double(finish - start) / CLOCKS_PER_SEC

        timePointCollision += GenerateQueryPositions(mesh, agentShape, context, queryPositions)

        start = clock()
        context.updatePathfindingPreprocessFor(agentShape)
        finish = clock()
        timeUpdatePathfindPreprocess += double(finish - start) / CLOCKS_PER_SEC

        timeFindPath += FindPaths(mesh, agentShape, context, startPosition, queryPositions, pathResults)

        j: "tSigned32" = None
        for j in range(0, pathIterations):
            if queryPositions[j].cell == -1:
                continue
            totalPathQueries += 1
            if pathResults[j] == 0:
                totalUnreachableTargets += 1
            else:
                totalPathPoints += pathResults[j].size()

        CleanUp(context, pathResults)

    if totalPathQueries == 0:
        os << "!!!Error - no path queries in dynamic obstacles pathfinding benchmark.\n"
        return

    os << "DynamicObstaclesPathfinding.placement per obstacle: " << timeToPlace / obstacleIterations / obstacles << '\n'
    os << "DynamicObstaclesPathfinding.update collision preprocess: " << timeUpdateCollisionPreprocess / obstacleIterations << '\n'
    os << "DynamicObstaclesPathfinding.point collision per query: " << timePointCollision / obstacleIterations / pathIterations << '\n'
    os << "DynamicObstaclesPathfinding.update pathfind preprocess: " << timeUpdatePathfindPreprocess / obstacleIterations << '\n'
    os << "DynamicObstaclesPathfinding.find path: " << timeFindPath / totalPathQueries << '\n'

        oss: "std.ostringstream" = None
        oss << "benchmark stats: totalPathQueries = " << totalPathQueries << ", "
        oss << "totalUnreachableTargets = " << totalUnreachableTargets << ", "
        oss << "totalPathPoints = " << totalPathPoints
        text.push_back(oss.str())

    testBed.setMesh(mesh)
    testBed.zoomExtents()

    obstacleIteration = 0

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
        testBed.printTextLine(10, "Dynamic obstacles pathfinding benchmark")

        if obstacleIteration == 0:
            pathEngine.setRandomSeed(randomSeed)
        obstacleIteration += 1
        if obstacleIteration == obstacleIterations:
            obstacleIteration = 0

            startPosition: "cPosition" = None
            GeneratePositions(mesh, agentShape, startPosition, obstaclePositions, queryPositions)
            context = mesh.newContext()
            AddObstacles(mesh, obstacleShape, obstaclePositions, context)
            context.updateCollisionPreprocessFor(agentShape)
            GenerateQueryPositions(mesh, agentShape, context, queryPositions)
            context.updatePathfindingPreprocessFor(agentShape)
            FindPaths(mesh, agentShape, context, startPosition, queryPositions, pathResults)

            i: "tSigned32" = None

            # draw obstacles in context
            testBed.setColour("orange")
            for i in range(0, obstacles):
                testBed.drawAgent(context.getAgent(i), 20)

            # draw paths
            testBed.setColour("green")
            for i in range(0, pathIterations):
                testBed.drawPath(pathResults[i])

            CleanUp(context, pathResults)

        testBed.update()

    testBed.releaseMesh()
