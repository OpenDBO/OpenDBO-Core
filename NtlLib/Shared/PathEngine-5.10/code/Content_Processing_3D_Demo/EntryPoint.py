# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/EntryPoint.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/EntryPoint.cpp` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from Demo import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.ClientEntryPoint import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from platform_common.BasicErrorHandler import *  # noqa: F403 (it is fine)
from common.MemoryLog import *  # noqa: F403 (it is fine)
from common.MemoryTracking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking import *  # noqa: F403 (it is fine)
from common.MemoryOverwriteChecking2 import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

import windows  # surely this is on PyPI

def ClientEntryPoint(ip, argc, argv) -> None:
    SetGlobalErrorHandler(cBasicErrorHandler.refInstance())
    nSingletons.init_TestBed(ip)
    Demo()
    nSingletons.shutDown_TestBed()
