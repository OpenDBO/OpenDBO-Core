# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEvent.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEvent.cpp` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSEvent import *  # noqa: F403 (it is fine)


#
# Event entity


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this
