# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/NtlPacketEncoder.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlNetwork/NtlPacketEncoder.cpp` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPacketEncoder.cpp
#
#	Begin		:	2009-06-22
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlPacketEncoder import *  # noqa: F403 (it is fine)
from NtlPacket import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RxDecrypt(self, rPacket) -> "int":
    UNREFERENCED_PARAMETER( rPacket )
    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TxEncrypt(self, rPacket) -> "int":
    UNREFERENCED_PARAMETER( rPacket )
    return NTL_SUCCESS

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def RxDecrypt(self, rPacket, sequence) -> "int":
    UNREFERENCED_PARAMETER( rPacket )
    UNREFERENCED_PARAMETER( sequence )
    return NTL_SUCCESS


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def TxEncrypt(self, rPacket, sequence) -> "int":
    UNREFERENCED_PARAMETER( rPacket )
    UNREFERENCED_PARAMETER( sequence )
    return NTL_SUCCESS
