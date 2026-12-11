# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/backgroundloading/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/backgroundloading/Main.cpp` (421 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from EntryPoint import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI
import string  # surely this is on PyPI
import sstream  # surely this is on PyPI
import windows  # surely this is on PyPI

iMesh*
def GenerateRandomMesh(pathEngine, testBed, meshName, baseObstacleShapes):
    meshBuffer: "char" = None
    meshBufferSize: "long" = None
        meshPath = "..\\resource\\meshes\\"
        meshPath += meshName
        meshPath += ".tok"
        meshBuffer = testBed.loadBinary(meshPath.c_str(), meshBufferSize)
    mesh = pathEngine.loadMeshFromBuffer("tok", meshBuffer, meshBufferSize, 0)
    testBed.freeBuffer(meshBuffer)
    context = mesh.newContext()
    i: "long" = None
    for i in range(0, long(baseObstacleShapes.size())):
        randomPosition: "cPosition" = None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            randomPosition = mesh.generateRandomPosition()
        while randomPosition.cell == -1:
            agent = mesh.placeAgent(baseObstacleShapes[i], randomPosition)
        context.addAgent(agent)
    mesh.burnContextIntoMesh(context)
    return mesh

class cMeshLoadingQueue:
    self._meshIterations: "long" = None
    self._queueMutexes: "CRITICAL_SECTION" = None
    self._queueMeshes: "iMesh" = None
    self._nextIndex: "long" = None

    self._numberLoadedMutex: "CRITICAL_SECTION" = None
    self._numberLoaded: "long" = None

    # public:  (we are all consenting adults here)

    # initialisation to be performed before foreground thread creation
    def __init__(self, meshIterations): ...

    # called by background thread to load meshes and place on queue
    def loadMeshesAndPlaceOnQueue(self, pathEngine, testBed, meshName, baseObstacleShapes, agentShape, collisionPreprocessAttributes) -> None: ...

    # called by a single foreground thread to obtain meshes from the queue
    # returns zero when queue is empty
    # the calling code takes responsibility for deleting the mesh
    def getNext(self) -> "iMesh": ...

    # called by the foreground thread just for printing in the testbed
    def getNumberLoaded(self) -> "long": ...
    def getQueuePosition(self) -> "long":
        return _nextIndex

    # destruction after foreground thread is completed
    def __del__(self): ...

def __init__(self, meshIterations):
    _meshIterations = meshIterations
    _queueMutexes = CRITICAL_SECTION[_meshIterations]
    _queueMeshes = iMesh*[_meshIterations]
    i: "long" = None
    for i in range(0, _meshIterations):
        InitializeCriticalSection(_queueMutexes + i)
        EnterCriticalSection(_queueMutexes + i)
    _nextIndex = 0
    InitializeCriticalSection(_numberLoadedMutex)
    _numberLoaded = 0

void
def loadMeshesAndPlaceOnQueue(self, pathEngine, testBed, meshName, baseObstacleShapes, agentShape, collisionPreprocessAttributes):
    i: "long" = None
    for i in range(0, _meshIterations):
        _queueMeshes[i] = GenerateRandomMesh(pathEngine, testBed, meshName, baseObstacleShapes)
        _queueMeshes[i].generateCollisionPreprocessFor(agentShape, collisionPreprocessAttributes)
        _queueMeshes[i].generatePathfindPreprocessFor(agentShape, 0)
        LeaveCriticalSection(_queueMutexes + i)

        EnterCriticalSection(_numberLoadedMutex)
        _numberLoaded += 1
        LeaveCriticalSection(_numberLoadedMutex)

iMesh*
def getNext(self):
    if _nextIndex == _meshIterations:
        return 0
    # the critical section is locked here as a way of waiting for the next queue item to be ready
    EnterCriticalSection(_queueMutexes + _nextIndex)
    LeaveCriticalSection(_queueMutexes + _nextIndex)
    return _queueMeshes[_nextIndex += 1]

long
def getNumberLoaded(self):
    result: "long" = None
    EnterCriticalSection(_numberLoadedMutex)
    result = _numberLoaded
    LeaveCriticalSection(_numberLoadedMutex)
    return result

def __del__(self):
    assertD(_nextIndex == _meshIterations)
    i: "long" = None
    for i in range(0, _meshIterations):
        DeleteCriticalSection(_queueMutexes + i)
    del _queueMutexes
    del _queueMeshes
    DeleteCriticalSection(_numberLoadedMutex)


class cGlobals:
    # public:  (we are all consenting adults here)

    def __init__(self, testBed, queue, agentShape, dynamicObstacleShapes, dynamicObstacleIterations, pathIterations):
        _testBed(testBed),
    _queue(queue),
    _agentShape(agentShape),
    _dynamicObstacleShapes(dynamicObstacleShapes),
    _dynamicObstacleIterations(dynamicObstacleIterations),
    def _pathIterations(self, pathIterations):
        pass  # TODO(snake): port the rest of this

    self._testBed: "iTestBed" = None
    self._queue: "cMeshLoadingQueue" = None
    self._agentShape: "iShape" = None
    const list& _dynamicObstacleShapes
    self._dynamicObstacleIterations: "long" = None
    self._pathIterations: "long" = None

def DrawContext(testbed, context) -> None:
    i: "long" = None
    for i in range(0, context.getNumberOfAgents()):
        agent = context.getAgent(i)
        testbed.drawAgent(agent, 40)

