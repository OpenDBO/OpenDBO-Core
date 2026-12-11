# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/GetWrapperAccessFunctions.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/GetWrapperAccessFunctions.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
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
from GetWrapperPointerAccessFunction import *  # noqa: F403 (it is fine)
from RefWrapperPointer import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

# typedef iAPIObjectWrapper** (__stdcall* tAccessFunction)(tSigned32, void*)
gAccessFunction: "tAccessFunction" = None

bool
def GetWrapperPointerAccessFunction(hi):
    procAddress = GetProcAddress(hi, (LPCSTR)2)
    if not procAddress:
        return False
    gAccessFunction = procAddress
    return True

# provide functions headered in WrapperPointerAccess.h

iAPIObjectWrapper*&
def RefWrapperPointer(interfaceIndex, interfacePointer):
    return *gAccessFunction(interfaceIndex, interfacePointer)
