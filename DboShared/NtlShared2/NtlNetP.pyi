# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlNetP.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlNetP.h` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

MAX_NETP_POINT = ( ((unsigned int)0xfffffffe) )

NETPY_POINTS_TIME_DURATION = 900
NETPY_MAX_SHOPPOINTS = 50000
# Latest known TW info mentions 4 points every 15 minutes (was 1 every 15 minutes at first).
# Everyone says 14 but that's because UI shows 14 due to seconds being simply trimmed on 14:XX.
# http://www.dbocom.com/forum/showthread.php?p=336784#post336784
# TODO: Also they should be account bound, not character bound.
NETPY_POINTS_TIME_REWARD = 15
NETPY_POINTS_REWARD = 4
