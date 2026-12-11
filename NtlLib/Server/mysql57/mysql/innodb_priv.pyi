# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/innodb_priv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/innodb_priv.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2010, 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef INNODB_PRIV_INCLUDED  (preprocessor? i barely know her)
INNODB_PRIV_INCLUDED = True

# @file Declaring server-internal functions that are used by InnoDB.

THD = object  # forward declaration (python: "what is a forward declaration")

def get_quote_char_for_identifier(thd, name, length) -> "int": ...
def schema_table_store_record(thd, table) -> "bool": ...
def localtime_to_TIME(to, from) -> None: ...
def check_global_access(thd, want_access) -> "bool": ...
def strconvert(from_cs, from, to_cs, to, to_length, errors) -> "size_t": ...
def sql_print_error(format, *args) -> None: ...

#
# Store record to I_S table, convert HEAP table to InnoDB table if necessary.
#
# @param[in]  thd            thread handler
# @param[in]  table          Information schema table to be updated
# @param[in]  make_ondisk    if true, convert heap table to on disk table.
# default value is true.
# @return 0 on success
# @return error code on failure.
def schema_table_store_record2(thd, table, make_ondisk) -> "int": ...

#
# Convert HEAP table to InnoDB table if necessary
#
# @param[in] thd     thread handler
# @param[in] table   Information schema table to be converted.
# @param[in] error   the error code returned previously.
# @return false on success, true on error.
def convert_heap_table_to_ondisk(thd, table, error) -> "bool": ...


# #endif /* INNODB_PRIV_INCLUDED */
