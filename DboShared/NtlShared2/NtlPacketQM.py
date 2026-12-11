# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketQM.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketQM.cpp` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketQM import *  # noqa: F403 (it is fine)

const char * s_packetName_QM[] =
    DECLARE_PACKET_NAME( QM_NOTIFY_SERVER_BEGIN ),
    DECLARE_PACKET_NAME( QM_HEARTBEAT ),
    DECLARE_PACKET_NAME( QM_SERVER_CONTROL_TURN_OFF_ALL_NFY ),
    DECLARE_PACKET_NAME( QM_REPORT_LOAD ),
    DECLARE_PACKET_NAME( QM_PING_REQ ),

    #	DECLARE_PACKET_NAME( QM_CHAR_PUNISH_RES ),


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_QM(wOpCode) -> "char":
    if wOpCode < QM_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > QM_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - QM_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_QM):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_QM[ nIndex ]
