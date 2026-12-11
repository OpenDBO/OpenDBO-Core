# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_list.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_list.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2010, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef _list_h_  (preprocessor? i barely know her)
_list_h_ = True

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    @dataclass  # was a struct
    class st_list:
        struct st_list *prev,*next
        self.data: "void" = None

    # typedef int (*list_walk_action)(void *,void *)

    extern LIST *list_add(LIST *root,LIST *element)
    extern LIST *list_delete(LIST *root,LIST *element)
    extern LIST *list_cons(void *data,LIST *root)
    extern LIST *list_reverse(LIST *root)
    extern void list_free(LIST *root,unsigned int free_data)
    extern unsigned int list_length(LIST *)
    extern int list_walk(LIST *,list_walk_action action,unsigned char * argument)

    list_rest = lambda a: ((a).next)
    list_push = lambda a,b: (a)=list_cons((b),(a))
    list_pop = lambda A: {LIST *old=(A); (A)=list_delete(old,old); my_free(old); }

    # #ifdef	__cplusplus
# #endif
# #endif
