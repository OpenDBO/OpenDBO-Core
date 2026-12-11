# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEPropContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEPropContainer.cpp` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWEPropContainer import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Load(self, pFileName) -> "RwBool":
    NTL_FUNCTION("__FUNCTION__")

    NTL_RETURN(True)
