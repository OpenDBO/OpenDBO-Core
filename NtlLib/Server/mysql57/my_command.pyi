# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_command.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_command.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef _mysql_command_h  (preprocessor? i barely know her)
_mysql_command_h = True

#
# @enum  enum_server_command
# @brief You should add new commands to the end of this list, otherwise old
# servers won't be able to handle them as 'unsupported'.
class enum_server_command(IntEnum):
    COM_SLEEP = auto()
    COM_QUIT = auto()
    COM_INIT_DB = auto()
    COM_QUERY = auto()
    COM_FIELD_LIST = auto()
    COM_CREATE_DB = auto()
    COM_DROP_DB = auto()
    COM_REFRESH = auto()
    COM_SHUTDOWN = auto()
    COM_STATISTICS = auto()
    COM_PROCESS_INFO = auto()
    COM_CONNECT = auto()
    COM_PROCESS_KILL = auto()
    COM_DEBUG = auto()
    COM_PING = auto()
    COM_TIME = auto()
    COM_DELAYED_INSERT = auto()
    COM_CHANGE_USER = auto()
    COM_BINLOG_DUMP = auto()
    COM_TABLE_DUMP = auto()
    COM_CONNECT_OUT = auto()
    COM_REGISTER_SLAVE = auto()
    COM_STMT_PREPARE = auto()
    COM_STMT_EXECUTE = auto()
    COM_STMT_SEND_LONG_DATA = auto()
    COM_STMT_CLOSE = auto()
    COM_STMT_RESET = auto()
    COM_SET_OPTION = auto()
    COM_STMT_FETCH = auto()
    COM_DAEMON = auto()
    COM_BINLOG_DUMP_GTID = auto()
    COM_RESET_CONNECTION = auto()
    # don't forget to update const char *command_name[] in sql_parse.cc

    # Must be last
    COM_END = auto()

# #endif /* _mysql_command_h */
