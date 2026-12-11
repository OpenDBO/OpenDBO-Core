# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/threadpool/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/threadpool/Main.cpp` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from LoadPathEngine import *  # noqa: F403 (it is fine)
from i_pathEngine import *  # noqa: F403 (it is fine)
from LoadBinary import *  # noqa: F403 (it is fine)
from ErrorHandler import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
import sstream  # surely this is on PyPI
import vector  # surely this is on PyPI
import windows  # surely this is on PyPI
import time  # surely this is on PyPI
import iostream  # surely this is on PyPI

class cGlobals:
    self._mesh: "iMesh" = None
    const list& _agentShapes
    list _obstacleAgents
    self._context: "iCollisionContext" = None
    self._newAgentFrequency: "long" = None
    self._moveObstacleFrequency: "long" = None

    self._communicationMutex: "CRITICAL_SECTION" = None
    self._iterationCount: "long" = None
    self._measurementCompleted: "bool" = None

    def signalIterationCompleted(self) -> None:
        EnterCriticalSection(_communicationMutex)
        _iterationCount += 1
        LeaveCriticalSection(_communicationMutex)

    def testMeasurementCompleted(self) -> "bool":
        EnterCriticalSection(_communicationMutex)
        result = _measurementCompleted
        LeaveCriticalSection(_communicationMutex)
        return result

    def getRandomUnobstructedPosition(self, shape) -> "cPosition":  # unobstructed against the base mesh
        result: "cPosition" = None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            result = _mesh.generateRandomPosition()
        while result.cell == -1 or _mesh.testPointCollision(shape, 0, result):
            return result

    def placeRandomAgent(self) -> "iAgent":
        i = (rand() % _agentShapes.size())
        return _mesh.placeAgent(_agentShapes[i], getRandomUnobstructedPosition(_agentShapes[i]))

    def getRandomUnobstructedPosition(self, agent) -> "cPosition":  # unobstructed against the base mesh
        return getRandomUnobstructedPosition(agent.getShape())

    def getRandomObstacle(self) -> "iAgent":
        i = (rand() % _obstacleAgents.size())
        return _obstacleAgents[i]

    def getRandomPosition(self) -> "cPosition":
        result: "cPosition" = None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            result = _mesh.generateRandomPosition()
        while result.cell == -1:
            return result

    # public:  (we are all consenting adults here)

    def __init__(self, mesh, agentShapes, obstacleShapes, newAgentFrequency, moveObstacleFrequency):
        _mesh(mesh),
    _agentShapes(agentShapes),
    _newAgentFrequency(newAgentFrequency),
    def _moveObstacleFrequency(self, moveObstacleFrequency):
        _context = _mesh.newContext()
        i: "size_t" = None
        for i in range(0, obstacleShapes.size()):
            _obstacleAgents.push_back(_mesh.placeAgent(obstacleShapes[i], getRandomPosition()))
            _context.addAgent(_obstacleAgents.back())
        InitializeCriticalSection(_communicationMutex)
        _iterationCount = 0
        _measurementCompleted = False
    def __del__(self):
        DeleteCriticalSection(_communicationMutex)
        del _context
        i: "size_t" = None
        for i in range(0, _obstacleAgents.size()):
            del _obstacleAgents[i]

    # this is run by each worker thread
    def runIterations(self) -> None: ...

    # called by the main thread for measuring throughput
    def getIterationCount(self) -> "long":
        EnterCriticalSection(_communicationMutex)
        result = _iterationCount
        LeaveCriticalSection(_communicationMutex)
        return result
    # called by the main thread to signal when the measurement has been completed
    def signalMeasurementCompleted(self) -> None:
        EnterCriticalSection(_communicationMutex)
        _measurementCompleted = True
        LeaveCriticalSection(_communicationMutex)
    # called by the main thread to clear the measurement complete signal
    # so that the globals object can be reused
    def clearMeasurementCompleteSignal(self) -> None:
        EnterCriticalSection(_communicationMutex)
        _measurementCompleted = False
        LeaveCriticalSection(_communicationMutex)

