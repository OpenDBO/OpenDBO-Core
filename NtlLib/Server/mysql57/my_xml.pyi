# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_xml.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_xml.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2012, Oracle and/or its affiliates. All rights reserved.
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
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA


# #ifndef _my_xml_h  (preprocessor? i barely know her)
_my_xml_h = True

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif


    MY_XML_OK = 0
    MY_XML_ERROR = 1

    #
    # A flag whether to use absolute tag names in call-back functions,
    # like "a", "a.b" and "a.b.c" (used in character set file parser),
    # or relative names like "a", "b" and "c".
    MY_XML_FLAG_RELATIVE_NAMES = 1

    #
    # A flag whether to skip normilization of text values before calling
    # call-back functions: i.e. skip leading/trailing spaces,
    # \r, \n, \t characters.
    MY_XML_FLAG_SKIP_TEXT_NORMALIZATION = 2

    class my_xml_node_type(IntEnum):
        MY_XML_NODE_TAG = auto()
        /* can have TAG = auto()
        ATTR and TEXT children */ = auto()
        MY_XML_NODE_ATTR = auto()
        /* can have TEXT children               */ = auto()
        MY_XML_NODE_TEXT   /* cannot have children                 */ = auto()

    @dataclass  # was a struct
    class xml_stack_st:
        self.flags: "int" = None
        enum my_xml_node_type current_node_type
        self.errstr = [None] * 128  # was char[128]

        # struct  (no idea what this block is)
        if True:
            static_buffer = [None] * 128  # was char[128]
            buffer: "char" = None
            buffer_size: "size_t" = None
            start: "char" = None
            end: "char" = None

        self.beg: "char" = None
        self.cur: "char" = None
        self.end: "char" = None
        self.user_data: "void" = None
        int (*enter)(struct xml_stack_st *st,const char *val, size_t len)
        int (*value)(struct xml_stack_st *st,const char *val, size_t len)
        int (*leave_xml)(struct xml_stack_st *st,const char *val, size_t len)

    void my_xml_parser_create(MY_XML_PARSER *st)
    void my_xml_parser_free(MY_XML_PARSER *st)
    int my_xml_parse(MY_XML_PARSER *st,const char *str, size_t len)

    void my_xml_set_value_handler(MY_XML_PARSER *st, int (*)(MY_XML_PARSER *, const char *, size_t len))
    void my_xml_set_enter_handler(MY_XML_PARSER *st, int (*)(MY_XML_PARSER *, const char *, size_t len))
    void my_xml_set_leave_handler(MY_XML_PARSER *st, int (*)(MY_XML_PARSER *, const char *, size_t len))
    void my_xml_set_user_data(MY_XML_PARSER *st, void *)

    size_t my_xml_error_pos(MY_XML_PARSER *st)
    uint my_xml_error_lineno(MY_XML_PARSER *st)

    const char *my_xml_error_string(MY_XML_PARSER *st)

    # #ifdef	__cplusplus
# #endif

# #endif /* _my_xml_h */
