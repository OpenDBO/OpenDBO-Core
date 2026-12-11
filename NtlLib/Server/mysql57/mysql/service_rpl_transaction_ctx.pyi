# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_rpl_transaction_ctx.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_rpl_transaction_ctx.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2014, 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_RPL_TRANSACTION_CTX_INCLUDED  (preprocessor? i barely know her)

#
# @file include/mysql/service_rpl_transaction_ctx.h
# This service provides a function for plugins to report if a transaction of a
# given THD should continue or be aborted.
#
# SYNOPSIS
# set_transaction_ctx()
# should be called during RUN_HOOK macro, on which we know that thread is
# on plugin context and it is before
# Rpl_transaction_ctx::is_transaction_rollback() check.

# #ifndef MYSQL_ABI_CHECK
import stdlib  # surely this is on PyPI
# #endif

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    @dataclass  # was a struct
    class st_transaction_termination_ctx:
        self.m_thread_id: "long" = None
        self.m_flags: "int" = None  # reserved

        #
        # If the instruction is to rollback the transaction,
        # then this flag is set to false.
        # Note: type is char like on my_bool.
        self.m_rollback_transaction: "char" = None

        #
        # If the plugin has generated a GTID, then the follwoing
        # fields MUST be set.
        # Note: type is char like on my_bool.
        self.m_generated_gtid: "char" = None
        self.m_sidno: "int" = None
        long long int m_gno
    Transaction_termination_ctx = struct st_transaction_termination_ctx

    # extern struct rpl_transaction_ctx_service_st  (no idea what this block is)
    if True:
        int (*set_transaction_ctx)(Transaction_termination_ctx transaction_termination_ctx)
    *rpl_transaction_ctx_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    set_transaction_ctx = lambda transaction_termination_ctx: None
    (rpl_transaction_ctx_service.set_transaction_ctx((transaction_termination_ctx)))

    # #else

    int set_transaction_ctx(Transaction_termination_ctx transaction_termination_ctx)

    # #endif

    # #ifdef __cplusplus
# #endif

MYSQL_SERVICE_RPL_TRANSACTION_CTX_INCLUDED = True
# #endif
