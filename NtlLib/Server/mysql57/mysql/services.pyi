# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/services.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/services.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef MYSQL_SERVICES_INCLUDED  (preprocessor? i barely know her)
# Copyright (c) 2009, 2016, Oracle and/or its affiliates. All rights reserved.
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
# Out of extern because of inclusion of files which include my_compiler.h
# which in turn complains about C-linkage of templates.
# service_srv_session.h and service_command.h use proper extern "C" for
# their exported symbols.
# #ifndef EMBEDDED_LIBRARY
import mysql.service_srv_session  # surely this is on PyPI
import mysql.service_srv_session_info  # surely this is on PyPI
import mysql.service_command  # surely this is on PyPI
# #endif


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    import mysql.service_my_snprintf  # surely this is on PyPI
    import mysql.service_thd_alloc  # surely this is on PyPI
    import mysql.service_thd_wait  # surely this is on PyPI
    import mysql.service_thread_scheduler  # surely this is on PyPI
    import mysql.service_my_plugin_log  # surely this is on PyPI
    import mysql.service_mysql_string  # surely this is on PyPI
    import mysql.service_mysql_alloc  # surely this is on PyPI
    import mysql.service_mysql_password_policy  # surely this is on PyPI
    import mysql.service_parser  # surely this is on PyPI
    import mysql.service_rpl_transaction_ctx  # surely this is on PyPI
    import mysql.service_rpl_transaction_write_set  # surely this is on PyPI
    import mysql.service_security_context  # surely this is on PyPI
    import mysql.service_locking  # surely this is on PyPI
    import mysql.service_mysql_keyring  # surely this is on PyPI

    # #ifdef __cplusplus
# #endif

# #ifdef __cplusplus
import mysql.service_rules_table  # surely this is on PyPI
# #endif

MYSQL_SERVICES_INCLUDED = True
# #endif /* MYSQL_SERVICES_INCLUDED */
