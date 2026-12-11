# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/PathEngine/platform_source/DLLMain_PC_x64_Xenon.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/PathEngine/platform_source/DLLMain_PC_x64_Xenon.cpp` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from common.MemoryLog import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking2 import *  # noqa: F403 (it is fine)
from common.LoggingHooks import *  # noqa: F403 (it is fine)
from platform_common.WindowsOSHeader import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def DLLExport_GetIPathEngine(handler) -> "iPathEngine* __stdcall":
        if not nSingletons.isInitialised_StandAlone():
            nSingletons.init_StandAlone()
        pathEngine = &nSingletons.pathEngineI()
        pathEngine.setErrorHandler(handler)
        return pathEngine
    def DllExport_GetIPathEngine(handler) -> "iPathEngine* __stdcall":
        if not nSingletons.isInitialised_StandAlone():
            nSingletons.init_StandAlone()
        pathEngine = &nSingletons.pathEngineI()
        pathEngine.setErrorHandler(handler)
        Error("Warning", "Obtaining the PathEngine DLL entrypoint by name, with GetProcAddress(hInstance, \"_DllExport_GetIPathEngine@4\") is depreciated. Use GetProcAddress(hInstance, (LPCSTR)1) instead.")
        return pathEngine

def DllMain(hi, reasonForCall, arg2) -> "BOOL APIENTRY":
    match reasonForCall:
        case DLL_PROCESS_ATTACH:
            break
        case DLL_PROCESS_DETACH:
            if nSingletons.isInitialised_StandAlone():
                nSingletons.shutDown_StandAlone()
        break
    return True
