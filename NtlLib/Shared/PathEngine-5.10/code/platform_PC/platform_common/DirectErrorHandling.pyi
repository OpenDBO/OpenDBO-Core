# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/DirectErrorHandling.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_PC/platform_common/DirectErrorHandling.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# to be included in just one .obj

from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from platform_common.Process import *  # noqa: F403 (it is fine)
import windows  # surely this is on PyPI

bool&
def FullAssertsOn():
    value = False
    return value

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
    Platform_DebugBreak()
    if strcmp(errorType, "Fatal") == 0:
        Platform_Abort()
bool
def HandleAssertion(file, line, comment):
    oss: "std.ostringstream" = None
    oss << file << '(' << line << "): Assert(" << comment << ")."
    Error("Assertion", oss.str().c_str(), 0)
    return True
bool
def ReportInterfaceCheckFailure(file, line, comment):
    oss: "std.ostringstream" = None
    oss << file << '(' << line << "): Interface check failed <" << comment << ">."
    Error("Assertion", oss.str().c_str(), 0)
    return True
