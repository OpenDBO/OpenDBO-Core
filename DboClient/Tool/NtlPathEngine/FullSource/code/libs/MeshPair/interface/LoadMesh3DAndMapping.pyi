# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/LoadMesh3DAndMapping.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/interface/LoadMesh3DAndMapping.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.LoadMesh3D import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cAdditionalVerticesLoader(iXMLHandler):
    # public:  (we are all consenting adults here)

    self._targetElements: "list" = None
    self._points: "list" = None

    # iXMLHandler
    def element(self, el, attr) -> "iXMLHandler": ...

class cMappingTo2DLoader(iXMLHandler):
    self._mesh3D: "tMesh_3D" = None
    self._mesh2DResult: "tMesh" = None
    self._additionalVertices: "cAdditionalVerticesLoader" = None
    self._reportedBadConnection: "bool" = None
    self._faces: "list" = None
    self._vertexData: "list" = None
    self._connections: "list" = None
    self._edgeData: "list" = None

    # public:  (we are all consenting adults here)

    def __init__(self, mesh3D): ...

    def swapOutResultAndClear(self, swapOutTo) -> None: ...

    # iXMLHandler
    def element(self, el, attr) -> "iXMLHandler": ...
    def elementCompleted(self, iXMLHandler) -> None: ...

class cMesh3DAndMappingLoader(iXMLHandler):
    self._mesh3D: "tMesh_3D" = None
    self._mesh2D: "tMesh" = None
    self._mesh3DLoader: "cMesh3DLoader" = None
    self._mappingLoader: "cMappingTo2DLoader" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    # if no mapping was present then mesh2D will be empty
    def swapOutResultAndClear(self, mesh3D, mesh2D) -> None: ...

    # iXMLHandler
    def element(self, el, attr) -> "iXMLHandler": ...
    def elementCompleted(self, handlerCompleted) -> None: ...
