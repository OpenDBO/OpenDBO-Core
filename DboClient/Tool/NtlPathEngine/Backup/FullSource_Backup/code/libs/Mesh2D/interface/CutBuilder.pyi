# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/CutBuilder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/CutBuilder.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CUT_BUILDER_INCLUDED  (preprocessor? i barely know her)
CUT_BUILDER_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.EdgesTraversal import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCircuitElement = object  # forward declaration (python: "what is a forward declaration")

class cCutBuilder:
    self._first: "cCircuitElement" = None
    self._last: "cCircuitElement" = None

    # current traversal
    self._currentTraversal: "cEdgesTraversal" = None
    self._currentDirection: "tLine" = None
    self._startCap: "tLine" = None
    self._startCapValid: "bool" = None

    def currentOrPendingDirection(self) -> "tLine": ...
    def retireCurrentTraversal(self) -> None: ...
    def retireCurrentTraversal(self, endCap) -> None: ...
    def elementsAreValid(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        _first = 0
        _last = 0
    def __del__(self): ...

    def init_Entry(self, e, direction) -> None: ...
    def init_Capped(self, f, capLine, direction) -> None: ...
    def init_Uncapped(self, f, direction) -> None: ...

    def edgeCrossed(self, e) -> None: ...
    def changeDirection(self, newDirection) -> None: ...
    def changeDirectionIfDifferent(self, newDirection) -> None: ...

    def closeAndTakeElements_Exit(self, e, first, last) -> None: ...
    def closeAndTakeElements_Capped(self, capLine, first, last) -> None: ...
    def closeAndTakeElements_Uncapped(self, first, last) -> None: ...

class cCutsBuilder:
    list& _addTo
    self._startIndex: "tSigned32" = None
    self._builder: "cCutBuilder" = None

    # public:  (we are all consenting adults here)

    def __init__(self, addTo): ...

    def meshEntry(self, e, direction) -> None: ...
    def startCapped(self, f, capLine, direction) -> None: ...
    def startLoop(self, f, direction) -> None: ...

    def edgeCrossed(self, e) -> None: ...
    def changeDirection(self, newDirection) -> None: ...
    def changeDirectionIfDifferent(self, newDirection) -> None: ...

    def meshExit(self, e) -> None: ...
    def endCapped(self, capLine) -> None: ...
    def endLoop(self) -> None: ...


# #endif
