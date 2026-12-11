# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/Linkage_DLL_QueryLoggingWrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/QueryLoggingWrapper/Linkage_DLL_QueryLoggingWrapper.cpp` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from Logger import *  # noqa: F403 (it is fine)
from GetWrapperPointerAccessFunction import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.LoggingHooks_Stub import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

def PathEngine_DebugBreak() -> None:
    DebugBreak()
def PathEngine_Abort() -> None:
    _exit(1)

void
def Error(errorType, errorString, attributes):
    message: "std.ostringstream" = None
    message << "Error type: " << errorType << std.endl
    message << "Error string: " << errorString << std.endl
    if attributes and *attributes:
        message << "Error attributes:" << std.endl
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            message << " " << attributes[0] << " = " << attributes[1] << std.endl
            attributes += 2
        while *attributes:
            pass  # TODO(snake): port the rest of this
        MessageBox(0, message.str().c_str(), "Error", MB_OK)
    if strcmp(errorType, "Fatal") == 0:
        exit(1)

bool
def HandleAssertion(file, line, comment):
    oss: "std.ostringstream" = None
    oss << file << '(' << line << "): Assert(" << comment << ")."
    Error("Assertion", oss.str().c_str(), 0)
    return True
bool&
def FullAssertsOn():
    value = False
    return value

def ReportInterfaceCheckFailure(file, line, comment) -> "bool":
    oss: "std.ostringstream" = None
    oss << file << '(' << line << "): Interface check failed <" << comment << ">."
    Error("Assertion", oss.str().c_str(), 0)
    return True

# typedef iPathEngine* (__stdcall* tGetInterfaceFunction)(iErrorHandler*)

iPathEngine*
def LoadAndWrap(fileName1, fileName2, handler):
    pathengine_hinstance: "HINSTANCE" = None
    pathengine_hinstance = LoadLibrary(fileName1)
    if not pathengine_hinstance:
        pathengine_hinstance = LoadLibrary(fileName2)
        if not pathengine_hinstance:
            Error("Fatal", "Query Logging Wrapper: Failed to load base PathEngine dll.")
            return 0

    procaddress: "FARPROC" = None
    SetLastError(0)
    procaddress = GetProcAddress(pathengine_hinstance, (LPCSTR)1)
    if not procaddress:
        Error("Fatal", "Query Logging Wrapper: GetProcAddress() failed to obtain entry point in wrapped dll.")
        return 0

    getInterfaceFunction = procaddress
    pathEngine = getInterfaceFunction(handler)

    if pathEngine.getInterfaceMajorVersion() != PATHENGINE_INTERFACE_MAJOR_VERSION or pathEngine.getInterfaceMinorVersion() > PATHENGINE_INTERFACE_MINOR_VERSION:
        Error("NonFatal", "Query Logging Wrapper: Target dll interface version is not compatible, falling back to pass-through mode.")
        return pathEngine

    if not GetWrapperPointerAccessFunction(pathengine_hinstance):
        Error("NonFatal", "Query Logging Wrapper: GetProcAddress() failed for wrapper pointer access hooks." "  Note that only PathEngine releases 4_65 and above support the query logging wrapper." "  Falling back to pass-through mode." )
        return pathEngine

    return WrapSingleton(pathEngine)

gPathEngine = 0

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def DLLExport_GetIPathEngine(handler) -> "iPathEngine* __stdcall":
        if not gPathEngine:
            gLogger.initialise()
            gPathEngine = LoadAndWrap("PathEngine_Renamed", "PathEngine", handler)
        return gPathEngine
    def DllExport_GetIPathEngine(handler) -> "iPathEngine* __stdcall":
        if not gPathEngine:
            gLogger.initialise()
            gPathEngine = LoadAndWrap("PathEngine_Renamed", "PathEngine", handler)
        Error("Warning", "Obtaining the PathEngine DLL entrypoint by name, with GetProcAddress(hInstance, \"_DllExport_GetIPathEngine@4\") is depreciated. Use GetProcAddress(hInstance, (LPCSTR)1) instead.")
        return gPathEngine

APIENTRY: "BOOL" = None
def DllMain(hi, reasonForCall, arg2):
    match reasonForCall:
        case DLL_PROCESS_ATTACH:
            break
        case DLL_PROCESS_DETACH:
            break
    return True
