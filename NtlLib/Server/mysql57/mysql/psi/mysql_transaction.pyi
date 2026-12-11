# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_transaction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_transaction.h` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2013, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_TRANSACTION_H  (preprocessor? i barely know her)
MYSQL_TRANSACTION_H = True

#
# @file mysql/psi/mysql_transaction.h
# Instrumentation helpers for transactions.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_TRANSACTION_CALL
PSI_TRANSACTION_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Transaction_instrumentation Transaction Instrumentation
# @ingroup Instrumentation_interface
# @{

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_START_TRANSACTION = lambda STATE, XID, TRXID, ISO, RO, AC: None
inline_mysql_start_transaction(STATE, XID, TRXID, ISO, RO, AC, __FILE__, __LINE__)
# #else
MYSQL_START_TRANSACTION = lambda STATE, XID, TRXID, ISO, RO, AC: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_SET_TRANSACTION_GTID = lambda LOCKER, P1, P2: None
inline_mysql_set_transaction_gtid(LOCKER, P1, P2)
# #else
MYSQL_SET_TRANSACTION_GTID = lambda LOCKER, P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_SET_TRANSACTION_XID = lambda LOCKER, P1, P2: None
inline_mysql_set_transaction_xid(LOCKER, P1, P2)
# #else
MYSQL_SET_TRANSACTION_XID = lambda LOCKER, P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_SET_TRANSACTION_XA_STATE = lambda LOCKER, P1: None
inline_mysql_set_transaction_xa_state(LOCKER, P1)
# #else
MYSQL_SET_TRANSACTION_XA_STATE = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_SET_TRANSACTION_TRXID = lambda LOCKER, P1: None
inline_mysql_set_transaction_trxid(LOCKER, P1)
# #else
MYSQL_SET_TRANSACTION_TRXID = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_INC_TRANSACTION_SAVEPOINTS = lambda LOCKER, P1: None
inline_mysql_inc_transaction_savepoints(LOCKER, P1)
# #else
MYSQL_INC_TRANSACTION_SAVEPOINTS = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_INC_TRANSACTION_ROLLBACK_TO_SAVEPOINT = lambda LOCKER, P1: None
inline_mysql_inc_transaction_rollback_to_savepoint(LOCKER, P1)
# #else
MYSQL_INC_TRANSACTION_ROLLBACK_TO_SAVEPOINT = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_INC_TRANSACTION_RELEASE_SAVEPOINT = lambda LOCKER, P1: None
inline_mysql_inc_transaction_release_savepoint(LOCKER, P1)
# #else
MYSQL_INC_TRANSACTION_RELEASE_SAVEPOINT = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_ROLLBACK_TRANSACTION = lambda LOCKER: None
inline_mysql_rollback_transaction(LOCKER)
# #else
MYSQL_ROLLBACK_TRANSACTION = lambda LOCKER: None
None
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
MYSQL_COMMIT_TRANSACTION = lambda LOCKER: None
inline_mysql_commit_transaction(LOCKER)
# #else
MYSQL_COMMIT_TRANSACTION = lambda LOCKER: None
None
# #endif

# #ifdef HAVE_PSI_TRANSACTION_INTERFACE
static inline struct PSI_transaction_locker *
inline_mysql_start_transaction(PSI_transaction_locker_state *state, const void *xid, const ulonglong *trxid, int isolation_level, my_bool read_only, my_bool autocommit, const char *src_file, int src_line)
    locker: "PSI_transaction_locker" = None
    locker= PSI_TRANSACTION_CALL(state, xid, trxid, isolation_level, read_only, autocommit)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, src_file, src_line)
    return locker

void: "inline" = None
inline_mysql_set_transaction_gtid(PSI_transaction_locker *locker, const void *sid, const void *gtid_spec)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, sid, gtid_spec)

void: "inline" = None
inline_mysql_set_transaction_xid(PSI_transaction_locker *locker, const void *xid, int xa_state)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, xid, xa_state)

void: "inline" = None
inline_mysql_set_transaction_xa_state(PSI_transaction_locker *locker, int xa_state)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, xa_state)

void: "inline" = None
inline_mysql_set_transaction_trxid(PSI_transaction_locker *locker, const ulonglong *trxid)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, trxid)

void: "inline" = None
inline_mysql_inc_transaction_savepoints(PSI_transaction_locker *locker, ulong count)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, count)

void: "inline" = None
inline_mysql_inc_transaction_rollback_to_savepoint(PSI_transaction_locker *locker, ulong count)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, count)

void: "inline" = None
inline_mysql_inc_transaction_release_savepoint(PSI_transaction_locker *locker, ulong count)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, count)

void: "inline" = None
inline_mysql_rollback_transaction(struct PSI_transaction_locker *locker)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, False)

void: "inline" = None
inline_mysql_commit_transaction(struct PSI_transaction_locker *locker)
    if likely(locker != None):
        PSI_TRANSACTION_CALL(locker, True)
# #endif

# @} (end of group Transaction_instrumentation)

# #endif
