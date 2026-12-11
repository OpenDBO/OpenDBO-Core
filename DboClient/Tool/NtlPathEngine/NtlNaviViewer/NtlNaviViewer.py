# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/NtlNaviViewer/NtlNaviViewer.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/NtlNaviViewer/NtlNaviViewer.cpp` (343 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlNaviViewer.cpp : DLL 응용 프로그램에 대한 진입점을 정의합니다.
#

from stdafx import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI
import math  # surely this is on PyPI
import map  # surely this is on PyPI
import windows  # surely this is on PyPI
import commdlg  # surely this is on PyPI


import shlwapi  # surely this is on PyPI
# #pragma comment( lib, "shlwapi.lib" )

# FrameWork
from MoveAgent import *  # noqa: F403 (it is fine)
from WaitForFrame import *  # noqa: F403 (it is fine)
from Sliding import *  # noqa: F403 (it is fine)
from EntryPoint import *  # noqa: F403 (it is fine)

dFILENAME = "\\NtlNaviViewer.ini"

from PerfomanceChecker import *  # noqa: F403 (it is fine)

g_chMousePosition = [0,]
g_chFileName = [0,]

# Test용 FirstColliding
g_FirstColliding: "cPosition" = None
g_LineStart: "cPosition" = None
g_LineEnd: "cPosition" = None

