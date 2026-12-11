# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_my_plugin_log.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_my_plugin_log.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License as
# published by the Free Software Foundation; version 2 of the
# License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA

#
# @file
# This service provides functions to report error conditions and log to
# mysql error log.

# #ifndef MYSQL_SERVICE_MY_PLUGIN_LOG_INCLUDED  (preprocessor? i barely know her)
MYSQL_SERVICE_MY_PLUGIN_LOG_INCLUDED = True

# #ifndef MYSQL_ABI_CHECK
import stdarg  # surely this is on PyPI
# #endif

# keep in sync with the loglevel enum in my_sys.h
class plugin_log_level(IntEnum):
    MY_ERROR_LEVEL = auto()
    MY_WARNING_LEVEL = auto()
    MY_INFORMATION_LEVEL = auto()


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    my_plugin_log_service: "struct" = None
        # write a message to the log
        int (*my_plugin_log_message)(MYSQL_PLUGIN *, enum plugin_log_level, const char *, ...)
    *my_plugin_log_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    my_plugin_log_message = my_plugin_log_service.my_plugin_log_message

    # #else

    int my_plugin_log_message(MYSQL_PLUGIN *plugin, enum plugin_log_level level, const char *format, ...)

    # #endif

    # #ifdef __cplusplus
# #endif

# #endif
