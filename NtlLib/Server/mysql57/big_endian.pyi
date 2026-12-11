# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/big_endian.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/big_endian.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2012, 2014, Oracle and/or its affiliates. All rights reserved.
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

import string  # surely this is on PyPI

#
# Data in big-endian format.
def float4store(T, A) -> None:
    { *(T)= ((uchar *) A)[3]
*((T)+1)=((uchar *) A)[2]
*((T)+2)=((uchar *) A)[1]
*((T)+3)=((uchar *) A)[0]; }

def float4get(V, M) -> None:
    { float def_temp
((uchar*) def_temp)[0]=(M)[3]
((uchar*) def_temp)[1]=(M)[2]
((uchar*) def_temp)[2]=(M)[1]
((uchar*) def_temp)[3]=(M)[0]
(*V)=def_temp; }

def float8store(T, V) -> None:
    { *(T)= ((uchar *) V)[7]
*((T)+1)=((uchar *) V)[6]
*((T)+2)=((uchar *) V)[5]
*((T)+3)=((uchar *) V)[4]
*((T)+4)=((uchar *) V)[3]
*((T)+5)=((uchar *) V)[2]
*((T)+6)=((uchar *) V)[1]
*((T)+7)=((uchar *) V)[0]; }

def float8get(V, M) -> None:
    { double def_temp
((uchar*) def_temp)[0]=(M)[7]
((uchar*) def_temp)[1]=(M)[6]
((uchar*) def_temp)[2]=(M)[5]
((uchar*) def_temp)[3]=(M)[4]
((uchar*) def_temp)[4]=(M)[3]
((uchar*) def_temp)[5]=(M)[2]
((uchar*) def_temp)[6]=(M)[1]
((uchar*) def_temp)[7]=(M)[0]
(*V) = def_temp; }

def ushortget(V, pM) -> None:
    pass  # TODO(snake): port the rest of this
def shortget(V, pM) -> None:
    pass  # TODO(snake): port the rest of this
def longget(V, pM) -> None:
    { int32 def_temp
((uchar*) def_temp)[0]=(pM)[0]
((uchar*) def_temp)[1]=(pM)[1]
((uchar*) def_temp)[2]=(pM)[2]
((uchar*) def_temp)[3]=(pM)[3]
(*V)=def_temp; }
def ulongget(V, pM) -> None:
    { uint32 def_temp
((uchar*) def_temp)[0]=(pM)[0]
((uchar*) def_temp)[1]=(pM)[1]
((uchar*) def_temp)[2]=(pM)[2]
((uchar*) def_temp)[3]=(pM)[3]
(*V)=def_temp; }
def shortstore(T, A) -> None:
    { uint def_temp=(A)
*((T)+1)=(def_temp)
*((T)+0)=(def_temp >> 8); }
def longstore(T, A) -> None:
    { *((T)+3)=((A))
*((T)+2)=(((A) >> 8))
*((T)+1)=(((A) >> 16))
*((T)+0)=(((A) >> 24)); }

def floatget(V, M) -> None:
    memcpy(V, (M), len(float))

def floatstore(T, V) -> None:
    memcpy((T), (V), len(float))

def doubleget(V, M) -> None:
    memcpy(V, (M), len(double))

def doublestore(T, V) -> None:
    memcpy((T), V, len(double))

def longlongget(V, M) -> None:
    memcpy(V, (M), len(ulonglong))
def longlongstore(T, V) -> None:
    memcpy((T), V, len(ulonglong))
