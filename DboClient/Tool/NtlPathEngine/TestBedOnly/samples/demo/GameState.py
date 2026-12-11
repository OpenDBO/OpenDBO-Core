# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameState.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameState.cpp` (681 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from GameState import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from GameObject import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)
from iBehaviour import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
from Resources import *  # noqa: F403 (it is fine)
from MoveAgent import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import math  # surely this is on PyPI

using str

def __init__(self, templates, levelScript):
    _frameScript = levelScript.refFirstChildWithName("frame")

    assertD(gGameState == 0)
    gGameState = self

        buffer: "char" = None
        size: "long" = None
        fileName = "..\\resource\\meshes\\"
        fileName += "demo_"
        fileName += levelScript.getAttribute("mesh")
        fileName += ".tok"
        buffer = gTestBed.loadBinary(fileName.c_str(), size)
        _mesh = gPathEngine.loadMeshFromBuffer("tok", buffer, size, 0)
        gTestBed.freeBuffer(buffer)

    gTestBed.setMesh(gGameState._mesh)
    gTestBed.zoomExtents()

    _switchesContext = _mesh.newContext()
    _obstructionsContext = _mesh.newContext()
    _collisionCheckersContext = _mesh.newContext()

    i: "long" = None
    for i in range(0, _mesh.getNumberOfAnchors()):
        position: "cPosition" = None
        orientationL: "long" = None
        id: "char" = None
        _mesh.retrieveAnchorByIndex(i, position, orientationL, id)
        if strncmp(id, "place.", 6) == 0:
            orientationF = float(orientationL)
            orientationF *= 6.283185
            orientationF /= 1048576.0
            _objects.push_back(cGameObject(_objects.size(), _mesh, position, templates, id + 6, orientationF))
    for i in range(0, _mesh.getNumberOfNamedObstacles()):
        agent: "iAgent" = None
        id: "char" = None
        _mesh.retrieveNamedObstacleByIndex(i, agent, id)
        _objects.push_back(cGameObject(_objects.size(), templates, id, agent))

    # add objects that should act as switches to the switches context
    # add fixed obstacles to a temporary context - these will be burnt in
    # the 'collision checkers' context is used when moving agents in the obstructions context

    if True:  # scoped block (python does not have those, so here is an if)
        burnInContext = _mesh.newContext()
        for i in range(0, long(_objects.size())):
            initTemplate = _objects[i].refTemplate()
            if initTemplate.getAttribute("isSwitch") == "true":
                _switchesContext.addAgent(_objects[i].getAgent())
            if initTemplate.getAttribute("burnIn") == "true":
                burnInContext.addAgent(_objects[i].getAgent())
            if initTemplate.getAttribute("isCollisionChecker") == "true":
                _collisionCheckersContext.addAgent(_objects[i].getAgent())
            if initTemplate.getAttribute("isPushable") == "true":
                _obstructionsContext.addAgent(_objects[i].getAgent())
        _mesh.burnContextIntoMesh(burnInContext)
        del burnInContext

    # doors are represented by two objects, for the open and closed states
    # the states are encoded into the name (together with a base name)
    # doors are initialised as closed

    for i in range(0, long(_objects.size())):
        pos = _objects[i].name().find(":")
        if pos != string.npos:
            string state(_objects[i].name().c_str() + pos + 1)
            if state == "closed":
                _obstructionsContext.addAgent(_objects[i].getAgent())
            else:
                if state == "open":
                    _objects[i]._visible = False

    for i in range(0, long(_objects.size())):
        initTemplate = _objects[i].refTemplate()
        if initTemplate.getAttribute("requiresCollisionPreprocess") == "true":
            if not gGameState.getMesh().shapeCanCollide(_objects[i].getShape()):
                gGameState.getMesh().generateCollisionPreprocessFor(_objects[i].getShape(), 0)
        if initTemplate.getAttribute("requiresPathfindPreprocess") == "true":
            if not gGameState.getMesh().shapeCanCollide(_objects[i].getShape()):
                gGameState.getMesh().generateCollisionPreprocessFor(_objects[i].getShape(), 0)
            if not gGameState.getMesh().shapeCanPathfind(_objects[i].getShape()):
                gGameState.getMesh().generatePathfindPreprocessFor(_objects[i].getShape(), 0)

    _agentsOverlappedBuffer.resize(_objects.size())

    _cameraDistance = 3300.0
    _cameraHeading = 3.14
    _cameraElevation = 1.0

    _lookAtActive = False
    _endLevel = False

    # a final stage of object initialisation is performed once game state initialisation is complete
    # this includes creation of default behaviour, setting default target, etc

    for i in range(0, long(_objects.size())):
        _objects[i].completeInitialisation()


