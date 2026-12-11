# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/Singletons_TestBed.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/Singletons_TestBed.cpp` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

class nSingletons:  # namespace (namespaces are just classes if you squint)

    _testBed = 0

    void
    init_TestBed(osinterface* os)
        init_StandAlone()
        assertD(_testBed == 0)
        _testBed = cTestBed(os)
    void
    shutDown_TestBed()
        assertD(_testBed != 0)
        del _testBed
        _testBed = 0
        shutDown_StandAlone()
    def isInitialised_TestBed() -> "bool":
        return _testBed != 0

    def testBed() -> "cTestBed":
        assertD(_testBed)
        return *_testBed
    def testBedI() -> "iTestBed":
        assertD(_testBed)
        return iTestBed&(*_testBed)
