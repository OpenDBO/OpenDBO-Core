# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCond.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCond.cpp` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSCond import *  # noqa: F403 (it is fine)


#
# Condition entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this
