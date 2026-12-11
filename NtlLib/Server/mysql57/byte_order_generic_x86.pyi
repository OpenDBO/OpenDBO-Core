# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/byte_order_generic_x86.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/byte_order_generic_x86.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2001, 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA

#
# Optimized functions for the x86 architecture (_WIN32 included).
#
# x86 handles misaligned reads and writes just fine, so suppress
# UBSAN warnings for these functions.
static inline int16 sint2korr(const uchar *A) SUPPRESS_UBSAN
def sint2korr(A) -> "int16":
    return *(A)

static inline int32 sint4korr(const uchar *A) SUPPRESS_UBSAN
def sint4korr(A) -> "int32":
    return *(A)

static inline uint16 uint2korr(const uchar *A) SUPPRESS_UBSAN
def uint2korr(A) -> "uint16":
    return *(A)

static inline uint32 uint4korr(const uchar *A) SUPPRESS_UBSAN
def uint4korr(A) -> "uint32":
    return *(A)

static inline ulonglong uint8korr(const uchar *A) SUPPRESS_UBSAN
def uint8korr(A) -> "ulonglong":
    return *(A)

static inline longlong sint8korr(const uchar *A) SUPPRESS_UBSAN
def sint8korr(A) -> "longlong":
    return *(A)

static inline void int2store(uchar *T, uint16 A) SUPPRESS_UBSAN
def int2store(T, A) -> None:
    *(T)= A

static inline void int4store(uchar *T, uint32 A) SUPPRESS_UBSAN
def int4store(T, A) -> None:
    *(T)= A

static inline void int8store(uchar *T, ulonglong A) SUPPRESS_UBSAN
def int8store(T, A) -> None:
    *(T)= A
