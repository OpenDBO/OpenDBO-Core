# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMW.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMW.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)

class eOPCODE_MW(IntEnum):
    MW_OPCODE_BEGIN = 18000

    WM_GET_PLAYER_COUNT_RES = MW_OPCODE_BEGIN
    WM_GET_CHANNEL_STATUS_RES = auto()

    MW_OPCODE_DUMMY = auto()
    MW_OPCODE_END = MW_OPCODE_DUMMY - 1


# #pragma pack(1)
#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    chPlayerCount = [None] * 10  # was char[10]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        auth = [None] * 1  # was char[1]
chat = [None] * 1  # was char[1]
channel0 = [None] * 1  # was char[1]
channel1 = [None] * 1  # was char[1]
channel2 = [None] * 1  # was char[1]
channel3 = [None] * 1  # was char[1]
channel4 = [None] * 1  # was char[1]
channel5 = [None] * 1  # was char[1]
channel6 = [None] * 1  # was char[1]
channel7 = [None] * 1  # was char[1]
channel8 = [None] * 1  # was char[1]
channel9 = [None] * 1  # was char[1]
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
