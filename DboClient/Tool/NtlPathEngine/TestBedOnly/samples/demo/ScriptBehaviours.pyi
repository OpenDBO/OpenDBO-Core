# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ScriptBehaviours.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/ScriptBehaviours.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")

class bScriptBehaviour(iBehaviour):
    self._currentBehaviour: "iBehaviour" = None

    # protected:  (we are all consenting adults here)

    self._controlScript: "cSimpleDOM" = None
    self._currentLine: "long" = None
    self._commandIsInProgress: "bool" = None

    # returns true if the current behaviour completed
    def stepCurrentBehaviour(self, controlledObject) -> "bool": ...

    # returns true if the command completed
    def processControlCommand(self, controlledObject, command, continuedFromLastFrame) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, element): ...
    def __del__(self): ...

class cRunScriptOnceBehaviour(bScriptBehaviour):
    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject):
        def bScriptBehaviour(self, element):
            pass  # TODO(snake): port the rest of this
    def update(self, controlledObject) -> "bool": ...

class cRepeatScriptBehaviour(bScriptBehaviour):
    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject):
        def bScriptBehaviour(self, element):
            pass  # TODO(snake): port the rest of this
    def update(self, controlledObject) -> "bool": ...
