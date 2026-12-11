# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/SetZBias.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/SetZBias.cpp` (22 lines of C++)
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
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)

def SetZBias(value) -> None:
    testBed = nSingletons.testBed()
    gip = testBed.getGIP()
    gip.setZBias(value)