def __del__(self):
    i: "size_t" = None
    for i in range(0, _objects.size()):
        del _objects[i]
    del _mesh

cGameObject*
def findObject(self, contentName):
    i: "size_t" = None
    for i in range(0, _objects.size()):
        if _objects[i].contentName() == contentName:
            return _objects[i]
    attributes = [None] * 3  # was char[3]
    attributes[0] = "object_name"
    attributes[1] = contentName.c_str()
    attributes[2] = 0
    Error("Fatal", "An object requested by the script was not found.", attributes)
    return 0
void
def findAllObjectsWithType(self, type, result):
    i: "long" = None
    for i in range(0, long(_objects.size())):
        if _objects[i].type() == type:
            result.push_back(_objects[i])

cGameObject*
def resolveObjectArgument(self, command):
    objectName = command.getAttribute("object")
    if objectName.empty():
        assertD(gCurrentObject)
        return gCurrentObject
    return findObject(objectName)

void
def updateCollisionFor(self, object):
    if object.collisionFlagsAreValid():
        return
    object.initialiseCollisionFlags()
    numberOverlapped: "long" = None
    object.getAgent().getAllAgentsOverlapped(_switchesContext, _agentsOverlappedBuffer.front(), numberOverlapped)
    i: "long" = None
    for i in range(0, numberOverlapped):
        overlapped = cGameObject(_agentsOverlappedBuffer[i].getUserData())
        object.setCollisionFlag(*overlapped)

void
def update(self):
    i: "size_t" = None
    for i in range(0, _objects.size()):
        _objects[i].update()
        _objects[i].invalidateCollisionFlags()
    _lookAtActive = False
    for i in range(0, _frameScript._children.size()):
        gGameState.execute(_frameScript._children[i])
    if gTestBed.getRightMouseState():
        # mouse movement controls the camera
        TurnAgentUnderMouseControl(gTestBed, _cameraHeading, _cameraElevation)

void
def draw(self):
    gTestBed.setColourRGB(0.0,0.0,0.85)
    gTestBed.drawMesh()
    gTestBed.drawMeshEdges()
    i: "size_t" = None
    for i in range(0, gGameState._objects.size()):
        gGameState._objects[i].draw()

    freeCameraOn = False
    if gTestBed.getKeyState("C"):
        freeCameraOn = gTestBed.getKeyState("_LSHIFT")

    if _lookAtActive:
        gTestBed.displaySplashImage(0, 0, cResources.SPLASH_CAMERA)
    elif not freeCameraOn:
        player = gGameState.findObject("player")
        if player:
            gTestBed.lookAtWithPrecision(player.getPosition(), player.getPrecisionX(), player.getPrecisionY(), _cameraHeading, _cameraElevation, _cameraDistance)

bool
def levelCompleted(self, result):
    if _endLevel:
        result = _result
        return True
    return False

