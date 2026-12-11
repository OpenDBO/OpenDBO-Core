# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/interface/LoadMesh3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/interface/LoadMesh3D.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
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
