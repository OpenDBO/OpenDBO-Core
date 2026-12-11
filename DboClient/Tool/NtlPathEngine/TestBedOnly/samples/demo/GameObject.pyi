# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameObject.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from i_pathengine import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
iBehaviour = object  # forward declaration (python: "what is a forward declaration")
cGameState = object  # forward declaration (python: "what is a forward declaration")

class cGameObject:
    # initialised by constructor
    self._contentName: "str" = None
    self._type: "str" = None
    self._name: "str" = None
    self._initTemplate: "cSimpleDOM" = None
    self._index: "size_t" = None
    self._shape: "iShape" = None
    self._agent: "iAgent" = None
    float _precisionX, _precisionY
    self._isPushable: "bool" = None
    self._speed: "float" = None

    # initialised in completeInitalisation()
    self._collisionFlagsValid: "bool" = None
    self._collisionFlags: "list" = None
    self._currentBehaviour: "iBehaviour" = None
    self._currentTarget: "cGameObject" = None

    # returns true if the current behaviour completed
    def stepCurrentBehaviour(self) -> "bool": ...

    def setContentName(self, contentName) -> None: ...
    def constructorCommon(self) -> None: ...

    # public:  (we are all consenting adults here)

    # purely graphical attributes
    # these can be accessed and changed at will, for example by script commands
    self._colour: "str" = None
    self._alpha: "float" = None
    self._height: "long" = None
    self._toggledColour: "str" = None
    self._toggledAlpha: "float" = None
    self._toggledHeight: "long" = None
    self._headingIndicatorColour: "str" = None
    self._headingIndicatorSize: "long" = None
    self._visible: "bool" = None  # note that visibility and toggled status are used to control script flow
    self._toggled: "bool" = None
    self._heading: "float" = None

    # at initial construction time, objects are placed and any properties not dependant on other objects or the game state are set

    # shapes index is supplied by template, placed at an anchor
    def __init__(self, index, mesh, position, templates, contentName, orientation): ...
    # obstruction info was retrieved directly from the mesh as an agent
    def __init__(self, index, templates, contentName, agent): ...

    # this method is then called once all objects have been placed and the game state has been initialised
    # at this point the default behaviour is created, default target set, etc.
    def completeInitialisation(self) -> None: ...

    def __del__(self): ...

    # accessor methods
    def contentName(self) -> "str":
        return _contentName
    def name(self) -> "str":
        return _name
    def type(self) -> "str":
        return _type
    def getShape(self) -> "iShape":
        return _shape
    def getAgent(self) -> "iAgent":
        return _agent
    def getPosition(self) -> "cPosition":
        return _agent.getPosition()
    def getPrecisionX(self) -> "float":
        return _precisionX
    def getPrecisionY(self) -> "float":
        return _precisionY
    def getSpeed(self) -> "float":
        return _speed
    def getTarget(self) -> "cGameObject":
        return _currentTarget
    def refTemplate(self) -> "cSimpleDOM":
        return *_initTemplate

    # call through to PathEngine
    #  the obstructions context is applied
    #  in the case of failed path, 0 is returned
    def findShortestPathTo(self, target) -> "iPath": ...
    def findShortestPathTo_IgnoringOneObject(self, target, toIgnore) -> "iPath": ...
    def findPathAway(self, awayFrom, distanceAway) -> "iPath": ...
    def findStraightLinePathTo(self, target) -> "iPath": ...

    # agent movement
    def moveUnderDirectControl(self, localX, localY, speedMultiplier) -> None: ...
    def moveInDirection(self, dX, dY) -> "bool": ...
    def advanceAlongPath(self, path, speedMultiplier=1.) -> "bool": ...

    def faceTowards(self, target) -> None: ...

    def distanceTo(self, rhs) -> "float": ...
    def distanceTo(self, p) -> "float": ...

    def setDefaultTarget(self) -> None: ...
    def setTarget(self, value) -> None:
        _currentTarget = value
    def setSpeed(self, value) -> None:
        _speed = value

    def setBehaviour(self, element) -> None: ...
    def setDefaultBehaviour(self) -> None: ...

    # these collision flags are used to speed up collision checking against objects that are designated as switches
    def invalidateCollisionFlags(self) -> None: ...
    def collisionFlagsAreValid(self) -> "bool": ...
    def initialiseCollisionFlags(self) -> None: ...
    def setCollisionFlag(self, collisionTarget) -> None: ...
    def testCollisionFlag(self, collisionTarget) -> "bool": ...

    def update(self) -> None: ...
    def draw(self) -> None: ...
