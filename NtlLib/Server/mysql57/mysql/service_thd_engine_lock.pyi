# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_thd_engine_lock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_thd_engine_lock.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_THD_EGINE_LOCK_INCLUDED  (preprocessor? i barely know her)
MYSQL_SERVICE_THD_EGINE_LOCK_INCLUDED = True

#
# @file include/mysql/service_thd_engine_lock.h
# This service provides functions for storage engines to report
# lock related activities.
#
# SYNOPSIS
# thd_row_lock_wait() - call it just when the engine find a transaction should wait
# another transaction to realease a row lock
# thd                   The session which is waiting  for the row lock to release.
# thd_wait_for          The session which is holding the row lock.

# #ifdef __cplusplus
THD = object  # forward declaration (python: "what is a forward declaration")
# #else
THD = void
# #endif

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    void thd_report_row_lock_wait(THD* self, THD *wait_for)

    # #ifdef __cplusplus
# #endif

# #endif
