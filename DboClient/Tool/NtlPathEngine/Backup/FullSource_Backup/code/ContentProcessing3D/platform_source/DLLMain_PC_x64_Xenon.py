# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/ContentProcessing3D/platform_source/DLLMain_PC_x64_Xenon.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/ContentProcessing3D/platform_source/DLLMain_PC_x64_Xenon.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.Version import *  # noqa: F403 (it is fine)
from common.MemoryLog import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking2 import *  # noqa: F403 (it is fine)
from common.LoggingHooks import *  # noqa: F403 (it is fine)
from platform_common.WindowsOSHeader import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

gContentProcessing3D: "cContentProcessing3D" = None

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def DLLExport_GetIContentProcessing3D(handler) -> "iContentProcessing3D* __stdcall":
        if not nSingletons.isInitialised_StandAlone():
            nSingletons.init_StandAlone()
        pathEngine = &nSingletons.pathEngineI()
        pathEngine.setErrorHandler(handler)
        return &gContentProcessing3D

def DllMain(hi, reasonForCall, arg2) -> "BOOL APIENTRY":
    match reasonForCall:
        case DLL_PROCESS_ATTACH:
            break
        case DLL_PROCESS_DETACH:
            if nSingletons.isInitialised_StandAlone():
                nSingletons.shutDown_StandAlone()
        break
    return True
