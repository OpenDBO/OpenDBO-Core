# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineLog.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineLog.cpp` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngineLog import *  # noqa: F403 (it is fine)

# Platform
import stdio  # surely this is on PyPI
import time  # surely this is on PyPI
import stdarg  # surely this is on PyPI

# NtlPathEngine
from NtlPathEngineDef import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this


def GetInstance(self) -> "CNtlPathEngineLog":
    instance: "CNtlPathEngineLog" = None
    return &instance

def handle(self, pchErrorType, pchErrorString, attributes) -> "iErrorHandler.eAction":
    # Log
    Log( "%s\t: %s (%s)\n", pchErrorType, pchErrorString, attributes )

    # Error가 Handling 되어도 어플리케이션은 지속적으로 돌린다.
    return iErrorHandler.CONTINUE

def Log(self, pFormat, *args) -> None:
    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    if fopen_s(fp, NTLPE_LOG_FILENAME, "a+") != 0:
        return
    # #else
    fp = fopen(NTLPE_LOG_FILENAME, "a+")
    if fp == None:
        return
    # #endif

    # Time
    acBuffer = [None] * 256  # was char[256]

    tmData: "tm" = None
    the_time: "time_t" = None

    time(the_time)
    localtime_s(tmData, the_time)

    strftime(acBuffer, 256, "[%H:%M:%S %p]\t", tmData)
    fprintf_s( fp, acBuffer )

    args: "va_list" = None
    va_start(args, pFormat)
    vfprintf_s(fp, pFormat, args)
    va_end(args)

    fprintf_s(fp, "\n" )

    fclose(fp)
