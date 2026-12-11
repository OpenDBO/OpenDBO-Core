# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/CircuitLoaders.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/CircuitLoaders.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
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

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cCutLoader(iXMLHandler):
    self._mesh: "tMesh" = None
    self._unconnected: "bool" = None
    self._loops: "bool" = None
    self._startCapped: "bool" = None
    self._startCap: "tLine" = None
    self._entry_SI: "tEdge" = None

    self._startFace: "tFace" = None
    self._lines: "list" = None
    self._intersects: "list" = None
    self._hasIntersect: "list" = None

    self._result: "cHandle<cMeshCut>" = None

    # public:  (we are all consenting adults here)
    def __init__(self, mesh): ...

    def getResult(self) -> "cHandle<cMeshCut>": ...

    # interface for iXMLHandler

    def init(self, attributes) -> None: ...
    def element(self, el, attributes) -> "iXMLHandler": ...
    def completed(self) -> None: ...


class cCircuitsLoader(iXMLHandler):
    self._cutLoader: "cCutLoader" = None
    self._result: "cHandle<tMeshCircuits>" = None

    # public:  (we are all consenting adults here)
    def __init__(self, mesh): ...

    def getResult(self) -> "cHandle<tMeshCircuits>": ...

    # interface for iXMLHandler

    def init(self, attributes) -> None: ...
    def element(self, el, attributes) -> "iXMLHandler": ...
    def elementCompleted(self, elementHandler) -> None: ...
