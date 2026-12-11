# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/testapplication/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/testapplication/Main.cpp` (362 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
from MoveAgent import *  # noqa: F403 (it is fine)
from WaitForFrame import *  # noqa: F403 (it is fine)
import sstream  # surely this is on PyPI
import vector  # surely this is on PyPI
import math  # surely this is on PyPI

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
    exitflag = False

    # create shapes
    agent_shape: "iShape" = None
    list obstruction_shapes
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
        obstruction_shapes.push_back(pathengine.newShape(len(array)/len(*array)/2,array))
        long array[]=
            10,35,
            20,-20,
            -10,-30,
            -15,32,
        obstruction_shapes.push_back(pathengine.newShape(len(array)/len(*array)/2,array))
        long array[]=
            15,60,
            50,0,
            10,-40,
            -40,-40,
            -40,-5,
        obstruction_shapes.push_back(pathengine.newShape(len(array)/len(*array)/2,array))
        long array[]=
            15,20,
            18,-5,
            7,-20,
            -18,-18,
            -16,16,
        obstruction_shapes.push_back(pathengine.newShape(len(array)/len(*array)/2,array))
    obstruction_shapes.push_back(0)

    mesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        buffer = testbed.loadBinary("..\\resource\\meshes\\mesh1.xml", size)
        mesh = pathengine.loadMeshFromBuffer("xml", buffer, size, 0)
        testbed.freeBuffer(buffer)

    testbed.setMesh(mesh)  # set this mesh as the current mesh for rendering
    testbed.zoomExtents()  # place camera to see all of newly loaded mesh

    # generate preprocess for the agent shape
    mesh.generateCollisionPreprocessFor(agent_shape, 0)
    mesh.generatePathfindPreprocessFor(agent_shape, 0)

    # iAgent objects are used to instantiate shapes on a mesh - either as true agents or as obstructions

    # values are initialised to 0 to indicate that nothing has yet been placed
    agent = 0
    agentPrecisionX = 0., agentPrecisionY = 0.
    list obstruction_agents
    i: "size_t" = None
    for i in range(0, obstruction_shapes.size() - 1):
        obstruction_agents.push_back(0)

    # iCollisionContext objects encapsulate a state of collision on a mesh - essentially this is a collection of agents
    context = mesh.newContext()

    # target position for pathfinding
    agent_target: "cPosition" = None
    # path to target
    path = 0

    # direction agent is currently facing
    agent_heading = 0

    drawExpansion = False
    paused = False

    while not exitflag:
        # draw mesh
        testbed.setColourRGB(0.0,0.0,0.85)
        testbed.drawMesh()
        testbed.setColour("blue")
        testbed.drawMeshEdges()

        if drawExpansion:
            testbed.setColour("orange")
            testbed.drawMeshExpansion(agent_shape)
            testbed.drawSmallConvexExpansions(agent_shape)

        # determine closest unobstructed point to agent target if necessary,
        # draw target and closest unobstructed point as appropriate
        agent_target_closest_unobstructed_point: "cPosition" = None
        if agent_target.cell!=-1:
            if mesh.testPointCollision(agent_shape,context,agent_target):
                testbed.setColour("red")
                testbed.drawPosition(agent_target,20)
                agent_target_closest_unobstructed_point=mesh.findClosestUnobstructedPosition( agent_shape, context, agent_target, 20)
                testbed.setColour("orange")
                if agent_target_closest_unobstructed_point.cell!=-1:
                    testbed.drawPosition(agent_target_closest_unobstructed_point,15)
            else:
                testbed.setColour("orange")
                testbed.drawPosition(agent_target,20)
                agent_target_closest_unobstructed_point=agent_target

        # draw agent if it has been placed
        if agent:
            testbed.setColour("white")
            testbed.drawAgentWithPrecision(agent, 70, agentPrecisionX, agentPrecisionY)
            testbed.setColour("orange")
            testbed.drawAgentHeadingWithPrecision(agent, 30, 70,agent_heading, agentPrecisionX, agentPrecisionY)

            # pathfind to target if it has been placed
            if agent_target_closest_unobstructed_point.cell!=-1 and path==0:
                path = agent.findShortestPathTo(context,agent_target_closest_unobstructed_point)

        # draw path
        testbed.setColour("green")
        testbed.drawPath(path)

        # draw any obstacles which have been placed
        i: "size_t" = None
        for i in range(0, obstruction_agents.size()):
            if obstruction_agents[i]:
                if obstruction_agents[i].getTraverseCost() == -1.:
                    testbed.setColour("red")
                    testbed.drawAgent(obstruction_agents[i], 20)
                else:
                    testbed.setColour("brown")
                    testbed.drawAgent(obstruction_agents[i], 4)
                if drawExpansion:
                    testbed.setColour("orange")
                    testbed.drawAgentExpansion(obstruction_agents[i], agent_shape)

        # tell the testbed to render this frame
        testbed.update()

        WaitForFrame()

        if agent:
            if path and not paused:
                if path.size()>=2:
                    # set heading for the current path section
                    next_target = path.position(1)
                    current = agent.getPosition()
                    long dx,dy
                    dx=next_target.x-current.x
                    dy=next_target.y-current.y
                    agent_heading = float(atan2(double(dx),double(dy)))
                agent.advanceAlongPathWithPrecision(path, 11., context, agentPrecisionX, agentPrecisionY)
            else:
                TurnAgentUnderMouseControl(testbed,agent_heading)
                MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, 7., agentPrecisionX, agentPrecisionY)

        # receive and process messages for all keys pressed since last frame
        keypressed: "char" = None
        while keypressed=testbed.receiveKeyMessage():
            if keypressed[0]!='d':  # is it a key down message?
                continue

            if keypressed[1]>='6' and keypressed[1]<='9':
                # move obstruction shape
                index = keypressed[1]-'6'
                if size_t(index) < obstruction_agents.size():
                    # get the position on the mesh under the mouse
                    # p.cell is set to -1 if the mouse is not over the mesh
                    p = testbed.positionAtMouse()
                    if p.cell!=-1 and (agent==0 or not agent.testCollisionDirectlyAgainstPlacedShape(obstruction_shapes[index],p)):
                        # place the obstruction if not yet placed, otherwise move to the requested position
                        if not obstruction_agents[index]:
                            obstruction_agents[index]=mesh.placeAgent(obstruction_shapes[index],p)
                            context.addAgent(obstruction_agents[index])
                        else:
                            obstruction_agents[index].moveTo(p)
                        # holding the left shift key makes the obstacle a 'soft obstacle'
                        if testbed.getKeyState("_LSHIFT"):
                            # note that the cost is in addition to base movement cost
                            # so movement through the obstacle will cost twice as much as movement around
                            obstruction_agents[index].setTraverseCost(1.)
                        else:
                            obstruction_agents[index].setTraverseCost(-1.)
                        # the current path may need to be regenerated
                        del path
                        path = 0
                continue

            match keypressed[1]:
                case '_':
                    if not strcmpi("ESCAPE",keypressed+2):
                        exitflag=True
                    break
                case '4':
                    # move or place the agent
                    p = testbed.positionAtMouse()
                    if p.cell!=-1 and not mesh.testPointCollision(agent_shape,context,p):
                        if not agent:
                            agent=mesh.placeAgent(agent_shape,p)
                        else:
                            agent.moveTo(p)
                        agent_target.cell = -1
                        del path
                        path = 0
                break
                case '5':
                    # set a target for pathfinding
                    p = testbed.positionAtMouse()
                    if p.cell!=-1:
                        agent_target=p
                    del path
                    path = 0
                break
                case 'W':
                    case 'A':
                        case 'S':
                            case 'D':
                                # a direct control key has been pressed
                                # delete path
                                # control will revert to user control
                                agent_target.cell = -1
                del path
                path = 0
                break
                case 'E':
                    drawExpansion = not drawExpansion
                break
                case 'P':
                    paused = not paused
                break
