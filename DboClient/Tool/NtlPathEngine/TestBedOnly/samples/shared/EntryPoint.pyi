# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/EntryPoint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/EntryPoint.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)
def demo(pathengine, testbed) -> None: ...
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def TestApplicationEntryPoint(pathengine, testbed) -> "void __stdcall":
        # check if interfaces are compatible with the headers used for compilation
        if testbed.getInterfaceMajorVersion()!=TESTBED_INTERFACE_MAJOR_VERSION or testbed.getInterfaceMinorVersion()<TESTBED_INTERFACE_MINOR_VERSION:
            testbed.reportError("Fatal","Checking version in entrypoint.h: testbed version is incompatible with headers used for compilation.")
            return
        if pathengine.getInterfaceMajorVersion()!=PATHENGINE_INTERFACE_MAJOR_VERSION or pathengine.getInterfaceMinorVersion()<PATHENGINE_INTERFACE_MINOR_VERSION:
            testbed.reportError("Fatal","Checking version in entrypoint.h: pathengine version is incompatible with headers used for compilation.")
            return
        demo(pathengine,testbed)
