# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketAM.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketAM.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketAM import *  # noqa: F403 (it is fine)

const char * s_packetName_AM[] =
    DECLARE_PACKET_NAME( AM_NOTIFY_SERVER_BEGIN ),
    DECLARE_PACKET_NAME( AM_HEARTBEAT ),
    DECLARE_PACKET_NAME( AM_REPORT_LOAD ),
    DECLARE_PACKET_NAME( AM_SERVER_CONTROL_TURN_OFF_ALL_NFY ),
    DECLARE_PACKET_NAME( AM_LOGIN_REQ ),
    DECLARE_PACKET_NAME( AM_LOGOUT_REQ ),
    DECLARE_PACKET_NAME( AM_MOVE_REQ ),
    DECLARE_PACKET_NAME( AM_KICKOUT_RES ),
    DECLARE_PACKET_NAME( AM_ON_PLAYER_INFO ),
    DECLARE_PACKET_NAME( AM_PING_REQ ),
    DECLARE_PACKET_NAME( AM_ON_PLAYER_CHECK_REQ ),




#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_AM(wOpCode) -> "char":
    if wOpCode < AM_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > AM_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - AM_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_AM ):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_AM[ nIndex ]
