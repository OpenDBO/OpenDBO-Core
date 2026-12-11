# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlPacketSYS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlPacketSYS.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacketSYS.h
#
#	Begin		:	2007-01-17
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

#------------------------------------------------------------------
# 시스템 opcode
#------------------------------------------------------------------
class eOPCODE_SYS(IntEnum):
    SYS_OPCODE_BEG = 0
    SYS_ALIVE = auto()
    SYS_PING = auto()
    SYS_AUTH_REQ = auto()
    SYS_AUTH_RES = auto()
    SYS_AUTH_APPLY = 0x10

    SYS_OPCODE_END_DUMMY = auto()
    SYS_OPCODE_END = SYS_OPCODE_END_DUMMY - 1
#------------------------------------------------------------------
