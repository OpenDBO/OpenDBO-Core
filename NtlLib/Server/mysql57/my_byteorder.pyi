# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_byteorder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_byteorder.h` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef MY_BYTEORDER_INCLUDED  (preprocessor? i barely know her)
MY_BYTEORDER_INCLUDED = True

# Copyright (c) 2001, 2014, Oracle and/or its affiliates. All rights reserved.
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
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA


#
# Functions for reading and storing in machine independent
# format (low byte first). There are 'korr' (assume 'corrector') variants
# for integer types, but 'get' (assume 'getter') for floating point types.
# #if defined(__i386__) || defined(_WIN32) || defined(__x86_64__)
from byte_order_generic_x86 import *  # noqa: F403 (it is fine)
# #else
from byte_order_generic import *  # noqa: F403 (it is fine)
# #endif

def sint3korr(A) -> "int32":
    return
    ((((A[2]) & 128) ? (((uint32) 255 << 24) | ((A[2]) << 16) | ((A[1]) << 8) | (A[0])) : ((A[2]) << 16) | ((A[1]) << 8) | (A[0])))

def uint3korr(A) -> "uint32":
    return
    (((A[0])) + (((A[1])) << 8) + (((A[2])) << 16))

def uint5korr(A) -> "ulonglong":
    return
    ((((A[0])) + (((A[1])) << 8) + (((A[2])) << 16) + (((A[3])) << 24)) + (((A[4])) << 32))

def uint6korr(A) -> "ulonglong":
    return
    ((((A[0])) + (((A[1])) << 8) + (((A[2])) << 16) + (((A[3])) << 24)) + (((A[4])) << 32) + (((A[5])) << 40))

def int3store(T, A) -> None:
    *(T)= (A)
    *(T+1)= (A >> 8)
    *(T+2)= (A >> 16)

def int5store(T, A) -> None:
    *(T)= (A)
    *(T+1)= (A >> 8)
    *(T+2)= (A >> 16)
    *(T+3)= (A >> 24)
    *(T+4)= (A >> 32)

def int6store(T, A) -> None:
    *(T)= (A)
    *(T+1)= (A >> 8)
    *(T+2)= (A >> 16)
    *(T+3)= (A >> 24)
    *(T+4)= (A >> 32)
    *(T+5)= (A >> 40)

# #ifdef __cplusplus

def sint2korr(pT) -> "int16":
    return sint2korr(uchar(void(pT)))

def uint2korr(pT) -> "uint16":
    return uint2korr(uchar(void(pT)))

def uint3korr(pT) -> "uint32":
    return uint3korr(uchar(void(pT)))

def sint3korr(pT) -> "int32":
    return sint3korr(uchar(void(pT)))

def uint4korr(pT) -> "uint32":
    return uint4korr(uchar(void(pT)))

def sint4korr(pT) -> "int32":
    return sint4korr(uchar(void(pT)))

def uint6korr(pT) -> "ulonglong":
    return uint6korr(uchar(void(pT)))

def uint8korr(pT) -> "ulonglong":
    return uint8korr(uchar(void(pT)))

def sint8korr(pT) -> "longlong":
    return sint8korr(uchar(void(pT)))


def int2store(pT, A) -> None:
    int2store(uchar(void(pT)), A)

def int3store(pT, A) -> None:
    int3store(uchar(void(pT)), A)

def int4store(pT, A) -> None:
    int4store(uchar(void(pT)), A)

def int5store(pT, A) -> None:
    int5store(uchar(void(pT)), A)

def int6store(pT, A) -> None:
    int6store(uchar(void(pT)), A)

def int8store(pT, A) -> None:
    int8store(uchar(void(pT)), A)

# #endif  /* __cplusplus */

#
# Functions for reading and storing in machine format from/to
# short/long to/from some place in memory V should be a variable
# and M a pointer to byte.
# #ifdef WORDS_BIGENDIAN
from big_endian import *  # noqa: F403 (it is fine)
# #else
from little_endian import *  # noqa: F403 (it is fine)
# #endif

# #ifdef __cplusplus

def float4store(V, M) -> None:
    float4store(uchar(void(V)), M)

def float8get(V, M) -> None:
    float8get(V, uchar(void(M)))

def float8store(V, M) -> None:
    float8store(uchar(void(V)), M)

# #endif /* __cplusplus */

# #endif /* MY_BYTEORDER_INCLUDED */
