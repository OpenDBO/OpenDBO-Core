# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketMT.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketMT.cpp` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketMT import *  # noqa: F403 (it is fine)

const char * s_packetName_MT[] =
    DECLARE_PACKET_NAME( MT_HEARTBEAT ),
    DECLARE_PACKET_NAME( MT_GAME_SERVER_FARM_INFO ),
    DECLARE_PACKET_NAME( MT_GAME_SERVER_CHANNEL_INFO ),
    DECLARE_PACKET_NAME( MT_SERVERS_INFO ),
    DECLARE_PACKET_NAME( MT_SERVERS_INFO_END ),
    DECLARE_PACKET_NAME( MT_NOTIFY_ILLEGAL_SERVER ),

    DECLARE_PACKET_NAME( MT_SERVER_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MT_GAME_SERVER_FARM_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MT_GAME_SERVER_CHANNEL_INFO_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MT_SERVER_VERSION_CHANGED_NFY ),
    DECLARE_PACKET_NAME( MT_SERVER_TURNOFF_FOR_DEVEL_NFY ),

    DECLARE_PACKET_NAME( MT_PING_RES ),


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_MT(wOpCode) -> "char":
    if wOpCode < MT_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > MT_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - MT_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_MT):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_MT[ nIndex ]
