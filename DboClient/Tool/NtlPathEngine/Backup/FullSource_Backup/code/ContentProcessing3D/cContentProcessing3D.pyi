# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/ContentProcessing3D/cContentProcessing3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/ContentProcessing3D/cContentProcessing3D.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Mutex import *  # noqa: F403 (it is fine)
from i_contentprocessing3d import *  # noqa: F403 (it is fine)

class cContentProcessing3D(iContentProcessing3D):
    self._mutex: "cMutex" = None

    # public:  (we are all consenting adults here)

    def getVersionAttributes(self) -> "char *const": ...
    def getInterfaceMajorVersion(self) -> "tSigned32": ...
    def getInterfaceMinorVersion(self) -> "tSigned32": ...

    def buildAndSaveGround(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, progressCallBack, format, includeMapping, outputStream) -> None: ...
    def saveSnapshot(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, outputStream) -> None: ...
