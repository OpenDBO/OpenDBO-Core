# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/plugin_audit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/plugin_audit.h` (560 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2007, 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation; version 2 of
# the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

# #ifndef _my_audit_h  (preprocessor? i barely know her)
_my_audit_h = True

from plugin import *  # noqa: F403 (it is fine)
from mysql.mysql_lex_string import *  # noqa: F403 (it is fine)
# #ifndef MYSQL_ABI_CHECK
from m_string import *  # noqa: F403 (it is fine)
# #endif
from my_command import *  # noqa: F403 (it is fine)
from my_sqlcommand import *  # noqa: F403 (it is fine)

MYSQL_AUDIT_INTERFACE_VERSION = 0x0401

#
# @enum mysql_event_class_t
#
# Audit event classes.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    MYSQL_AUDIT_GENERAL_CLASS = 0,
    MYSQL_AUDIT_CONNECTION_CLASS = 1,
    MYSQL_AUDIT_PARSE_CLASS = 2,
    MYSQL_AUDIT_AUTHORIZATION_CLASS = 3,
    MYSQL_AUDIT_TABLE_ACCESS_CLASS = 4,
    MYSQL_AUDIT_GLOBAL_VARIABLE_CLASS = 5,
    MYSQL_AUDIT_SERVER_STARTUP_CLASS = 6,
    MYSQL_AUDIT_SERVER_SHUTDOWN_CLASS = 7,
    MYSQL_AUDIT_COMMAND_CLASS = 8,
    MYSQL_AUDIT_QUERY_CLASS = 9,
    MYSQL_AUDIT_STORED_PROGRAM_CLASS = 10,
    # This item must be last in the list.
    MYSQL_AUDIT_CLASS_MASK_SIZE

#
# @struct st_mysql_audit
#
# The descriptor structure that is referred from st_mysql_plugin.
@dataclass  # was a struct
class st_mysql_audit:
    #
    # Interface version.
    self.interface_version: "int" = None

    #
    # Event occurs when the event class consumer is to be
    # disassociated from the specified THD.This would typically occur
    # before some operation which may require sleeping - such as when
    # waiting for the next query from the client.
    def void(self, MYSQL_THD): ...

    #
    # Invoked whenever an event occurs which is of any
    # class for which the plugin has interest.The second argument
    # indicates the specific event class and the third argument is data
    # as required for that class.
    def int(self, MYSQL_THD, mysql_event_class_t, void): ...

    #
    # An array of bits used to indicate what event classes
    # that this plugin wants to receive.
    self.class_mask = [None] * MYSQL_AUDIT_CLASS_MASK_SIZE  # was long[MYSQL_AUDIT_CLASS_MASK_SIZE]

#
# @typedef enum_sql_command_t
#
# SQL command type definition.
enum_sql_command_t = enum enum_sql_command

#
# @enum mysql_event_general_subclass_t
#
# Events for the MYSQL_AUDIT_GENERAL_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # occurs before emitting to the general query log.
    MYSQL_AUDIT_GENERAL_LOG = 1 << 0,
    # occurs before transmitting errors to the user.
    MYSQL_AUDIT_GENERAL_ERROR = 1 << 1,
    # occurs after transmitting a resultset to the user.
    MYSQL_AUDIT_GENERAL_RESULT = 1 << 2,
    # occurs after transmitting a resultset or errors
    MYSQL_AUDIT_GENERAL_STATUS = 1 << 3

