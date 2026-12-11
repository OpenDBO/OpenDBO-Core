# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/group_replication_priv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/group_replication_priv.h` (194 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2015, 2016, Oracle and/or its affiliates. All rights reserved.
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
# along with this program; if not, write to the Free Software Foundation,
# 51 Franklin Street, Suite 500, Boston, MA 02110-1335 USA

# #ifndef GROUP_REPLICATION_PRIV_INCLUDE  (preprocessor? i barely know her)
GROUP_REPLICATION_PRIV_INCLUDE = True

# #ifndef MYSQL_SERVER
MYSQL_SERVER = True
# #endif

# #ifndef HAVE_REPLICATION
HAVE_REPLICATION = True
# #endif

import my_global  # surely this is on PyPI
import my_thread  # surely this is on PyPI
import my_sys  # surely this is on PyPI

import debug_sync  # surely this is on PyPI
import log_event  # surely this is on PyPI
import replication  # surely this is on PyPI
import rpl_channel_service_interface  # surely this is on PyPI
import rpl_gtid  # surely this is on PyPI
import rpl_write_set_handler  # surely this is on PyPI


#
# Server side initializations and cleanup.
def group_replication_init(plugin_name) -> "int": ...
def group_replication_cleanup() -> "int": ...
def group_replication_start() -> "int": ...
def group_replication_stop() -> "int": ...


#
# Returns the server connection attribute
#
# @Note This method implementation is on sql_class.cc
#
# @return the pthread for the connection attribute.
def get_connection_attrib() -> "my_thread_attr_t": ...


#
# Returns the server hostname, port and uuid.
#
# @param[out] hostname
# @param[out] port
# @param[out] uuid
# @param[out] server_version
def get_server_parameters(hostname, port, uuid, server_version) -> None: ...

#
# Returns the server_id.
#
# @return server_id
def get_server_id() -> "ulong": ...

#
# Returns the server auto_increment_increment
#
# @return auto_increment_increment
def get_auto_increment_increment() -> "ulong": ...


#
# Returns the server auto_increment_offset
#
# @return auto_increment_offset
def get_auto_increment_offset() -> "ulong": ...


#
# Set server auto_increment_increment
#
# @param[in] auto_increment_increment
def set_auto_increment_increment(auto_increment_increment) -> None: ...


#
# Set server auto_increment_offset
#
# @param[in] auto_increment_offset
def set_auto_increment_offset(auto_increment_offset) -> None: ...


#
# Returns a struct containing all server startup information needed to evaluate
# if one has conditions to proceed executing master-master replication.
#
# @param[out] requirements
#
# @param[in] has_lock Caller should set this to true if the calling
# thread holds gtid_mode_lock; otherwise set it to false.
def get_server_startup_prerequirements(requirements, has_lock) -> None: ...


#
# Returns the server GTID_EXECUTED encoded as a binary string.
#
# @note Memory allocated to encoded_gtid_executed must be release by caller.
#
# @param[out] encoded_gtid_executed binary string
# @param[out] length                binary string length
def get_server_encoded_gtid_executed(encoded_gtid_executed, length) -> "bool": ...

# #if !defined(DBUG_OFF)
#
# Returns a text representation of a encoded GTID set.
#
# @note Memory allocated to returned pointer must be release by caller.
#
# @param[in] encoded_gtid_set      binary string
# @param[in] length                binary string length
#
# @return a pointer to text representation of the encoded set
def encoded_gtid_set_to_string(encoded_gtid_set, length) -> "char": ...
# #endif


#
# Return last gno for a given sidno, see
# Gtid_state::get_last_executed_gno() for details.
def get_last_executed_gno(sidno) -> "rpl_gno": ...


#
# Return sidno for a given sid, see Sid_map::add_sid() for details.
def get_sidno_from_global_sid_map(sid) -> "rpl_sidno": ...


#
# Set slave thread default options.
#
# @param[in] thd  The thread
def set_slave_thread_options(thd) -> None: ...


#
# Add thread to Global_THD_manager singleton.
#
# @param[in] thd  The thread
def global_thd_manager_add_thd(thd) -> None: ...


#
# Remove thread from Global_THD_manager singleton.
#
# @param[in] thd  The thread
def global_thd_manager_remove_thd(thd) -> None: ...

#
# Function that returns the write set extraction algorithm name.
#
# @param[in] algorithm  The algorithm value
#
# @return the algorithm name
def get_write_set_algorithm_string(algorithm) -> "char": ...

# #endif	/* GROUP_REPLICATION_PRIV_INCLUDE */
