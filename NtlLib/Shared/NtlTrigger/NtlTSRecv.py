# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSRecv.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSRecv.cpp` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSRecv import *  # noqa: F403 (it is fine)


#
# Receiver


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Search(self, pEntity, pParam) -> "NTL_TSRESULT":
    UNREFERENCED_PARAMETER( pEntity )
    UNREFERENCED_PARAMETER( pParam )

    return 0

def Run(self, pEntity, pParam) -> "NTL_TSRESULT":
    UNREFERENCED_PARAMETER( pEntity )
    UNREFERENCED_PARAMETER( pParam )

    return 0
