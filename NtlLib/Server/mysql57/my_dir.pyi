# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_dir.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_dir.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2013, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MY_DIR_H  (preprocessor? i barely know her)
MY_DIR_H = True

from my_global import *  # noqa: F403 (it is fine)

import sys.stat  # surely this is on PyPI

# #ifdef	__cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # Defines for my_dir and my_stat

    # #ifdef _WIN32
    S_IROTH = _S_IREAD
    S_IFIFO = _S_IFIFO
    # #endif

    MY_S_IFMT = S_IFMT /* type of file */
    MY_S_IFDIR = S_IFDIR /* directory */
    MY_S_IFCHR = S_IFCHR /* character special */
    MY_S_IFBLK = S_IFBLK /* block special */
    MY_S_IFREG = S_IFREG /* regular */
    MY_S_IFIFO = S_IFIFO /* fifo */
    MY_S_ISUID = S_ISUID /* set user id on execution */
    MY_S_ISGID = S_ISGID /* set group id on execution */
    MY_S_ISVTX = S_ISVTX /* save swapped text even after use */
    MY_S_IREAD = S_IREAD /* read permission, owner */
    MY_S_IWRITE = S_IWRITE /* write permission, owner */
    MY_S_IEXEC = S_IEXEC /* execute/search permission, owner */

    MY_S_ISDIR = lambda m: (((m) & MY_S_IFMT) == MY_S_IFDIR)
    MY_S_ISCHR = lambda m: (((m) & MY_S_IFMT) == MY_S_IFCHR)
    MY_S_ISBLK = lambda m: (((m) & MY_S_IFMT) == MY_S_IFBLK)
    MY_S_ISREG = lambda m: (((m) & MY_S_IFMT) == MY_S_IFREG)
    MY_S_ISFIFO = lambda m: (((m) & MY_S_IFMT) == MY_S_IFIFO)

    MY_DONT_SORT = 512 /* my_lib; Don't sort files */
    MY_WANT_STAT = 1024 /* my_lib; stat files */

    # typedefs for my_dir & my_stat

    # #if(_MSC_VER)
    MY_STAT = struct _stati64 /* 64 bit file size */
    # #else
    MY_STAT = struct stat /* Orginal struct have what we need */
    # #endif

    # Struct describing one file returned from my_dir
    @dataclass  # was a struct
    class fileinfo:
        self.name: "char" = None
        self.mystat: "MY_STAT" = None

    # typedef struct st_my_dir	/* Struct returned from my_dir */
    if True:  # scoped block (python does not have those, so here is an if)
        #
        # These members are just copies of parts of DYNAMIC_ARRAY structure,
        # which is allocated right after the end of MY_DIR structure (MEM_ROOT for storing names is also resides there). We've left them here because
        # we don't want to change code that uses my_dir.
        struct fileinfo *dir_entry
        number_off_files: "uint" = None

    extern MY_DIR *my_dir(const char *path,myf MyFlags)
    extern void my_dirend(MY_DIR *buffer)
    extern MY_STAT *my_stat(const char *path, MY_STAT *stat_area, myf my_flags)
    extern int my_fstat(int filenr, MY_STAT *stat_area, myf MyFlags)

    # #ifdef	__cplusplus
# #endif

# #endif /* MY_DIR_H */
