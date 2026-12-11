# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketXR.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketXR.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlLogSystem import *  # noqa: F403 (it is fine)

class eOPCODE_XR(IntEnum):
    XR_OPCODE_BEGIN = 59000

    XR_LOG_REQ = XR_OPCODE_BEGIN
    XR_LOG_RES = auto()

    XR_OPCODE_DUMMY = auto()
    XR_OPCODE_END = XR_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_XR(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    dwReportType: "DWORD" = None
serverFarmID: "SERVERFARMID" = None
nIP: "int" = None
wszReportName = [None] * NTL_MAX_LENGTH_REPORT_NAME_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_REPORT_NAME_UNICODE + 1]
accountID: "ACCOUNTID" = None
charID: "CHARACTERID" = None
wszAccountID = [None] * NTL_MAX_SIZE_USERID + 1  # was WCHAR[NTL_MAX_SIZE_USERID + 1]
wszCharName = [None] * NTL_MAX_SIZE_CHAR_NAME +1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME +1]
byLevel: "BYTE" = None
dwExp: "DWORD" = None
idTid: "TBLIDX" = None
idParty: "PARTYID" = None
idGuild: "GUILDID" = None
idSerial: "TBLIDX" = None
nCount1: "int" = None
nCount2: "int" = None
nSum: "int" = None
idTargetObject: "TBLIDX" = None
wszTargetObject = [None] * NTL_MAX_LENGTH_REPORT_NAME_UNICODE +1  # was WCHAR[NTL_MAX_LENGTH_REPORT_NAME_UNICODE +1]
fPositionX: "float" = None
fPositionY: "float" = None
fPositionZ: "float" = None
dwParameter = [None] * 7  # was DWORD[7]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bSuccess: "bool" = None
dwReportType: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
