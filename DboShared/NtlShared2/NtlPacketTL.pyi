# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTL.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTL.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlLogSystem import *  # noqa: F403 (it is fine)


class eOPCODE_TL(IntEnum):
    TL_OPCODE_BEGIN = 50000

    TL_LOG_REQ = TL_OPCODE_BEGIN
    TL_LOG_RES = auto()
    TL_LOG_SOURCE = auto()
    TL_CHANNEL_ADD = auto()

    TL_OPCODE_DUMMY = auto()
    TL_OPCODE_END = TL_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TL(wOpCode) -> "char": ...
#------------------------------------------------------------------


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    byChannel: "BYTE" = None
sequence: "DWORD64" = None
wTextLen: "WORD" = None
achText = [None] * 1  # was CHAR[1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bSuccess: "bool" = None
sequence: "DWORD64" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwSource: "DWORD" = None
szLogSourceName = [None] * CNtlLogSystem.MAX_SOURCE_NAME + 1  # was char[CNtlLogSystem::MAX_SOURCE_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byChannel: "BYTE" = None
achChannelName = [None] * CNtlLogSystem.MAX_CHANNEL_NAME + 1  # was CHAR[CNtlLogSystem::MAX_CHANNEL_NAME + 1]
achLogFileNamePrefix = [None] * CNtlLogSystem.MAX_FILE_PREFIX_LENGTH + 1  # was CHAR[CNtlLogSystem::MAX_FILE_PREFIX_LENGTH + 1]
achLogFileNameSuffix = [None] * CNtlLogSystem.MAX_FILE_SUFFIX_LENGTH + 1  # was CHAR[CNtlLogSystem::MAX_FILE_SUFFIX_LENGTH + 1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
