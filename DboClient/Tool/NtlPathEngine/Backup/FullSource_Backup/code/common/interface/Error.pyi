# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/Error.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/Error.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef ERROR_INCLUDED  (preprocessor? i barely know her)
ERROR_INCLUDED = True

def Error(error_type, error_string, attributes=0) -> None: ...
def PathEngine_DebugBreak() -> None: ...
def PathEngine_Abort() -> None: ...

iErrorHandler = object  # forward declaration (python: "what is a forward declaration")
def SetGlobalErrorHandler(iErrorHandler) -> None: ...
def GetGlobalErrorHandler() -> "iErrorHandler": ...

# #endif
