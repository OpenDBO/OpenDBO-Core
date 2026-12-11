# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketWM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketWM.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)

class eOPCODE_WM(IntEnum):
    WM_OPCODE_BEGIN = 17000

    WM_GET_PLAYER_COUNT = WM_OPCODE_BEGIN
    WM_GET_CHANNEL_STATUS = auto()

    WM_OPCODE_DUMMY = auto()
    WM_OPCODE_END = WM_OPCODE_DUMMY - 1


# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    def END_PROTOCOL():
        pass  # TODO(snake): port the rest of this
        #------------------------------------------------------------------
        # #pragma pack()
