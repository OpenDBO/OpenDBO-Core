# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketQM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketQM.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlSystemTool import *  # noqa: F403 (it is fine)
from NtlAdmin import *  # noqa: F403 (it is fine)


class eOPCODE_QM(IntEnum):
    QM_OPCODE_BEGIN = 17000

    QM_NOTIFY_SERVER_BEGIN = QM_OPCODE_BEGIN
    QM_HEARTBEAT = auto()

    QM_SERVER_CONTROL_TURN_OFF_ALL_NFY = auto()

    # SYSTEM TOOL
    #	QM_CHAR_PUNISH_RES,						// PUNISH CHARACTER
    QM_REPORT_LOAD = auto()

    QM_PING_RES = auto()  # by itzrnb 08/05/2009

    QM_OPCODE_DUMMY = auto()
    QM_OPCODE_END = QM_OPCODE_DUMMY - 1


#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_QM(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    dwMaxLoad: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            # BEGIN_PROTOCOL( QM_CHAR_PUNISH_RES )
            # WORD					wResultCode;
            # ACCOUNTID				managerID;			// SYSTEM Tool 에 접속한 유저의 시리얼
            # BYTE					byQueryType;			  //
            #
            # CHARACTERID				charTargetID;								// target CharID
            # ACCOUNTID				AccountTargetID;							// Target AccountID
            # WCHAR					wchTargetCharName[NTL_MAX_SIZE_CHAR_NAME+1];  // Target Char Name
            # WCHAR				    wchTargetUserName[NTL_MAX_SIZE_USERID+1];		// Target User Name
            #
            # BYTE					byPunishType;		      // Punish Type
            # DWORD					dwPunishAmount;          // How Many Day or Minutes
            # WCHAR				    wchGMCharName[NTL_MAX_SIZE_CHAR_NAME+1];	      // GM Char Name
            # bool					bDateOption;	          // 0: Day 1: Minutes
            # bool					bIsOn;
            # END_PROTOCOL()
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        dwProcessUsage: "DWORD" = None  # Process Usage
dwSystemUsage: "DWORD" = None  # System Usage
dwMemoryUsage: "DWORD" = None  # Memory Usage
dwRecvQuery: "DWORD" = None  # During Queue Recieved Query
dwEndQuery: "DWORD" = None  # During Queue Ended Query
dwCurQuery: "DWORD" = None  # Current time Queue Query Count
dwPing: "DWORD" = None  # by itzrnb 08/05/2009
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTick: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this
    #------------------------------------------------------------------

    # #pragma pack()
