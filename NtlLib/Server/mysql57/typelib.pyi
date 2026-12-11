# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/typelib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/typelib.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2011, Oracle and/or its affiliates. All rights reserved.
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
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA


# #ifndef _typelib_h  (preprocessor? i barely know her)
_typelib_h = True

from my_alloc import *  # noqa: F403 (it is fine)

# typedef struct st_typelib {	/* Different types saved here */
count: "int" = None
/* How many types */
name: "char" = None
/* Name of typelib */
type_names: "char" = None
type_lengths: "int" = None

def find_typeset(x, typelib, error_position) -> "my_ulonglong": ...
def find_type_or_exit(x, typelib, option) -> "int": ...
FIND_TYPE_BASIC = 0
# makes @c find_type() require the whole name, no prefix
FIND_TYPE_NO_PREFIX = (1 << 0)
# always implicitely on, so unused, but old code may pass it
FIND_TYPE_NO_OVERWRITE = (1 << 1)
# makes @c find_type() accept a number
FIND_TYPE_ALLOW_NUMBER = (1 << 2)
# makes @c find_type() treat ',' as terminator
FIND_TYPE_COMMA_TERM = (1 << 3)

def find_type(x, typelib, flags) -> "int": ...
def make_type(to, nr, typelib) -> None: ...
def get_type(typelib, nr) -> "char": ...
def copy_typelib(root, from) -> "TYPELIB": ...

sql_protocol_typelib: "TYPELIB" = None

def find_set_from_flags(lib, default_name, cur_set, default_set, str, length, err_pos, err_len) -> "my_ulonglong": ...

# #endif /* _typelib_h */
