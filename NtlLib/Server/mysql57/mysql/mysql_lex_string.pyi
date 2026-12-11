# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/mysql_lex_string.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/mysql_lex_string.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_LEX_STRING_INCLUDED  (preprocessor? i barely know her)
MYSQL_LEX_STRING_INCLUDED = True

@dataclass  # was a struct
class st_mysql_lex_string:
    self.str: "char" = None
    self.length: "size_t" = None
MYSQL_LEX_STRING = struct st_mysql_lex_string

@dataclass  # was a struct
class st_mysql_const_lex_string:
    self.str: "char" = None
    self.length: "size_t" = None
MYSQL_LEX_CSTRING = struct st_mysql_const_lex_string

# #endif  // MYSQL_LEX_STRING_INCLUDED
