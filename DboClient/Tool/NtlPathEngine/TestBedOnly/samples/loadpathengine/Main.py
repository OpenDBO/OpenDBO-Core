# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/loadpathengine/Main.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/loadpathengine/Main.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from loadpathengine import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from test_linkage import *  # noqa: F403 (it is fine)
from MessageBox import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

class cErrorHandler(iErrorHandler):
    def __init__(self):
        pass
    # public:  (we are all consenting adults here)
    def handle(self, error_type, error_string, attributes) -> "eAction":
        ShowMessageBox(error_type,error_string)
        return CONTINUE
    def refInstance(self) -> "cErrorHandler":
        the_instance: "cErrorHandler" = None
        return the_instance

def WinMain(hInstance, hPrevInstance, lpCmdLine, nCmdShow) -> "int APIENTRY":
    pathengine = LoadPathEngine("pathengine", cErrorHandler.refInstance())
    if not pathengine:
        return 0

    # check if interface for dll loaded is compatible with the headers used for compilation
    if pathengine.getInterfaceMajorVersion()!=PATHENGINE_INTERFACE_MAJOR_VERSION or pathengine.getInterfaceMinorVersion()<PATHENGINE_INTERFACE_MINOR_VERSION:
        cErrorHandler.refInstance().handle("Fatal","LoadPathEngine: pathengine version is incompatible with headers used for compilation.",0)
        return 0

    # use the interface..

    if Test_Linkage(pathengine,cErrorHandler.refInstance()):
        ShowMessageBox("'loadpathengine' example project", "Test_Linkage() succeeded.")
    else:
        ShowMessageBox("'loadpathengine' example project", "Test_Linkage() failed.")

    return 0