void
def runIterations(self):
    count = 0
    agent = placeRandomAgent()
    while not testMeasurementCompleted():
        path = agent.findShortestPathTo(_context, getRandomUnobstructedPosition(agent))
        if path:
            agent.moveTo(path.position(path.size() - 1))
            del path
        count += 1
        if (count % _newAgentFrequency) == 0:
            del agent
            agent = placeRandomAgent()
        if (count % _moveObstacleFrequency) == 0:
            obstacleAgent = getRandomObstacle()
            obstacleAgent.moveTo(getRandomPosition())
        signalIterationCompleted()
    del agent

# thread proc for the worker threads
WINAPI: "DWORD" = None
def RunIterations(globalsVP):
    globals = *cGlobals(globalsVP)
    globals.runIterations()

    return 0


void: "static" = None
def RunThreadPoolAndMeasureThroughput(numberOfThreads, globals):
    assertD(numberOfThreads > 0)
    list threadHandles(numberOfThreads)

    std.cout << "starting "
    if numberOfThreads == 1:
        std.cout << "1 thread\n"
    else:
        std.cout << numberOfThreads << " threads\n"

    i: "long" = None
    for i in range(0, numberOfThreads):
        threadHandles[i] = CreateThread(0, 0, RunIterations, LPVOID(globals), 0, 0)

    Sleep(2000)  # warm up time (milliseconds)
    std.cout << "warmed up, starting timer\n"

    startIterationCount = globals.getIterationCount()
    startTime = clock()

    for i in range(0, 30):
        std.cout << '.'
        Sleep(500)
    std.cout << '\n'

    endIterationCount = globals.getIterationCount()
    endTime = clock()

    globals.signalMeasurementCompleted()

    result = WaitForMultipleObjects(numberOfThreads, threadHandles.front(), True, INFINITE)
    assertD(result >= WAIT_OBJECT_0 and result <= WAIT_OBJECT_0 + (numberOfThreads - 1))

    globals.clearMeasurementCompleteSignal()

    duration = double(endTime - startTime) / CLOCKS_PER_SEC
    throughput = (endIterationCount - startIterationCount) / duration

    std.cout << "throughput = " << throughput << " iterations per second\n"

int
main(int argC, char** argV)
    pathEngine = LoadPathEngine("PathEngine", cErrorHandler.refInstance())
    if not pathEngine:
        return 0

    # check if interface for dll loaded is compatible with the headers used for compilation
    if pathEngine.getInterfaceMajorVersion() != PATHENGINE_INTERFACE_MAJOR_VERSION or pathEngine.getInterfaceMinorVersion() < PATHENGINE_INTERFACE_MINOR_VERSION:
        cErrorHandler.refInstance().handle("Fatal", "LoadPathEngine: pathengine version is incompatible with headers used for compilation.",0)
        return 0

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

    list agentShapes
    agentShapes.push_back(shape_Swarmer)
    agentShapes.push_back(shape_Square20)

    list obstacleShapes
    obstacleShapes.push_back(shape_Square60)
    obstacleShapes.push_back(shape_Swarmer)
    obstacleShapes.push_back(shape_Octagon8_20)

    mesh: "iMesh" = None

        buffer: "list" = None
        fullName = "..\\resource\\meshes\\mesh1.tok"
        LoadBinary(fullName.c_str(), buffer)
        mesh = pathEngine.loadMeshFromBuffer("tok", buffer.front(), buffer.size(), 0)

        attributes = [None] * 3  # was char[3]
        attributes[0] = "split_with_circumference_below"
        attributes[1] = "2000"
        attributes[2] = 0
        i: "size_t" = None
        for i in range(0, agentShapes.size()):
            if mesh.shapeCanPathfind(agentShapes[i]):
                continue
            mesh.generateCollisionPreprocessFor(agentShapes[i], attributes)
            mesh.generatePathfindPreprocessFor(agentShapes[i], 0)
        mesh.preprocessGenerationCompleted()

    results: "std.ostringstream" = None

    cGlobals globals(mesh, agentShapes, obstacleShapes, 10, 8 )

    RunThreadPoolAndMeasureThroughput(1, globals)
    RunThreadPoolAndMeasureThroughput(5, globals)
    RunThreadPoolAndMeasureThroughput(40, globals)

    std.cout << "completed"
        c: "char" = None
        std.cin.get(c)

    return 0
