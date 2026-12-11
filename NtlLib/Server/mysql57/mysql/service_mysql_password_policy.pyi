# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_mysql_password_policy.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_mysql_password_policy.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2014, 2015 Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_MYSQL_PLUGIN_AUTH_INCLUDED  (preprocessor? i barely know her)
MYSQL_SERVICE_MYSQL_PLUGIN_AUTH_INCLUDED = True

#
# @file include/mysql/service_mysql_plugin_auth.h
# This service provides functions to validatete password, check for strength
# of password based on common policy.
#
# SYNOPSIS
# my_validate_password_policy()    - function to validate password
# based on defined policy
# const char*                        buffer holding the password value
# unsigned int                       buffer length
#
# my_calculate_password_strength() - function to calculate strength
# of the password based on the policies defined.
# const char*                        buffer holding the password value
# unsigned int                       buffer length
#
# Both the service function returns 0 on SUCCESS and 1 incase input password does not
# match against the policy rules defined.

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # extern struct mysql_password_policy_service_st  (no idea what this block is)
    if True:
        int (*my_validate_password_policy_func)(const char *, unsigned int)
        int (*my_calculate_password_strength_func)(const char *, unsigned int)
    *mysql_password_policy_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    my_validate_password_policy = lambda buffer, length: None
    mysql_password_policy_service.my_validate_password_policy_func(buffer, length)
    my_calculate_password_strength = lambda buffer, length: None
    mysql_password_policy_service.my_calculate_password_strength_func(buffer, length)

    # #else

    int my_validate_password_policy(const char *, unsigned int)
    int my_calculate_password_strength(const char *, unsigned int)

    # #endif

    # #ifdef __cplusplus
# #endif

# #endif
