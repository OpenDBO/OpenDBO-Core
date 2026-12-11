# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSQRecv.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSQRecv.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSQRecv import *  # noqa: F403 (it is fine)


#
# Quest receiver


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def Search(self, arg1, void) -> "NTL_TSRESULT":
        return NTL_TSRESULT_TYPE_SUCCESS

def Run(self, arg1, void) -> "NTL_TSRESULT":
    return NTL_TSRESULT_TYPE_SUCCESS
