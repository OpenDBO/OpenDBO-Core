# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMQ.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMQ.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketMQ import *  # noqa: F403 (it is fine)

const char * s_packetName_MQ[] =
    DECLARE_PACKET_NAME( MQ_HEARTBEAT ),
    DECLARE_PACKET_NAME( MQ_GAME_SERVER_FARM_INFO ),
    DECLARE_PACKET_NAME( MQ_GAME_SERVER_CHANNEL_INFO ),
    DECLARE_PACKET_NAME( MQ_SERVERS_INFO ),
    DECLARE_PACKET_NAME( MQ_SERVERS_INFO_END ),
    DECLARE_PACKET_NAME( MQ_NOTIFY_ILLEGAL_SERVER ),

    DECLARE_PACKET_NAME( MQ_SERVER_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MQ_GAME_SERVER_FARM_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MQ_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MQ_SERVER_TURNOFF_FOR_DEVEL_NFY ),

    DECLARE_PACKET_NAME( MQ_PING_RES ),


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MQ(wOpCode) -> "char":
    if wOpCode < MQ_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > MQ_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - MQ_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_MQ):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_MQ[ nIndex ]
