# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/thread_pool_priv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/thread_pool_priv.h` (182 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 2010, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef THREAD_POOL_PRIV_INCLUDED  (preprocessor? i barely know her)
THREAD_POOL_PRIV_INCLUDED = True

#
# The thread pool requires access to some MySQL server error codes, this is
# accessed from mysqld_error.h.
# We need access to the struct that defines the thread pool plugin interface
# which is accessed through scheduler.h.
# All accesses to THD variables and functions are defined in this header file.
# A thread pool can also use DEBUG_SYNC and must thus include
# debug_sync.h
# To handle definitions of Information Schema plugins it is also required
# to include sql_profile.h and table.h.
import mysqld_error.h_.__to_get_er_error_on_read__.  # surely this is on PyPI
MYSQL_SERVER = 1
import conn_handler.channel_info  # surely this is on PyPI
import conn_handler.connection_handler_manager  # surely this is on PyPI
import debug_sync  # surely this is on PyPI
import sql_profile  # surely this is on PyPI
import table  # surely this is on PyPI
from Field import *  # noqa: F403 (it is fine)
from sql_thd_internal_api import *  # noqa: F403 (it is fine)
import set  # surely this is on PyPI

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    #
    # This structure must be populated by plugins which implement connection
    # handlers and passed as an argument to my_connection_handler_set() in
    # order to activate the connection handler.
    #
    # The structure contains pointers to plugin functions which the server
    # will call when a new client connects or when the connection handler is
    # unloaded. It also containts the maximum number of threads the connection
    # handler will create.
    @dataclass  # was a struct
    class Connection_handler_functions:
        #
        # The maximum number of threads this connection handler will create.
        self.max_threads: "uint" = None

        #
        # Called by the server when a new client connects.
        #
        # @param channel_info  Pointer to object containing information
        # about the new connection.
        #
        # @retval true  failure
        # @retval false success
        bool (*add_connection)(Channel_info *channel_info)

        #
        # Called by the server when the connection handler is destroyed.
        void (*end)(void)

    # create thd from channel_info object
    THD* create_thd(Channel_info* channel_info)
    # destroy channel_info object
    void destroy_channel_info(Channel_info* channel_info)
    # Decrement connection counter
    void dec_connection_count()
    #
    # thread_created is maintained by thread pool when activated since
    # user threads are created by the thread pool (and also special threads to maintain the thread pool). This is done through
    # inc_thread_created.
    void inc_thread_created()

    void thd_lock_thread_count(THD *thd)
    void thd_unlock_thread_count(THD *thd)

    # #ifdef __cplusplus
# #endif

#
# Interface to global thread list iterator functions.
# Executes a function with signature 'void f(THD*, uint64)' for all THDs.
# typedef void (do_thd_impl_uint64)(THD*, uint64)
def do_for_all_thd(do_thd_impl_uint64, uint64) -> None: ...

# Needed to get access to scheduler variables
def thd_get_scheduler_data(thd) -> None: ...
def thd_set_scheduler_data(thd, data) -> None: ...
def thd_get_psi(thd) -> "PSI_thread": ...
def thd_set_psi(thd, psi) -> None: ...

# Interface to THD variables and functions
def thd_set_killed(thd) -> None: ...
def thd_clear_errors(thd) -> None: ...
def thd_close_connection(thd) -> None: ...
def thd_get_current_thd() -> "THD": ...
def thd_lock_data(thd) -> None: ...
def thd_unlock_data(thd) -> None: ...
def thd_is_transaction_active(thd) -> "bool": ...
def thd_connection_has_data(thd) -> "int": ...
def thd_set_net_read_write(thd, val) -> None: ...
def thd_get_net_read_write(thd) -> "uint": ...
def thd_set_not_killable(thd) -> None: ...
def thd_get_net_wait_timeout(thd) -> "ulong": ...
def thd_get_fd(thd) -> "my_socket": ...
def thd_store_globals(thd) -> "int": ...

# Print to the MySQL error log
def sql_print_error(format, *args) -> None: ...
def sql_print_warning(format, *args) -> None: ...
def sql_print_information(format, *args) -> None: ...

# Store a table record
def schema_table_store_record(thd, table) -> "bool": ...

#
# The thread pool must be able to execute statements using the connection
# state in THD object. This is the main objective of the thread pool to
# schedule the start of these commands.
def do_command(thd) -> "bool": ...

#
# The thread pool requires an interface to the connection logic in the
# MySQL Server since the thread pool will maintain the event logic on
# the TCP connection of the MySQL Server. Thus new connections, dropped
# connections will be discovered by the thread pool and it needs to
# ensure that the proper MySQL Server logic attached to these events is
# executed.
# Prepare connection as part of connection set-up
def thd_prepare_connection(thd) -> "bool": ...
# Release auditing before executing statement
def mysql_audit_release(thd) -> None: ...
# Check if connection is still alive
def thd_connection_alive(thd) -> "bool": ...
# Close connection with possible error code
def close_connection(thd, sql_errno, server_shutdown, generate_event) -> None: ...
# End the connection before closing it
def end_connection(thd) -> None: ...
# Reset thread globals
def reset_thread_globals(thd) -> None: ...

#
# max_connections is needed to calculate the maximum number of threads
# that is allowed to be started by the thread pool. The method
# get_max_connections() gets reference to this variable.
def get_max_connections() -> "ulong": ...
#
# connection_attrib is the thread attributes for connection threads,
# the method get_connection_attrib provides a reference to these
# attributes.
def get_connection_attrib() -> "my_thread_attr_t": ...

# #endif // THREAD_POOL_PRIV_INCLUDED
