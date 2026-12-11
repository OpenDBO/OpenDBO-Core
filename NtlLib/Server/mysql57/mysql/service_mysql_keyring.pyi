# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_mysql_keyring.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_mysql_keyring.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2014, 2016 Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_MYSQL_PLUGIN_KEYRING_INCLUDED  (preprocessor? i barely know her)
MYSQL_SERVICE_MYSQL_PLUGIN_KEYRING_INCLUDED = True

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    mysql_keyring_service_st: "struct" = None
        int (*my_key_store_func)(const char *, const char *, const char *, const void *, size_t)
        int (*my_key_fetch_func)(const char *, char **, const char *, void **, size_t *)
        int (*my_key_remove_func)(const char *, const char *)
        int (*my_key_generate_func)(const char *, const char *, const char *, size_t)
    *mysql_keyring_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    my_key_store = lambda key_id, key_type, user_id, key, key_len: None
    mysql_keyring_service.my_key_store_func(key_id, key_type, user_id, key, \ key_len)
    my_key_fetch = lambda key_id, key_type, user_id, key, key_len: None
    mysql_keyring_service.my_key_fetch_func(key_id, key_type, user_id, key, \ key_len)
    my_key_remove = lambda key_id, user_id: None
    mysql_keyring_service.my_key_remove_func(key_id, user_id)
    my_key_generate = lambda key_id, key_type, user_id, key_len: None
    mysql_keyring_service.my_key_generate_func(key_id, key_type, user_id, \ key_len)
    # #else

    int my_key_store(const char *, const char *, const char *, const void *, size_t)
    int my_key_fetch(const char *, char **, const char *, void **, size_t *)
    int my_key_remove(const char *, const char *)
    int my_key_generate(const char *, const char *, const char *, size_t)

    # #endif

    # #ifdef __cplusplus
# #endif

# #endif //MYSQL_SERVICE_MYSQL_PLUGIN_KEYRING_INCLUDED
