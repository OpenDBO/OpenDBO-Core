# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/GameState.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import vector  # surely this is on PyPI
import string  # surely this is on PyPI
import map  # surely this is on PyPI
iAgent = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")
iShape = object  # forward declaration (python: "what is a forward declaration")
iCollisionContext = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")

class cGameState:
    self._frameScript: "cSimpleDOM" = None
    self._mesh: "iMesh" = None
    list _objects
    self._obstructionsContext: "iCollisionContext" = None
    self._switchesContext: "iCollisionContext" = None
    self._collisionCheckersContext: "iCollisionContext" = None
    list _agentsOverlappedBuffer
    dict _flags
    self._cameraDistance: "float" = None
    self._cameraHeading: "float" = None
    self._cameraElevation: "float" = None
    self._lookAtActive: "bool" = None
    self._endLevel: "bool" = None
    self._result: "str" = None

    def resolveObjectArgument(self, command) -> "cGameObject": ...
    def updateCollisionFor(self, object) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, templates, levelScript): ...
    def __del__(self): ...

    # accessors
    def getMesh(self) -> "iMesh":
        return _mesh
    def getObstructionsContext(self) -> "iCollisionContext":
        return _obstructionsContext
    def getCollisionCheckersContext(self) -> "iCollisionContext":
        return _collisionCheckersContext
    def getCameraHeading(self) -> "float":
        return _cameraHeading

    def uiControlIsFrozen(self) -> "bool":
        return _lookAtActive

    def numberOfObjects(self) -> "size_t":
        return _objects.size()
    def findObject(self, contentName) -> "cGameObject": ...
    def findAllObjectsWithType(self, type, result) -> None: ...

    def update(self) -> None: ...
    def draw(self) -> None: ...

    def levelCompleted(self, result) -> "bool": ...

    def execute(self, command) -> None: ...
    def evaluate(self, expression) -> "bool": ...