MYSQL_AUDIT_GENERAL_ALL = (MYSQL_AUDIT_GENERAL_LOG |
MYSQL_AUDIT_GENERAL_ERROR | \
MYSQL_AUDIT_GENERAL_RESULT | \
MYSQL_AUDIT_GENERAL_STATUS)
#
# @struct mysql_event_general
#
# Structure for the MYSQL_AUDIT_GENERAL_CLASS event class.
@dataclass  # was a struct
class mysql_event_general:
    self.event_subclass: "mysql_event_general_subclass_t" = None
    self.general_error_code: "int" = None
    self.general_thread_id: "long" = None
    self.general_user: "MYSQL_LEX_CSTRING" = None
    self.general_command: "MYSQL_LEX_CSTRING" = None
    self.general_query: "MYSQL_LEX_CSTRING" = None
    struct charset_info_st *general_charset
    unsigned long long general_time
    unsigned long long general_rows
    self.general_host: "MYSQL_LEX_CSTRING" = None
    self.general_sql_command: "MYSQL_LEX_CSTRING" = None
    self.general_external_user: "MYSQL_LEX_CSTRING" = None
    self.general_ip: "MYSQL_LEX_CSTRING" = None

#
# @enum mysql_event_connection_subclass_t
#
# Events for MYSQL_AUDIT_CONNECTION_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # occurs after authentication phase is completed.
    MYSQL_AUDIT_CONNECTION_CONNECT = 1 << 0,
    # occurs after connection is terminated.
    MYSQL_AUDIT_CONNECTION_DISCONNECT = 1 << 1,
    # occurs after COM_CHANGE_USER RPC is completed.
    MYSQL_AUDIT_CONNECTION_CHANGE_USER = 1 << 2,
    # occurs before authentication.
    MYSQL_AUDIT_CONNECTION_PRE_AUTHENTICATE = 1 << 3

MYSQL_AUDIT_CONNECTION_ALL = (MYSQL_AUDIT_CONNECTION_CONNECT |
MYSQL_AUDIT_CONNECTION_DISCONNECT | \
MYSQL_AUDIT_CONNECTION_CHANGE_USER | \
MYSQL_AUDIT_CONNECTION_PRE_AUTHENTICATE)
#
# @struct mysql_event_connection
#
# Structure for the MYSQL_AUDIT_CONNECTION_CLASS event class.
@dataclass  # was a struct
class mysql_event_connection:
    # Event subclass.
    self.event_subclass: "mysql_event_connection_subclass_t" = None
    # Current status of the connection.
    self.status: "int" = None
    # Connection id.
    self.connection_id: "long" = None
    # User name of this connection.
    self.user: "MYSQL_LEX_CSTRING" = None
    # Priv user name.
    self.priv_user: "MYSQL_LEX_CSTRING" = None
    # External user name.
    self.external_user: "MYSQL_LEX_CSTRING" = None
    # Proxy user used for this connection.
    self.proxy_user: "MYSQL_LEX_CSTRING" = None
    # Connection host.
    self.host: "MYSQL_LEX_CSTRING" = None
    # IP of the connection.
    self.ip: "MYSQL_LEX_CSTRING" = None
    # Database name specified at connection time.
    self.database: "MYSQL_LEX_CSTRING" = None
    # Connection type:
    # - 0 Undefined
    # - 1 TCP/IP
    # - 2 Socket
    # - 3 Named pipe
    # - 4 SSL
    # - 5 Shared memory
    self.connection_type: "int" = None

#
# @enum mysql_event_parse_subclass_t
#
# Events for MYSQL_AUDIT_PARSE_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # occurs before the query parsing.
    MYSQL_AUDIT_PARSE_PREPARSE = 1 << 0,
    # occurs after the query parsing.
    MYSQL_AUDIT_PARSE_POSTPARSE = 1 << 1

MYSQL_AUDIT_PARSE_ALL = (MYSQL_AUDIT_PARSE_PREPARSE |
MYSQL_AUDIT_PARSE_POSTPARSE)

# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    MYSQL_AUDIT_PARSE_REWRITE_PLUGIN_NONE = 0,
    #/ mysql_event_parse::flags Must be set by a plugin if the query is rewritten.
    MYSQL_AUDIT_PARSE_REWRITE_PLUGIN_QUERY_REWRITTEN = 1 << 0,
    #/ mysql_event_parse::flags Is set by the server if the query is prepared statement.
    MYSQL_AUDIT_PARSE_REWRITE_PLUGIN_IS_PREPARED_STATEMENT = 1 << 1

