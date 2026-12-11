# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/i_contentprocessing3d.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/i_contentprocessing3d.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTENT_PROCESSING_3D_INTERFACE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_INTERFACE_HAS_BEEN_INCLUDED = True

# #if defined(__GNUC__) && defined(__x86_64__)
tSigned32 = int
tUnsigned32 = unsigned int
# #else
tSigned32 = long
tUnsigned32 = unsigned long
# #endif

CONTENT_PROCESSING_3D_INTERFACE_MAJOR_VERSION = 2
CONTENT_PROCESSING_3D_INTERFACE_MINOR_VERSION = 0

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iSolidObjects = object  # forward declaration (python: "what is a forward declaration")
iProgressCallBack = object  # forward declaration (python: "what is a forward declaration")
iOutputStream = object  # forward declaration (python: "what is a forward declaration")

class iContentProcessing3D:
    # public:  (we are all consenting adults here)

    @abstractmethod
    def getVersionAttributes(self) -> "char *const": ...
    @abstractmethod
    def getInterfaceMajorVersion(self) -> "tSigned32": ...
    @abstractmethod
    def getInterfaceMinorVersion(self) -> "tSigned32": ...

    @abstractmethod
    def buildAndSaveGround(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, progressCallBack, format, includeMapping, outputStream) -> None: ...
    @abstractmethod
    def saveSnapshot(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, outputStream) -> None: ...

# #endif // Include guard
