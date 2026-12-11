# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/Demo.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/Demo.cpp` (293 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from Demo import *  # noqa: F403 (it is fine)
from Scene import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.StandardXMLOutputStream import *  # noqa: F403 (it is fine)
from platform_common.FileOutputStream import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void
def Demo():
    maxStepHeight = 500  # allow maximum 50 centimetres step height
    maxSlope = 65  # allow maximum 65% gradient

    scene: "cScene" = None
        buffer: "list" = None
        LoadBinary("..\\resource\\placement3D\\demoPlacement.xml", buffer)
        if buffer.empty():
            Error("Fatal", "Failed loading placement file.")
            return
        parsedOK = ParseXML(buffer[0], tUnsigned32(buffer.size()), scene)
        if not parsedOK:
            Error("Fatal", "Failed to parse placement file as xml.")
            return

    if scene.empty():
        Error("Fatal", "Scene is empty.")
        return
    scene.initSelection()
    scene.zoomExtentsAll()

    testBed = nSingletons.testBedI()
    pathEngine = nSingletons.pathEngineI()

    agentShape: "iShape" = None
        tSigned32 shapeCoords[] =
            80,200,
            200,80,
            200,-80,
            80,-200,
            -80,-200,
            -200,-80,
            -200,80,
            -80,200,
        agentShape = pathEngine.newShape(len(shapeCoords) / len(*shapeCoords) / 2, shapeCoords)

    agentHeights: "list" = None
    agentHeights.push_back(1700)  # 1 metre 70 centimetres
    agentHeights.push_back(2800)  # 2 metres 80 centimetres
    agentHeights.push_back(500)  # 50 centimetres
    currentAgentHeight = 0

    while 1:
        proceedToNextState: "bool" = None
        proceedToNextState = False
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            scene.updateWithEditing()
            scene.render(True)
            testBed.setColour("green")
                oss: "std.ostringstream" = None
                oss << "Current agent height is: " << agentHeights[currentAgentHeight] << " (millimeters)"
                testBed.printTextLine(10, oss.str().c_str())

            keyPressed: "char" = None
            while keyPressed = testBed.receiveKeyMessage():
                if keyPressed[0]!='d':
                    # only interested in key down messages
                    continue
                match keyPressed[1]:
                    case '_':
                        if strcmp("SPACE", keyPressed + 2) == 0:
                            proceedToNextState = True
                            break
                    break
                    case 'H':
                        currentAgentHeight += 1
                    if currentAgentHeight == SizeL(agentHeights):
                        currentAgentHeight = 0
                    break
                scene.handleKeyPress(keyPressed)

            testBed.update()
        while not proceedToNextState:

            cFileOutputStream fos("..\\resource\\placement3D\\demoPlacement.xml")
            cStandardXMLOutputStream xos(fos)
            scene.save(xos)

        mesh = scene.buildGround(agentHeights[currentAgentHeight], maxStepHeight, maxSlope)

        if mesh == 0:
            Error("NonFatal", "No ground faces in result of 3D content processing. Returning to edit mode.")
            continue

        mesh.generateCollisionPreprocessFor(agentShape, 0)
        mesh.generatePathfindPreprocessFor(agentShape, 0)
        testBed.setMesh(mesh)

        agent = 0
        agentPath = 0
        failedPlacementMarker: "cPosition" = None
        failedTargetMarker: "cPosition" = None
        failedPathfindMarker: "cPosition" = None
        failedPlacementMarker.cell = -1
        paused = True
        renderScene = False

        proceedToNextState = False
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if renderScene:
                testBed.setAdditiveBlending(0.2)
                scene.render(False)
                testBed.setOpaque()
            testBed.setColour("green")
            testBed.drawMesh()
            testBed.setColour("darkGreen")
            testBed.drawMeshEdges()
            testBed.setColour("orange")
            testBed.drawAgent(agent, agentHeights[currentAgentHeight])
            testBed.drawPath(agentPath)
            testBed.setColour("red")
            if failedPlacementMarker.cell != -1:
                testBed.drawPosition(failedPlacementMarker, 1000)
                testBed.printTextLine(10, "Failed to resolve an unobstructed position for agent placement")
            elif failedTargetMarker.cell != -1:
                testBed.drawPosition(failedTargetMarker, 1000)
                testBed.printTextLine(10, "Failed to resolve an unobstructed target position")
            elif failedPathfindMarker.cell != -1:
                testBed.drawPosition(failedPathfindMarker, 1000)
                testBed.printTextLine(10, "No path to the selected target")
            if paused:
                testBed.setColour("white")
                testBed.printTextLine(10, "Paused")
            elif agent:
                agent.advanceAlongPath(agentPath, 200., 0)

            keyPressed: "char" = None
            while keyPressed = testBed.receiveKeyMessage():
                if keyPressed[0]!='d':
                    # only interested in key down messages
                    continue
                match keyPressed[1]:
                    case '_':
                        if strcmp("SPACE", keyPressed + 2) == 0:
                            proceedToNextState = True
                            break
                    break
                    case 'R':
                        renderScene = not renderScene
                    break
                    case 'P':
                        paused = not paused
                    break
                    case 'A':
                        failedPlacementMarker.cell = -1
                    failedTargetMarker.cell = -1
                    failedPathfindMarker.cell = -1
                    if agentPath:
                        del agentPath
                        agentPath = 0
                    # place or move the player controlled agent
                    if True:  # scoped block (python does not have those, so here is an if)
                        p = testBed.positionAtMouse()
                        if p.cell == -1:
                            break
                        unobstructedP = mesh.findClosestUnobstructedPosition(agentShape, 0, p, 1000)  # resolve unobstructed position within range of 1 metre
                        if unobstructedP.cell == -1:
                            failedPlacementMarker = p
                            break
                        # place the agent if not yet placed, otherwise move to the requested position
                        if not agent:
                            agent = mesh.placeAgent(agentShape, unobstructedP)
                        else:
                            agent.moveTo(unobstructedP)
                    break
                    case 'T':
                        if agent:
                            # set a target for pathfinding
                            failedPlacementMarker.cell = -1
                            failedTargetMarker.cell = -1
                            failedPathfindMarker.cell = -1
                            if agentPath:
                                del agentPath
                                agentPath = 0

                            p = testBed.positionAtMouse()
                            if p.cell == -1:
                                break
                            unobstructedP = mesh.findClosestUnobstructedPosition(agentShape, 0, p, 1000)  # resolve unobstructed position within range of 1 metre
                            if unobstructedP.cell == -1:
                                failedTargetMarker = p
                                break
                            agentPath = agent.findShortestPathTo(0, unobstructedP)
                            if agentPath == 0:
                                failedPathfindMarker = unobstructedP
                    break

            testBed.update()
        while not proceedToNextState:

            testBed.releaseMesh()
        del mesh
