# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ConnectionsMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/ConnectionsMap.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
