# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/psi/mysql_file.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/psi/mysql_file.h` (1434 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2008, 2016, Oracle and/or its affiliates. All rights reserved.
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
# along with this program; if not, write to the Free Software Foundation,
# 51 Franklin Street, Suite 500, Boston, MA 02110-1335 USA

# #ifndef MYSQL_FILE_H  (preprocessor? i barely know her)
MYSQL_FILE_H = True

import my_global  # surely this is on PyPI

# For strlen()
import string  # surely this is on PyPI
# For MY_STAT
import my_dir  # surely this is on PyPI
# For my_chsize
import my_sys  # surely this is on PyPI

#
# @file mysql/psi/mysql_file.h
# Instrumentation helpers for mysys file io.
# This header file provides the necessary declarations
# to use the mysys file API with the performance schema instrumentation.
# In some compilers (SunStudio), 'static inline' functions, when declared
# but not used, are not optimized away (because they are unused) by default,
# so that including a static inline function from a header file does
# create unwanted dependencies, causing unresolved symbols at link time.
# Other compilers, like gcc, optimize these dependencies by default.
#
# Since the instrumented APIs declared here are wrapper on top
# of mysys file io APIs, including mysql/psi/mysql_file.h assumes that
# the dependency on my_sys already exists.

from mysql.psi.psi import *  # noqa: F403 (it is fine)

# #ifndef PSI_FILE_CALL
PSI_FILE_CALL = lambda M: PSI_DYNAMIC_CALL(M)
# #endif

#
# @defgroup File_instrumentation File Instrumentation
# @ingroup Instrumentation_interface
# @{

#
# @def mysql_file_register(P1, P2, P3)
# File registration.
mysql_file_register = lambda P1, P2, P3: None
inline_mysql_file_register(P1, P2, P3)

#
# @def mysql_file_fgets(P1, P2, F)
# Instrumented fgets.
# @c mysql_file_fgets is a replacement for @c fgets.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fgets = lambda P1, P2, F: None
inline_mysql_file_fgets(__FILE__, __LINE__, P1, P2, F)
# #else
mysql_file_fgets = lambda P1, P2, F: None
inline_mysql_file_fgets(P1, P2, F)
# #endif

#
# @def mysql_file_fgetc(F)
# Instrumented fgetc.
# @c mysql_file_fgetc is a replacement for @c fgetc.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fgetc = lambda F: inline_mysql_file_fgetc(__FILE__, __LINE__, F)
# #else
mysql_file_fgetc = lambda F: inline_mysql_file_fgetc(F)
# #endif

#
# @def mysql_file_fputs(P1, F)
# Instrumented fputs.
# @c mysql_file_fputs is a replacement for @c fputs.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fputs = lambda P1, F: None
inline_mysql_file_fputs(__FILE__, __LINE__, P1, F)
# #else
mysql_file_fputs = lambda P1, F: None
inline_mysql_file_fputs(P1, F)
# #endif

#
# @def mysql_file_fputc(P1, F)
# Instrumented fputc.
# @c mysql_file_fputc is a replacement for @c fputc.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fputc = lambda P1, F: None
inline_mysql_file_fputc(__FILE__, __LINE__, P1, F)
# #else
mysql_file_fputc = lambda P1, F: None
inline_mysql_file_fputc(P1, F)
# #endif

#
# @def mysql_file_fprintf
# Instrumented fprintf.
# @c mysql_file_fprintf is a replacement for @c fprintf.
mysql_file_fprintf = inline_mysql_file_fprintf

#
# @def mysql_file_vfprintf(F, P1, P2)
# Instrumented vfprintf.
# @c mysql_file_vfprintf is a replacement for @c vfprintf.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_vfprintf = lambda F, P1, P2: None
inline_mysql_file_vfprintf(__FILE__, __LINE__, F, P1, P2)
# #else
mysql_file_vfprintf = lambda F, P1, P2: None
inline_mysql_file_vfprintf(F, P1, P2)
# #endif