# Data for the MYSQL_AUDIT_PARSE events
@dataclass  # was a struct
class mysql_event_parse:
    # MYSQL_AUDIT_[PRE|POST]_PARSE event id
    self.event_subclass: "mysql_event_parse_subclass_t" = None

    # one of FLAG_REWRITE_PLUGIN_
    self.flags: "mysql_event_parse_rewrite_plugin_flag" = None

    # input: the original query text
    self.query: "MYSQL_LEX_CSTRING" = None

    # output: returns the null-terminated rewriten query allocated by my_malloc()
    self.rewritten_query: "MYSQL_LEX_CSTRING" = None

#
# @enum mysql_event_authorization_subclass_t
#
# Events for MYSQL_AUDIT_AUTHORIZATION_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    MYSQL_AUDIT_AUTHORIZATION_USER = 1 << 0,
    # Occurs when database privilege is checked.
    MYSQL_AUDIT_AUTHORIZATION_DB = 1 << 1,
    # Occurs when table privilege is checked.
    MYSQL_AUDIT_AUTHORIZATION_TABLE = 1 << 2,
    # Occurs when column privilege is checked.
    MYSQL_AUDIT_AUTHORIZATION_COLUMN = 1 << 3,
    # Occurs when procedure privilege is checked.
    MYSQL_AUDIT_AUTHORIZATION_PROCEDURE = 1 << 4,
    # Occurs when proxy privilege is checked.
    MYSQL_AUDIT_AUTHORIZATION_PROXY = 1 << 5

MYSQL_AUDIT_AUTHORIZATION_ALL = (MYSQL_AUDIT_AUTHORIZATION_USER |
MYSQL_AUDIT_AUTHORIZATION_DB | \
MYSQL_AUDIT_AUTHORIZATION_TABLE | \
MYSQL_AUDIT_AUTHORIZATION_COLUMN | \
MYSQL_AUDIT_AUTHORIZATION_PROCEDURE | \
MYSQL_AUDIT_AUTHORIZATION_PROXY)
#
# @struct mysql_event_authorization
#
# Structure for MYSQL_AUDIT_AUTHORIZATION_CLASS event class.
@dataclass  # was a struct
class mysql_event_authorization:
    # Event subclass.
    self.event_subclass: "mysql_event_authorization_subclass_t" = None
    # Event status.
    self.status: "int" = None
    # Connection id.
    self.connection_id: "int" = None
    # SQL command id.
    self.sql_command_id: "enum_sql_command_t" = None
    # SQL query text.
    self.query: "MYSQL_LEX_CSTRING" = None
    # SQL query charset.
    const struct charset_info_st *query_charset
    # Database name.
    self.database: "MYSQL_LEX_CSTRING" = None
    # Table name.
    self.table: "MYSQL_LEX_CSTRING" = None
    # Other name associated with the event.
    self.object: "MYSQL_LEX_CSTRING" = None
    # Requested authorization privileges.
    self.requested_privilege: "long" = None
    # Currently granted authorization privileges.
    self.granted_privilege: "long" = None

#
# @enum mysql_event_table_row_access_subclass_t
#
# Events for MYSQL_AUDIT_TABLE_ACCES_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Occurs when table data are read.
    MYSQL_AUDIT_TABLE_ACCESS_READ = 1 << 0,
    # Occurs when table data are inserted.
    MYSQL_AUDIT_TABLE_ACCESS_INSERT = 1 << 1,
    # Occurs when table data are updated.
    MYSQL_AUDIT_TABLE_ACCESS_UPDATE = 1 << 2,
    # Occurs when table data are deleted.
    MYSQL_AUDIT_TABLE_ACCESS_DELETE = 1 << 3

MYSQL_AUDIT_TABLE_ACCESS_ALL = (MYSQL_AUDIT_TABLE_ACCESS_READ |
MYSQL_AUDIT_TABLE_ACCESS_INSERT | \
MYSQL_AUDIT_TABLE_ACCESS_UPDATE | \
MYSQL_AUDIT_TABLE_ACCESS_DELETE)

