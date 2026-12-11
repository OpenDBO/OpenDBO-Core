# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/LoadMesh3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh3D/interface/LoadMesh3D.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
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

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cMesh3DVertexLoader(iXMLHandler):
    self._mesh: "tMesh_3D" = None

    # public:  (we are all consenting adults here)

    def __init__(self, mesh): ...

    self._vertices: "list" = None
    self._heights: "list" = None

    # iXMLHandler
    def element(self, el, attr) -> "iXMLHandler": ...


class cMesh3DLoader(iXMLHandler):
    self._vertexLoader: "cMesh3DVertexLoader" = None
    self._meshResult: "tMesh_3D" = None
    self._reportedBadConnection: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def swapOutResultAndClear(self, swapOutTo) -> None: ...

    # iXMLHandler
    def element(self, el, attr) -> "iXMLHandler": ...