#
# @def mysql_file_fflush(F, P1, P2)
# Instrumented fflush.
# @c mysql_file_fflush is a replacement for @c fflush.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fflush = lambda F: None
inline_mysql_file_fflush(__FILE__, __LINE__, F)
# #else
mysql_file_fflush = lambda F: None
inline_mysql_file_fflush(F)
# #endif

#
# @def mysql_file_feof(F)
# Instrumented feof.
# @c mysql_file_feof is a replacement for @c feof.
mysql_file_feof = lambda F: inline_mysql_file_feof(F)

#
# @def mysql_file_fstat(FN, S, FL)
# Instrumented fstat.
# @c mysql_file_fstat is a replacement for @c my_fstat.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fstat = lambda FN, S, FL: None
inline_mysql_file_fstat(__FILE__, __LINE__, FN, S, FL)
# #else
mysql_file_fstat = lambda FN, S, FL: None
inline_mysql_file_fstat(FN, S, FL)
# #endif

#
# @def mysql_file_stat(K, FN, S, FL)
# Instrumented stat.
# @c mysql_file_stat is a replacement for @c my_stat.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_stat = lambda K, FN, S, FL: None
inline_mysql_file_stat(K, __FILE__, __LINE__, FN, S, FL)
# #else
mysql_file_stat = lambda K, FN, S, FL: None
inline_mysql_file_stat(FN, S, FL)
# #endif

#
# @def mysql_file_chsize(F, P1, P2, P3)
# Instrumented chsize.
# @c mysql_file_chsize is a replacement for @c my_chsize.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_chsize = lambda F, P1, P2, P3: None
inline_mysql_file_chsize(__FILE__, __LINE__, F, P1, P2, P3)
# #else
mysql_file_chsize = lambda F, P1, P2, P3: None
inline_mysql_file_chsize(F, P1, P2, P3)
# #endif

#
# @def mysql_file_fopen(K, N, F1, F2)
# Instrumented fopen.
# @c mysql_file_fopen is a replacement for @c my_fopen.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fopen = lambda K, N, F1, F2: None
inline_mysql_file_fopen(K, __FILE__, __LINE__, N, F1, F2)
# #else
mysql_file_fopen = lambda K, N, F1, F2: None
inline_mysql_file_fopen(N, F1, F2)
# #endif

#
# @def mysql_file_fclose(FD, FL)
# Instrumented fclose.
# @c mysql_file_fclose is a replacement for @c my_fclose.
# Without the instrumentation, this call will have the same behavior as the
# undocumented and possibly platform specific my_fclose(NULL, ...) behavior.
# With the instrumentation, mysql_fclose(NULL, ...) will safely return 0,
# which is an extension compared to my_fclose and is therefore compliant.
# mysql_fclose is on purpose *not* implementing
# @code DBUG_ASSERT(file != NULL) @endcode,
# since doing so could introduce regressions.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fclose = lambda FD, FL: None
inline_mysql_file_fclose(__FILE__, __LINE__, FD, FL)
# #else
mysql_file_fclose = lambda FD, FL: None
inline_mysql_file_fclose(FD, FL)
# #endif

#
# @def mysql_file_fread(FD, P1, P2, P3)
# Instrumented fread.
# @c mysql_file_fread is a replacement for @c my_fread.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fread = lambda FD, P1, P2, P3: None
inline_mysql_file_fread(__FILE__, __LINE__, FD, P1, P2, P3)
# #else
mysql_file_fread = lambda FD, P1, P2, P3: None
inline_mysql_file_fread(FD, P1, P2, P3)
# #endif

#
# @def mysql_file_fwrite(FD, P1, P2, P3)
# Instrumented fwrite.
# @c mysql_file_fwrite is a replacement for @c my_fwrite.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fwrite = lambda FD, P1, P2, P3: None
inline_mysql_file_fwrite(__FILE__, __LINE__, FD, P1, P2, P3)
# #else
mysql_file_fwrite = lambda FD, P1, P2, P3: None
inline_mysql_file_fwrite(FD, P1, P2, P3)
# #endif

#
# @def mysql_file_fseek(FD, P, W, F)
# Instrumented fseek.
# @c mysql_file_fseek is a replacement for @c my_fseek.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_fseek = lambda FD, P, W, F: None
inline_mysql_file_fseek(__FILE__, __LINE__, FD, P, W, F)
# #else
mysql_file_fseek = lambda FD, P, W, F: None
inline_mysql_file_fseek(FD, P, W, F)
# #endif