#
# @struct mysql_event_table_row_access
#
# Structure for MYSQL_AUDIT_TABLE_ACCES_CLASS event class.
@dataclass  # was a struct
class mysql_event_table_access:
    # Event subclass.
    self.event_subclass: "mysql_event_table_access_subclass_t" = None
    # Connection id.
    self.connection_id: "long" = None
    # SQL command id.
    self.sql_command_id: "enum_sql_command_t" = None
    # SQL query.
    self.query: "MYSQL_LEX_CSTRING" = None
    # SQL query charset.
    const struct charset_info_st *query_charset
    # Database name.
    self.table_database: "MYSQL_LEX_CSTRING" = None
    # Table name.
    self.table_name: "MYSQL_LEX_CSTRING" = None

#
# @enum mysql_event_global_variable_subclass_t
#
# Events for MYSQL_AUDIT_GLOBAL_VARIABLE_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Occurs when global variable is retrieved.
    MYSQL_AUDIT_GLOBAL_VARIABLE_GET = 1 << 0,
    # Occurs when global variable is set.
    MYSQL_AUDIT_GLOBAL_VARIABLE_SET = 1 << 1

MYSQL_AUDIT_GLOBAL_VARIABLE_ALL = (MYSQL_AUDIT_GLOBAL_VARIABLE_GET |
MYSQL_AUDIT_GLOBAL_VARIABLE_SET)

# Events for MYSQL_AUDIT_GLOBAL_VARIABLE_CLASS event class.
@dataclass  # was a struct
class mysql_event_global_variable:
    # Event subclass.
    self.event_subclass: "mysql_event_global_variable_subclass_t" = None
    # Connection id.
    self.connection_id: "long" = None
    # SQL command id.
    self.sql_command_id: "enum_sql_command_t" = None
    # Variable name.
    self.variable_name: "MYSQL_LEX_CSTRING" = None
    # Variable value.
    self.variable_value: "MYSQL_LEX_CSTRING" = None

#
# @enum mysql_event_server_startup_subclass_t
#
# Events for MYSQL_AUDIT_SERVER_STARTUP_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Occurs after all subsystem are initialized during system start.
    MYSQL_AUDIT_SERVER_STARTUP_STARTUP = 1 << 0

MYSQL_AUDIT_SERVER_STARTUP_ALL = (MYSQL_AUDIT_SERVER_STARTUP_STARTUP)

#
# @struct mysql_event_server_startup
#
# Structure for MYSQL_AUDIT_SERVER_STARTUP_CLASS event class.
@dataclass  # was a struct
class mysql_event_server_startup:
    # Event subclass.
    self.event_subclass: "mysql_event_server_startup_subclass_t" = None
    # Command line arguments.
    self.argv: "char" = None
    # Command line arguments count.
    self.argc: "int" = None

#
# @enum mysql_event_server_shutdown_subclass_t
#
# Events for MYSQL_AUDIT_SERVER_SHUTDOWN_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Occurs when global variable is set.
    MYSQL_AUDIT_SERVER_SHUTDOWN_SHUTDOWN = 1 << 0

MYSQL_AUDIT_SERVER_SHUTDOWN_ALL = (MYSQL_AUDIT_SERVER_SHUTDOWN_SHUTDOWN)

#
# @enum mysql_server_shutdown_reason_t
#
# Server shutdown reason.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # User requested shut down.
    MYSQL_AUDIT_SERVER_SHUTDOWN_REASON_SHUTDOWN,
    # The server aborts.
    MYSQL_AUDIT_SERVER_SHUTDOWN_REASON_ABORT

#
# @struct mysql_event_server_shutdown
#
# Structure for MYSQL_AUDIT_SERVER_SHUTDOWN_CLASS event class.
@dataclass  # was a struct
class mysql_event_server_shutdown:
    # Shutdown event.
    self.event_subclass: "mysql_event_server_shutdown_subclass_t" = None
    # Exit code associated with the shutdown event.
    self.exit_code: "int" = None
    # Shutdown reason.
    self.reason: "mysql_server_shutdown_reason_t" = None

