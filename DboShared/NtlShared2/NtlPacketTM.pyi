# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTM.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

class eOPCODE_TM(IntEnum):
    TM_OPCODE_BEGIN = 19000

    TM_NOTIFY_SERVER_BEGIN = TM_OPCODE_BEGIN
    TM_HEARTBEAT = auto()
    TM_REPORT_LOAD = auto()
    TM_SERVER_CONTROL_TURN_OFF_ALL_NFY = auto()

    TM_PING_RES = auto()  # by itzrnb 08/05/2009

    TM_OPCODE_DUMMY = auto()
    TM_OPCODE_END = TM_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TM(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    sServerInfo: "sDBO_SERVER_INFO" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                dwMaxLoad: "DWORD" = None
dwLoad: "DWORD" = None
dwProcessUsage: "DWORD" = None  # Process Usage
dwSystemUsage: "DWORD" = None  # System Usage
dwMemoryUsage: "DWORD" = None  # Memory Usage
dwPing: "DWORD" = None  # by itzrnb 08/05/2009
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                dwTick: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