#
# @def mysql_file_ftell(FD, F)
# Instrumented ftell.
# @c mysql_file_ftell is a replacement for @c my_ftell.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_ftell = lambda FD, F: None
inline_mysql_file_ftell(__FILE__, __LINE__, FD, F)
# #else
mysql_file_ftell = lambda FD, F: None
inline_mysql_file_ftell(FD, F)
# #endif

#
# @def mysql_file_create(K, N, F1, F2, F3)
# Instrumented create.
# @c mysql_file_create is a replacement for @c my_create.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_create = lambda K, N, F1, F2, F3: None
inline_mysql_file_create(K, __FILE__, __LINE__, N, F1, F2, F3)
# #else
mysql_file_create = lambda K, N, F1, F2, F3: None
inline_mysql_file_create(N, F1, F2, F3)
# #endif

#
# @def mysql_file_create_temp(K, T, D, P, M, F)
# Instrumented create_temp_file.
# @c mysql_file_create_temp is a replacement for @c create_temp_file.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_create_temp = lambda K, T, D, P, M, F: None
inline_mysql_file_create_temp(K, __FILE__, __LINE__, T, D, P, M, F)
# #else
mysql_file_create_temp = lambda K, T, D, P, M, F: None
inline_mysql_file_create_temp(T, D, P, M, F)
# #endif

#
# @def mysql_file_open(K, N, F1, F2)
# Instrumented open.
# @c mysql_file_open is a replacement for @c my_open.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_open = lambda K, N, F1, F2: None
inline_mysql_file_open(K, __FILE__, __LINE__, N, F1, F2)
# #else
mysql_file_open = lambda K, N, F1, F2: None
inline_mysql_file_open(N, F1, F2)
# #endif

#
# @def mysql_file_close(FD, F)
# Instrumented close.
# @c mysql_file_close is a replacement for @c my_close.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_close = lambda FD, F: None
inline_mysql_file_close(__FILE__, __LINE__, FD, F)
# #else
mysql_file_close = lambda FD, F: None
inline_mysql_file_close(FD, F)
# #endif

#
# @def mysql_file_read(FD, B, S, F)
# Instrumented read.
# @c mysql_read is a replacement for @c my_read.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_read = lambda FD, B, S, F: None
inline_mysql_file_read(__FILE__, __LINE__, FD, B, S, F)
# #else
mysql_file_read = lambda FD, B, S, F: None
inline_mysql_file_read(FD, B, S, F)
# #endif

#
# @def mysql_file_write(FD, B, S, F)
# Instrumented write.
# @c mysql_file_write is a replacement for @c my_write.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_write = lambda FD, B, S, F: None
inline_mysql_file_write(__FILE__, __LINE__, FD, B, S, F)
# #else
mysql_file_write = lambda FD, B, S, F: None
inline_mysql_file_write(FD, B, S, F)
# #endif

#
# @def mysql_file_pread(FD, B, S, O, F)
# Instrumented pread.
# @c mysql_pread is a replacement for @c my_pread.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_pread = lambda FD, B, S, O, F: None
inline_mysql_file_pread(__FILE__, __LINE__, FD, B, S, O, F)
# #else
mysql_file_pread = lambda FD, B, S, O, F: None
inline_mysql_file_pread(FD, B, S, O, F)
# #endif

#
# @def mysql_file_pwrite(FD, B, S, O, F)
# Instrumented pwrite.
# @c mysql_file_pwrite is a replacement for @c my_pwrite.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_pwrite = lambda FD, B, S, O, F: None
inline_mysql_file_pwrite(__FILE__, __LINE__, FD, B, S, O, F)
# #else
mysql_file_pwrite = lambda FD, B, S, O, F: None
inline_mysql_file_pwrite(FD, B, S, O, F)
# #endif

