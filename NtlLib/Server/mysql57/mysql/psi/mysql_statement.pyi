# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_statement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_statement.h` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2010, 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_STATEMENT_H  (preprocessor? i barely know her)
MYSQL_STATEMENT_H = True

#
# @file mysql/psi/mysql_statement.h
# Instrumentation helpers for statements.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

Diagnostics_area = object  # forward declaration (python: "what is a forward declaration")
CHARSET_INFO = struct charset_info_st

# #ifndef PSI_STATEMENT_CALL
PSI_STATEMENT_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

# #ifndef PSI_DIGEST_CALL
PSI_DIGEST_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Statement_instrumentation Statement Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def mysql_statement_register(P1, P2, P3)
# Statement registration.
# #ifdef HAVE_PSI_STATEMENT_INTERFACE
mysql_statement_register = lambda P1, P2, P3: None
inline_mysql_statement_register(P1, P2, P3)
# #else
mysql_statement_register = lambda P1, P2, P3: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_DIGEST_INTERFACE
MYSQL_DIGEST_START = lambda LOCKER: None
inline_mysql_digest_start(LOCKER)
# #else
MYSQL_DIGEST_START = lambda LOCKER: None
None
# #endif

# #ifdef HAVE_PSI_STATEMENT_DIGEST_INTERFACE
MYSQL_DIGEST_END = lambda LOCKER, DIGEST: None
inline_mysql_digest_end(LOCKER, DIGEST)
# #else
MYSQL_DIGEST_END = lambda LOCKER, DIGEST: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_START_STATEMENT = lambda STATE, K, DB, DB_LEN, CS, SPS: None
inline_mysql_start_statement(STATE, K, DB, DB_LEN, CS, SPS, __FILE__, __LINE__)
# #else
MYSQL_START_STATEMENT = lambda STATE, K, DB, DB_LEN, CS, SPS: None
None
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_REFINE_STATEMENT = lambda LOCKER, K: None
inline_mysql_refine_statement(LOCKER, K)
# #else
MYSQL_REFINE_STATEMENT = lambda LOCKER, K: None
None
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_SET_STATEMENT_TEXT = lambda LOCKER, P1, P2: None
inline_mysql_set_statement_text(LOCKER, P1, P2)
# #else
MYSQL_SET_STATEMENT_TEXT = lambda LOCKER, P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_SET_STATEMENT_LOCK_TIME = lambda LOCKER, P1: None
inline_mysql_set_statement_lock_time(LOCKER, P1)
# #else
MYSQL_SET_STATEMENT_LOCK_TIME = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_SET_STATEMENT_ROWS_SENT = lambda LOCKER, P1: None
inline_mysql_set_statement_rows_sent(LOCKER, P1)
# #else
MYSQL_SET_STATEMENT_ROWS_SENT = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_SET_STATEMENT_ROWS_EXAMINED = lambda LOCKER, P1: None
inline_mysql_set_statement_rows_examined(LOCKER, P1)
# #else
MYSQL_SET_STATEMENT_ROWS_EXAMINED = lambda LOCKER, P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
MYSQL_END_STATEMENT = lambda LOCKER, DA: None
inline_mysql_end_statement(LOCKER, DA)
# #else
MYSQL_END_STATEMENT = lambda LOCKER, DA: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STATEMENT_INTERFACE
def inline_mysql_statement_register(category, info, count) -> None:
    PSI_STATEMENT_CALL(category, info, count)

# #ifdef HAVE_PSI_STATEMENT_DIGEST_INTERFACE
static inline struct PSI_digest_locker *
inline_mysql_digest_start(PSI_statement_locker *locker)
    digest_locker = None

    if likely(locker != None):
        digest_locker= PSI_DIGEST_CALL(locker)
    return digest_locker
# #endif

# #ifdef HAVE_PSI_STATEMENT_DIGEST_INTERFACE
void: "inline" = None
inline_mysql_digest_end(PSI_digest_locker *locker, const sql_digest_storage *digest)
    if likely(locker != None):
        PSI_DIGEST_CALL(locker, digest)
# #endif

static inline struct PSI_statement_locker *
inline_mysql_start_statement(PSI_statement_locker_state *state, PSI_statement_key key, const char *db, uint db_len, const CHARSET_INFO *charset, PSI_sp_share *sp_share, const char *src_file, int src_line)
    locker: "PSI_statement_locker" = None
    locker= PSI_STATEMENT_CALL(state, key, charset, sp_share)
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, db, db_len, src_file, src_line)
    return locker

static inline struct PSI_statement_locker *
inline_mysql_refine_statement(PSI_statement_locker *locker, PSI_statement_key key)
    if likely(locker != None):
        locker= PSI_STATEMENT_CALL(locker, key)
    return locker

void: "inline" = None
inline_mysql_set_statement_text(PSI_statement_locker *locker, const char *text, uint text_len)
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, text, text_len)

void: "inline" = None
inline_mysql_set_statement_lock_time(PSI_statement_locker *locker, ulonglong count)
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, count)

void: "inline" = None
inline_mysql_set_statement_rows_sent(PSI_statement_locker *locker, ulonglong count)
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, count)

void: "inline" = None
inline_mysql_set_statement_rows_examined(PSI_statement_locker *locker, ulonglong count)
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, count)

void: "inline" = None
inline_mysql_end_statement(struct PSI_statement_locker *locker, Diagnostics_area *stmt_da)
    PSI_STAGE_CALL()
    if likely(locker != None):
        PSI_STATEMENT_CALL(locker, stmt_da)
# #endif

# @} (end of group Statement_instrumentation)

# #endif
