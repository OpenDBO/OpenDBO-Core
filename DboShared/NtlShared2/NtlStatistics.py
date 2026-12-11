# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlStatistics.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlStatistics.cpp` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlStatistics.cpp
#
#	Begin		:	2009-08-02
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlStatistics import *  # noqa: F403 (it is fine)