void
def execute(self, command):
    if command._name == "setVisible":
        object = resolveObjectArgument(command)
        object._visible = True
    else:
        if command._name == "setInvisible":
            object = resolveObjectArgument(command)
            object._visible = False
    else:
        if command._name == "setColour":
            object = resolveObjectArgument(command)
            object._colour = command.getAttribute("value")
    else:
        if command._name == "setToggledColour":
            object = resolveObjectArgument(command)
            object._toggledColour = command.getAttribute("value")
    else:
        if command._name == "setToggled":
            object = resolveObjectArgument(command)
            object._toggled = True
    else:
        if command._name == "clearToggled":
            object = resolveObjectArgument(command)
            object._toggled = False
    else:
        if command._name == "toggleDoorState":
            string openName("door.")
            openName += command.getAttribute("door")
            openName += ":"
            string closedName(openName)
            openName += "open"
            closedName += "closed"
            open = findObject(openName)
            closed = findObject(closedName)
            if open._visible:
                open._visible = False
                _obstructionsContext.removeAgent(open.getAgent())
                closed._visible = True
                _obstructionsContext.addAgent(closed.getAgent())
            else:
                open._visible = True
                _obstructionsContext.addAgent(open.getAgent())
                closed._visible = False
                _obstructionsContext.removeAgent(closed.getAgent())
    else:
        if command._name == "setDoorOpen":
            string openName("door.")
            openName += command.getAttribute("door")
            openName += ":"
            string closedName(openName)
            openName += "open"
            closedName += "closed"
            open = findObject(openName)
            closed = findObject(closedName)
            if closed._visible:
                open._visible = True
                _obstructionsContext.addAgent(open.getAgent())
                closed._visible = False
                _obstructionsContext.removeAgent(closed.getAgent())
    else:
        if command._name == "setDoorClosed":
            string openName("door.")
            openName += command.getAttribute("door")
            openName += ":"
            string closedName(openName)
            openName += "open"
            closedName += "closed"
            open = findObject(openName)
            closed = findObject(closedName)
            if open._visible:
                open._visible = False
                _obstructionsContext.removeAgent(open.getAgent())
                closed._visible = True
                _obstructionsContext.addAgent(closed.getAgent())
    else:
        if command._name == "setFlag":
            _flags[command.getAttribute("flag")] = command.attributeAsLongWithDefault("value", 1)
    else:
        if command._name == "clearFlag":
            _flags[command.getAttribute("flag")] = 0
    else:
        if command._name == "decrement":
            ref = _flags[command.getAttribute("flag")]
            if ref:
                ref -= 1
    else:
        if command._name == "setSpeed":
            object = resolveObjectArgument(command)
            object.setSpeed(command.attributeAsFloat("value"))
    else:
        if command._name == "endLevel":
            _endLevel = True
            _result = command.getAttribute("result")
    else:
        if command._name == "setBehaviour":
            object = resolveObjectArgument(command)
            object.setBehaviour(command)
    else:
        if command._name == "setDefaultBehaviour":
            object = resolveObjectArgument(command)
            object.setDefaultBehaviour()
    else:
        if command._name == "setTarget":
            object = resolveObjectArgument(command)
            object.setTarget(findObject(command.getAttribute("target")))
    else:

        # conditional, looping, or programmatical constructs

        if command._name == "if":
            assertR(command._children.size() > 1)
            if evaluate(command._children[0]):
                i: "size_t" = None
                for i in range(1, command._children.size()):
                    if command._children[i]._name != "else":
                        execute(command._children[i])
            else:
                i: "size_t" = None
                for i in range(1, command._children.size()):
                    if command._children[i]._name != "else":
                        continue
                    j: "size_t" = None
                    for j in range(0, command._children[i]._children.size()):
                        execute(command._children[i]._children[j])
    else:
        if command._name == "forAllOfType":
            toRestore = gCurrentObject
            type = command.getAttribute("type")
            i: "long" = None
            for i in range(0, long(_objects.size())):
                object = gGameState._objects[i]
                if object.type() == type:
                    gCurrentObject = object
                    j: "size_t" = None
                    for j in range(0, command._children.size()):
                        execute(command._children[j])
            gCurrentObject = toRestore
    else:
        if command._name == "commented":
            pass  # TODO(snake): port the rest of this
    else:

        # commands that feed through directly to the testbed or rendering parameters

        if command._name == "playSound":
            gTestBed.playSound(command.attributeAsLong("index"))
    else:
        if command._name == "lookAt":
            object = resolveObjectArgument(command)
            target = object.getPosition()
            angle: "float" = None
            if command.hasAttribute("faceTowards"):
                faceTowardsObject = findObject(command.getAttribute("faceTowards"))
                faceTowardsPosition = faceTowardsObject.getPosition()
                dx = target.x - faceTowardsPosition.x
                dy = target.y - faceTowardsPosition.y
                angle = float(atan2(double(dx), double(dy)))
            else:
                angle = command.attributeAsFloatWithDefault("angle", 0.)
            gTestBed.lookAt(target, angle, command.attributeAsFloatWithDefault("elevation", 1.), command.attributeAsFloatWithDefault("distance", 3300.) )
            _lookAtActive = True
    else:
        if command._name == "setCameraDistance":
            _cameraDistance = command.attributeAsFloat("value")
    else:
        pass  # TODO(snake): port the rest of this

        # command not recognised

    if True:  # scoped block (python does not have those, so here is an if)
        attributes = [None] * 3  # was char[3]
        attributes[0] = "tag"
        attributes[1] = command._name.c_str()
        attributes[2] = 0
        Error("NonFatal", "Unknown command tag. Skipping.", attributes)

