# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_alloc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_alloc.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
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
# Data structures for mysys/my_alloc.c (root memory allocator)

# #ifndef _my_alloc_h  (preprocessor? i barely know her)
_my_alloc_h = True

ALLOC_MAX_BLOCK_TO_DROP = 4096
ALLOC_MAX_BLOCK_USAGE_BEFORE_DROP = 10

# PSI_memory_key
from mysql.psi.psi_memory import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    @dataclass  # was a struct
    class st_used_mem:
        { /* struct for once_alloc (block) */
    struct st_used_mem *next
    /* Next block in use */
    left: "int" = None
    /* memory left in block */
    size: "int" = None
    /* size of block */


@dataclass  # was a struct
class st_mem_root:
    self.free: "USED_MEM" = None
    /* blocks with free memory in it */
    self.used: "USED_MEM" = None
    /* blocks almost without free memory */
    self.pre_alloc: "USED_MEM" = None
    /* preallocated block */
    # if block have less memory it will be put in 'used' list
    self.min_malloc: "size_t" = None
    self.block_size: "size_t" = None
    /* initial block size */
    self.block_num: "int" = None
    /* allocated blocks counter */
    #
    # first free block in queue test counter (if it exceed MAX_BLOCK_USAGE_BEFORE_DROP block will be dropped in 'used' list)
    self.first_block_usage: "int" = None

    #
    # Maximum amount of memory this mem_root can hold. A value of 0
    # implies there is no limit.
    self.max_capacity: "size_t" = None

    # Allocated size for this mem_root

    self.allocated_size: "size_t" = None

    # Enable this for error reporting if capacity is exceeded
    self.error_for_capacity_exceeded: "my_bool" = None

    def void(self, void): ...

    self.m_psi_key: "PSI_memory_key" = None

# #ifdef  __cplusplus
# #endif

# #endif
