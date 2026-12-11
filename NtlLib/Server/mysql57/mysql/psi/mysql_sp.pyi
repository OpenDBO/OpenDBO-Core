# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_sp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_sp.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef MYSQL_SP_H  (preprocessor? i barely know her)
MYSQL_SP_H = True

#
# @file mysql/psi/mysql_sp.h
# Instrumentation helpers for stored programs.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_SP_CALL
PSI_SP_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

# #ifdef HAVE_PSI_SP_INTERFACE
MYSQL_START_SP = lambda STATE, SP_SHARE: None
inline_mysql_start_sp(STATE, SP_SHARE)
# #else
MYSQL_START_SP = lambda STATE, SP_SHARE: None
None
# #endif


# #ifdef HAVE_PSI_SP_INTERFACE
MYSQL_END_SP = lambda LOCKER: None
inline_mysql_end_sp(LOCKER)
# #else
MYSQL_END_SP = lambda LOCKER: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_SP_INTERFACE
MYSQL_DROP_SP = lambda OT, SN, SNL, ON, ONL: None
inline_mysql_drop_sp(OT, SN, SNL, ON, ONL)
# #else
MYSQL_DROP_SP = lambda OT, SN, SNL, ON, ONL: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
# #endif

# #ifdef HAVE_PSI_SP_INTERFACE
MYSQL_GET_SP_SHARE = lambda OT, SN, SNL, ON, ONL: None
inline_mysql_get_sp_share(OT, SN, SNL, ON, ONL)
# #else
MYSQL_GET_SP_SHARE = lambda OT, SN, SNL, ON, ONL: None
None
# #endif

# #ifdef HAVE_PSI_SP_INTERFACE
static inline struct PSI_sp_locker*
inline_mysql_start_sp(PSI_sp_locker_state *state, PSI_sp_share *sp_share)
    return PSI_SP_CALL(state, sp_share)

def inline_mysql_end_sp(locker) -> None:
    if likely(locker != None):
        PSI_SP_CALL(locker)

void: "inline" = None
inline_mysql_drop_sp(uint sp_type, const char* schema_name, uint shcema_name_length, const char* object_name, uint object_name_length)
    PSI_SP_CALL(sp_type, schema_name, shcema_name_length, object_name, object_name_length)

static inline PSI_sp_share*
inline_mysql_get_sp_share(uint sp_type, const char* schema_name, uint shcema_name_length, const char* object_name, uint object_name_length)
    return PSI_SP_CALL(sp_type, schema_name, shcema_name_length, object_name, object_name_length)
# #endif

# #endif
