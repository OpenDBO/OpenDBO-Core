# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketTL.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketTL.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketTL import *  # noqa: F403 (it is fine)


const char * s_packetName_TL[] =
    DECLARE_PACKET_NAME( TL_LOG_REQ ),
    DECLARE_PACKET_NAME( TL_LOG_RES ),
    DECLARE_PACKET_NAME( TL_LOG_SOURCE ),
    DECLARE_PACKET_NAME( TL_CHANNEL_ADD ),


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_TL(wOpCode) -> "char":
    if wOpCode < TL_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > TL_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - TL_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_TL):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_TL[ nIndex ]
