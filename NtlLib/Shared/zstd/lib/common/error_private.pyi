# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/error_private.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/error_private.h` (159 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# Note : this module is expected to remain private, do not expose it

# #ifndef ERROR_H_MODULE  (preprocessor? i barely know her)
ERROR_H_MODULE = True

#
# Dependencies
from ...zstd_errors.h__.__enum_list__. import *  # noqa: F403 (it is fine)
from compiler import *  # noqa: F403 (it is fine)
from debug import *  # noqa: F403 (it is fine)
from zstd_deps.h_______.__size_t__. import *  # noqa: F403 (it is fine)

#
# Compiler-specific
# #if defined(__GNUC__)
ERR_STATIC = static __attribute__((unused))
# #elif defined (__cplusplus) || (defined (__STDC_VERSION__) && (__STDC_VERSION__ >= 199901L) /* C99 */)
ERR_STATIC = static inline
# #elif defined(_MSC_VER)
ERR_STATIC = static __inline
# #else
ERR_STATIC = static /* self version may generate warnings for unused static functions; disable the relevant warning */
# #endif


# -
# Customization (error_public.h)
ERR_enum = ZSTD_ErrorCode
PREFIX = lambda name: ZSTD_error_##name


# -
# Error codes handling
# #undef ERROR   /* already defined on Visual Studio */
ERROR = lambda name: ZSTD_ERROR(name)
ZSTD_ERROR = lambda name: ((size_t)-PREFIX(name))

def ERR_isError(code) -> "ERR_STATIC unsigned":
    return (code > ERROR(maxCode))

def ERR_getErrorCode(code) -> "ERR_STATIC ERR_enum":
    if (not ERR_isError(code)) return (ERR_enum)0
    return (0-code)

# check and forward error code
CHECK_V_F = lambda e, f: None
size_t const e = f
\
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if ERR_isError(e):
    \
return e
\
while 0:
    CHECK_F = lambda f: do { CHECK_V_F(_var_err__, f); } while (0)


    # -
    # Error Strings

    const char* ERR_getErrorString(ERR_enum code); /* error_private.c */

def ERR_getErrorName(code) -> "ERR_STATIC const char":
    return ERR_getErrorString(ERR_getErrorCode(code))

#
# Ignore: this is an internal helper.
#
# This is a helper function to help force C99-correctness during compilation.
# Under strict compilation modes, variadic macro arguments can't be empty.
# However, variadic function arguments can be. Using a function therefore lets
# us statically check that at least one (string) argument was passed,
# independent of the compilation flags.
UNUSED_ATTR: "INLINE_KEYWORD" = None
def _force_has_format_string(format, *args) -> None:
    format

#
# Ignore: this is an internal helper.
#
# We want to force this function invocation to be syntactically correct, but
# we don't want to force runtime evaluation of its arguments.
_FORCE_HAS_FORMAT_STRING = lambda ...: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if 0:
    { \
_force_has_format_string(__VA_ARGS__); \
\
while 0:

    ERR_QUOTE = lambda str: #str

    #
    # Return the specified error if the condition evaluates to true.
    #
    # In debug modes, prints additional information.
    # In order to do that (particularly, printing the conditional that failed),
    # this can't just wrap RETURN_ERROR().
    RETURN_ERROR_IF = lambda cond, err, ...: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if cond:
    { \
RAWLOG(3, "%s:%d: ERROR!: check %s failed, returning %s", \ __FILE__, __LINE__, ERR_QUOTE(cond), ERR_QUOTE(ERROR(err))); \
_FORCE_HAS_FORMAT_STRING(__VA_ARGS__); \
RAWLOG(3, ": " __VA_ARGS__); \
RAWLOG(3, "\n"); \
return ERROR(err); \
\
while 0:

    #
    # Unconditionally return the specified error.
    #
    # In debug modes, prints additional information.
    RETURN_ERROR = lambda err, ...: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
RAWLOG(3, "%s:%d: ERROR!: unconditional check failed, returning %s", \ __FILE__, __LINE__, ERR_QUOTE(ERROR(err))); \
_FORCE_HAS_FORMAT_STRING(__VA_ARGS__); \
RAWLOG(3, ": " __VA_ARGS__); \
RAWLOG(3, "\n"); \
return ERROR(err); \
while 0:

    #
    # If the provided expression evaluates to an error code, returns that error code.
    #
    # In debug modes, prints additional information.
    FORWARD_IF_ERROR = lambda err, ...: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
size_t const err_code = (err); \
if ERR_isError(err_code):
    { \
RAWLOG(3, "%s:%d: ERROR!: forwarding error in %s: %s", \ __FILE__, __LINE__, ERR_QUOTE(err), ERR_getErrorName(err_code)); \
_FORCE_HAS_FORMAT_STRING(__VA_ARGS__); \
RAWLOG(3, ": " __VA_ARGS__); \
RAWLOG(3, "\n"); \
return err_code
\
\
while 0:
    pass  # TODO(snake): port the rest of this

    # #endif /* ERROR_H_MODULE */
