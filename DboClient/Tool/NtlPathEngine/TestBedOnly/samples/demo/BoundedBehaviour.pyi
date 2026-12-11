# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/BoundedBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/BoundedBehaviour.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from iBehaviour import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")

class cBoundedBehaviour(iBehaviour):
    self._base: "iBehaviour" = None
    list _bounds

    # public:  (we are all consenting adults here)

    def __init__(self, element, controlledObject): ...
    def update(self, controlledObject) -> "bool": ...