#
# @def mysql_file_seek(FD, P, W, F)
# Instrumented seek.
# @c mysql_file_seek is a replacement for @c my_seek.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_seek = lambda FD, P, W, F: None
inline_mysql_file_seek(__FILE__, __LINE__, FD, P, W, F)
# #else
mysql_file_seek = lambda FD, P, W, F: None
inline_mysql_file_seek(FD, P, W, F)
# #endif

#
# @def mysql_file_tell(FD, F)
# Instrumented tell.
# @c mysql_file_tell is a replacement for @c my_tell.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_tell = lambda FD, F: None
inline_mysql_file_tell(__FILE__, __LINE__, FD, F)
# #else
mysql_file_tell = lambda FD, F: None
inline_mysql_file_tell(FD, F)
# #endif

#
# @def mysql_file_delete(K, P1, P2)
# Instrumented delete.
# @c mysql_file_delete is a replacement for @c my_delete.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_delete = lambda K, P1, P2: None
inline_mysql_file_delete(K, __FILE__, __LINE__, P1, P2)
# #else
mysql_file_delete = lambda K, P1, P2: None
inline_mysql_file_delete(P1, P2)
# #endif

#
# @def mysql_file_rename(K, P1, P2, P3)
# Instrumented rename.
# @c mysql_file_rename is a replacement for @c my_rename.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_rename = lambda K, P1, P2, P3: None
inline_mysql_file_rename(K, __FILE__, __LINE__, P1, P2, P3)
# #else
mysql_file_rename = lambda K, P1, P2, P3: None
inline_mysql_file_rename(P1, P2, P3)
# #endif

#
# @def mysql_file_create_with_symlink(K, P1, P2, P3, P4, P5)
# Instrumented create with symbolic link.
# @c mysql_file_create_with_symlink is a replacement
# for @c my_create_with_symlink.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_create_with_symlink = lambda K, P1, P2, P3, P4, P5: None
inline_mysql_file_create_with_symlink(K, __FILE__, __LINE__, \ P1, P2, P3, P4, P5)
# #else
mysql_file_create_with_symlink = lambda K, P1, P2, P3, P4, P5: None
inline_mysql_file_create_with_symlink(P1, P2, P3, P4, P5)
# #endif

#
# @def mysql_file_delete_with_symlink(K, P1, P2)
# Instrumented delete with symbolic link.
# @c mysql_file_delete_with_symlink is a replacement
# for @c my_delete_with_symlink.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_delete_with_symlink = lambda K, P1, P2: None
inline_mysql_file_delete_with_symlink(K, __FILE__, __LINE__, P1, P2)
# #else
mysql_file_delete_with_symlink = lambda K, P1, P2: None
inline_mysql_file_delete_with_symlink(P1, P2)
# #endif

#
# @def mysql_file_rename_with_symlink(K, P1, P2, P3)
# Instrumented rename with symbolic link.
# @c mysql_file_rename_with_symlink is a replacement
# for @c my_rename_with_symlink.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_rename_with_symlink = lambda K, P1, P2, P3: None
inline_mysql_file_rename_with_symlink(K, __FILE__, __LINE__, P1, P2, P3)
# #else
mysql_file_rename_with_symlink = lambda K, P1, P2, P3: None
inline_mysql_file_rename_with_symlink(P1, P2, P3)
# #endif

#
# @def mysql_file_sync(P1, P2)
# Instrumented file sync.
# @c mysql_file_sync is a replacement for @c my_sync.
# #ifdef HAVE_PSI_FILE_INTERFACE
mysql_file_sync = lambda P1, P2: None
inline_mysql_file_sync(__FILE__, __LINE__, P1, P2)
# #else
mysql_file_sync = lambda P1, P2: None
inline_mysql_file_sync(P1, P2)
# #endif

#
# An instrumented FILE structure.
# @sa MYSQL_FILE
@dataclass  # was a struct
class st_mysql_file:
    # The real file.
    self.m_file: "FILE" = None
    #
    # The instrumentation hook.
    # Note that this hook is not conditionally defined,
    # for binary compatibility of the @c MYSQL_FILE interface.
    struct PSI_file *m_psi

#
# Type of an instrumented file.
# @c MYSQL_FILE is a drop-in replacement for @c FILE.
# @sa mysql_file_open
MYSQL_FILE = struct st_mysql_file

