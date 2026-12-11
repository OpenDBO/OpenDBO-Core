# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/interface/Singletons_TestBed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/interface/Singletons_TestBed.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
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

osinterface = object  # forward declaration (python: "what is a forward declaration")
cTestBed = object  # forward declaration (python: "what is a forward declaration")
iTestBed = object  # forward declaration (python: "what is a forward declaration")

class nSingletons:  # namespace (namespaces are just classes if you squint)

    def init_TestBed(os) -> None: ...
    def shutDown_TestBed() -> None: ...
    def isInitialised_TestBed() -> "bool": ...

    def testBed() -> "cTestBed": ...
    def testBedI() -> "iTestBed": ...


# #endif
