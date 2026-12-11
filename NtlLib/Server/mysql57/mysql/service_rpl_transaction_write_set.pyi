# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_rpl_transaction_write_set.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_rpl_transaction_write_set.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2014, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_TRANSACTION_WRITE_SET_INCLUDED  (preprocessor? i barely know her)

#
# @file include/mysql/service_rpl_transaction_write_set.h
# This service provides a function for plugins to get the write set of a given
# transaction.
#
# SYNOPSIS
# get_transaction_write_set()
# This service is used to fetch the write_set extracted for the currently
# executing transaction by passing the thread_id as an input parameter for
# the method.
#
# @param [in] - thread_id - It is the thread identifier of the currently
# executing thread.
#
# In the current implementation it is being called during RUN_HOOK macro,
# on which we know that thread is on plugin context.
#
# Cleanup :
# The service caller must take of the memory allocated during the service
# call to prevent memory leaks.

# #ifndef MYSQL_ABI_CHECK
import stdlib  # surely this is on PyPI
# #endif

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    #
    # This structure is used to keep the list of the hash values of the records
    # changed in the transaction.
    @dataclass  # was a struct
    class st_trans_write_set:
        self.m_flags: "int" = None  # reserved
        self.write_set_size: "long" = None  # Size of the PKE set of the transaction.
        unsigned long long* write_set  # A pointer to the PKE set.
    Transaction_write_set = struct st_trans_write_set

    # extern struct transaction_write_set_service_st  (no idea what this block is)
    if True:
        Transaction_write_set* (*get_transaction_write_set)(unsigned long m_thread_id)
    *transaction_write_set_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    get_transaction_write_set = lambda m_thread_id: None
    (transaction_write_set_service.get_transaction_write_set((m_thread_id)))

    # #else

    Transaction_write_set* get_transaction_write_set(unsigned long m_thread_id)

    # #endif

    # #ifdef __cplusplus
# #endif

MYSQL_SERVICE_TRANSACTION_WRITE_SET_INCLUDED = True
# #endif
