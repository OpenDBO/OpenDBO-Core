# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/SquareRoot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/platform_PC/platform_common/SquareRoot.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SQUARE_ROOT_INCLUDED  (preprocessor? i barely know her)
SQUARE_ROOT_INCLUDED = True

inline __declspecfloat __fastcall
def SquareRoot(value):
    __asm
        fld DWORD PTR [esp+4]
        fsqrt
        ret 4

# #endif
