# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport_Maya/Main.cpp` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from Exporter import *  # noqa: F403 (it is fine)
from GetBufferFromResource import *  # noqa: F403 (it is fine)
from FormatVersionString import *  # noqa: F403 (it is fine)
from MayaErrorHandler import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)
import maya.mglobal  # surely this is on PyPI
import maya.mfnplugin  # surely this is on PyPI
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

MStatus
initializePlugin(MObject obj)
    nSingletons.init_StandAlone()
    nSingletons.pathEngineI().setErrorHandler(cMayaErrorHandler.refInstance())

    status: "MStatus" = None

    script: "list" = None
    gotResource = GetBufferFromResource(MhInstPlugin, "BIN", UI_SCRIPT, script)
    if not gotResource:
        MGlobal.displayInfo("Warning: Failed to load UI script from resource.")

    script.push_back(0)
    command = &script.front()
    status = MGlobal.executeCommand(command, True)
    if not status:
        status.perror("Executing UI script")

    MFnPlugin plugin(obj, "PathEngine", FormatVersionString(nSingletons.pathEngineI()).c_str(), "Any")

    status = plugin.registerFileTranslator("PathEngine data", "", cExporter.creator, "GroundExportOpts", "", True)
    if not status:
        status.perror("registerFileTranslator")
        return status

    return status

MStatus
uninitializePlugin(MObject obj)
    status: "MStatus" = None
    MFnPlugin plugin(obj)

    status = plugin.deregisterFileTranslator("PathEngine data")
    if not status:
        status.perror("deregisterFileTranslator")

    nSingletons.shutDown_StandAlone()
    return status
