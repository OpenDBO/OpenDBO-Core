# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_stage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_stage.h` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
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
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

# #ifndef MYSQL_STAGE_H  (preprocessor? i barely know her)
MYSQL_STAGE_H = True

#
# @file mysql/psi/mysql_stage.h
# Instrumentation helpers for stages.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_STAGE_CALL
PSI_STAGE_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup Stage_instrumentation Stage Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def mysql_stage_register(P1, P2, P3)
# Stage registration.
# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_stage_register = lambda P1, P2, P3: None
inline_mysql_stage_register(P1, P2, P3)
# #else
mysql_stage_register = lambda P1, P2, P3: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

#
# @def MYSQL_SET_STAGE
# Set the current stage.
# Use this API when the file and line
# is passed from the caller.
# @param K the stage key
# @param F the source file name
# @param L the source file line
# @return the current stage progress
# #ifdef HAVE_PSI_STAGE_INTERFACE
MYSQL_SET_STAGE = lambda K, F, L: None
inline_mysql_set_stage(K, F, L)
# #else
MYSQL_SET_STAGE = lambda K, F, L: None
None
# #endif

#
# @def mysql_set_stage
# Set the current stage.
# @param K the stage key
# @return the current stage progress
# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_set_stage = lambda K: None
inline_mysql_set_stage(K, __FILE__, __LINE__)
# #else
mysql_set_stage = lambda K: None
None
# #endif

#
# @def mysql_end_stage
# End the last stage
# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_end_stage = True
inline_mysql_end_stage
# #else
mysql_end_stage = True
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
def inline_mysql_stage_register(category, info, count) -> None:
    PSI_STAGE_CALL(category, info, count)
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
static inline PSI_stage_progress*
inline_mysql_set_stage(PSI_stage_key key, const char *src_file, int src_line)
    return PSI_STAGE_CALL(key, src_file, src_line)
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
void: "inline" = None
inline_mysql_end_stage()
    PSI_STAGE_CALL()
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_stage_set_work_completed = lambda P1, P2: None
inline_mysql_stage_set_work_completed(P1, P2)

mysql_stage_get_work_completed = lambda P1: None
inline_mysql_stage_get_work_completed(P1)
# #else
mysql_stage_set_work_completed = lambda P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass

mysql_stage_get_work_completed = lambda P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_stage_inc_work_completed = lambda P1, P2: None
inline_mysql_stage_inc_work_completed(P1, P2)
# #else
mysql_stage_inc_work_completed = lambda P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
mysql_stage_set_work_estimated = lambda P1, P2: None
inline_mysql_stage_set_work_estimated(P1, P2)

mysql_stage_get_work_estimated = lambda P1: None
inline_mysql_stage_get_work_estimated(P1)
# #else
mysql_stage_set_work_estimated = lambda P1, P2: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass

mysql_stage_get_work_estimated = lambda P1: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
void: "inline" = None
inline_mysql_stage_set_work_completed(PSI_stage_progress *progress, ulonglong val)
    if progress != None:
        progress.m_work_completed= val

ulonglong: "inline" = None
inline_mysql_stage_get_work_completed(PSI_stage_progress *progress)
    return progress.m_work_completed
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
void: "inline" = None
inline_mysql_stage_inc_work_completed(PSI_stage_progress *progress, ulonglong val)
    if progress != None:
        progress.m_work_completed+= val
# #endif

# #ifdef HAVE_PSI_STAGE_INTERFACE
void: "inline" = None
inline_mysql_stage_set_work_estimated(PSI_stage_progress *progress, ulonglong val)
    if progress != None:
        progress.m_work_estimated= val

ulonglong: "inline" = None
inline_mysql_stage_get_work_estimated(PSI_stage_progress *progress)
    return progress.m_work_estimated
# #endif

# @} (end of group Stage_instrumentation)

# #endif
