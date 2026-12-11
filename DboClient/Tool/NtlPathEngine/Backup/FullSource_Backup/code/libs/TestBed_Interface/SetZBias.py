# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/SetZBias.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/SetZBias.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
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
