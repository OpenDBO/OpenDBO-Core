# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ValidationHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ValidationHandler.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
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

from i_pathengine import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

Interface = object  # forward declaration (python: "what is a forward declaration")
cMeshesForSelectionSet = object  # forward declaration (python: "what is a forward declaration")
cCombinedFaceVertexMeshes = object  # forward declaration (python: "what is a forward declaration")

class cValidationHandler(iErrorHandler):
    self._contextDescription: "char" = None
    self._meshes: "cMeshesForSelectionSet" = None
    self._contextCombinedMeshes: "cCombinedFaceVertexMeshes" = None
    self._ip: "Interface" = None
    self._logToFileEnabled: "bool" = None
    self._logFileName: "str" = None
    self._attemptedToOpenLogFile: "bool" = None
    self._logFile: "FILE" = None
    self._skipFurtherErrorsInThisContext: "bool" = None
    self._facesSelectedForThisContext: "bool" = None
    self._vertsSelectedForThisContext: "bool" = None
    self._wasConvertedErrorEmittedForThisContext: "bool" = None

    def logString(self, toLog) -> None: ...
    def logErrorIfLogEnabled(self, title, description) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        _contextDescription = 0
        _meshes = 0
        _contextCombinedMeshes = 0
        _logToFileEnabled = False
        _skipFurtherErrorsInThisContext = False
    def __del__(self): ...

    def setContext(self, description, meshes, ip, combinedMeshes=0) -> None:
        _contextDescription = description
        _meshes = meshes
        _contextCombinedMeshes = combinedMeshes
        _ip = ip
        _facesSelectedForThisContext = False
        _vertsSelectedForThisContext = False
        _wasConvertedErrorEmittedForThisContext = False
    def setContext(self, description) -> None:
        _contextDescription = description
        _meshes = 0
        _contextCombinedMeshes = 0
        _facesSelectedForThisContext = False
        _vertsSelectedForThisContext = False
        _wasConvertedErrorEmittedForThisContext = False
    def clearContext(self) -> None:
        _contextDescription = 0
        _meshes = 0
        _contextCombinedMeshes = 0
        _skipFurtherErrorsInThisContext = False

    def enableLogToFile(self, logFileName) -> None: ...
    def disableLogToFile(self) -> None: ...

    # interface for iErrorHandler

    def handle(self, errorType, errorString, attributes) -> "eAction": ...
