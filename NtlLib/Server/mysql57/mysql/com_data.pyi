# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/com_data.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/com_data.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the Free
# Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along
# with this program; if not, write to the Free Software Foundation, Inc., 51
# Franklin St, Fifth Floor, Boston, MA 02110-1301 USA
# #ifndef PLUGIN_PROTOCOL_INCLUDED  (preprocessor? i barely know her)
PLUGIN_PROTOCOL_INCLUDED = True

# #ifndef MYSQL_ABI_CHECK
from my_global.h_.__Needed_for_my_bool_in_mysql_com.h__. import *  # noqa: F403 (it is fine)
from mysql_com.h_.__mysql_enum_shutdown_level__. import *  # noqa: F403 (it is fine)
# #endif


#
# @file
# Definition of COM_DATA to be used with the Command service as data input
# structure.


@dataclass  # was a struct
class st_com_init_db_data:
    self.db_name: "char" = None
    self.length: "long" = None

@dataclass  # was a struct
class st_com_refresh_data:
    self.options: "char" = None

@dataclass  # was a struct
class st_com_shutdown_data:
    enum mysql_enum_shutdown_level level

@dataclass  # was a struct
class st_com_kill_data:
    self.id: "long" = None

@dataclass  # was a struct
class st_com_set_option_data:
    self.opt_command: "int" = None

@dataclass  # was a struct
class st_com_stmt_execute_data:
    self.stmt_id: "long" = None
    self.flags: "long" = None
    self.params: "char" = None
    self.params_length: "long" = None

@dataclass  # was a struct
class st_com_stmt_fetch_data:
    self.stmt_id: "long" = None
    self.num_rows: "long" = None

@dataclass  # was a struct
class st_com_stmt_send_long_data_data:
    self.stmt_id: "long" = None
    self.param_number: "int" = None
    self.longdata: "char" = None
    self.length: "long" = None

@dataclass  # was a struct
class st_com_stmt_prepare_data:
    self.query: "char" = None
    self.length: "int" = None

@dataclass  # was a struct
class st_stmt_close_data:
    self.stmt_id: "int" = None

@dataclass  # was a struct
class st_com_stmt_reset_data:
    self.stmt_id: "int" = None

@dataclass  # was a struct
class st_com_query_data:
    self.query: "char" = None
    self.length: "int" = None

@dataclass  # was a struct
class st_com_field_list_data:
    self.table_name: "char" = None
    self.table_name_length: "int" = None
    self.query: "char" = None
    self.query_length: "int" = None

class COM_DATA:
    self.com_init_db: "COM_INIT_DB_DATA" = None
    self.com_refresh: "COM_REFRESH_DATA" = None
    self.com_shutdown: "COM_SHUTDOWN_DATA" = None
    self.com_kill: "COM_KILL_DATA" = None
    self.com_set_option: "COM_SET_OPTION_DATA" = None
    self.com_stmt_execute: "COM_STMT_EXECUTE_DATA" = None
    self.com_stmt_fetch: "COM_STMT_FETCH_DATA" = None
    self.com_stmt_send_long_data: "COM_STMT_SEND_LONG_DATA_DATA" = None
    self.com_stmt_prepare: "COM_STMT_PREPARE_DATA" = None
    self.com_stmt_close: "COM_STMT_CLOSE_DATA" = None
    self.com_stmt_reset: "COM_STMT_RESET_DATA" = None
    self.com_query: "COM_QUERY_DATA" = None
    self.com_field_list: "COM_FIELD_LIST_DATA" = None

# #endif /* PLUGIN_PROTOCOL_INCLUDED */
