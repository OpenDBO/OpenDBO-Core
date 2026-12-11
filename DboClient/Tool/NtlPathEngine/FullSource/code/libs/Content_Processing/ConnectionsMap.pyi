# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ConnectionsMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/ConnectionsMap.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from common.interface.Assert import *  # noqa: F403 (it is fine)
from FaceVertexEdge import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.map import *  # noqa: F403 (it is fine)

tEdgeConnections = std.pair<list, list >

class cConnectionsMap:
    self._noConnectionsVector: "list" = None
    self._edgeIsConnected: "cBitVector" = None
    mutable dict _map

    # public:  (we are all consenting adults here)

    def __init__(self, mesh): ...

    def addFaceConnections(self, mesh, faceIndex) -> None: ...

    def disconnectAll(self, vp) -> None: ...
    def disconnectSingle(self, toDisconnect, mesh) -> None: ...

    def lookupConnections(self, vp) -> "tEdgeConnections":
        return _map[vp]
    #    const std::vector<cFaceVertexEdge>& lookupReturnConnections(const cFaceVertexEdge& edge, const iFaceVertexMesh& mesh) const;

    def connectionIsNonManifold(self, edge, mesh) -> "bool": ...
    def twin(self, edge, mesh) -> "cFaceVertexEdge": ...
