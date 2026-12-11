# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaErrorHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/MayaErrorHandler.h` (45 lines of C++)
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
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MAYA_ERROR_HANDLER_INCLUDED  (preprocessor? i barely know her)
MAYA_ERROR_HANDLER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

MDagPath = object  # forward declaration (python: "what is a forward declaration")
cCombinedFaceVertexMeshes = object  # forward declaration (python: "what is a forward declaration")

class cMayaErrorHandler(iErrorHandler):
    self._contextDescription: "str" = None
    self._contextDagPaths: "list" = None
    self._contextCombinedMeshes: "cCombinedFaceVertexMeshes" = None
    self._objectsSelected: "bool" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # public:  (we are all consenting adults here)

    def refInstance(self) -> "cMayaErrorHandler": ...

    def setContext(self, description, dagPaths, combinedMeshes=0) -> None: ...
    def clearContext(self) -> None: ...

    # interface for iErrorHandler

    def handle(self, errorType, errorString, attributes) -> "eAction": ...

# #endif
