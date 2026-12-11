# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ElementCollisionInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ElementCollisionInfo.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ELEMENT_COLLISION_INFO_INCLUDED  (preprocessor? i barely know her)
ELEMENT_COLLISION_INFO_INCLUDED = True

from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

cCircuitElement = object  # forward declaration (python: "what is a forward declaration")

class cElementCollisionInfo:
    # public:  (we are all consenting adults here)

    def __init__(self):
        element = 0

    def collisionOccurred(self) -> "bool":
        return element != 0

    self.element: "cCircuitElement" = None
    self.faceIndex: "tSigned32" = None
    self.atCorner: "bool" = None
    tPoint.tDistance n, d

    def getIntersectingLine(self, testLine, result) -> None: ...
    def isBefore(self, rhs) -> "bool": ...

# #endif