void
def DoPathIterations(globals, mesh, context):
    pathIterations = globals._pathIterations
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        globals._testBed.setColourRGB(0.0,0.0,0.85)
        globals._testBed.drawMesh()
        globals._testBed.setColour("blue")
        globals._testBed.drawMeshEdges()
        globals._testBed.setColour("red")
        globals._testBed.drawBurntInObstacles()
        globals._testBed.setColour("orange")
        DrawContext(globals._testBed, context)

            os: "std.ostringstream" = None
            os << "meshes dispatched = " << globals._queue.getQueuePosition()
            globals._testBed.printTextLine(10, os.str().c_str())
            os: "std.ostringstream" = None
            os << "meshes loaded = " << globals._queue.getNumberLoaded()
            globals._testBed.printTextLine(10, os.str().c_str())

        i: "long" = None
        for i in range(0, 10):
            if not pathIterations:
                break
            start: "cPosition" = None
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                start = mesh.generateRandomPosition()
            while start.cell == -1 or mesh.testPointCollision(globals._agentShape, context, start):

                goal: "cPosition" = None
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                goal = mesh.generateRandomPosition()
            while goal.cell == -1:

                path = mesh.findShortestPath(globals._agentShape, context, start, goal)
            globals._testBed.setColour("green")
            globals._testBed.drawPath(path)
            del path

            pathIterations -= 1

        globals._testBed.update()
    while pathIterations:
        pass  # TODO(snake): port the rest of this

    iCollisionContext*
def InitContext(mesh, shapes, agents):
    result = mesh.newContext()
    randomPosition: "cPosition" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        randomPosition = mesh.generateRandomPosition()
    while randomPosition.cell == -1:
        i: "size_t" = None
    for i in range(0, shapes.size()):
        placed = mesh.placeAgent(shapes[i], randomPosition)
        result.addAgent(placed)
        agents[i] = placed
    return result
void
def DeleteContextAndAgents(context):
    while context.getNumberOfAgents():
        agent = context.getAgent(0)
        del agent
    del context

void
def DoDynamicObstacleIterations(globals, mesh):
    dynamicObstacles = globals._dynamicObstacleShapes.size()
    list agents(dynamicObstacles)
    context = InitContext(mesh, globals._dynamicObstacleShapes, agents)
    i: "long" = None
    for i in range(0, globals._dynamicObstacleIterations):
        j: "long" = None
        for j in range(0, dynamicObstacles):
            randomPosition: "cPosition" = None
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                randomPosition = mesh.generateRandomPosition()
            while randomPosition.cell == -1:
                agents[j].moveTo(randomPosition)
        DoPathIterations(globals, mesh, context)
    DeleteContextAndAgents(context)

# thread proc for the foreground pathfinding thread
WINAPI: "DWORD" = None
def PopMeshesAndRunQueries(globalsVP):
    globals = *cGlobals(globalsVP)

    isFirst = True
    mesh: "iMesh" = None
    while mesh = globals._queue.getNext():
        globals._testBed.setMesh(mesh)
        if isFirst:
            globals._testBed.zoomExtents()
            isFirst = False
        DoDynamicObstacleIterations(globals, mesh)
        del mesh

    return 0

void
demo(iPathEngine* pathEngine, iTestBed* testBed)
    shape_Square20: "iShape" = None
        long array[]=
            -20, 20,
            20, 20,
            20, -20,
            -20, -20,
        shape_Square20 = pathEngine.newShape(len(array)/len(*array)/2, array)
    shape_Octagon8_20: "iShape" = None
        long array[]=
            8,20,
            20,8,
            20,-8,
            8,-20,
            -8,-20,
            -20,-8,
            -20,8,
            -8,20,
        shape_Octagon8_20 = pathEngine.newShape(len(array)/len(*array)/2,array)
    shape_Swarmer: "iShape" = None
        long array[]=
            0,16,
            14,-8,
            -14,-8,
        shape_Swarmer = pathEngine.newShape(len(array)/len(*array)/2,array)
    shape_Square60: "iShape" = None
        long array[]=
            -60,60,
            60,60,
            60,-60,
            -60,-60,
        shape_Square60 = pathEngine.newShape(len(array)/len(*array)/2,array)

    attributes = [None] * 3  # was char[3]
    attributes[0] = "split_with_circumference_below"
    attributes[1] = "2000"
    attributes[2] = 0

    list baseObstacles
    baseObstacles.push_back(shape_Square60)
    baseObstacles.push_back(shape_Square60)
    baseObstacles.push_back(shape_Square60)
    baseObstacles.push_back(shape_Square60)
    baseObstacles.push_back(shape_Square60)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Swarmer)
    baseObstacles.push_back(shape_Square20)
    baseObstacles.push_back(shape_Square20)
    baseObstacles.push_back(shape_Octagon8_20)
    baseObstacles.push_back(shape_Octagon8_20)
    baseObstacles.push_back(shape_Octagon8_20)
    baseObstacles.push_back(shape_Octagon8_20)
    list dynamicObstacles
    dynamicObstacles.push_back(shape_Square60)
    dynamicObstacles.push_back(shape_Swarmer)
    dynamicObstacles.push_back(shape_Octagon8_20)

    cMeshLoadingQueue queue(100)

    agentShape = shape_Swarmer
    cGlobals globals(testBed, queue, agentShape, dynamicObstacles, 5, 50 )

    foregroundThread = CreateThread(0, 0, PopMeshesAndRunQueries, LPVOID(globals), 0, 0)

    queue.loadMeshesAndPlaceOnQueue(pathEngine, testBed, "mesh1", baseObstacles, shape_Swarmer, attributes)

    result = WaitForSingleObject(foregroundThread, INFINITE)
    assertD(result == WAIT_OBJECT_0)