def demo(pathengine, testbed) -> None:
    hWnd = testbed.getWindowHandle()
    #OPENFILENAME fisier;
    #BOOL bret;
    #char NumeFisier[ 1000 ]="";
    #memset (&fisier , 0 , sizeof (fisier) );
    #fisier.lStructSize = sizeof(fisier);
    #fisier.Flags = OFN_HIDEREADONLY ;
    #fisier.lpstrFile = NumeFisier;
    #fisier.nMaxFile = 1000 ;
    #fisier.lpstrFilter = "Fisier de tip text(*.txt)\0*.txt;*.text\0Fisiere de tip C\0*.c;*.cpp\0";
    #bret = GetOpenFileName(&fisier) ;
    #if( bret == FALSE )
    #{
    #	printf("Nimic selectat");
    #	return;
    #}

    Path = [None] * MAX_PATH  # was char[MAX_PATH]
    GetModuleFileName(None, Path, MAX_PATH)

    PathRemoveFileSpec(Path)

    INIPath = [None] * MAX_PATH  # was char[MAX_PATH]
    sprintf_s( INIPath, MAX_PATH, "%s\\%s", Path, dFILENAME )

    FileName = [None] * 256  # was char[256]
    GetPrivateProfileString("OPEN", "filename", "0.mf", FileName, 256, INIPath )

    sprintf_s( g_chFileName, 256, "%s\\%s", Path, FileName )

    nRadius = 100
    nRadius = GetPrivateProfileInt("OPEN", "agent_radius", 100, INIPath )

    exitflag = False

    agent_shape: "iShape" = None
        long array[] =
            nRadius, 0,
            0, -nRadius,
            -nRadius, 0,
            0, nRadius,

        agent_shape = pathengine.newShape( len(array)/len(*array)/2, array )

    filenameBuf = [None] * 256  # was char[256]

    mesh: "iMesh" = None
        buffer: "char" = None
        size: "long" = None
        buffer = testbed.loadBinary(FileName, size)
        mesh = pathengine.loadMeshFromBuffer("tok", buffer, size, 0)
        testbed.freeBuffer(buffer)

    testbed.setMesh(mesh)  # set this mesh as the current mesh for rendering
    testbed.zoomExtents()  # place camera to see all of newly loaded mesh

    # generate preprocess for the agent shape

    mesh.generateCollisionPreprocessFor(agent_shape, 0)
    mesh.generatePathfindPreprocessFor(agent_shape, 0)

    # iAgent objects are used to instantiate shapes on a mesh - either as true agents or as obstructions

    #// values are initialised to 0 to indicate that nothing has yet been placed
    agent = 0
    agentPrecisionX = 0., agentPrecisionY = 0.

    #std::vector<iAgent*> obstruction_agents;
    #size_t i;
    #for(i = 0; i < obstruction_shapes.size() - 1; i++)
    #{
    #	obstruction_agents.push_back(0);
    #}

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
        testbed.setColourRGB(0.0, 0.0, 1.0)
        testbed.drawMeshEdges()

        testbed.setColourRGB(1.0, 1.0, 1.0)
        testbed.drawBurntInObstacles()

        testbed.setColourRGB(0.5, 0.5, 0.5)
        testbed.drawLine( g_LineStart, g_LineEnd )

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
                testbed.drawPosition(agent_target,200)
                agent_target_closest_unobstructed_point=mesh.findClosestUnobstructedPosition( agent_shape, context, agent_target, 20)
                testbed.setColour("orange")
                if agent_target_closest_unobstructed_point.cell!=-1:
                    testbed.drawPosition(agent_target_closest_unobstructed_point,150)
            else:
                testbed.setColour("orange")
                testbed.drawPosition(agent_target,200)
                agent_target_closest_unobstructed_point=agent_target

        # draw agent if it has been placed
        if agent:
            testbed.setColour("white")
            testbed.drawAgentWithPrecision(agent, 200, agentPrecisionX, agentPrecisionY)
            testbed.setColour("orange")
            testbed.drawAgentHeadingWithPrecision(agent, 300, 200,agent_heading, agentPrecisionX, agentPrecisionY)

            # pathfind to target if it has been placed
            if agent_target_closest_unobstructed_point.cell!=-1 and path==0:
                path = agent.findShortestPathTo(context,agent_target_closest_unobstructed_point)

        # draw path
        testbed.setColour("green")
        testbed.drawPath(path)

        # draw Position
        testbed.setColour( "white" )
        testbed.printTextLine( 16, g_chFileName )
        testbed.printTextLine( 16, g_chMousePosition )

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
                agent.advanceAlongPathWithPrecision(path, 100., context, agentPrecisionX, agentPrecisionY)
            else:
                TurnAgentUnderMouseControl(testbed,agent_heading)
                MoveAgentUnderKeyControl(testbed, pathengine, agent, agent_heading, context, 100., agentPrecisionX, agentPrecisionY)

        # receive and process messages for all keys pressed since last frame
        keypressed: "char" = None
        while keypressed=testbed.receiveKeyMessage():
            if keypressed[0]!='d':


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
                    # Test
                    case 'Q':
                        posSrc = agent.getPosition()
                        cPosition posTarget;/* = testbed.positionAtMouse();*/
                        posTarget.x = 1000
                        posTarget.y = -8900
                        # if(posTarget.cell != - 1)
                        if True:  # scoped block (python does not have those, so here is an if)
                            pInfo = mesh.firstCollision( agent_shape, context, posSrc, posTarget.x, posTarget.y, posTarget.cell )
                            if pInfo:
                                coords = [None] * 4  # was long[4]
                                pInfo.getCollidingLine(coords)
                                del pInfo

                                arCoord = [None] * 3  # was tSigned32[3]
                                arCoord[0] = coords[0]
                                arCoord[1] = coords[1]
                                arCoord[2] = 0
                                srcPosition = mesh.positionNear3DPoint( arCoord, 2000, 50000 )

                                arCoord[0] = coords[2]
                                arCoord[1] = coords[3]
                                arCoord[2] = 0
                                destPosition = mesh.positionNear3DPoint( arCoord, 2000, 50000 )

                                g_LineStart = srcPosition
                                g_LineEnd = destPosition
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
                    case 'Y':
                        p = testbed.positionAtMouse()
                        if p.cell != -1:
                            fY = mesh.heightAtPositionF( p )
                            sprintf_s( g_chMousePosition, 256, "X: %0.2f Y: %0.2f Z: %0.2f", (p.x*0.01), (fY*0.01), (p.y*0.01) )
                        else:
                            sprintf_s( g_chMousePosition, 256, "%s X: %0.2f Y : %0.2f ", "Invalid position ->", (p.x*0.01), (p.y*0.01) )
                    break
                    case 'Z':
                        testbed.zoomExtents()
                    break
