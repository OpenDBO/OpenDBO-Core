# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/sql_common.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/sql_common.h` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef SQL_COMMON_INCLUDED  (preprocessor? i barely know her)
SQL_COMMON_INCLUDED = True

# Copyright (c) 2003, 2016, Oracle and/or its affiliates. All rights reserved.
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

SQL_COMMON_INCLUDED = True

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    import mysql  # surely this is on PyPI
    import hash  # surely this is on PyPI

    unknown_sqlstate: "char" = None
    cant_connect_sqlstate: "char" = None
    not_error_sqlstate: "char" = None


    #
    # Free all memory allocated in MYSQL handle except the
    # current options.
    void mysql_close_free(MYSQL *mysql)

    #
    # Clear connection options stored in MYSQL handle and
    # free memory used by them.
    void mysql_close_free_options(MYSQL *mysql)


    #
    # The structure is used to hold the state change information
    # received from the server. LIST functions are used for manipulation
    # of the members of the structure.
    @dataclass  # was a struct
    class st_session_track_info_node:
        # head_node->data is a LEX_STRING which contains the variable name.
        self.head_node: "LIST" = None
        self.current_node: "LIST" = None

    #
    # Store the change info received from the server in an array of linked lists
    # with STATE_INFO_NODE elements (one per state type).
    @dataclass  # was a struct
    class st_session_track_info:
        # Array of STATE_NODE_INFO elements (one per state type).
        struct st_session_track_info_node info_list[SESSION_TRACK_END + 1]

    #
    # Access to MYSQL::extension member.
    #
    # Note: functions mysql_extension_{init,free}() are defined
    # in client.c.

    st_mysql_trace_info = object  # forward declaration (python: "what is a forward declaration")

    @dataclass  # was a struct
    class st_mysql_extension:
        struct st_mysql_trace_info *trace_data
        struct st_session_track_info state_change

    # "Constructor/destructor" for MYSQL extension structure.
    struct st_mysql_extension* mysql_extension_init(struct st_mysql*)
    void mysql_extension_free(struct st_mysql_extension*)

    #
    # Note: Allocated extension structure is freed in mysql_close_free()
    # called by mysql_close().
    MYSQL_EXTENSION_PTR = lambda H: None
    ( \ (struct st_mysql_extension*) \ ( (H).extension ? \ (H).extension : ((H).extension= mysql_extension_init(H)) \ ) \ )


    @dataclass  # was a struct
    class st_mysql_options_extention:
        self.plugin_dir: "char" = None
        self.default_auth: "char" = None
        self.ssl_crl: "char" = None
        /* PEM CRL file */
        self.ssl_crlpath: "char" = None
        /* PEM directory of CRL-s? */
        self.connection_attributes: "HASH" = None
        self.server_public_key_path: "char" = None
        self.connection_attributes_length: "size_t" = None
        self.enable_cleartext_plugin: "my_bool" = None
        self.unused0: "my_bool" = None
        /* Former ssl_enforce */
        self.tls_version: "char" = None
        /* TLS version option */
        self.ssl_ctx_flags: "long" = None
        /* SSL ctx options flag */
        self.ssl_mode: "int" = None

    @dataclass  # was a struct
    class st_mysql_methods:
        my_bool (*read_query_result)(MYSQL *mysql)
        my_bool (*advanced_command)(MYSQL *mysql, enum enum_server_command command, const unsigned char *header, size_t header_length, const unsigned char *arg, size_t arg_length, my_bool skip_check, MYSQL_STMT *stmt)
        MYSQL_DATA *(*read_rows)(MYSQL *mysql,MYSQL_FIELD *mysql_fields, unsigned int fields)
        MYSQL_RES * (*use_result)(MYSQL *mysql)
        void (*fetch_lengths)(unsigned long *to, MYSQL_ROW column, unsigned int field_count)
        void (*flush_use_result)(MYSQL *mysql, my_bool flush_all_results)
        int (*read_change_user_result)(MYSQL *mysql)
        # #if !defined(MYSQL_SERVER) || defined(EMBEDDED_LIBRARY)
        MYSQL_FIELD * (*list_fields)(MYSQL *mysql)
        my_bool (*read_prepare_result)(MYSQL *mysql, MYSQL_STMT *stmt)
        int (*stmt_execute)(MYSQL_STMT *stmt)
        int (*read_binary_rows)(MYSQL_STMT *stmt)
        int (*unbuffered_fetch)(MYSQL *mysql, char **row)
        void (*free_embedded_thd)(MYSQL *mysql)
        const char *(*read_statistics)(MYSQL *mysql)
        my_bool (*next_result)(MYSQL *mysql)
        int (*read_rows_from_cursor)(MYSQL_STMT *stmt)
        void (*free_rows)(MYSQL_DATA *cur)
        # #endif

    simple_command = lambda mysql, command, arg, length, skip_check: None
    ((mysql).methods \ ? (*(mysql).methods.advanced_command)(mysql, command, 0, \ 0, arg, length, skip_check, None) \ : (set_mysql_error(mysql, CR_COMMANDS_OUT_OF_SYNC, unknown_sqlstate), 1))
    stmt_command = lambda mysql, command, arg, length, stmt: None
    ((mysql).methods \ ? (*(mysql).methods.advanced_command)(mysql, command, 0, \ 0, arg, length, 1, stmt) \ : (set_mysql_error(mysql, CR_COMMANDS_OUT_OF_SYNC, unknown_sqlstate), 1))

    default_client_charset_info: "CHARSET_INFO" = None
    MYSQL_FIELD *unpack_fields(MYSQL *mysql, MYSQL_ROWS *data,MEM_ROOT *alloc, uint fields, my_bool default_value, uint server_capabilities)
    MYSQL_FIELD * cli_read_metadata_ex(MYSQL *mysql, MEM_ROOT *alloc, unsigned long field_count, unsigned int fields)
    MYSQL_FIELD * cli_read_metadata(MYSQL *mysql, unsigned long field_count, unsigned int fields)
    void free_rows(MYSQL_DATA *cur)
    void free_old_query(MYSQL *mysql)
    void end_server(MYSQL *mysql)
    my_bool mysql_reconnect(MYSQL *mysql)
    void mysql_read_default_options(struct st_mysql_options *options, const char *filename,const char *group)
    my_bool
    cli_advanced_command(MYSQL *mysql, enum enum_server_command command, const unsigned char *header, size_t header_length, const unsigned char *arg, size_t arg_length, my_bool skip_check, MYSQL_STMT *stmt)
    unsigned long cli_safe_read(MYSQL *mysql, my_bool *is_data_packet)
    unsigned long cli_safe_read_with_ok(MYSQL *mysql, my_bool parse_ok, my_bool *is_data_packet)
    void net_clear_error(NET *net)
    void set_stmt_errmsg(MYSQL_STMT *stmt, NET *net)
    void set_stmt_error(MYSQL_STMT *stmt, int errcode, const char *sqlstate, const char *err)
    void set_mysql_error(MYSQL *mysql, int errcode, const char *sqlstate)
    void set_mysql_extended_error(MYSQL *mysql, int errcode, const char *sqlstate, const char *format, ...)

    # client side of the pluggable authentication
    st_plugin_vio_info = object  # forward declaration (python: "what is a forward declaration")
    void mpvio_info(Vio *vio, struct st_plugin_vio_info *info)
    int run_plugin_auth(MYSQL *mysql, char *data, uint data_len, const char *data_plugin, const char *db)
    int mysql_client_plugin_init()
    void mysql_client_plugin_deinit()

    st_mysql_client_plugin = object  # forward declaration (python: "what is a forward declaration")
    extern struct st_mysql_client_plugin *mysql_client_builtins[]
    uchar * send_client_connect_attrs(MYSQL *mysql, uchar *buf)
    libmysql_cleartext_plugin_enabled: "my_bool" = None
    void read_ok_ex(MYSQL *mysql, unsigned long len)

    # #ifdef	__cplusplus
# #endif

protocol_41 = lambda A: ((A).server_capabilities & CLIENT_PROTOCOL_41)

# #endif /* SQL_COMMON_INCLUDED */
