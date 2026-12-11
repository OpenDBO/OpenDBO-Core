# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/Singletons_TestBed.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/Singletons_TestBed.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
    _hwnd = 0

    void
    init_TestBed(osinterface* os)
        init_StandAlone()
        assertD(_testBed == 0)
        _testBed = cTestBed(os)

    void
    init_TestBedHandle( HWND hwnd )
        assertD(_hwnd == 0)
        _hwnd = hwnd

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

    def testBedHandle() -> "HWND":
        assertD(_hwnd)
        return _hwnd
