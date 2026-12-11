# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_security_context.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_security_context.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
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

# #ifndef MYSQL_SERVICE_SECURITY_CONTEXT  (preprocessor? i barely know her)
MYSQL_SERVICE_SECURITY_CONTEXT = True

#
# @file include/mysql/service_security_context.h
#
# This service provides functions for plugins and storage engines to
# manipulate the thread's security context.

# #ifdef __cplusplus
Security_context = object  # forward declaration (python: "what is a forward declaration")
MYSQL_SECURITY_CONTEXT = Security_context*
# #else
MYSQL_SECURITY_CONTEXT = void*
# #endif
my_svc_bool = char

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # extern struct security_context_service_st  (no idea what this block is)
    if True:
        my_svc_bool (*thd_get_security_context)(MYSQL_THD, MYSQL_SECURITY_CONTEXT *out_ctx)
        my_svc_bool (*thd_set_security_context)(MYSQL_THD, MYSQL_SECURITY_CONTEXT in_ctx)

        my_svc_bool (*security_context_create)(MYSQL_SECURITY_CONTEXT *out_ctx)
        my_svc_bool (*security_context_destroy)(MYSQL_SECURITY_CONTEXT)
        my_svc_bool (*security_context_copy)(MYSQL_SECURITY_CONTEXT in_ctx, MYSQL_SECURITY_CONTEXT *out_ctx)

        my_svc_bool (*security_context_lookup)(MYSQL_SECURITY_CONTEXT ctx, const char *user, const char *host, const char *ip, const char *db)

        my_svc_bool (*security_context_get_option)(MYSQL_SECURITY_CONTEXT, const char *name, void *inout_pvalue)
        my_svc_bool (*security_context_set_option)(MYSQL_SECURITY_CONTEXT, const char *name, void *pvalue)
    *security_context_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    thd_get_security_context = lambda _THD, _CTX: None
    security_context_service.thd_get_security_context(_THD, _CTX)
    thd_set_security_context = lambda _THD, _CTX: None
    security_context_service.thd_set_security_context(_THD, _CTX)

    security_context_create = lambda _CTX: None
    security_context_service.security_context_create(_CTX)
    security_context_destroy = lambda _CTX: None
    security_context_service.security_context_destroy(_CTX)
    security_context_copy = lambda _CTX1, _CTX2: None
    security_context_service.security_context_copy(_CTX1,_CTX2)

    security_context_lookup = lambda _CTX, _U, _H, _IP, _DB: None
    security_context_service.security_context_lookup(_CTX, _U, _H, _IP, _DB)

    security_context_get_option = lambda _SEC_CTX, _NAME, _VALUE: None
    security_context_service.security_context_get_option(_SEC_CTX, _NAME, _VALUE)
    security_context_set_option = lambda _SEC_CTX, _NAME, _VALUE: None
    security_context_service.security_context_set_option(_SEC_CTX, _NAME, _VALUE)
    # #else
    my_svc_bool thd_get_security_context(MYSQL_THD, MYSQL_SECURITY_CONTEXT *out_ctx)
    my_svc_bool thd_set_security_context(MYSQL_THD, MYSQL_SECURITY_CONTEXT in_ctx)

    my_svc_bool security_context_create(MYSQL_SECURITY_CONTEXT *out_ctx)
    my_svc_bool security_context_destroy(MYSQL_SECURITY_CONTEXT ctx)
    my_svc_bool security_context_copy(MYSQL_SECURITY_CONTEXT in_ctx, MYSQL_SECURITY_CONTEXT *out_ctx)

    my_svc_bool security_context_lookup(MYSQL_SECURITY_CONTEXT ctx, const char *user, const char *host, const char *ip, const char *db)

    my_svc_bool security_context_get_option(MYSQL_SECURITY_CONTEXT, const char *name, void *inout_pvalue)
    my_svc_bool security_context_set_option(MYSQL_SECURITY_CONTEXT, const char *name, void *pvalue)
    # #endif /* !MYSQL_DYNAMIC_PLUGIN */

    # #ifdef __cplusplus
# #endif /* _cplusplus */

# #endif /* !MYSQL_SERVICE_SECURITY_CONTEXT */
