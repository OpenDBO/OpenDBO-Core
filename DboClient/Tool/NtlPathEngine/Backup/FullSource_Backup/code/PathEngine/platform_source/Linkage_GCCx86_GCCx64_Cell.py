# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/PathEngine/platform_source/Linkage_GCCx86_GCCx64_Cell.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/PathEngine/platform_source/Linkage_GCCx86_GCCx64_Cell.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from common.MemoryLog import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking2 import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI
import signal  # surely this is on PyPI

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def GetIPathEngine(handler) -> "iPathEngine":
        nSingletons.init_StandAlone()
        pathEngine = &nSingletons.pathEngineI()
        pathEngine.setErrorHandler(handler)
        return pathEngine
    def ShutDownPathEngine() -> None:
        nSingletons.shutDown_StandAlone()