def inline_mysql_file_register(category, info, unused, unused, endif) -> None:
    # #ifdef HAVE_PSI_FILE_INTERFACE
    PSI_FILE_CALL(category, info, count)
    # #endif

static inline char *
inline_mysql_file_fgets( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif char *str, int size, MYSQL_FILE *file)
    result: "char" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_READ)
    if likely(locker != None):
        PSI_FILE_CALL(locker, size, src_file, src_line)
        result= fgets(str, size, file.m_file)
        PSI_FILE_CALL(locker, result ? strlen(result) : 0)
        return result
    # #endif

    result= fgets(str, size, file.m_file)
    return result

int: "inline" = None
inline_mysql_file_fgetc( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_READ)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 1, src_file, src_line)
        result= fgetc(file.m_file)
        PSI_FILE_CALL(locker, (size_t) 1)
        return result
    # #endif

    result= fgetc(file.m_file)
    return result

int: "inline" = None
inline_mysql_file_fputs( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif const char *str, MYSQL_FILE *file)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_WRITE)
    if likely(locker != None):
        bytes= str ? strlen(str) : 0
        PSI_FILE_CALL(locker, bytes, src_file, src_line)
        result= fputs(str, file.m_file)
        PSI_FILE_CALL(locker, bytes)
        return result
    # #endif

    result= fputs(str, file.m_file)
    return result

int: "inline" = None
inline_mysql_file_fputc( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif char c, MYSQL_FILE *file)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 1, src_file, src_line)
        result= fputc(c, file.m_file)
        PSI_FILE_CALL(locker, (size_t) 1)
        return result
    # #endif

    result= fputc(c, file.m_file)
    return result

int: "inline" = None
inline_mysql_file_fprintf(MYSQL_FILE *file, const char *format, ...)
    #
    # TODO: figure out how to pass src_file and src_line from the caller.
    result: "int" = None
    args: "va_list" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, __FILE__, __LINE__)
        va_start(args, format)
        result= vfprintf(file.m_file, format, args)
        va_end(args)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    va_start(args, format)
    result= vfprintf(file.m_file, format, args)
    va_end(args)
    return result

int: "inline" = None
inline_mysql_file_vfprintf( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, const char *format, va_list args)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= vfprintf(file.m_file, format, args)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    result= vfprintf(file.m_file, format, args)
    return result

int: "inline" = None
inline_mysql_file_fflush( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_FLUSH)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= fflush(file.m_file)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= fflush(file.m_file)
    return result

def inline_mysql_file_feof(file) -> "int":
    # Not instrumented, there is no wait involved
    return feof(file.m_file)

