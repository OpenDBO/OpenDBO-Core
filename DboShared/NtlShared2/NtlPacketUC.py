# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUC.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUC.cpp` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketUC import *  # noqa: F403 (it is fine)

const char * s_packetName_UC[] =
    DECLARE_PACKET_NAME( UC_LOGIN_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_SERVERLIST_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_SERVERLIST_ONE_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_ADD_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_DEL_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_SELECT_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_EXIT_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_LOAD_REQ ),
    DECLARE_PACKET_NAME( UC_CHARACTER_DEL_CANCEL_REQ ),

    DECLARE_PACKET_NAME( UC_CONNECT_WAIT_CHECK_REQ ),  # 대기자가 있는지 확인
    DECLARE_PACKET_NAME( UC_CONNECT_WAIT_CANCEL_REQ ),  # 대기 취소

    DECLARE_PACKET_NAME( UC_CHARACTER_RENAME_REQ ),




#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_UC(wOpCode) -> "char":
    if wOpCode < UC_OPCODE_BEGIN:
        return "NOT DEFINED PACKET NAME : OPCODE LOW"

    if wOpCode > UC_OPCODE_END:
        return "NOT DEFINED PACKET NAME : OPCODE HIGH"

    nIndex = wOpCode - UC_OPCODE_BEGIN
    if nIndex >= _countof( s_packetName_UC):
        return "OPCODE BUFFER OVERFLOW"

    return s_packetName_UC[ nIndex ]
