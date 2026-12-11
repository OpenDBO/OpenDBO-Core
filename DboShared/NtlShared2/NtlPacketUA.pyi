# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUA.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUA.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)

class eOPCODE_UA(IntEnum):
    UA_OPCODE_BEGIN = 100

    UA_LOGIN_REQ = auto()
    UA_LOGIN_DISCONNECT_REQ = auto()

    UA_OPCODE_DUMMY = auto()
    UA_OPCODE_END = UA_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_UA(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
achPasswd = [None] * NTL_MAX_SIZE_USERPW_ENCRYPT + 1  # was char[NTL_MAX_SIZE_USERPW_ENCRYPT + 1]
wLVersion: "WORD" = None
wRVersion: "WORD" = None
abyMacAddress = [None] * DBO_MAX_ADAPTER_ADDRESS_LENGTH  # was BYTE[DBO_MAX_ADAPTER_ADDRESS_LENGTH]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
bIsEnteringCharacterServer: "bool" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------
    # #pragma pack()
