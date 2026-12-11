# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUtil.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUtil.cpp` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)
from NtlPacketAll import *  # noqa: F403 (it is fine)

def NtlGetPacketName(wOpCode) -> "char":
    if 0 <= wOpCode and UA_OPCODE_BEGIN > wOpCode:
        return "RESERVED SYSTEM PACKET"
    elif UA_OPCODE_BEGIN <= wOpCode and UA_OPCODE_END >= wOpCode:
        return NtlGetPacketName_UA( wOpCode )
    elif AU_OPCODE_BEGIN <= wOpCode and AU_OPCODE_END >= wOpCode:
        return NtlGetPacketName_AU( wOpCode )
    elif UC_OPCODE_BEGIN <= wOpCode and UC_OPCODE_END >= wOpCode:
        return NtlGetPacketName_UC( wOpCode )
    elif CU_OPCODE_BEGIN <= wOpCode and CU_OPCODE_END >= wOpCode:
        return NtlGetPacketName_CU( wOpCode )
    elif UG_OPCODE_BEGIN <= wOpCode and UG_OPCODE_END >= wOpCode:
        return NtlGetPacketName_UG( wOpCode )
    elif GU_OPCODE_BEGIN <= wOpCode and GU_OPCODE_END >= wOpCode:
        return NtlGetPacketName_GU( wOpCode )
    elif UT_OPCODE_BEGIN <= wOpCode and UT_OPCODE_END >= wOpCode:
        return NtlGetPacketName_UT( wOpCode )
    elif MA_OPCODE_BEGIN <= wOpCode and MA_OPCODE_END >= wOpCode:
        return NtlGetPacketName_MA( wOpCode )
    elif AM_OPCODE_BEGIN <= wOpCode and AM_OPCODE_END >= wOpCode:
        return NtlGetPacketName_AM( wOpCode )
    elif MC_OPCODE_BEGIN <= wOpCode and MC_OPCODE_END >= wOpCode:
        return NtlGetPacketName_MC( wOpCode )
    elif CM_OPCODE_BEGIN <= wOpCode and CM_OPCODE_END >= wOpCode:
        return NtlGetPacketName_CM( wOpCode )
    elif MG_OPCODE_BEGIN <= wOpCode and MG_OPCODE_END >= wOpCode:
        return NtlGetPacketName_MG( wOpCode )
    elif GM_OPCODE_BEGIN <= wOpCode and GM_OPCODE_END >= wOpCode:
        return NtlGetPacketName_GM( wOpCode )
    elif MT_OPCODE_BEGIN <= wOpCode and MT_OPCODE_END >= wOpCode:
        return NtlGetPacketName_MT( wOpCode )
    elif TM_OPCODE_BEGIN <= wOpCode and TM_OPCODE_END >= wOpCode:
        return NtlGetPacketName_TM( wOpCode )
    elif CQ_OPCODE_BEGIN <= wOpCode and CQ_OPCODE_END >= wOpCode:
        return NtlGetPacketName_CQ( wOpCode )
    elif QC_OPCODE_BEGIN <= wOpCode and QC_OPCODE_END >= wOpCode:
        return NtlGetPacketName_QC( wOpCode )
    elif GN_OPCODE_BEGIN <= wOpCode and GN_OPCODE_END >= wOpCode:
        return NtlGetPacketName_GN( wOpCode )
    elif NG_OPCODE_BEGIN <= wOpCode and NG_OPCODE_END >= wOpCode:
        return NtlGetPacketName_NG( wOpCode )
    elif GQ_OPCODE_BEGIN <= wOpCode and GQ_OPCODE_END >= wOpCode:
        return NtlGetPacketName_GQ( wOpCode )
    elif QG_OPCODE_BEGIN <= wOpCode and QG_OPCODE_END >= wOpCode:
        return NtlGetPacketName_QG( wOpCode )
    elif GT_OPCODE_BEGIN <= wOpCode and GT_OPCODE_END >= wOpCode:
        return NtlGetPacketName_GT( wOpCode )
    elif TG_OPCODE_BEGIN <= wOpCode and TG_OPCODE_END >= wOpCode:
        return NtlGetPacketName_TG( wOpCode )
    elif TL_OPCODE_BEGIN <= wOpCode and TL_OPCODE_END >= wOpCode:
        return NtlGetPacketName_TL( wOpCode )
    elif QT_OPCODE_BEGIN <= wOpCode and QT_OPCODE_END >= wOpCode:
        return NtlGetPacketName_QT( wOpCode )
    elif TQ_OPCODE_BEGIN <= wOpCode and TQ_OPCODE_END >= wOpCode:
        return NtlGetPacketName_TQ( wOpCode )
    elif XR_OPCODE_BEGIN <= wOpCode and XR_OPCODE_END >= wOpCode:
        return NtlGetPacketName_XR( wOpCode )
    else:
        return "NOT DEFINED PACKET ID"



def NtlCheckPacketName(fp=None */) -> "bool":
    bPacketNameSuccess = True

    pTest = None
    for i in range(0, USHRT_MAX):
        pTest = NtlGetPacketName( i )
        if 0 == strncmp( pTest, "RESERVED SYSTEM PACKET", strlen( pTest) ):
            pass  # TODO(snake): port the rest of this
        elif 0 == strncmp( pTest, "NOT DEFINED PACKET ID", strlen( pTest) ):
            pass  # TODO(snake): port the rest of this
        elif 0 == strncmp( pTest, "NOT DEFINED PACKET NAME : OPCODE LOW", strlen( pTest) ):
            if fp:
                fprintf_s( fp, "PacketID[%d] PacketName[%s]", i, NtlGetPacketName( i ) )
            bPacketNameSuccess = False
        elif 0 == strncmp( pTest, "NOT DEFINED PACKET NAME : OPCODE HIGH", strlen( pTest) ):
            if fp:
                fprintf_s( fp, "PacketID[%d] PacketName[%s]", i, NtlGetPacketName( i ) )
            bPacketNameSuccess = False
        elif 0 == strncmp( pTest, "OPCODE BUFFER OVERFLOW", strlen( pTest) ):
            if fp:
                fprintf_s( fp, "PacketID[%d] PacketName[%s]", i, NtlGetPacketName( i ) )
            bPacketNameSuccess = False
        else:
            pass  # TODO(snake): port the rest of this
            #fprintf_s( TRACE_APP, "PacketID[%d] PacketName[%s]", i, NtlGetPacketName( i ) );

    return bPacketNameSuccess
