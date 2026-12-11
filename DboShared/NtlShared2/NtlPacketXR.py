# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketXR.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketXR.cpp` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketXR import *  # noqa: F403 (it is fine)


const char * s_packetName_XR[] =
    DECLARE_PACKET_NAME( XR_LOG_REQ ),
    DECLARE_PACKET_NAME( XR_LOG_RES ),


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_XR(wOpCode) -> "char":
    if wOpCode < XR_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > XR_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - XR_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_XR):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_XR[ nIndex ]
