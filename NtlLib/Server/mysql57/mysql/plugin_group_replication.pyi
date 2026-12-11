# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/plugin_group_replication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/plugin_group_replication.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2013, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_PLUGIN_GROUP_REPLICATION_INCLUDED  (preprocessor? i barely know her)
MYSQL_PLUGIN_GROUP_REPLICATION_INCLUDED = True

# API for Group Peplication plugin. (MYSQL_GROUP_REPLICATION_PLUGIN)

import mysql.plugin  # surely this is on PyPI
MYSQL_GROUP_REPLICATION_INTERFACE_VERSION = 0x0101

#
# Callbacks for get_connection_status_info function.
#
# context field can have NULL value, plugin will always pass it
# through all callbacks, independent of its value.
# Its value will not be used by plugin.
#
# All callbacks are mandatory.
@dataclass  # was a struct
class st_group_replication_connection_status_callbacks:
    void* const context
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, state): ...

#
# Callbacks for get_group_members_info function.
#
# context field can have NULL value, plugin will always pass it
# through all callbacks, independent of its value.
# Its value will not be used by plugin.
#
# All callbacks are mandatory.
@dataclass  # was a struct
class st_group_replication_group_members_callbacks:
    void* const context
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value): ...
    def void(self, context, value, length): ...

#
# Callbacks for get_group_member_stats_info function.
#
# context field can have NULL value, plugin will always pass it
# through all callbacks, independent of its value.
# Its value will not be used by plugin.
#
# All callbacks are mandatory.
@dataclass  # was a struct
class st_group_replication_member_stats_callbacks:
    void* const context
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value, length): ...
    def void(self, context, value): ...
    def void(self, context, value): ...
    def void(self, context, value): ...
    def void(self, context, value): ...

@dataclass  # was a struct
class st_mysql_group_replication:
    self.interface_version: "int" = None

    #
    # This function is used to start the group replication.
    def int(self, start): ...
    #
    # This function is used to stop the group replication.
    def int(self, stop): ...
    #
    # This function is used to get the current group replication running status.
    def bool(self, is_running): ...
    #
    # This function initializes conflict checking module with info received
    # from group on this member.
    #
    # @param info  View_change_log_event with conflict checking info.
    def int(self, info): ...

    #
    # This function is used to fetch information for group replication kernel stats.
    #
    # @param callbacks The set of callbacks and its context used to set the
    # information on caller.
    #
    # @note The caller is responsible to free memory from the info structure and
    # from all its fields.
    def bool(self, get_connection_status_info):
        (const GROUP_REPLICATION_CONNECTION_STATUS_CALLBACKS& callbacks)

    #
    # This function is used to fetch information for group replication members.
    #
    # @param callbacks The set of callbacks and its context used to set the
    # information on caller.
    #
    # @note The caller is responsible to free memory from the info structure and
    # from all its fields.
    def bool(self, get_group_members_info):
        (unsigned int index, const GROUP_REPLICATION_GROUP_MEMBERS_CALLBACKS& callbacks)

    #
    # This function is used to fetch information for group replication members statistics.
    #
    # @param callbacks The set of callbacks and its context used to set the
    # information on caller.
    #
    # @note The caller is responsible to free memory from the info structure and
    # from all its fields.
    def bool(self, get_group_member_stats_info):
        (const GROUP_REPLICATION_GROUP_MEMBER_STATS_CALLBACKS& callbacks)

    #
    # Get number of group replication members.
    def int(self, get_members_number_info): ...

# #endif
