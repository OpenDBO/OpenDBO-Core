# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlLine.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlLine.cpp` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlLine.h
#
#	Begin		:	2008-01-08
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Jeong Ho, Rho   ( lleo52@ntl-inc.com )
#
#	Desc		:	Line Class
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlLine import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this
    # 초기화를 하지 않는다


def __init__(self, rBegin, rEnd):
    m_rBegin = rBegin
    m_rEnd = rEnd
