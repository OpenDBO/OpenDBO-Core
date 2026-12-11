# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlRide.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlRide.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlRide.h
#
#	Begin		:	2008-04-8
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

#-----------------------------------------------------------------------------------
# 탈것 정의
#-----------------------------------------------------------------------------------
NTL_RIDE_ON_BUS_FARE = 15
#const DWORD			NTL_TURNING_END_TIME				= 1000; // 슬라이딩 끝나는 타임
NTL_RIDE_OFF_DISTANCE = 5
