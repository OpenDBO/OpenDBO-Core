# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_table.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_table.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2010, 2014, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_TABLE_H  (preprocessor? i barely know her)
MYSQL_TABLE_H = True

#
# @file mysql/psi/mysql_table.h
# Instrumentation helpers for table io.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_TABLE_CALL
PSI_TABLE_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Table_instrumentation Table Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def MYSQL_TABLE_WAIT_VARIABLES
# Instrumentation helper for table waits.
# This instrumentation declares local variables.
# Do not use a ';' after this macro
# @param LOCKER the locker
# @param STATE the locker state
# @sa MYSQL_START_TABLE_IO_WAIT.
# @sa MYSQL_END_TABLE_IO_WAIT.
# @sa MYSQL_START_TABLE_LOCK_WAIT.
# @sa MYSQL_END_TABLE_LOCK_WAIT.
# #ifdef HAVE_PSI_TABLE_INTERFACE
MYSQL_TABLE_WAIT_VARIABLES = lambda LOCKER, STATE: None
struct PSI_table_locker* LOCKER
\
STATE: "PSI_table_locker_state" = None
# #else
MYSQL_TABLE_WAIT_VARIABLES = lambda LOCKER, STATE: None
# #endif

#
# @def MYSQL_START_TABLE_LOCK_WAIT
# Instrumentation helper for table lock waits.
# This instrumentation marks the start of a wait event.
# @param LOCKER the locker
# @param STATE the locker state
# @param PSI the instrumented table
# @param OP the table operation to be performed
# @param FLAGS per table operation flags.
# @sa MYSQL_END_TABLE_LOCK_WAIT.
# #ifdef HAVE_PSI_TABLE_INTERFACE
MYSQL_START_TABLE_LOCK_WAIT = lambda LOCKER, STATE, PSI, OP, FLAGS: None
LOCKER= inline_mysql_start_table_lock_wait(STATE, PSI, \ OP, FLAGS, __FILE__, __LINE__)
# #else
MYSQL_START_TABLE_LOCK_WAIT = lambda LOCKER, STATE, PSI, OP, FLAGS: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

#
# @def MYSQL_END_TABLE_LOCK_WAIT
# Instrumentation helper for table lock waits.
# This instrumentation marks the end of a wait event.
# @param LOCKER the locker
# @sa MYSQL_START_TABLE_LOCK_WAIT.
# #ifdef HAVE_PSI_TABLE_INTERFACE
MYSQL_END_TABLE_LOCK_WAIT = lambda LOCKER: None
inline_mysql_end_table_lock_wait(LOCKER)
# #else
MYSQL_END_TABLE_LOCK_WAIT = lambda LOCKER: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TABLE_INTERFACE
MYSQL_UNLOCK_TABLE = lambda T: None
inline_mysql_unlock_table(T)
# #else
MYSQL_UNLOCK_TABLE = lambda T: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TABLE_INTERFACE
#
# Instrumentation calls for MYSQL_START_TABLE_LOCK_WAIT.
# @sa MYSQL_END_TABLE_LOCK_WAIT.
static inline struct PSI_table_locker *
inline_mysql_start_table_lock_wait(PSI_table_locker_state *state, struct PSI_table *psi, enum PSI_table_lock_operation op, ulong flags, const char *src_file, int src_line)
    if psi != None:
        struct PSI_table_locker *locker
        locker= PSI_TABLE_CALL(start_table_lock_wait)
        (state, psi, op, flags, src_file, src_line)
        return locker
    return None

#
# Instrumentation calls for MYSQL_END_TABLE_LOCK_WAIT.
# @sa MYSQL_START_TABLE_LOCK_WAIT.
void: "inline" = None
inline_mysql_end_table_lock_wait(struct PSI_table_locker *locker)
    if locker != None:
        PSI_TABLE_CALL(locker)

void: "inline" = None
inline_mysql_unlock_table(struct PSI_table *table)
    if table != None:
        PSI_TABLE_CALL(table)
# #endif

# @} (end of group Table_instrumentation)

# #endif
