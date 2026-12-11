# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/MoveDirectlyTowardsBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/MoveDirectlyTowardsBehaviour.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")

class cMoveDirectlyTowardsBehaviour(iBehaviour):
    self._targetName: "str" = None
    self._engageDistance: "float" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...

    # interface for iController

    def update(self, controlledObject) -> "bool": ...
