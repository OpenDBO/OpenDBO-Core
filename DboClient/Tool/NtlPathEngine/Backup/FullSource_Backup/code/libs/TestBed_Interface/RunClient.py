# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/RunClient.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/RunClient.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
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
from interface.RunClient import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

static str
def ErrorString(errorCode):
    ptr: "LPTSTR" = None
    if FormatMessage(FORMAT_MESSAGE_ALLOCATE_BUFFER + FORMAT_MESSAGE_FROM_SYSTEM, 0, errorCode, 0, (LPTSTR)&ptr, 0, 0):
        # Format Message succeeded
        crlfPtr = strchr(ptr,'\r')
        if crlfPtr:
            *crlfPtr = 0
        str result(ptr)
        LocalFree(ptr)
        return result
    return "Unknown error code"

FARPROC: "static" = None
def DoGetProcAddress(hi, functionname):
    withunderscore = "_"
    withunderscore+=functionname
    SetLastError(0)
    procaddress: "FARPROC" = None
    procaddress=GetProcAddress(hi,withunderscore.c_str())
    if not procaddress:
        procaddress=GetProcAddress(hi,functionname)
    return procaddress

#typedef void (__stdcall *runclientroutine)(iPathEngine *pathengine, iTestBed *interface_to_this);
#void
#RunClient(const char* name)
#{
#    iPathEngine* pathengine = &nSingletons::pathEngine();
#    iTestBed* interface_to_this = &nSingletons::testBed();
#
#    HINSTANCE hi;
#    FARPROC procAddress;
#    hi = LoadLibrary(name);
#    if(!hi)
#    {
#        std::string errorString = ErrorString(GetLastError());
#        std::ostringstream s;
#        s << "The Testbed could load the specified client application dll.\n";
#        s << "This could be because the specified dll is not in the dll search path, or because it fails to load for some other reason.\n\n";
#        s << "Try putting the Testbed application dll in the same directory as the Testbed executable.\n\n";
#        s << "LoadLibrary() was called for:\n\"";
#        s << name;
#        s << "\"\n\n";
#        s << "And failed, with the following error:\n\"";
#        s << errorString;
#        s << "\"";
#        MessageBox(0, s.str().c_str(), "PathEngine Testbed: failed to load client application", MB_OK );
#        exit(1);
#    }
#    procAddress = DoGetProcAddress(hi, "TestApplicationEntryPoint@8");
#    if(!procAddress)
#    {
#        std::string errorString = ErrorString(GetLastError());
#        std::ostringstream s;
#        s << "The Testbed could not obtain obtain an entry point within the specified client application dll.\n";
#        s << "Perhaps the specified dll is not a testbed application, or the entrypoint is setup incorrectly.\n\n";
#        s << "Dll loaded:\n\"";
#        s << name;
#        s << "\"\n\n";
#        s << "DoGetProcAddress() was called for:\n\"";
#        s << "TestApplicationEntryPoint@8";
#        s << "\"\n\n";
#        s << "And failed, with the following error:\n\"";
#        s << errorString;
#        s << "\"";
#        MessageBox(0, s.str().c_str(), "PathEngine Testbed: failed to start client application", MB_OK );
#        exit(1);
#    }
#    runclientroutine rcr;
#    rcr = (runclientroutine)procAddress;
#    rcr(pathengine, interface_to_this);
#}
