# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketAU.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketAU.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCSArchitecture import *  # noqa: F403 (it is fine)



#------------------------------------------------------------------
# Packet Enumeration
#------------------------------------------------------------------
class eOPCODE_AU(IntEnum):
    AU_OPCODE_BEGIN = 1000

    AU_LOGIN_RES = auto()
    AU_LOGIN_DISCONNECT_RES = auto()

    AU_OPCODE_DUMMY = auto()
    AU_OPCODE_END = AU_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_AU(wOpCode) -> "char": ...
#------------------------------------------------------------------



# #pragma pack(1)
#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    wResultCode: "WORD" = None
awchUserId = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
accountId: "ACCOUNTID" = None
lastServerFarmId: "SERVERFARMID" = None
dwAllowedFunctionForDeveloper: "DWORD" = None
bIsGM: "bool" = None
byServerInfoCount: "BYTE" = None
aServerInfo = [None] * DBO_MAX_CHARACTER_SERVER_COUNT  # was sSERVER_INFO[DBO_MAX_CHARACTER_SERVER_COUNT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            pass  # TODO(snake): port the rest of this
            #------------------------------------------------------------------
            # #pragma pack()
