# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/ContentProcessing3D/cContentProcessing3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/ContentProcessing3D/cContentProcessing3D.cpp` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from cContentProcessing3D import *  # noqa: F403 (it is fine)
from libs.Content_Processing_3D.interface.BuildMeshFrom3DContent import *  # noqa: F403 (it is fine)
from libs.Content_Processing_3D.interface.Save3DContentSnapshot import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from common.MemoryTracking_Interface import *  # noqa: F403 (it is fine)
from common.MutexLock import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

const char *const*
def getVersionAttributes(self):
    cMutexLock lock(_mutex)
    firstTime = True
    static const char *const* attributes
    if firstTime:
        builder: "cAttributesBuilder" = None
        firstTime = False
        builder.add("buildstring", VersionTimeString())
        builder.add("release", MajorRelease())
        builder.add("minor_release", MinorRelease())
        builder.add("interface_major_version", CONTENT_PROCESSING_3D_INTERFACE_MAJOR_VERSION)
        builder.add("interface_minor_version", CONTENT_PROCESSING_3D_INTERFACE_MINOR_VERSION)
        if MemoryTrackingIsEnabled():
            builder.add("memory_tracking_enabled", "true")
        # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
        builder.add("assertions_on", "true")
        # #endif
        # #ifdef RANGE_CHECKING
        builder.add("range_checking", "true")
        # #endif
        # #ifdef PATHENGINE_FULL_RELEASE
        builder.add("full_release", "true")
        # #endif
        # #ifdef _DEBUG
        builder.add("debug_build", "true")
        # #endif
        attributes = builder.get()
    return attributes
tSigned32
def getInterfaceMajorVersion(self):
    return CONTENT_PROCESSING_3D_INTERFACE_MAJOR_VERSION
tSigned32
def getInterfaceMinorVersion(self):
    return CONTENT_PROCESSING_3D_INTERFACE_MINOR_VERSION

void
def buildAndSaveGround(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, progressCallBack, format, includeMapping, outputStream):
    result = BuildMeshFrom3DContent( meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, progressCallBack )
    if result:
        result.saveGround(format, includeMapping, outputStream)
        del result
void
def saveSnapshot(self, meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, outputStream):
    Save3DContentSnapshot( meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, format, outputStream )
