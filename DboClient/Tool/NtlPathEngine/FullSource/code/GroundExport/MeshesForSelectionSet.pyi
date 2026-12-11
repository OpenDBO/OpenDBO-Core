# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport/MeshesForSelectionSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport/MeshesForSelectionSet.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from common.Containers.BitVector import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI
import string  # surely this is on PyPI

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")

class cMeshesForSelectionSet:
    list _triObjects
    self._mustBeDeleted: "cBitVector" = None
    list _names
    list _wrappers

    void
    def add_Recursive(self, ip, prefix, prefixLength, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY, node): ...

    # public:  (we are all consenting adults here)

    # if prefix is non-zero then searches the whole scene for objects
    # otherwise uses current selection set
    def __init__(self, ip, prefix, useMaterialIDs, setTerrainLayer, processConnections, scale, negateY): ...
    def __del__(self): ...

    def wasConverted(self, index) -> "bool": ...

    def refMeshes(self) -> "list":
        return _wrappers
    def name(self, index) -> "char":
        return _names[index]