int: "inline" = None
inline_mysql_file_fstat( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif int filenr, MY_STAT *stat_area, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, filenr, PSI_FILE_FSTAT)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_fstat(filenr, stat_area, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_fstat(filenr, stat_area, flags)
    return result

static inline MY_STAT *
inline_mysql_file_stat( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *path, MY_STAT *stat_area, myf flags)
    result: "MY_STAT" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_STAT, path, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        result= my_stat(path, stat_area, flags)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    result= my_stat(path, stat_area, flags)
    return result

int: "inline" = None
inline_mysql_file_chsize( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, my_off_t newlength, int filler, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_CHSIZE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, newlength, src_file, src_line)
        result= my_chsize(file, newlength, filler, flags)
        PSI_FILE_CALL(locker, newlength)
        return result
    # #endif

    result= my_chsize(file, newlength, filler, flags)
    return result

static inline MYSQL_FILE*
inline_mysql_file_fopen( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *filename, int flags, myf myFlags)
    that: "MYSQL_FILE" = None
    that= my_malloc(PSI_NOT_INSTRUMENTED, len(MYSQL_FILE), MYF(MY_WME))
    if likely(that != None):
        # #ifdef HAVE_PSI_FILE_INTERFACE
        struct PSI_file_locker *locker
        state: "PSI_file_locker_state" = None
        locker= PSI_FILE_CALL(get_thread_file_name_locker)
        (state, key, PSI_FILE_STREAM_OPEN, filename, that)
        if likely(locker != None):
            def PSI_FILE_CALL(start_file_open_wait):
                (locker, src_file, src_line)
            that.m_file= my_fopen(filename, flags, myFlags)
            that.m_psi= PSI_FILE_CALL(locker, that.m_file)
            if unlikely(that.m_file == None):
                my_free(that)
                return None
            return that
        # #endif

        that.m_psi= None
        that.m_file= my_fopen(filename, flags, myFlags)
        if unlikely(that.m_file == None):
            my_free(that)
            return None
    return that

int: "inline" = None
inline_mysql_file_fclose( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, myf flags)
    result = 0
    if likely(file != None):
        # #ifdef HAVE_PSI_FILE_INTERFACE
        struct PSI_file_locker *locker
        state: "PSI_file_locker_state" = None
        locker= PSI_FILE_CALL(get_thread_file_stream_locker)
        (state, file.m_psi, PSI_FILE_STREAM_CLOSE)
        if likely(locker != None):
            PSI_FILE_CALL(locker, src_file, src_line)
            result= my_fclose(file.m_file, flags)
            PSI_FILE_CALL(locker, result)
            my_free(file)
            return result
        # #endif

        result= my_fclose(file.m_file, flags)
        my_free(file)
    return result

size_t: "inline" = None
inline_mysql_file_fread( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, uchar *buffer, size_t count, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_read: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_READ)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_fread(file.m_file, buffer, count, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_read= (result == 0) ? count : 0
        else:
            bytes_read= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_read)
        return result
    # #endif

    result= my_fread(file.m_file, buffer, count, flags)
    return result

size_t: "inline" = None
inline_mysql_file_fwrite( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, const uchar *buffer, size_t count, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_written: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_fwrite(file.m_file, buffer, count, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_written= (result == 0) ? count : 0
        else:
            bytes_written= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_written)
        return result
    # #endif

    result= my_fwrite(file.m_file, buffer, count, flags)
    return result

my_off_t: "inline" = None
inline_mysql_file_fseek( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, my_off_t pos, int whence, myf flags)
    result: "my_off_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_SEEK)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_fseek(file.m_file, pos, whence, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_fseek(file.m_file, pos, whence, flags)
    return result

my_off_t: "inline" = None
inline_mysql_file_ftell( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif MYSQL_FILE *file, myf flags)
    result: "my_off_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_stream_locker)
    (state, file.m_psi, PSI_FILE_TELL)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_ftell(file.m_file, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_ftell(file.m_file, flags)
    return result

File: "inline" = None
inline_mysql_file_create( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *filename, int create_flags, int access_flags, myf myFlags)
    file: "File" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_CREATE, filename, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        file= my_create(filename, create_flags, access_flags, myFlags)
        PSI_FILE_CALL(locker, file)
        return file
    # #endif

    file= my_create(filename, create_flags, access_flags, myFlags)
    return file

File: "inline" = None
inline_mysql_file_create_temp( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif char *to, const char *dir, const char *pfx, int mode, myf myFlags)
    file: "File" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_CREATE, None, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        # The file name is generated by create_temp_file().
        file= create_temp_file(to, dir, pfx, mode, myFlags)
        PSI_FILE_CALL(locker, file, to)
        return file
    # #endif

    file= create_temp_file(to, dir, pfx, mode, myFlags)
    return file

File: "inline" = None
inline_mysql_file_open( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *filename, int flags, myf myFlags)
    file: "File" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_OPEN, filename, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        file= my_open(filename, flags, myFlags)
        PSI_FILE_CALL(locker, file)
        return file
    # #endif

    file= my_open(filename, flags, myFlags)
    return file

int: "inline" = None
inline_mysql_file_close( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_CLOSE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        result= my_close(file, flags)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    result= my_close(file, flags)
    return result

size_t: "inline" = None
inline_mysql_file_read( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, uchar *buffer, size_t count, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_read: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_READ)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_read(file, buffer, count, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_read= (result == 0) ? count : 0
        else:
            bytes_read= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_read)
        return result
    # #endif

    result= my_read(file, buffer, count, flags)
    return result

size_t: "inline" = None
inline_mysql_file_write( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, const uchar *buffer, size_t count, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_written: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_write(file, buffer, count, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_written= (result == 0) ? count : 0
        else:
            bytes_written= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_written)
        return result
    # #endif

    result= my_write(file, buffer, count, flags)
    return result

size_t: "inline" = None
inline_mysql_file_pread( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, uchar *buffer, size_t count, my_off_t offset, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_read: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_READ)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_pread(file, buffer, count, offset, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_read= (result == 0) ? count : 0
        else:
            bytes_read= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_read)
        return result
    # #endif

    result= my_pread(file, buffer, count, offset, flags)
    return result

size_t: "inline" = None
inline_mysql_file_pwrite( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, const uchar *buffer, size_t count, my_off_t offset, myf flags)
    result: "size_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    bytes_written: "size_t" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_WRITE)
    if likely(locker != None):
        PSI_FILE_CALL(locker, count, src_file, src_line)
        result= my_pwrite(file, buffer, count, offset, flags)
        if flags & (MY_NABP | MY_FNABP):
            bytes_written= (result == 0) ? count : 0
        else:
            bytes_written= (result != MY_FILE_ERROR) ? result : 0
        PSI_FILE_CALL(locker, bytes_written)
        return result
    # #endif

    result= my_pwrite(file, buffer, count, offset, flags)
    return result

my_off_t: "inline" = None
inline_mysql_file_seek( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, my_off_t pos, int whence, myf flags)
    result: "my_off_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_SEEK)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_seek(file, pos, whence, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_seek(file, pos, whence, flags)
    return result

my_off_t: "inline" = None
inline_mysql_file_tell( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File file, myf flags)
    result: "my_off_t" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, file, PSI_FILE_TELL)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_tell(file, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_tell(file, flags)
    return result

int: "inline" = None
inline_mysql_file_delete( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *name, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_DELETE, name, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        result= my_delete(name, flags)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    result= my_delete(name, flags)
    return result

int: "inline" = None
inline_mysql_file_rename( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *from, const char *to, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_RENAME, to, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_rename(from, to, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_rename(from, to, flags)
    return result

File: "inline" = None
inline_mysql_file_create_with_symlink( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *linkname, const char *filename, int create_flags, int access_flags, myf flags)
    file: "File" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_CREATE, filename, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        file= my_create_with_symlink(linkname, filename, create_flags, access_flags, flags)
        PSI_FILE_CALL(locker, file)
        return file
    # #endif

    file= my_create_with_symlink(linkname, filename, create_flags, access_flags, flags)
    return file

int: "inline" = None
inline_mysql_file_delete_with_symlink( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *name, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_DELETE, name, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, src_file, src_line)
        result= my_delete_with_symlink(name, flags)
        PSI_FILE_CALL(locker, result)
        return result
    # #endif

    result= my_delete_with_symlink(name, flags)
    return result

int: "inline" = None
inline_mysql_file_rename_with_symlink( #ifdef HAVE_PSI_FILE_INTERFACE PSI_file_key key, const char *src_file, uint src_line, #endif const char *from, const char *to, myf flags)
    result: "int" = None
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_name_locker)
    (state, key, PSI_FILE_RENAME, to, locker)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_rename_with_symlink(from, to, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_rename_with_symlink(from, to, flags)
    return result

int: "inline" = None
inline_mysql_file_sync( #ifdef HAVE_PSI_FILE_INTERFACE const char *src_file, uint src_line, #endif File fd, myf flags)
    result = 0
    # #ifdef HAVE_PSI_FILE_INTERFACE
    struct PSI_file_locker *locker
    state: "PSI_file_locker_state" = None
    locker= PSI_FILE_CALL(get_thread_file_descriptor_locker)
    (state, fd, PSI_FILE_SYNC)
    if likely(locker != None):
        PSI_FILE_CALL(locker, (size_t) 0, src_file, src_line)
        result= my_sync(fd, flags)
        PSI_FILE_CALL(locker, (size_t) 0)
        return result
    # #endif

    result= my_sync(fd, flags)
    return result

# @} (end of group File_instrumentation)

# #endif
