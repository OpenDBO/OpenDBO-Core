# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/tutorial3/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/tutorial3/Main.cpp` (272 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import string  # surely this is on PyPI
import math  # surely this is on PyPI
from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)

def demo(pathengine, testbed) -> None: ...

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def TestApplicationEntryPoint(pathengine, testbed) -> "void __stdcall":
        # check if interfaces are compatible with the headers used for compilation
        if testbed.getInterfaceMajorVersion()!=TESTBED_INTERFACE_MAJOR_VERSION or testbed.getInterfaceMinorVersion()<TESTBED_INTERFACE_MINOR_VERSION:
            testbed.reportError("Fatal","TestApplication: testbed version is incompatible with headers used for compilation.")
            return
        if pathengine.getInterfaceMajorVersion()!=PATHENGINE_INTERFACE_MAJOR_VERSION or pathengine.getInterfaceMinorVersion()<PATHENGINE_INTERFACE_MINOR_VERSION:
            testbed.reportError("Fatal","TestApplication: pathengine version is incompatible with headers used for compilation.")
            return

        demo(pathengine,testbed)



def demo(pathengine, testbed) -> None:
    mesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        buffer=testbed.loadBinary("..\\resource\\meshes\\mesh1.xml",size)
        mesh=pathengine.loadMeshFromBuffer("xml", buffer, size, 0)
        testbed.freeBuffer(buffer)
    testbed.setMesh(mesh)
    testbed.zoomExtents()


    # create shapes
    agent_shape: "iShape" = None
    obstruction_shape1: "iShape" = None
    obstruction_shape2: "iShape" = None
        long array[]=
            8,20,
            20,8,
            20,-8,
            8,-20,
            -8,-20,
            -20,-8,
            -20,8,
            -8,20,
        agent_shape=pathengine.newShape(len(array)/len(*array)/2,array)
        long array[]=
            30,30,
            30,-30,
            -30,-30,
            -30,30,
        obstruction_shape1=pathengine.newShape(len(array)/len(*array)/2,array)
        long array[]=
            10,35,
            20,-20,
            -10,-30,
            -15,32,
        obstruction_shape2=pathengine.newShape(len(array)/len(*array)/2,array)

    # generate collision and pathfinding preprocess for the agent shape
    mesh.generateCollisionPreprocessFor(agent_shape, 0)
    mesh.generatePathfindPreprocessFor(agent_shape, 0)

    # iAgent objects are used to instantiate shapes on a mesh - either as true agents or as obstructions
    # values are initialised to 0 here to indicate that nothing has yet been placed
    agent = 0
    obstruction_agent1 = 0
    obstruction_agent2 = 0

    # iCollisionContext objects encapsulate a state of collision on a mesh - essentially this is a set of agents
    context = mesh.newContext()

    # direction agent is currently facing
    agent_heading = 0

    # the agents current path
    path = 0

    exitflag = False
    while not exitflag:
        testbed.setColourRGB(0.0,0.0,0.85)
        testbed.drawMesh()
        testbed.setColour("blue")
        testbed.drawMeshEdges()

        # draw agent if it has been placed
        if agent:
            testbed.setColour("white")
            testbed.drawAgent(agent,20)
            testbed.setColour("orange")
            testbed.drawAgentHeading(agent,30,20,agent_heading)

        # draw any obstructions that have been placed
        if obstruction_agent1:
            testbed.setColour("red")
            testbed.drawAgent(obstruction_agent1,20)
        if obstruction_agent2:
            testbed.setColour("red")
            testbed.drawAgent(obstruction_agent2,20)

        # draw path if there is one
        testbed.setColour("green")
        testbed.drawPath(path)

        testbed.update()

        if agent:
            if testbed.getLeftMouseState():
                # path towards position under mouse
                del path
                path = 0
                target = testbed.positionAtMouse()
                if target.cell!=-1:
                    # modified to add curved path post processing
                    base_path = agent.findShortestPathTo(context, target)
                    if base_path:
                        path = agent.generateCurvedPath(base_path, context, 0, 0, 20, 0.3, 0.4)
                        del base_path
            else:
                if testbed.getRightMouseState():
                    # path away from position under mouse
                    del path
                    path = 0
                    awayfrom = testbed.positionAtMouse()
                    if awayfrom.cell!=-1:
                        imaginary_agent = mesh.placeAgent(obstruction_shape1,awayfrom)
                        context.addAgent(imaginary_agent)
                        # modified to add curved path post processing
                        base_path = agent.findPathAway(context,awayfrom,500)
                        if base_path:
                            path = agent.generateCurvedPath(base_path, context, 0, 0, 20, 0.3, 0.4)
                            del base_path
                        del imaginary_agent
            if path:
                if path.size() >= 2:
                    # set heading from the vector for the current path section
                    next_target = path.position(1)
                    current = agent.getPosition()
                    long dx,dy
                    dx=next_target.x-current.x
                    dy=next_target.y-current.y
                    agent_heading=float(atan2(double(dx),double(dy)))
                agent.advanceAlongPath(path,3,context)

        # receive and process messages for all keys pressed since last frame
        keypressed: "char" = None
        while keypressed=testbed.receiveKeyMessage():
            if keypressed[0]!='d':  # is it a key down message?
                continue

            match keypressed[1]:
                case '_':
                    if strcmp("ESCAPE",keypressed+2)==0:
                        exitflag=True
                    break
                case '4':
                    pass  # TODO(snake): port the rest of this
                    # place or move the agent
                if True:  # scoped block (python does not have those, so here is an if)
                    p = testbed.positionAtMouse()
                    if p.cell!=-1 and not mesh.testPointCollision(agent_shape,context,p):
                        if not agent:
                            agent=mesh.placeAgent(agent_shape,p)
                        else:
                            agent.moveTo(p)
                        del path
                        path = 0
                break
                case '5':
                    pass  # TODO(snake): port the rest of this
                    # place or move obstruction 1
                if True:  # scoped block (python does not have those, so here is an if)
                    p = testbed.positionAtMouse()
                    if p.cell!=-1 and (agent==0 or not agent.testCollisionDirectlyAgainstPlacedShape(obstruction_shape1,p)):
                        # place the agent if not yet placed, otherwise move to the requested position
                        if not obstruction_agent1:
                            obstruction_agent1=mesh.placeAgent(obstruction_shape1,p)
                            context.addAgent(obstruction_agent1)
                        else:
                            obstruction_agent1.moveTo(p)
                        del path
                        path = 0
                break
                case '6':
                    pass  # TODO(snake): port the rest of this
                    # place or move obstruction 2
                if True:  # scoped block (python does not have those, so here is an if)
                    p = testbed.positionAtMouse()
                    if p.cell!=-1 and (agent==0 or not agent.testCollisionDirectlyAgainstPlacedShape(obstruction_shape2,p)):
                        # place the agent if not yet placed, otherwise move to the requested position
                        if not obstruction_agent2:
                            obstruction_agent2=mesh.placeAgent(obstruction_shape2,p)
                            context.addAgent(obstruction_agent2)
                        else:
                            obstruction_agent2.moveTo(p)
                        del path
                        path = 0
                break
