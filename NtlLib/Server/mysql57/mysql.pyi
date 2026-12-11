# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql.h` (729 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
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
# This file defines the client API to MySQL and also the ABI of the
# dynamically linked libmysqlclient.
#
# The ABI should never be changed in a released product of MySQL,
# thus you need to take great care when changing the file. In case
# the file is changed so the ABI is broken, you must also update
# the SHARED_LIB_MAJOR_VERSION in cmake/mysql_version.cmake

# #ifndef _mysql_h  (preprocessor? i barely know her)
_mysql_h = True

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # #ifndef MY_GLOBAL_INCLUDED                /* If not standard header */
    # #ifndef MYSQL_ABI_CHECK
    import sys.types  # surely this is on PyPI
    # #endif
    my_bool = char
    # #if !defined(_WIN32)
    STDCALL = True
    # #else
    STDCALL = __stdcall
    # #endif

    # #ifndef my_socket_defined
    # #ifdef _WIN32
    import windows  # surely this is on PyPI
    # #ifdef WIN32_LEAN_AND_MEAN
    import winsock2  # surely this is on PyPI
    # #endif
    my_socket = SOCKET
    # #else
    my_socket = int
    # #endif /* _WIN32 */
    # #endif /* my_socket_defined */
    # #endif /* MY_GLOBAL_INCLUDED */

    from mysql_version import *  # noqa: F403 (it is fine)
    from mysql_com import *  # noqa: F403 (it is fine)
    from mysql_time import *  # noqa: F403 (it is fine)

    from my_list.h_.__for_LISTs_used_in__MYSQL__and__MYSQL_STMT___. import *  # noqa: F403 (it is fine)

    # Include declarations of plug-in API
    from mysql.client_plugin import *  # noqa: F403 (it is fine)

    mysql_port: "int" = None
    mysql_unix_port: "char" = None

    CLIENT_NET_READ_TIMEOUT = 365*24*3600 /* Timeout on read */
    CLIENT_NET_WRITE_TIMEOUT = 365*24*3600 /* Timeout on write */

    IS_PRI_KEY = lambda n: ((n) & PRI_KEY_FLAG)
    IS_NOT_NULL = lambda n: ((n) & NOT_NULL_FLAG)
    IS_BLOB = lambda n: ((n) & BLOB_FLAG)
    #
    # Returns true if the value is a number which does not need quotes for
    # the sql_lex.cc parser to parse correctly.
    IS_NUM = lambda t: (((t) <= MYSQL_TYPE_INT24 and (t) != MYSQL_TYPE_TIMESTAMP) or (t) == MYSQL_TYPE_YEAR or (t) == MYSQL_TYPE_NEWDECIMAL)
    IS_LONGDATA = lambda t: ((t) >= MYSQL_TYPE_TINY_BLOB and (t) <= MYSQL_TYPE_STRING)


    @dataclass  # was a struct
    class st_mysql_field:
        self.name: "char" = None
        /* Name of column */
        self.org_name: "char" = None
        /* Original column name, if an alias */
        self.table: "char" = None
        /* Table of column if column was a field */
        self.org_table: "char" = None
        /* Org table name, if table was an alias */
        self.db: "char" = None
        /* Database for table */
        self.catalog: "char" = None
        /* Catalog for table */
        char *def; /* Default value (set by mysql_list_fields) */
        unsigned long length; /* Width of column (create length) */
        self.max_length: "long" = None
        /* Max width for selected set */
        self.name_length: "int" = None
        self.org_name_length: "int" = None
        self.table_length: "int" = None
        self.org_table_length: "int" = None
        self.db_length: "int" = None
        self.catalog_length: "int" = None
        self.def_length: "int" = None
        self.flags: "int" = None
        /* Div flags */
        self.decimals: "int" = None
        /* Number of decimals in field */
        self.charsetnr: "int" = None
        /* Character set */
        enum enum_field_types type
        /* Type of field. See mysql_com.h for types */
        self.extension: "void" = None

    MYSQL_ROW = char
    /* return data as array of strings */
    MYSQL_FIELD_OFFSET = unsigned int
    /* offset to current field */

    # #ifndef MY_GLOBAL_INCLUDED
    # #if defined (_WIN32)
    my_ulonglong = unsigned __int64
    # #else
    my_ulonglong = unsigned long long
    # #endif
    # #endif

    from typelib import *  # noqa: F403 (it is fine)

    MYSQL_COUNT_ERROR = (~(my_ulonglong) 0)

    # backward compatibility define - to be removed eventually
    ER_WARN_DATA_TRUNCATED = WARN_DATA_TRUNCATED

    @dataclass  # was a struct
    class st_mysql_rows:
        struct st_mysql_rows *next
        /* list of rows */
        self.data: "MYSQL_ROW" = None
        self.length: "long" = None

    MYSQL_ROW_OFFSET = MYSQL_ROWS
    /* offset to current row */

    from my_alloc import *  # noqa: F403 (it is fine)

    EMBEDDED_QUERY_RESULT = struct embedded_query_result
    @dataclass  # was a struct
    class st_mysql_data:
        self.data: "MYSQL_ROWS" = None
        struct embedded_query_result *embedded_info
        self.alloc: "MEM_ROOT" = None
        self.rows: "my_ulonglong" = None
        self.fields: "int" = None
        # extra info for embedded library
        self.extension: "void" = None

    class mysql_option(IntEnum):
        MYSQL_OPT_CONNECT_TIMEOUT = auto()
        MYSQL_OPT_COMPRESS = auto()
        MYSQL_OPT_NAMED_PIPE = auto()
        MYSQL_INIT_COMMAND = auto()
        MYSQL_READ_DEFAULT_FILE = auto()
        MYSQL_READ_DEFAULT_GROUP = auto()
        MYSQL_SET_CHARSET_DIR = auto()
        MYSQL_SET_CHARSET_NAME = auto()
        MYSQL_OPT_LOCAL_INFILE = auto()
        MYSQL_OPT_PROTOCOL = auto()
        MYSQL_SHARED_MEMORY_BASE_NAME = auto()
        MYSQL_OPT_READ_TIMEOUT = auto()
        MYSQL_OPT_WRITE_TIMEOUT = auto()
        MYSQL_OPT_USE_RESULT = auto()
        MYSQL_OPT_USE_REMOTE_CONNECTION = auto()
        MYSQL_OPT_USE_EMBEDDED_CONNECTION = auto()
        MYSQL_OPT_GUESS_CONNECTION = auto()
        MYSQL_SET_CLIENT_IP = auto()
        MYSQL_SECURE_AUTH = auto()
        MYSQL_REPORT_DATA_TRUNCATION = auto()
        MYSQL_OPT_RECONNECT = auto()
        MYSQL_OPT_SSL_VERIFY_SERVER_CERT = auto()
        MYSQL_PLUGIN_DIR = auto()
        MYSQL_DEFAULT_AUTH = auto()
        MYSQL_OPT_BIND = auto()
        MYSQL_OPT_SSL_KEY = auto()
        MYSQL_OPT_SSL_CERT = auto()
        MYSQL_OPT_SSL_CA = auto()
        MYSQL_OPT_SSL_CAPATH = auto()
        MYSQL_OPT_SSL_CIPHER = auto()
        MYSQL_OPT_SSL_CRL = auto()
        MYSQL_OPT_SSL_CRLPATH = auto()
        MYSQL_OPT_CONNECT_ATTR_RESET = auto()
        MYSQL_OPT_CONNECT_ATTR_ADD = auto()
        MYSQL_OPT_CONNECT_ATTR_DELETE = auto()
        MYSQL_SERVER_PUBLIC_KEY = auto()
        MYSQL_ENABLE_CLEARTEXT_PLUGIN = auto()
        MYSQL_OPT_CAN_HANDLE_EXPIRED_PASSWORDS = auto()
        MYSQL_OPT_SSL_ENFORCE = auto()
        MYSQL_OPT_MAX_ALLOWED_PACKET = auto()
        MYSQL_OPT_NET_BUFFER_LENGTH = auto()
        MYSQL_OPT_TLS_VERSION = auto()
        MYSQL_OPT_SSL_MODE = auto()

    #
    # @todo remove the "extension", move st_mysql_options completely
    # out of mysql.h
    st_mysql_options_extention = object  # forward declaration (python: "what is a forward declaration")

    @dataclass  # was a struct
    class st_mysql_options:
        unsigned int connect_timeout, read_timeout, write_timeout
        unsigned int port, protocol
        self.client_flag: "long" = None
        char *host,*user,*password,*unix_socket,*db
        struct st_dynamic_array *init_commands
        char *my_cnf_file,*my_cnf_group, *charset_dir, *charset_name
        self.ssl_key: "char" = None
        /* PEM key file */
        self.ssl_cert: "char" = None
        /* PEM cert file */
        self.ssl_ca: "char" = None
        /* PEM CA file */
        self.ssl_capath: "char" = None
        /* PEM directory of CA-s? */
        self.ssl_cipher: "char" = None
        /* cipher to use */
        self.shared_memory_base_name: "char" = None
        self.max_allowed_packet: "long" = None
        self.use_ssl: "my_bool" = None
        /* Deprecated not Former use_ssl */
        my_bool compress,named_pipe
        self.unused1: "my_bool" = None
        self.unused2: "my_bool" = None
        self.unused3: "my_bool" = None
        self.unused4: "my_bool" = None
        enum mysql_option methods_to_use
        # union  (no idea what this block is)
        if True:
            #
            # The ip/hostname to use when authenticating
            # client against embedded server built with
            # grant tables - only used in embedded server
            client_ip: "char" = None

            #
            # The local address to bind when connecting to
            # remote server - not used in embedded server
            bind_address: "char" = None
        self.unused5: "my_bool" = None
        # 0 - never report, 1 - always report (default)
        self.report_data_truncation: "my_bool" = None

        # function pointers for local infile support
        int (*local_infile_init)(void **, const char *, void *)
        int (*local_infile_read)(void *, char *, unsigned int)
        void (*local_infile_end)(void *)
        int (*local_infile_error)(void *, char *, unsigned int)
        self.local_infile_userdata: "void" = None
        struct st_mysql_options_extention *extension

    class mysql_status(IntEnum):
        MYSQL_STATUS_READY = auto()
        MYSQL_STATUS_GET_RESULT = auto()
        MYSQL_STATUS_USE_RESULT = auto()
        MYSQL_STATUS_STATEMENT_GET_RESULT = auto()

    class mysql_protocol_type(IntEnum):
        MYSQL_PROTOCOL_DEFAULT = auto()
        MYSQL_PROTOCOL_TCP = auto()
        MYSQL_PROTOCOL_SOCKET = auto()
        MYSQL_PROTOCOL_PIPE = auto()
        MYSQL_PROTOCOL_MEMORY = auto()

    class mysql_ssl_mode(IntEnum):
        SSL_MODE_DISABLED = 1
        SSL_MODE_PREFERRED = auto()
        SSL_MODE_REQUIRED = auto()
        SSL_MODE_VERIFY_CA = auto()
        SSL_MODE_VERIFY_IDENTITY = auto()

    @dataclass  # was a struct
    class character_set:
        self.number: "int" = None
        /* character set number */
        self.state: "int" = None
        /* character set state */
        self.csname: "char" = None
        /* collation name */
        self.name: "char" = None
        /* character set name */
        self.comment: "char" = None
        /* comment */
        self.dir: "char" = None
        /* character set directory */
        self.mbminlen: "int" = None
        /* min. length for multibyte strings */
        self.mbmaxlen: "int" = None
        /* max. length for multibyte strings */

    st_mysql_methods = object  # forward declaration (python: "what is a forward declaration")
    st_mysql_stmt = object  # forward declaration (python: "what is a forward declaration")

    @dataclass  # was a struct
    class st_mysql:
        self.net: "NET" = None
        /* Communication parameters */
        self.connector_fd: "char" = None
        /* ConnectorFd for SSL */
        char *host,*user,*passwd,*unix_socket,*server_version,*host_info
        char *info, *db
        struct charset_info_st *charset
        self.fields: "MYSQL_FIELD" = None
        self.field_alloc: "MEM_ROOT" = None
        self.affected_rows: "my_ulonglong" = None
        self.insert_id: "my_ulonglong" = None
        /* id if insert on table with NEXTNR */
        self.extra_info: "my_ulonglong" = None
        /* Not used */
        self.thread_id: "long" = None
        /* Id for connection in server */
        self.packet_length: "long" = None
        self.port: "int" = None
        unsigned long client_flag,server_capabilities
        self.protocol_version: "int" = None
        self.field_count: "int" = None
        self.server_status: "int" = None
        self.server_language: "int" = None
        self.warning_count: "int" = None
        struct st_mysql_options options
        enum mysql_status status
        self.free_me: "my_bool" = None
        /* If free in mysql_close */
        self.reconnect: "my_bool" = None
        /* set to 1 if automatic reconnect */

        # session-wide random string
        self.scramble = [None] * SCRAMBLE_LENGTH+1  # was char[SCRAMBLE_LENGTH+1]
        self.unused1: "my_bool" = None
        void *unused2, *unused3, *unused4, *unused5

        self.stmts: "LIST" = None
        /* list of all statements */
        const struct st_mysql_methods *methods
        self.thd: "void" = None
        #
        # Points to boolean flag in MYSQL_RES  or MYSQL_STMT. We set this flag
        # from mysql_stmt_close if close had to cancel result set of this object.
        self.unbuffered_fetch_owner: "my_bool" = None
        # needed for embedded server - no net buffer to store the 'info'
        self.info_buffer: "char" = None
        self.extension: "void" = None


    @dataclass  # was a struct
    class st_mysql_res:
        self.row_count: "my_ulonglong" = None
        self.fields: "MYSQL_FIELD" = None
        self.data: "MYSQL_DATA" = None
        self.data_cursor: "MYSQL_ROWS" = None
        self.lengths: "long" = None
        /* column lengths of current row */
        self.handle: "MYSQL" = None
        /* for unbuffered reads */
        const struct st_mysql_methods *methods
        self.row: "MYSQL_ROW" = None
        /* If unbuffered read */
        self.current_row: "MYSQL_ROW" = None
        /* buffer to current row */
        self.field_alloc: "MEM_ROOT" = None
        unsigned int field_count, current_field
        self.eof: "my_bool" = None
        /* Used by mysql_fetch_row */
        # mysql_stmt_close() had to cancel this result
        self.unbuffered_fetch_cancelled: "my_bool" = None
        self.extension: "void" = None


    # #if !defined(MYSQL_SERVER) && !defined(MYSQL_CLIENT)
    MYSQL_CLIENT = True
    # #endif

    #
    # Set up and bring down the server; to ensure that applications will
    # work when linked against either the standard client library or the
    # embedded server library, these functions should be called.
    int STDCALL mysql_server_init(int argc, char **argv, char **groups)
    void STDCALL mysql_server_end(void)

    #
    # mysql_server_init/end need to be called when using libmysqld or
    # libmysqlclient (exactly, mysql_server_init() is called by mysql_init() so you don't need to call it explicitely; but you need to call mysql_server_end() to free memory). The names are a bit misleading
    # (mysql_SERVER* to be used when using libmysqlCLIENT). So we add more general
    # names which suit well whether you're using libmysqld or libmysqlclient. We
    # intend to promote these aliases over the mysql_server* ones.
    mysql_library_init = mysql_server_init
    mysql_library_end = mysql_server_end


    #
    # Set up and bring down a thread; these function should be called
    # for each thread in an application which opens at least one MySQL
    # connection.  All uses of the connection(s) should be between these
    # function calls.
    my_bool STDCALL mysql_thread_init(void)
    void STDCALL mysql_thread_end(void)

    #
    # Functions to get information from the MYSQL and MYSQL_RES structures
    # Should definitely be used if one uses shared libraries.

    my_ulonglong STDCALL mysql_num_rows(MYSQL_RES *res)
    unsigned int STDCALL mysql_num_fields(MYSQL_RES *res)
    my_bool STDCALL mysql_eof(MYSQL_RES *res)
    MYSQL_FIELD *STDCALL mysql_fetch_field_direct(MYSQL_RES *res, unsigned int fieldnr)
    MYSQL_FIELD * STDCALL mysql_fetch_fields(MYSQL_RES *res)
    MYSQL_ROW_OFFSET STDCALL mysql_row_tell(MYSQL_RES *res)
    MYSQL_FIELD_OFFSET STDCALL mysql_field_tell(MYSQL_RES *res)

    unsigned int STDCALL mysql_field_count(MYSQL *mysql)
    my_ulonglong STDCALL mysql_affected_rows(MYSQL *mysql)
    my_ulonglong STDCALL mysql_insert_id(MYSQL *mysql)
    unsigned int STDCALL mysql_errno(MYSQL *mysql)
    const char * STDCALL mysql_error(MYSQL *mysql)
    const char *STDCALL mysql_sqlstate(MYSQL *mysql)
    unsigned int STDCALL mysql_warning_count(MYSQL *mysql)
    const char * STDCALL mysql_info(MYSQL *mysql)
    unsigned long STDCALL mysql_thread_id(MYSQL *mysql)
    const char * STDCALL mysql_character_set_name(MYSQL *mysql)
    int STDCALL mysql_set_character_set(MYSQL *mysql, const char *csname)

    MYSQL * STDCALL mysql_init(MYSQL *mysql)
    my_bool STDCALL mysql_ssl_set(MYSQL *mysql, const char *key, const char *cert, const char *ca, const char *capath, const char *cipher)
    const char * STDCALL mysql_get_ssl_cipher(MYSQL *mysql)
    my_bool STDCALL mysql_change_user(MYSQL *mysql, const char *user, const char *passwd, const char *db)
    MYSQL * STDCALL mysql_real_connect(MYSQL *mysql, const char *host, const char *user, const char *passwd, const char *db, unsigned int port, const char *unix_socket, unsigned long clientflag)
    int STDCALL mysql_select_db(MYSQL *mysql, const char *db)
    int STDCALL mysql_query(MYSQL *mysql, const char *q)
    int STDCALL mysql_send_query(MYSQL *mysql, const char *q, unsigned long length)
    int STDCALL mysql_real_query(MYSQL *mysql, const char *q, unsigned long length)
    MYSQL_RES * STDCALL mysql_store_result(MYSQL *mysql)
    MYSQL_RES * STDCALL mysql_use_result(MYSQL *mysql)

    void STDCALL mysql_get_character_set_info(MYSQL *mysql, MY_CHARSET_INFO *charset)

    int STDCALL mysql_session_track_get_first(MYSQL *mysql, enum enum_session_state_type type, const char **data, size_t *length)
    int STDCALL mysql_session_track_get_next(MYSQL *mysql, enum enum_session_state_type type, const char **data, size_t *length)
    # local infile support

    LOCAL_INFILE_ERROR_LEN = 512

    void
    mysql_set_local_infile_handler(MYSQL *mysql, int (*local_infile_init)(void **, const char *, void *), int (*local_infile_read)(void *, char *, unsigned int), void (*local_infile_end)(void *), int (*local_infile_error)(void *, char*, unsigned int), void *)

    void
    mysql_set_local_infile_default(MYSQL *mysql)

    int STDCALL mysql_shutdown(MYSQL *mysql, enum mysql_enum_shutdown_level shutdown_level)
    int STDCALL mysql_dump_debug_info(MYSQL *mysql)
    int STDCALL mysql_refresh(MYSQL *mysql, unsigned int refresh_options)
    int STDCALL mysql_kill(MYSQL *mysql,unsigned long pid)
    int STDCALL mysql_set_server_option(MYSQL *mysql, enum enum_mysql_set_option option)
    int STDCALL mysql_ping(MYSQL *mysql)
    const char * STDCALL mysql_stat(MYSQL *mysql)
    const char * STDCALL mysql_get_server_info(MYSQL *mysql)
    const char * STDCALL mysql_get_client_info(void)
    unsigned long STDCALL mysql_get_client_version(void)
    const char * STDCALL mysql_get_host_info(MYSQL *mysql)
    unsigned long STDCALL mysql_get_server_version(MYSQL *mysql)
    unsigned int STDCALL mysql_get_proto_info(MYSQL *mysql)
    MYSQL_RES * STDCALL mysql_list_dbs(MYSQL *mysql,const char *wild)
    MYSQL_RES * STDCALL mysql_list_tables(MYSQL *mysql,const char *wild)
    MYSQL_RES * STDCALL mysql_list_processes(MYSQL *mysql)
    int STDCALL mysql_options(MYSQL *mysql,enum mysql_option option, const void *arg)
    int STDCALL mysql_options4(MYSQL *mysql,enum mysql_option option, const void *arg1, const void *arg2)
    int STDCALL mysql_get_option(MYSQL *mysql, enum mysql_option option, const void *arg)
    void STDCALL mysql_free_result(MYSQL_RES *result)
    void STDCALL mysql_data_seek(MYSQL_RES *result, my_ulonglong offset)
    MYSQL_ROW_OFFSET STDCALL mysql_row_seek(MYSQL_RES *result, MYSQL_ROW_OFFSET offset)
    MYSQL_FIELD_OFFSET STDCALL mysql_field_seek(MYSQL_RES *result, MYSQL_FIELD_OFFSET offset)
    MYSQL_ROW STDCALL mysql_fetch_row(MYSQL_RES *result)
    unsigned long * STDCALL mysql_fetch_lengths(MYSQL_RES *result)
    MYSQL_FIELD * STDCALL mysql_fetch_field(MYSQL_RES *result)
    MYSQL_RES * STDCALL mysql_list_fields(MYSQL *mysql, const char *table, const char *wild)
    unsigned long STDCALL mysql_escape_string(char *to,const char *from, unsigned long from_length)
    unsigned long STDCALL mysql_hex_string(char *to,const char *from, unsigned long from_length)
    unsigned long STDCALL mysql_real_escape_string(MYSQL *mysql, char *to,const char *from, unsigned long length)
    unsigned long STDCALL mysql_real_escape_string_quote(MYSQL *mysql, char *to, const char *from, unsigned long length, char quote)
    void STDCALL mysql_debug(const char *debug)
    void STDCALL myodbc_remove_escape(MYSQL *mysql,char *name)
    unsigned int STDCALL mysql_thread_safe(void)
    my_bool STDCALL mysql_embedded(void)
    my_bool STDCALL mysql_read_query_result(MYSQL *mysql)
    int STDCALL mysql_reset_connection(MYSQL *mysql)

    #
    # The following definitions are added for the enhanced
    # client-server protocol

    # statement state
    class enum_mysql_stmt_state(IntEnum):
        MYSQL_STMT_INIT_DONE = 1
        MYSQL_STMT_PREPARE_DONE = auto()
        MYSQL_STMT_EXECUTE_DONE = auto()
        MYSQL_STMT_FETCH_DONE = auto()


    #
    # This structure is used to define bind information, and
    # internally by the client library.
    # Public members with their descriptions are listed below
    # (conventionally `On input' refers to the binds given to mysql_stmt_bind_param, `On output' refers to the binds given to mysql_stmt_bind_result):
    #
    # buffer_type    - One of the MYSQL_* types, used to describe
    # the host language type of buffer.
    # On output: if column type is different from
    # buffer_type, column value is automatically converted
    # to buffer_type before it is stored in the buffer.
    # buffer         - On input: points to the buffer with input data.
    # On output: points to the buffer capable to store
    # output data.
    # The type of memory pointed by buffer must correspond
    # to buffer_type. See the correspondence table in
    # the comment to mysql_stmt_bind_param.
    #
    # The two above members are mandatory for any kind of bind.
    #
    # buffer_length  - the length of the buffer. You don't have to set
    # it for any fixed length buffer: float, double,
    # int, etc. It must be set however for variable-length
    # types, such as BLOBs or STRINGs.
    #
    # length         - On input: in case when lengths of input values
    # are different for each execute, you can set this to
    # point at a variable containining value length. This
    # way the value length can be different in each execute.
    # If length is not NULL, buffer_length is not used.
    # Note, length can even point at buffer_length if
    # you keep bind structures around while fetching:
    # this way you can change buffer_length before
    # each execution, everything will work ok.
    # On output: if length is set, mysql_stmt_fetch will
    # write column length into it.
    #
    # is_null        - On input: points to a boolean variable that should
    # be set to TRUE for NULL values.
    # This member is useful only if your data may be
    # NULL in some but not all cases.
    # If your data is never NULL, is_null should be set to 0.
    # If your data is always NULL, set buffer_type
    # to MYSQL_TYPE_NULL, and is_null will not be used.
    #
    # is_unsigned    - On input: used to signify that values provided for one
    # of numeric types are unsigned.
    # On output describes signedness of the output buffer.
    # If, taking into account is_unsigned flag, column data
    # is out of range of the output buffer, data for this column
    # is regarded truncated. Note that this has no correspondence
    # to the sign of result set column, if you need to find it out
    # use mysql_stmt_result_metadata.
    # error          - where to write a truncation error if it is present.
    # possible error value is:
    # 0  no truncation
    # 1  value is out of range or buffer is too small
    #
    # Please note that MYSQL_BIND also has internals members.

    @dataclass  # was a struct
    class st_mysql_bind:
        self.length: "long" = None
        /* output length pointer */
        self.is_null: "my_bool" = None
        /* Pointer to null indicator */
        self.buffer: "void" = None
        /* buffer to get/put data */
        # set this if you want to track data truncations happened during fetch
        self.error: "my_bool" = None
        self.row_ptr: "char" = None
        /* for the current data position */
        void (*store_param_func)(NET *net, struct st_mysql_bind *param)
        void (*fetch_result)(struct st_mysql_bind *, MYSQL_FIELD *, unsigned char **row)
        void (*skip_result)(struct st_mysql_bind *, MYSQL_FIELD *, unsigned char **row)
        # output buffer length, must be set when fetching str/binary
        self.buffer_length: "long" = None
        self.offset: "long" = None
        /* offset position for char/binary fetch */
        self.length_value: "long" = None
        /* Used if length is 0 */
        self.param_number: "int" = None
        /* For null count and error messages */
        self.pack_length: "int" = None
        /* Internal length for packed data */
        enum enum_field_types buffer_type
        /* buffer type */
        self.error_value: "my_bool" = None
        /* used if error is 0 */
        self.is_unsigned: "my_bool" = None
        /* set if integer type is unsigned */
        self.long_data_used: "my_bool" = None
        /* If used with mysql_send_long_data */
        self.is_null_value: "my_bool" = None
        /* Used if is_null is 0 */
        self.extension: "void" = None


    st_mysql_stmt_extension = object  # forward declaration (python: "what is a forward declaration")

    # statement handler
    @dataclass  # was a struct
    class st_mysql_stmt:
        self.mem_root: "MEM_ROOT" = None
        /* root allocations */
        self.list: "LIST" = None
        /* list to keep track of all stmts */
        self.mysql: "MYSQL" = None
        /* connection handle */
        self.params: "MYSQL_BIND" = None
        /* input parameters */
        self.bind: "MYSQL_BIND" = None
        /* output parameters */
        self.fields: "MYSQL_FIELD" = None
        /* result set metadata */
        self.result: "MYSQL_DATA" = None
        /* cached result set */
        self.data_cursor: "MYSQL_ROWS" = None
        /* current row in cached result */
        #
        # mysql_stmt_fetch() calls this function to fetch one row (it's different for buffered, unbuffered and cursor fetch).
        int (*read_row_func)(struct st_mysql_stmt *stmt, unsigned char **row)
        # copy of mysql->affected_rows after statement execution
        self.affected_rows: "my_ulonglong" = None
        self.insert_id: "my_ulonglong" = None
        /* copy of mysql.insert_id */
        self.stmt_id: "long" = None
        /* Id for prepared statement */
        self.flags: "long" = None
        /* i.e. type of cursor to open */
        self.prefetch_rows: "long" = None
        /* number of rows per one COM_FETCH */
        #
        # Copied from mysql->server_status after execute/fetch to know
        # server-side cursor status for this statement.
        self.server_status: "int" = None
        self.last_errno: "int" = None
        /* error code */
        self.param_count: "int" = None
        /* input parameter count */
        self.field_count: "int" = None
        /* number of columns in result set */
        enum enum_mysql_stmt_state state
        /* statement state */
        self.last_error = [None] * MYSQL_ERRMSG_SIZE  # was char[MYSQL_ERRMSG_SIZE]
        /* error message */
        self.sqlstate = [None] * SQLSTATE_LENGTH+1  # was char[SQLSTATE_LENGTH+1]
        # Types of input parameters should be sent to server
        self.send_types_to_server: "my_bool" = None
        self.bind_param_done: "my_bool" = None
        /* input buffers were supplied */
        self.bind_result_done: "char" = None
        /* output buffers were supplied */
        # mysql_stmt_close() had to cancel this result
        self.unbuffered_fetch_cancelled: "my_bool" = None
        #
        # Is set to true if we need to calculate field->max_length for
        # metadata fields when doing mysql_stmt_store_result.
        self.update_max_length: "my_bool" = None
        struct st_mysql_stmt_extension *extension

    class enum_stmt_attr_type(IntEnum):
        #
        # When doing mysql_stmt_store_result calculate max_length attribute
        # of statement metadata. This is to be consistent with the old API,
        # where this was done automatically.
        # In the new API we do that only by request because it slows down
        # mysql_stmt_store_result sufficiently.
        STMT_ATTR_UPDATE_MAX_LENGTH = auto()
        #
        # unsigned long with combination of cursor flags (read only, for update, etc)
        STMT_ATTR_CURSOR_TYPE = auto()
        #
        # Amount of rows to retrieve from server per one fetch if using cursors.
        # Accepts unsigned long attribute in the range 1 - ulong_max
        STMT_ATTR_PREFETCH_ROWS = auto()


    MYSQL_STMT * STDCALL mysql_stmt_init(MYSQL *mysql)
    int STDCALL mysql_stmt_prepare(MYSQL_STMT *stmt, const char *query, unsigned long length)
    int STDCALL mysql_stmt_execute(MYSQL_STMT *stmt)
    int STDCALL mysql_stmt_fetch(MYSQL_STMT *stmt)
    int STDCALL mysql_stmt_fetch_column(MYSQL_STMT *stmt, MYSQL_BIND *bind_arg, unsigned int column, unsigned long offset)
    int STDCALL mysql_stmt_store_result(MYSQL_STMT *stmt)
    unsigned long STDCALL mysql_stmt_param_count(MYSQL_STMT * stmt)
    my_bool STDCALL mysql_stmt_attr_set(MYSQL_STMT *stmt, enum enum_stmt_attr_type attr_type, const void *attr)
    my_bool STDCALL mysql_stmt_attr_get(MYSQL_STMT *stmt, enum enum_stmt_attr_type attr_type, void *attr)
    my_bool STDCALL mysql_stmt_bind_param(MYSQL_STMT * stmt, MYSQL_BIND * bnd)
    my_bool STDCALL mysql_stmt_bind_result(MYSQL_STMT * stmt, MYSQL_BIND * bnd)
    my_bool STDCALL mysql_stmt_close(MYSQL_STMT * stmt)
    my_bool STDCALL mysql_stmt_reset(MYSQL_STMT * stmt)
    my_bool STDCALL mysql_stmt_free_result(MYSQL_STMT *stmt)
    my_bool STDCALL mysql_stmt_send_long_data(MYSQL_STMT *stmt, unsigned int param_number, const char *data, unsigned long length)
    MYSQL_RES *STDCALL mysql_stmt_result_metadata(MYSQL_STMT *stmt)
    MYSQL_RES *STDCALL mysql_stmt_param_metadata(MYSQL_STMT *stmt)
    unsigned int STDCALL mysql_stmt_errno(MYSQL_STMT * stmt)
    const char *STDCALL mysql_stmt_error(MYSQL_STMT * stmt)
    const char *STDCALL mysql_stmt_sqlstate(MYSQL_STMT * stmt)
    MYSQL_ROW_OFFSET STDCALL mysql_stmt_row_seek(MYSQL_STMT *stmt, MYSQL_ROW_OFFSET offset)
    MYSQL_ROW_OFFSET STDCALL mysql_stmt_row_tell(MYSQL_STMT *stmt)
    void STDCALL mysql_stmt_data_seek(MYSQL_STMT *stmt, my_ulonglong offset)
    my_ulonglong STDCALL mysql_stmt_num_rows(MYSQL_STMT *stmt)
    my_ulonglong STDCALL mysql_stmt_affected_rows(MYSQL_STMT *stmt)
    my_ulonglong STDCALL mysql_stmt_insert_id(MYSQL_STMT *stmt)
    unsigned int STDCALL mysql_stmt_field_count(MYSQL_STMT *stmt)

    my_bool STDCALL mysql_commit(MYSQL * mysql)
    my_bool STDCALL mysql_rollback(MYSQL * mysql)
    my_bool STDCALL mysql_autocommit(MYSQL * mysql, my_bool auto_mode)
    my_bool STDCALL mysql_more_results(MYSQL *mysql)
    int STDCALL mysql_next_result(MYSQL *mysql)
    int STDCALL mysql_stmt_next_result(MYSQL_STMT *stmt)
    void STDCALL mysql_close(MYSQL *sock)


    # status return codes
    MYSQL_NO_DATA = 100
    MYSQL_DATA_TRUNCATED = 101

    mysql_reload = lambda mysql: mysql_refresh((mysql),REFRESH_GRANT)

    HAVE_MYSQL_REAL_CONNECT = True

    # #ifdef	__cplusplus
# #endif

# #endif /* _mysql_h */
