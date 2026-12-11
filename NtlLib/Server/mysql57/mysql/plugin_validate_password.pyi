# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/plugin_validate_password.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/plugin_validate_password.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2012, 2014, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_PLUGIN_VALIDATE_PASSWORD_INCLUDED  (preprocessor? i barely know her)
MYSQL_PLUGIN_VALIDATE_PASSWORD_INCLUDED = True

# API for validate_password plugin. (MYSQL_VALIDATE_PASSWORD_PLUGIN)

import mysql.plugin  # surely this is on PyPI
MYSQL_VALIDATE_PASSWORD_INTERFACE_VERSION = 0x0100

#
# The descriptor structure for the plugin, that is referred from
# st_mysql_plugin.

mysql_string_handle = void

@dataclass  # was a struct
class st_mysql_validate_password:
    self.interface_version: "int" = None
    #
    # This function retuns TRUE for passwords which satisfy the password
    # policy (as choosen by plugin variable) and FALSE for all other
    # password
    def int(self, password): ...
    #
    # This function returns the password strength (0-100) depending
    # upon the policies
    def int(self, password): ...
# #endif