bool
def evaluate(self, expression):
    if expression._name == "and":
        assertR(expression._children.size() >= 2)
        i: "size_t" = None
        for i in range(0, expression._children.size()):
            if not evaluate(expression._children[i]):
                return False
        return True
    if expression._name == "or":
        assertR(expression._children.size() >= 2)
        i: "size_t" = None
        for i in range(0, expression._children.size()):
            if evaluate(expression._children[i]):
                return True
        return False
    if expression._name == "not":
        assertR(expression._children.size() == 1)
        return not evaluate(expression._children[0])
    if expression._name == "overlaps":
        tester = resolveObjectArgument(expression)
        target = findObject(expression.getAttribute("target"))
        assertR(tester)
        assertR(target)
        updateCollisionFor(*tester)
        return tester.testCollisionFlag(*target)
    if expression._name == "flagSet":
        return _flags[expression.getAttribute("flag")] != 0
    if expression._name == "flagNotSet":
        return _flags[expression.getAttribute("flag")] == 0
    if expression._name == "flagEquals":
        return _flags[expression.getAttribute("flag")] == expression.attributeAsLong("value")
    if expression._name == "flagInRange":
        value = _flags[expression.getAttribute("flag")]
        return value >= expression.attributeAsLong("rangeStart") and value <= expression.attributeAsLong("rangeEnd")
    if expression._name == "isToggled":
        object = resolveObjectArgument(expression)
        return object._toggled
    if expression._name == "isNotToggled":
        object = resolveObjectArgument(expression)
        return not object._toggled
    if expression._name == "isVisible":
        object = resolveObjectArgument(expression)
        return object._visible
    if expression._name == "isInvisible":
        object = resolveObjectArgument(expression)
        return not object._visible
    if expression._name == "doorIsOpen":
        string openName("door.")
        openName += expression.getAttribute("door")
        openName += ":open"
        open = findObject(openName)
        return open._visible
    if expression._name == "doorIsClosed":
        string openName("door.")
        openName += expression.getAttribute("door")
        openName += ":open"
        open = findObject(openName)
        return not open._visible
    if expression._name == "isObstruction":
        object = resolveObjectArgument(expression)
        return _obstructionsContext.includes(object.getAgent())
    if expression._name == "inRange":
        object = resolveObjectArgument(expression)
        object2 = findObject(expression.getAttribute("object2"))
        range = expression.attributeAsLong("range")
        assertD(range >= 0)
        distance = long(object.distanceTo(*object2))
        if distance < 0:
            distance = -distance
        return distance <= range

    # expression not recognised

    attributes = [None] * 3  # was char[3]
    attributes[0] = "tag"
    attributes[1] = expression._name.c_str()
    attributes[2] = 0
    Error("NonFatal", "Unknown expression tag. Returning false.", attributes)
    return False
