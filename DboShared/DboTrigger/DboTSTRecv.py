# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSTRecv.py

Python module, lovingly hand-ported from `DboShared/DboTrigger/DboTSTRecv.cpp` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from DboTSTRecv import *  # noqa: F403 (it is fine)


#
# Trigger receiver


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def Search(self, arg1, void) -> "NTL_TSRESULT":
        return NTL_TSRESULT_TYPE_SUCCESS

def Run(self, arg1, void) -> "NTL_TSRESULT":
    return NTL_TSRESULT_TYPE_SUCCESS
