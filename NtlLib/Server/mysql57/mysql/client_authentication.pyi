# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/client_authentication.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/client_authentication.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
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
# #ifndef CLIENT_AUTHENTICATION_H  (preprocessor? i barely know her)
CLIENT_AUTHENTICATION_H = True
import my_global  # surely this is on PyPI
from mysql import *  # noqa: F403 (it is fine)
from mysql.client_plugin import *  # noqa: F403 (it is fine)

C_MODE_START
def sha256_password_auth_client(vio, mysql) -> "int": ...
def sha256_password_init(char, size_t, int, va_list) -> "int": ...
def sha256_password_deinit() -> "int": ...
C_MODE_END

# #endif
