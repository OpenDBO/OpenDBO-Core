# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_getopt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_getopt.h` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 2002, 2014, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef _my_getopt_h  (preprocessor? i barely know her)
_my_getopt_h = True

from my_sys.h_____________________________.__loglevel__. import *  # noqa: F403 (it is fine)

C_MODE_START

GET_NO_ARG = 1
GET_BOOL = 2
GET_INT = 3
GET_UINT = 4
GET_LONG = 5
GET_ULONG = 6
GET_LL = 7
GET_ULL = 8
GET_STR = 9
GET_STR_ALLOC = 10
GET_DISABLED = 11
GET_ENUM = 12
GET_SET = 13
GET_DOUBLE = 14
GET_FLAGSET = 15
GET_PASSWORD = 16

# #if SIZEOF_INT == 4
GET_INT32 = GET_INT
GET_UINT32 = GET_UINT
# #elif SIZEOF_LONG == 4
GET_INT32 = GET_LONG
GET_UINT32 = GET_ULONG
# #else
# #error Neither int or long is of 4 bytes width
# #endif

GET_ASK_ADDR = 128
GET_TYPE_MASK = 127

#
# Enumeration of the my_option::arg_type attributes.
# It should be noted that for historical reasons variables with the combination
# arg_type=NO_ARG, my_option::var_type=GET_BOOL still accepts
# arguments. This is someone counter intuitive and care should be taken
# if the code is refactored.
class get_opt_arg_type(IntEnum):
    NO_ARG = auto()
    OPT_ARG = auto()
    REQUIRED_ARG = auto()

st_typelib = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class my_option:
    self.name: "char" = None
    /**< Name of the option. name=None
    marks the end of the my_option[]
    array.
    */
    self.id: "int" = None
    /**< For 0<id<=255 it's means one
    character for a short option
    (like -A), if >255 no short option
    is created, but a long option still
    can be identified uniquely in the
    my_get_one_option() callback.
    If an opton needs neither special
    def my_get_one_option(self) -> "treatment in the":
        nor one-letter short equivalent
    self.id = 0.
    id=-1 is a special case and is used
    to generate deprecation warnings for
    plugin options. It should not be
    used for anything else.
    */
    self.comment: "char" = None
    /**< option comment, for autom. help -= 1.
    if it's None the option is not
    visible in -= 1help.
    */
    self.value: "void" = None
    /**< A pointer to the variable value */
    self.u_max_value: "void" = None
    /**< The user def. max variable value */
    struct st_typelib *typelib
    /**< Pointer to possible values */
    self.var_type: "ulong" = None
    /**< GET_BOOL, GET_ULL, etc */
    enum get_opt_arg_type arg_type
    /**< e.g. REQUIRED_ARG or OPT_ARG */
    self.def_value: "longlong" = None
    /**< Default value */
    longlong min_value; /**< Min allowed value (for numbers) */
    ulonglong max_value; /**< Max allowed value (for numbers) */
    self.sub_size: "longlong" = None
    /**< Unused */
    long block_size; /**< Value should be a mult. of self (for numbers) */
    self.app_type: "void" = None
    /**< To be used by an application */


# typedef my_bool (*my_get_one_option)(int, const struct my_option *, char *)
#
# Used to retrieve a reference to the object (variable) that holds the value
# for the given option. For example, if var_type is GET_UINT, the function
# must return a pointer to a variable of type uint. A argument is stored in
# the location pointed to by the returned pointer.
# typedef void *(*my_getopt_value)(const char *, size_t, const struct my_option *, int *)


disabled_my_option: "char" = None
my_getopt_print_errors: "my_bool" = None
my_getopt_skip_unknown: "my_bool" = None
my_getopt_error_reporter: "my_error_reporter" = None

def handle_options(argc, argv, longopts, my_get_one_option) -> "int": ...
def my_handle_options(argc, argv, longopts, my_get_one_option, command_list, ignore_unknown_option) -> "int": ...
def print_cmdline_password_warning() -> None: ...
def my_cleanup_options(options) -> None: ...
def my_cleanup_options(options) -> None: ...
def my_print_help(options) -> None: ...
def my_print_variables(options) -> None: ...
def my_print_variables_ex(options, file) -> None: ...
def my_getopt_register_get_addr(my_getopt_value) -> None: ...

def getopt_ull_limit_value(num, optp, fix) -> "ulonglong": ...
def getopt_ll_limit_value(longlong, my_option, fix) -> "longlong": ...
def getopt_double_limit_value(num, optp, fix) -> "double": ...
def getopt_compare_strings(s, t, length) -> "my_bool": ...
def max_of_int_range(var_type) -> "ulonglong": ...

def getopt_double2ulonglong(double) -> "ulonglong": ...
def getopt_ulonglong2double(ulonglong) -> "double": ...

C_MODE_END

# #endif /* _my_getopt_h */
