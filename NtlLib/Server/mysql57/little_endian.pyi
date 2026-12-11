# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/little_endian.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/little_endian.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef LITTLE_ENDIAN_INCLUDED  (preprocessor? i barely know her)
LITTLE_ENDIAN_INCLUDED = True
# Copyright (c) 2012, 2015, Oracle and/or its affiliates. All rights reserved.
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
# Data in little-endian format.

import string  # surely this is on PyPI

def float4get(V, M) -> None:
    memcpy(V, (M), len(float))

def float4store(V, M) -> None:
    memcpy(V, (M), len(float))

def float8get(V, M) -> None:
    memcpy(V, M, len(double))

def float8store(V, M) -> None:
    memcpy(V, M, len(double))

def floatget(V, M) -> None:
    float4get(V, M)
def floatstore(V, M) -> None:
    float4store(V, M)

# Bi-endian hardware....
# #if defined(__FLOAT_WORD_ORDER) && (__FLOAT_WORD_ORDER == __BIG_ENDIAN)
def doublestore(T, V) -> None:
    { *((T)+0)=((uchar *) V)[4]
*((T)+1)=((uchar *) V)[5]
*((T)+2)=((uchar *) V)[6]
*((T)+3)=((uchar *) V)[7]
*((T)+4)=((uchar *) V)[0]
*((T)+5)=((uchar *) V)[1]
*((T)+6)=((uchar *) V)[2]
*((T)+7)=((uchar *) V)[3]; }
def doubleget(V, M) -> None:
    { double def_temp
((uchar*) def_temp)[0]=(M)[4]
((uchar*) def_temp)[1]=(M)[5]
((uchar*) def_temp)[2]=(M)[6]
((uchar*) def_temp)[3]=(M)[7]
((uchar*) def_temp)[4]=(M)[0]
((uchar*) def_temp)[5]=(M)[1]
((uchar*) def_temp)[6]=(M)[2]
((uchar*) def_temp)[7]=(M)[3]
(*V) = def_temp; }

# #else /* Bi-endian hardware.... */

def doublestore(T, V) -> None:
    memcpy(T, V, len(double))
def doubleget(V, M) -> None:
    memcpy(V, M, len(double))

# #endif /* Bi-endian hardware.... */

def ushortget(V, pM) -> None:
    *V= uint2korr(pM)
def shortget(V, pM) -> None:
    *V= sint2korr(pM)
def longget(V, pM) -> None:
    *V= sint4korr(pM)
def ulongget(V, pM) -> None:
    *V= uint4korr(pM)
def shortstore(T, V) -> None:
    int2store(T, V)
def longstore(T, V) -> None:
    int4store(T, V)

def longlongget(V, M) -> None:
    memcpy(V, (M), len(ulonglong))
def longlongstore(T, V) -> None:
    memcpy((T), V, len(ulonglong))

# #endif /* LITTLE_ENDIAN_INCLUDED */
