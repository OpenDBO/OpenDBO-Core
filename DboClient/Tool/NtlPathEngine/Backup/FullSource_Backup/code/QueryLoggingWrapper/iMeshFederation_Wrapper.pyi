# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iMeshFederation_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iMeshFederation_Wrapper.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef QUERY_LOGGING_WRAPPER_IMESHFEDERATION_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_IMESHFEDERATION_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iMeshFederation_Wrapper(iMeshFederation, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iMeshFederation

    self._target: "iMeshFederation" = None

    def interfaceIndex(self) -> "tSigned32":
        return 12

    void
    def destroy(self): ...

    void
    def save(self, format, outputStream): ...

    tSigned32
    def size(self): ...

    bool
    def coordinatesAreInsideRange(self, x, y): ...

    tSigned32
    def tileForQuery(self, queryStartX, queryStartY): ...

    void
    def getTileCentre(self, tileIndex, centreX, centreY): ...

    void
    def getHandledRegion_World(self, tileIndex, result): ...

    void
    def getRepresentedRegion_World(self, tileIndex, result): ...

    void
    def getHandledRegion_Local(self, tileIndex, result): ...

    void
    def getRepresentedRegion_Local(self, tileIndex, result): ...

    cPosition
    def translatePosition(self, fromTileIndex, fromMesh, toTileIndex, toMesh, fromPosition): ...

    void
    def getRepresentedRegionsOverlapped(self, queryRegion, resultsBuffer, numberOverlapped): ...

    iMesh*
    def buildTileMeshFromContent(self, tileIndex, instancePointers, numberOfInstances, options, os): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
