# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/interface/Singletons_TestBed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/interface/Singletons_TestBed.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef SINGLETONS_TESTBED_INCLUDED  (preprocessor? i barely know her)
SINGLETONS_TESTBED_INCLUDED = True

from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

osinterface = object  # forward declaration (python: "what is a forward declaration")
cTestBed = object  # forward declaration (python: "what is a forward declaration")
iTestBed = object  # forward declaration (python: "what is a forward declaration")

class nSingletons:  # namespace (namespaces are just classes if you squint)

    def init_TestBed(os) -> None: ...
    def shutDown_TestBed() -> None: ...
    def isInitialised_TestBed() -> "bool": ...

    def init_TestBedHandle(hwnd) -> None: ...

    def testBed() -> "cTestBed": ...
    def testBedI() -> "iTestBed": ...

    def testBedHandle() -> "HWND": ...


# #endif
