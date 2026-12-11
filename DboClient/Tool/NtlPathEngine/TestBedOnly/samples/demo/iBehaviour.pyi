# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/iBehaviour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/iBehaviour.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef I_BEHAVIOUR_INCLUDED  (preprocessor? i barely know her)
I_BEHAVIOUR_INCLUDED = True

cGameState = object  # forward declaration (python: "what is a forward declaration")
cGameObject = object  # forward declaration (python: "what is a forward declaration")
cSimpleDOM = object  # forward declaration (python: "what is a forward declaration")

class iBehaviour:
    # protected:  (we are all consenting adults here)

    def __init__(self):
        pass

    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def update(self, controlledObject) -> "bool": ...
    def draw(self, controlledObject) -> None:
        pass  # TODO(snake): port the rest of this

    def create(self, element, controlledObject) -> "iBehaviour": ...
    def create_IgnoreDuration(self, element, controlledObject) -> "iBehaviour": ...

class cNullBehaviour(iBehaviour):
    # public:  (we are all consenting adults here)

    def update(self, controlledObject) -> "bool":
        return False

# #endif
