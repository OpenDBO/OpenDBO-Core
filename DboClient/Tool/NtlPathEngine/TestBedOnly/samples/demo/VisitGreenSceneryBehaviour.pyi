# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/VisitGreenSceneryBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/VisitGreenSceneryBehaviour.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")

class cVisitGreenSceneryBehaviour(iBehaviour):
    self._greenScenery: "list" = None
    self._engageDistance: "float" = None
    self._path: "iPath" = None

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def update(self, controlledObject) -> "bool": ...
