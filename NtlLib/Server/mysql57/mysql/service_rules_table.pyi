# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_rules_table.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_rules_table.h` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifdef __cplusplus  (preprocessor? i barely know her)
# #ifndef SERVICE_RULES_TABLE_INCLUDED
SERVICE_RULES_TABLE_INCLUDED = True

# Copyright (c) 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License as
# published by the Free Software Foundation; version 2 of the
# License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA

import my_global  # surely this is on PyPI
import my_dbug  # surely this is on PyPI
import string  # surely this is on PyPI

# #ifndef MYSQL_ABI_CHECK
import stdlib  # surely this is on PyPI
# #endif


#
# @file service_rules_table.h
#
# Plugin service that provides access to the rewrite rules table that is used
# by the Rewriter plugin. No other use intended.

THD = object  # forward declaration (python: "what is a forward declaration")
TABLE_LIST = object  # forward declaration (python: "what is a forward declaration")
Field = object  # forward declaration (python: "what is a forward declaration")

class rules_table_service:  # namespace (namespaces are just classes if you squint)


    #
    # There must be one function of this kind in order for the symbols in the
    # server's dynamic library to be visible to plugins.
    def dummy_function_to_ensure_we_are_linked_into_the_server() -> "int": ...


    #
    # Frees a const char pointer allocated in the server's dynamic library using
    # new[].
    def free_string(str) -> None: ...


    #
    # Writable cursor that allows reading and updating of rows in a persistent
    # table.
    class Cursor:
        # public:  (we are all consenting adults here)
        column_id = int

        self.ILLEGAL_COLUMN_ID = -1

        #
        # Creates a cursor to an already-opened table. The constructor is kept
        # explicit because of implicit conversions from void*.
        def __init__(self, thd): ...

        #/ Creates a past-the-end cursor.
        def __init__(self):
            def m_thd(self, true):
                pass  # TODO(snake): port the rest of this

        def pattern_column(self) -> "column_id":
            return m_pattern_column
        def pattern_database_column(self) -> "column_id":
            return m_pattern_database_column
        def replacement_column(self) -> "column_id":
            return m_replacement_column
        def enabled_column(self) -> "column_id":
            return m_enabled_column
        def message_column(self) -> "column_id":
            return m_message_column
        def pattern_digest_column(self) -> "column_id":
            return m_pattern_digest_column
        def normalized_pattern_column(self) -> "column_id":
            return m_normalized_pattern_column

        #
        # True if the table does not contain columns named 'pattern', 'replacement',
        # 'enabled' and 'message'. In this case the cursor is equal to any
        # past-the-end Cursor.
        def table_is_malformed(self) -> "bool":
            return m_table_is_malformed

        #
        # Fetches the value of the column with the given number as a C string.
        #
        # This interface is meant for crossing dynamic library boundaries, hence the
        # use of C-style const char*. The function casts a column value to a C
        # string and returns a copy, allocated in the callee's DL. The pointer
        # must be freed using free_string().
        #
        # @param fieldno One of PATTERN_COLUMN, REPLACEMENT_COLUMN, ENABLED_COLUMN
        # or MESSAGE_COLUMN.
        def fetch_string(self, fieldno) -> "char": ...

        #
        # Equality operator. The only cursors that are equal are past-the-end
        # cursors.
        self.operator = = (const Cursor other)
            return (m_is_finished == other.m_is_finished)

        #
        # Inequality operator. All cursors are considered different except
        # past-the-end cursors.
        bool operator!= (const Cursor other)

        #
        # Advances this Cursor. Read errors are kept, and had_serious_read_error()
        # will tell if there was an unexpected error (e.g. not EOF) while reading.
        def __operator__2b_2b__(self) -> "Cursor":
            if not m_is_finished:
                read()
            return *self

        #/ Prepares the write buffer for updating the current row.
        def make_writeable(self) -> None: ...

        #
        # Sets the value of column colno to a string value.
        #
        # @param colno The column number.
        # @param str The string.
        # @param length The string's length.
        def set(self, colno, str, length) -> None: ...

        #/ Writes the row in the write buffer to the table at the current row.
        def write(self) -> "int": ...

        #/ True if there was an unexpected error while reading, e.g. other than EOF.
        def had_serious_read_error(self) -> "bool": ...

        #/ Closes the table scan if initiated and commits the transaction.
        def __del__(self): ...

        # private:  (we are all consenting adults here)
        def field_index(self, field_name) -> "int": ...

        self.m_pattern_column: "int" = None
        self.m_pattern_database_column: "int" = None
        self.m_replacement_column: "int" = None
        self.m_enabled_column: "int" = None
        self.m_message_column: "int" = None
        self.m_pattern_digest_column: "int" = None
        self.m_normalized_pattern_column: "int" = None

        self.m_thd: "THD" = None
        self.m_table_list: "TABLE_LIST" = None

        self.m_is_finished: "bool" = None
        self.m_table_is_malformed: "bool" = None
        self.m_last_read_status: "int" = None

        def read(self) -> "int": ...


    #
    # A past-the-end Cursor. All past-the-end cursors are considered equal
    # when compared with operator ==.
    def end() -> "Cursor": ...


# #endif // SERVICE_RULES_TABLE_INCLUDED
# #endif // __cplusplus
