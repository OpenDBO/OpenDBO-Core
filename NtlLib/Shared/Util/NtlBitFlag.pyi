# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlBitFlag.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlBitFlag.h` (11 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# macro bit flag
BIT_FLAG_CLEAR = lambda b: ( (b) = 0 )
BIT_FLAG_FLIP = lambda b: ( (b) ^= (b) )
BIT_FLAG_SET = lambda b, f: ( (b) |= (f) )
BIT_FLAG_UNSET = lambda b, f: ( (b) &= ~(f) )
BIT_FLAG_TEST = lambda b, f: ( (b) & (f) ? True : False )
BIT_FLAG_TOGGLE = lambda b, f: ( (b) ^= (f) )
MAKE_BIT_FLAG = lambda x: ( 0x01 << (x) )
MAKE_BIT_FLAG64 = lambda x: ( DWORD64(0x01) << (x) )