#
# @enum mysql_event_command_subclass_t
#
# Events for MYSQL_AUDIT_COMMAND_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Command start event.
    MYSQL_AUDIT_COMMAND_START = 1 << 0,
    # Command end event.
    MYSQL_AUDIT_COMMAND_END = 1 << 1

MYSQL_AUDIT_COMMAND_ALL = (MYSQL_AUDIT_COMMAND_START |
MYSQL_AUDIT_COMMAND_END)
#
# @typedef enum_server_command_t
#
# Server command type definition.
enum_server_command_t = enum enum_server_command

#
# @struct mysql_event_command
#
# Event for MYSQL_AUDIT_COMMAND_CLASS event class.
# Events generated as a result of RPC command requests.
@dataclass  # was a struct
class mysql_event_command:
    # Command event subclass.
    self.event_subclass: "mysql_event_command_subclass_t" = None
    # Command event status.
    self.status: "int" = None
    # Connection id.
    self.connection_id: "long" = None
    # Command id.
    self.command_id: "enum_server_command_t" = None

#
# @enum mysql_event_query_subclass_t
#
# Events for MYSQL_AUDIT_QUERY_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Query start event.
    MYSQL_AUDIT_QUERY_START = 1 << 0,
    # Nested query start event.
    MYSQL_AUDIT_QUERY_NESTED_START = 1 << 1,
    # Query post parse event.
    MYSQL_AUDIT_QUERY_STATUS_END = 1 << 2,
    # Nested query status end event.
    MYSQL_AUDIT_QUERY_NESTED_STATUS_END = 1 << 3

MYSQL_AUDIT_QUERY_ALL = (MYSQL_AUDIT_QUERY_START |
MYSQL_AUDIT_QUERY_NESTED_START | \
MYSQL_AUDIT_QUERY_STATUS_END | \
MYSQL_AUDIT_QUERY_NESTED_STATUS_END)
#
# @struct mysql_event_command
#
# Event for MYSQL_AUDIT_COMMAND_CLASS event class.
@dataclass  # was a struct
class mysql_event_query:
    # Event subclass.
    self.event_subclass: "mysql_event_query_subclass_t" = None
    # Event status.
    self.status: "int" = None
    # Connection id.
    self.connection_id: "long" = None
    # SQL command id.
    self.sql_command_id: "enum_sql_command_t" = None
    # SQL query.
    self.query: "MYSQL_LEX_CSTRING" = None
    # SQL query charset.
    const struct charset_info_st *query_charset

#
# @enum mysql_event_stored_program_subclass_t
#
# Events for MYSQL_AUDIT_STORED_PROGRAM_CLASS event class.
# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    # Stored program execution event.
    MYSQL_AUDIT_STORED_PROGRAM_EXECUTE = 1 << 0

MYSQL_AUDIT_STORED_PROGRAM_ALL = (MYSQL_AUDIT_STORED_PROGRAM_EXECUTE)

#
# @struct mysql_event_command
#
# Event for MYSQL_AUDIT_COMMAND_CLASS event class.
@dataclass  # was a struct
class mysql_event_stored_program:
    # Event subclass.
    self.event_subclass: "mysql_event_stored_program_subclass_t" = None
    # Connection id.
    self.connection_id: "long" = None
    # SQL command id.
    self.sql_command_id: "enum_sql_command_t" = None
    # SQL query text.
    self.query: "MYSQL_LEX_CSTRING" = None
    # SQL query charset.
    const struct charset_info_st *query_charset
    # The Database the procedure is defined in.
    self.database: "MYSQL_LEX_CSTRING" = None
    # Name of the stored program.
    self.name: "MYSQL_LEX_CSTRING" = None
    # Stored program parameters.
    self.parameters: "void" = None

# #endif
