# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_memory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_memory.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2012, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_MEMORY_H  (preprocessor? i barely know her)
MYSQL_MEMORY_H = True

#
# @file mysql/psi/mysql_memory.h
# Instrumentation helpers for memory allocation.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_MEMORY_CALL
PSI_MEMORY_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Memory_instrumentation Memory Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def mysql_memory_register(P1, P2, P3)
# Memory registration.
mysql_memory_register = lambda P1, P2, P3: None
inline_mysql_memory_register(P1, P2, P3)

def inline_mysql_memory_register(category, info, count) -> None:
    # #else
    const char *category MY_ATTRIBUTE((unused)),
void *info MY_ATTRIBUTE((unused)),
def MY_ATTRIBUTE(unused) -> "int count":
    pass  # TODO(snake): port the rest of this
    # #endif
if True:  # scoped block (python does not have those, so here is an if)
    # #ifdef HAVE_PSI_MEMORY_INTERFACE
    PSI_MEMORY_CALL(category, info, count)
    # #endif

# @} (end of group Memory_instrumentation)

# #endif
