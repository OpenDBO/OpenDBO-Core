# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlPacketEncoder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlPacketEncoder.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacketEncoder.h
#
#	Begin		:	2007-01-27
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


PACKETHEADER = object  # forward declaration (python: "what is a forward declaration")
PACKETDATA = object  # forward declaration (python: "what is a forward declaration")
CNtlPacket = object  # forward declaration (python: "what is a forward declaration")
class CNtlPacketEncoder:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass

    def __del__(self):
        pass


    # public:  (we are all consenting adults here)

    def RxDecrypt(self, pvPacketHeader) -> "int":
        UNREFERENCED_PARAMETER( pvPacketHeader )
        return NTL_SUCCESS

    def TxEncrypt(self, pvPacketHeader) -> "int":
        UNREFERENCED_PARAMETER( pvPacketHeader )
        return NTL_SUCCESS

    def RxDecrypt(self, rPacket) -> "int": ...

    def TxEncrypt(self, rPacket) -> "int": ...

    def RxDecrypt(self, rPacket, sequence) -> "int": ...

    def TxEncrypt(self, rPacket, sequence) -> "int": ...
