# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/binary_log_types.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/binary_log_types.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2014, 2015 Oracle and/or its affiliates. All rights reserved.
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
# @file binary_log_types.h
#
# @brief This file contains the field type.
#
#
# @note This file can be imported both from C and C++ code, so the
# definitions have to be constructed to support this.

# #ifndef BINARY_LOG_TYPES_INCLUDED  (preprocessor? i barely know her)
BINARY_LOG_TYPES_INCLUDED = True

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    #
    # Constants exported from this package.

    class enum_field_types(IntEnum):
        MYSQL_TYPE_DECIMAL = auto()
        MYSQL_TYPE_TINY = auto()
        MYSQL_TYPE_SHORT = auto()
        MYSQL_TYPE_LONG = auto()
        MYSQL_TYPE_FLOAT = auto()
        MYSQL_TYPE_DOUBLE = auto()
        MYSQL_TYPE_NULL = auto()
        MYSQL_TYPE_TIMESTAMP = auto()
        MYSQL_TYPE_LONGLONG = auto()
        MYSQL_TYPE_INT24 = auto()
        MYSQL_TYPE_DATE = auto()
        MYSQL_TYPE_TIME = auto()
        MYSQL_TYPE_DATETIME = auto()
        MYSQL_TYPE_YEAR = auto()
        MYSQL_TYPE_NEWDATE = auto()
        MYSQL_TYPE_VARCHAR = auto()
        MYSQL_TYPE_BIT = auto()
        MYSQL_TYPE_TIMESTAMP2 = auto()
        MYSQL_TYPE_DATETIME2 = auto()
        MYSQL_TYPE_TIME2 = auto()
        MYSQL_TYPE_JSON = 245
        MYSQL_TYPE_NEWDECIMAL = 246
        MYSQL_TYPE_ENUM = 247
        MYSQL_TYPE_SET = 248
        MYSQL_TYPE_TINY_BLOB = 249
        MYSQL_TYPE_MEDIUM_BLOB = 250
        MYSQL_TYPE_LONG_BLOB = 251
        MYSQL_TYPE_BLOB = 252
        MYSQL_TYPE_VAR_STRING = 253
        MYSQL_TYPE_STRING = 254
        MYSQL_TYPE_GEOMETRY = 255

    DATETIME_MAX_DECIMALS = 6

    # #ifdef __cplusplus
# #endif // __cplusplus

# #endif /* BINARY_LOG_TYPES_INCLUDED */
