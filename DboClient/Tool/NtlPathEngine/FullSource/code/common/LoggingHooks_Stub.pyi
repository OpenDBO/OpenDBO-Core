# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/LoggingHooks_Stub.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/LoggingHooks_Stub.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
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

# This file to be included in just one .obj

from common.interface.Error import *  # noqa: F403 (it is fine)

iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def DLLExport_RefWrapperPointer(interfaceIndex, p) -> "iAPIObjectWrapper** __stdcall":
        Error("Fatal", "This build of the PathEngine DLL does not support automatic query logging.")
        return 0
