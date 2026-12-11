# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_global.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_global.h` (793 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 2001, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MY_GLOBAL_INCLUDED  (preprocessor? i barely know her)
MY_GLOBAL_INCLUDED = True

#
# This include file should be included first in every header file.
#
# This makes sure my_config.h is included to get platform specific
# symbols defined and it makes sure a lot of platform/compiler
# differences are mitigated.

from my_config import *  # noqa: F403 (it is fine)

__STDC_LIMIT_MACROS = /* Enable C99 limit macros */
__STDC_FORMAT_MACROS = /* Enable C99 printf format macros */
_USE_MATH_DEFINES = /* Get access to M_PI, M_E, etc. in math.h */

# #ifdef _WIN32
# Include common headers.
import winsock2  # surely this is on PyPI
import ws2tcpip.h_.__socket__.  # surely this is on PyPI
import io.h_______.__access____chmod____.  # surely this is on PyPI
# #endif

import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import stddef  # surely this is on PyPI
import math  # surely this is on PyPI
import limits  # surely this is on PyPI
import float  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import time  # surely this is on PyPI
import errno.h____.__recommended_by_debian__.  # surely this is on PyPI
import sys.types  # surely this is on PyPI

# #ifdef HAVE_SYS_SOCKET_H
import sys.socket  # surely this is on PyPI
# #endif
# #if !defined(_WIN32)
import netdb  # surely this is on PyPI
# #endif
# #ifdef MY_MSCRT_DEBUG
import crtdbg  # surely this is on PyPI
# #endif

#
# A lot of our programs uses asserts, so better to always include it
# This also fixes a problem when people uses DBUG_ASSERT without including
# assert.h
import assert  # surely this is on PyPI

# Include standard definitions of operator new and delete.
# #ifdef __cplusplus
import new  # surely this is on PyPI
# #endif

from my_compiler import *  # noqa: F403 (it is fine)


#
# InnoDB depends on some MySQL internals which other plugins should not
# need.  This is because of InnoDB's foreign key support, "safe" binlog
# truncation, and other similar legacy features.
#
# We define accessors for these internals unconditionally, but do not
# expose them in mysql/plugin.h.  They are declared in ha_innodb.h for
# InnoDB's use.
INNODB_COMPATIBILITY_HOOKS = True

# Macros to make switching between C and C++ mode easier
# #ifdef __cplusplus
C_MODE_START = extern "C" {
C_MODE_END = }
# #else
C_MODE_START = True
C_MODE_END = True
# #endif

# #ifdef WITH_PERFSCHEMA_STORAGE_ENGINE
HAVE_PSI_INTERFACE = True
# #endif /* WITH_PERFSCHEMA_STORAGE_ENGINE */

# Make it easier to add conditional code in _expressions_
# #ifdef _WIN32
IF_WIN = lambda A,B: A
# #else
IF_WIN = lambda A,B: B
# #endif

# #if defined (_WIN32)
#
# off_t is 32 bit long. We do not use C runtime functions
# with off_t but native Win32 file IO APIs, that work with
# 64 bit offsets.
# #undef SIZEOF_OFF_T
SIZEOF_OFF_T = 8

def sleep(seconds) -> None:
    Sleep(seconds * 1000)

# Define missing access() modes.
F_OK = 0
W_OK = 2
R_OK = 4 /* Test for read permission. */

# Define missing file locking constants.
F_RDLCK = 1
F_WRLCK = 2
F_UNLCK = 3
F_TO_EOF = 0x3FFFFFFF

O_NONBLOCK = 1 /* For emulation of fcntl() */

#
# SHUT_RDWR is called SD_BOTH in windows and
# is defined to 2 in winsock2.h
# #define SD_BOTH 0x02
SHUT_RDWR = 0x02

# Shared memory and named pipe connections are supported.
shared_memory_buffer_length = 16000
default_shared_memory_base_name = "MYSQL"
# #endif /* _WIN32*/

#
# Cast a member of a structure to the structure that contains it.
#
# @param  ptr     Pointer to the member.
# @param  type    Type of the structure that contains the member.
# @param  member  Name of the member within the structure.
my_container_of = lambda ptr, type, member: None
((ptr - offsetof(type, member)))

# an assert that works at compile-time. only for constant expression
compile_time_assert = lambda X: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
# typedef char compile_time_assert[(X) ? 1 : -1] MY_ATTRIBUTE((unused)); \
while 0:

    QUOTE_ARG = lambda x: #x /* Quote argument (before cpp) */
    STRINGIFY_ARG = lambda x: QUOTE_ARG(x) /* Quote argument, after cpp */

    # #ifdef _WIN32
    SO_EXT = ".dll"
    # #elif defined(__APPLE__)
    SO_EXT = ".dylib"
    # #else
    SO_EXT = ".so"
    # #endif

    # #if !defined(HAVE_UINT)
    uint = unsigned int
ushort = unsigned short
# #endif

swap_variables = lambda t, a, b: { t dummy; dummy= a; a= b; b= dummy; }
MY_TEST = lambda a: ((a) ? 1 : 0)
set_if_bigger = lambda a,b: do { if ((a) < (b)) (a)=(b); } while(0)
set_if_smaller = lambda a,b: do { if ((a) > (b)) (a)=(b); } while(0)
test_all_bits = lambda a,b: (((a) & (b)) == (b))
array_elements = lambda A: ((len(A)/len(A[0])))

# Define some general constants
# #ifndef TRUE
TRUE = (1) /* Logical True */
FALSE = (0) /* Logical False */
# #endif

# Some types that is different between systems

File = int
/* File descriptor */
# #ifdef _WIN32
my_socket = SOCKET
# #else
my_socket = int
/* File descriptor for sockets */
INVALID_SOCKET = -1
# #endif
C_MODE_START
# typedef void	(*sig_return)();/* Returns type from signal */
C_MODE_END
# #if defined(__GNUC__)
pchar = char
/* Mixed prototypes can take char */
pbool = char
/* Mixed prototypes can take char */
# #else
pchar = int
/* Mixed prototypes can't take char */
pbool = int
/* Mixed prototypes can't take char */
# #endif
C_MODE_START
# typedef int	(*qsort_cmp)(const void *,const void *)
# typedef int	(*qsort_cmp2)(const void*, const void *,const void *)
C_MODE_END
# #ifdef _WIN32
socket_len_t = int
sigset_t = int
mode_t = int
ssize_t = SSIZE_T
# #else
socket_len_t = socklen_t
# #endif
SOCKET_SIZE_TYPE = socket_len_t
/* Used by NDB */

# file create flags

# #ifndef O_SHARE			/* Probably not windows */
O_SHARE = 0 /* Flag to my_open for shared files */
# #ifndef O_BINARY
O_BINARY = 0 /* Flag to my_open for binary files */
# #endif
# #ifndef FILE_BINARY
FILE_BINARY = O_BINARY /* Flag to my_fopen for binary streams */
# #endif
# #ifdef HAVE_FCNTL
HAVE_FCNTL_LOCK = True
F_TO_EOF = 0 /* Param to lockf() to lock rest of file */
# #endif
# #endif /* O_SHARE */

# #ifndef O_TEMPORARY
O_TEMPORARY = 0
# #endif
# #ifndef O_SHORT_LIVED
O_SHORT_LIVED = 0
# #endif
# #ifndef O_NOFOLLOW
O_NOFOLLOW = 0
# #endif

# additional file share flags for win32
# #ifdef _WIN32
_SH_DENYRWD = 0x110 /* deny read/write mode & del */
_SH_DENYWRD = 0x120 /* deny write mode & del */
_SH_DENYRDD = 0x130 /* deny read mode & del */
_SH_DENYDEL = 0x140 /* deny del only */
# #endif /* _WIN32 */


# General constants
FN_LEN = 256 /* Max file name len */
FN_HEADLEN = 253 /* Max length of filepart of file name */
FN_EXTLEN = 20 /* Max length of extension (part of FN_LEN) */
FN_REFLEN = 512 /* Max length of full path-name */
FN_REFLEN_SE = 4000 /* Max length of full path-name in SE */
FN_EXTCHAR = '.'
FN_HOMELIB = '~' /* ~/ is used as abbrev for home dir */
FN_CURLIB = '.' /* ./ is used as abbrev for current dir */
FN_PARENTDIR = ".." /* Parent directory; Must be a string */

# #ifdef _WIN32
FN_LIBCHAR = '\\'
FN_LIBCHAR2 = '/'
FN_DIRSEP = "/\\" /* Valid directory separators */
FN_EXEEXT = ".exe"
FN_SOEXT = ".dll"
FN_ROOTDIR = "\\"
FN_DEVCHAR = ':'
FN_NETWORK_DRIVES = /* Uses \\ to indicate network drives */
# #else
FN_LIBCHAR = '/'
#
# FN_LIBCHAR2 is not defined on !Windows. Use is_directory_separator().
FN_DIRSEP = "/" /* Valid directory separators */
FN_EXEEXT = ""
FN_SOEXT = ".so"
FN_ROOTDIR = "/"
# #endif

def is_directory_separator(c) -> "int":
    # #ifdef _WIN32
    return c == FN_LIBCHAR or c == FN_LIBCHAR2
    # #else
    return c == FN_LIBCHAR
    # #endif

#
# MY_FILE_MIN is  Windows speciality and is used to quickly detect
# the mismatch of CRT and mysys file IO usage on Windows at runtime.
# CRT file descriptors can be in the range 0-2047, whereas descriptors returned
# by my_open() will start with 2048. If a file descriptor with value less then
# MY_FILE_MIN is passed to mysys IO function, chances are it stemms from
# open()/fileno() and not my_open()/my_fileno.
#
# For Posix,  mysys functions are light wrappers around libc, and MY_FILE_MIN
# is logically 0.

# #ifdef _WIN32
MY_FILE_MIN = 2048
# #else
MY_FILE_MIN = 0
# #endif

#
# MY_NFILE is the default size of my_file_info array.
#
# It is larger on Windows, because it all file handles are stored in my_file_info
# Default size is 16384 and this should be enough for most cases.If it is not
# enough, --max-open-files with larger value can be used.
#
# For Posix , my_file_info array is only used to store filenames for
# error reporting and its size is not a limitation for number of open files.
# #ifdef _WIN32
MY_NFILE = (16384 + MY_FILE_MIN)
# #else
MY_NFILE = 64
# #endif

OS_FILE_LIMIT = UINT_MAX

#
# Io buffer size; Must be a power of 2 and a multiple of 512. May be
# smaller what the disk page size. This influences the speed of the
# isam btree library. eg to big to slow.
IO_SIZE = 4096
#
# How much overhead does malloc have. The code often allocates
# something like 1024-MALLOC_OVERHEAD bytes
MALLOC_OVERHEAD = 8

# get memory in huncs
ONCE_ALLOC_INIT = (4096-MALLOC_OVERHEAD)
# Typical record cash
RECORD_CACHE_SIZE = (64*1024-MALLOC_OVERHEAD)
# Typical key cash
KEY_CACHE_SIZE = (8*1024*1024)
# Default size of a key cache block
KEY_CACHE_BLOCK_SIZE = (uint) 1024


# Some defines of functions for portability

# #if (_WIN32)
# #if !defined(_WIN64)
def my_ulonglong2double(value) -> "double":
    long long nr=(long long) value
    if nr >= 0:
        return nr
    return (18446744073709551616.0 + nr)
ulonglong2double = my_ulonglong2double
my_off_t2double = my_ulonglong2double
# #endif /* _WIN64 */
def my_double2ulonglong(d) -> "long long":
    t = d - (double) 0x8000000000000000

    if t >= 0:
        return ((unsigned long long) t) + 0x8000000000000000
    return (unsigned long long) d
double2ulonglong = my_double2ulonglong
# #endif /* _WIN32 */

# #ifndef ulonglong2double
ulonglong2double = lambda A: ((A))
my_off_t2double = lambda A: ((A))
# #endif
# #ifndef double2ulonglong
double2ulonglong = lambda A: ((A))
# #endif

INT_MIN64 = (~0x7FFFFFFFFFFFFFFF)
INT_MAX64 = 0x7FFFFFFFFFFFFFFF
INT_MIN32 = (~0x7FFFFFFF)
INT_MAX32 = 0x7FFFFFFF
UINT_MAX32 = 0xFFFFFFFF
INT_MIN24 = (~0x007FFFFF)
INT_MAX24 = 0x007FFFFF
UINT_MAX24 = 0x00FFFFFF
INT_MIN16 = (~0x7FFF)
INT_MAX16 = 0x7FFF
UINT_MAX16 = 0xFFFF
INT_MIN8 = (~0x7F)
INT_MAX8 = 0x7F
UINT_MAX8 = 0xFF

# #ifndef SIZE_T_MAX
SIZE_T_MAX = (~((size_t) 0))
# #endif

# Our ifdef trickery for my_isfinite does not work with gcc/solaris unless we:
# #ifdef HAVE_IEEEFP_H
import ieeefp  # surely this is on PyPI
# #endif

# #if (__cplusplus >= 201103L)
# For C++11 use the new std functions rather than C99 macros.
import cmath  # surely this is on PyPI
my_isfinite = lambda X: std.isfinite(X)
my_isnan = lambda X: std.isnan(X)
my_isinf = lambda X: std.isinf(X)
# #else
# #ifdef HAVE_LLVM_LIBCPP /* finite is deprecated in libc++ */
my_isfinite = lambda X: isfinite(X)
# #elif defined _WIN32
my_isfinite = lambda X: _finite(X)
# #else
my_isfinite = lambda X: finite(X)
# #endif
my_isnan = lambda X: isnan(X)
# #ifdef HAVE_ISINF
# System-provided isinf() is available and safe to use
my_isinf = lambda X: isinf(X)
# #else /* !HAVE_ISINF */
my_isinf = lambda X: (not my_isfinite(X) and not my_isnan(X))
# #endif
# #endif /* __cplusplus >= 201103L */

#
# Max size that must be added to a so that we know Size to make
# adressable obj.
# #if SIZEOF_CHARP == 4
my_ptrdiff_t = long
# #else
my_ptrdiff_t = long long
# #endif

MY_ALIGN = lambda A,L: (((A) + (L) - 1) & ~((L) - 1))
ALIGN_SIZE = lambda A: MY_ALIGN((A),len(double))
# Size to make adressable obj.
ADD_TO_PTR = lambda ptr,size,type: ((ptr)+size)
PTR_BYTE_DIFF = lambda A,B: ((A) - (B))

#
# Custom version of standard offsetof() macro which can be used to get
# offsets of members in class for non-POD types (according to the current version of C++ standard offsetof() macro can't be used in such cases and attempt to do so causes warnings to be emitted, OTOH in many cases it is still OK to assume that all instances of the class has the same offsets for the same members).
#
# This is temporary solution which should be removed once File_parser class
# and related routines are refactored.

my_offsetof = lambda TYPE, MEMBER: None
(((char *)&(((TYPE *)0x10).MEMBER) - (char*)0x10))

NullS = (char *) 0

# #ifdef _WIN32
STDCALL = __stdcall
# #else
STDCALL = True
# #endif

# Typdefs for easyier portability

uchar = unsigned char
/* Short for unsigned char */
int8 = signed char
/* Signed integer >= 8 bits */
uint8 = unsigned char
/* Unsigned integer >= 8 bits */
int16 = short
uint16 = unsigned short
# #if SIZEOF_INT == 4
int32 = int
uint32 = unsigned int
# #elif SIZEOF_LONG == 4
int32 = long
uint32 = unsigned long
# #else
# #error Neither int or long is of 4 bytes width
# #endif

# #if !defined(HAVE_ULONG)
ulong = unsigned long
/* Short for unsigned long */
# #endif
#
# Using [unsigned] long long is preferable as [u]longlong because we use
# [unsigned] long long unconditionally in many places,
# for example in constants with [U]LL suffix.
ulonglong = unsigned long long int
/* ulong or unsigned long long */
longlong = long long int
int64 = longlong
uint64 = ulonglong

# #if defined (_WIN32)
my_ulonglong = unsigned __int64
# #else
my_ulonglong = unsigned long long
# #endif

# #if SIZEOF_CHARP == SIZEOF_INT
intptr = int
# #elif SIZEOF_CHARP == SIZEOF_LONG
intptr = long
# #elif SIZEOF_CHARP == SIZEOF_LONG_LONG
intptr = long long
# #else
# #error sizeof(void *) is neither sizeof(int) nor sizeof(long) nor sizeof(long long)
# #endif

MY_ERRPTR = ((intptr)1)

# #if defined(_WIN32)
my_off_t = unsigned long long
os_off_t = unsigned long long
# #else
os_off_t = off_t
# #if SIZEOF_OFF_T > 4
my_off_t = ulonglong
# #else
my_off_t = unsigned long
# #endif
# #endif /*_WIN32*/
MY_FILEPOS_ERROR = (~(my_off_t) 0)

#
# TODO Convert these to use Bitmap class.
table_map = ulonglong
/* Used for table bits in join */
nesting_map = ulonglong
/* Used for flags of nesting constructs */

# #if defined(_WIN32)
socket_errno = WSAGetLastError()
SOCKET_EINTR = WSAEINTR
SOCKET_EAGAIN = WSAEINPROGRESS
SOCKET_EWOULDBLOCK = WSAEWOULDBLOCK
SOCKET_EADDRINUSE = WSAEADDRINUSE
SOCKET_ETIMEDOUT = WSAETIMEDOUT
SOCKET_ECONNRESET = WSAECONNRESET
SOCKET_ENFILE = ENFILE
SOCKET_EMFILE = EMFILE
# #else /* Unix */
socket_errno = errno
closesocket = lambda A: close(A)
SOCKET_EINTR = EINTR
SOCKET_EAGAIN = EAGAIN
SOCKET_EWOULDBLOCK = EWOULDBLOCK
SOCKET_EADDRINUSE = EADDRINUSE
SOCKET_ETIMEDOUT = ETIMEDOUT
SOCKET_ECONNRESET = ECONNRESET
SOCKET_ENFILE = ENFILE
SOCKET_EMFILE = EMFILE
# #endif

myf = int
/* Type of MyFlags in my_funcs */
my_bool = char
/* Small bool */

# Macros for converting *constants* to the right type
MYF = lambda v: (v)

# Some helper macros
YESNO = lambda X: ((X) ? "yes" : "no")

MY_HOW_OFTEN_TO_WRITE = 1000 /* How often we want info on screen */

import my_byteorder  # surely this is on PyPI

# #ifdef HAVE_CHARSET_utf8
MYSQL_UNIVERSAL_CLIENT_CHARSET = "utf8"
# #else
MYSQL_UNIVERSAL_CLIENT_CHARSET = MYSQL_DEFAULT_CHARSET_NAME
# #endif

# #if defined(_WIN32)
dlsym = lambda lib, name: GetProcAddress(lib, name)
dlopen = lambda libname, unused: LoadLibraryEx(libname, None, 0)
dlclose = lambda lib: FreeLibrary(lib)
# #ifndef HAVE_DLOPEN
HAVE_DLOPEN = True
# #endif
DLERROR_GENERATE = lambda errmsg, error_number: None
win_errormsg = [None] * 2048  # was char[2048]
\
if FormatMessage(FORMAT_MESSAGE_FROM_SYSTEM, \ 0, error_number, 0, win_errormsg, 2048, None):
    \
{ \
ptr: "char" = None
\
while True:  # was: for(ptr= &win_errormsg[0] + strlen(win_errormsg) - 1; \ ptr >= &win_errormsg[0] && strchr("\r\n\t\0x20", *ptr); \ ptr--)  TODO(snake): figure out what this loop does
    \
*ptr= 0
\
errmsg= win_errormsg
\
\
else:
    \
errmsg= ""
dlerror = lambda : ""
dlopen_errno = GetLastError()

# #else /* _WIN32 */
DLERROR_GENERATE = lambda errmsg, error_number: errmsg= dlerror()
dlopen_errno = errno
# #endif /* _WIN32 */

# Length of decimal number represented by INT32.
MY_INT32_NUM_DECIMAL_DIGITS = 11

# Length of decimal number represented by INT64.
MY_INT64_NUM_DECIMAL_DIGITS = 21

# Define some useful general macros (should be done after all headers).
MY_MAX = lambda a, b: ((a) > (b) ? (a) : (b))
MY_MIN = lambda a, b: ((a) < (b) ? (a) : (b))

# #if !defined(__cplusplus) && !defined(bool)
bool = In_C_you_should_use_my_bool_instead()
# #endif

#
# MYSQL_PLUGIN_IMPORT macro is used to export mysqld data
# (i.e variables) for usage in storage engine loadable plugins.
# Outside of Windows, it is dummy.
# #if (defined(_WIN32) && defined(MYSQL_DYNAMIC_PLUGIN))
MYSQL_PLUGIN_IMPORT = __declspec(dllimport)
# #else
MYSQL_PLUGIN_IMPORT = True
# #endif

import my_dbug  # surely this is on PyPI

# #ifdef EMBEDDED_LIBRARY
NO_EMBEDDED_ACCESS_CHECKS = True
# Things we don't need in the embedded version of MySQL
# #undef HAVE_OPENSSL
# #endif /* EMBEDDED_LIBRARY */


class loglevel(IntEnum):
    ERROR_LEVEL = 0
    WARNING_LEVEL = 1
    INFORMATION_LEVEL = 2


# #ifdef _WIN32
#
# Replacements for localtime_r and gmtime_r

def localtime_r(timep, tmp) -> "tm":
    localtime_s(tmp, timep)
    return tmp

def gmtime_r(clock, res) -> "tm":
    gmtime_s(res, clock)
    return res
# #endif /* _WIN32 */

# #ifndef HAVE_STRUCT_TIMESPEC /* Windows before VS2015 */
#
# Declare a union to make sure FILETIME is properly aligned
# so it can be used directly as a 64 bit value. The value
# stored is in 100ns units.
class ft64:
    self.ft: "FILETIME" = None
    self.i64: "__int64" = None

@dataclass  # was a struct
class timespec:
    union ft64 tv
    # The max timeout value in millisecond for native_cond_timedwait
    self.max_timeout_msec: "long" = None

# #endif /* !HAVE_STRUCT_TIMESPEC */

C_MODE_START
def my_getsystime() -> "ulonglong": ...
C_MODE_END

def set_timespec_nsec(abstime, nsec) -> None:
    # #ifdef HAVE_STRUCT_TIMESPEC
    now = my_getsystime() + (nsec / 100)
    tv_sec = now / 10000000
    # #if SIZEOF_TIME_T < SIZEOF_LONG_LONG
    # Ensure that the number of seconds don't overflow.
    tv_sec= MY_MIN(tv_sec, (INT_MAX32))
    # #endif
    abstime.tv_sec= tv_sec
    abstime.tv_nsec= (now % 10000000) * 100 + (nsec % 100)
    # #else /* !HAVE_STRUCT_TIMESPEC */
    max_timeout_msec = (nsec / 1000000)
    union ft64 tv
    GetSystemTimeAsFileTime(tv.ft)
    abstime.tv.i64= tv.i64 + (nsec / 100)
    # #if SIZEOF_LONG < SIZEOF_LONG_LONG
    # Ensure that the msec value doesn't overflow.
    max_timeout_msec= MY_MIN(max_timeout_msec, (INT_MAX32))
    # #endif
    abstime.max_timeout_msec= max_timeout_msec
    # #endif /* !HAVE_STRUCT_TIMESPEC */

def set_timespec(abstime, sec) -> None:
    set_timespec_nsec(abstime, sec * 1000000000)

#
# Compare two timespec structs.
#
# @retval  1 If ts1 ends after ts2.
# @retval -1 If ts1 ends before ts2.
# @retval  0 If ts1 is equal to ts2.
def cmp_timespec(ts1, ts2) -> "int":
    # #ifdef HAVE_STRUCT_TIMESPEC
    if ts1.tv_sec > ts2.tv_sec or (ts1.tv_sec == ts2.tv_sec and ts1.tv_nsec > ts2.tv_nsec):
        return 1
    if ts1.tv_sec < ts2.tv_sec or (ts1.tv_sec == ts2.tv_sec and ts1.tv_nsec < ts2.tv_nsec):
        return -1
    # #else
    if ts1.tv.i64 > ts2.tv.i64:
        return 1
    if ts1.tv.i64 < ts2.tv.i64:
        return -1
    # #endif
    return 0

def diff_timespec(ts1, ts2) -> "ulonglong":
    # #ifdef HAVE_STRUCT_TIMESPEC
    return (ts1.tv_sec - ts2.tv_sec) * 1000000000 +
    ts1.tv_nsec - ts2.tv_nsec
    # #else
    return (ts1.tv.i64 - ts2.tv.i64) * 100
    # #endif

# #ifdef _WIN32
MY_MODE = int
# #else
MY_MODE = mode_t
# #endif /* _WIN32 */

# File permissions
USER_READ = (1 << 0)
USER_WRITE = (1 << 1)
USER_EXECUTE = (1 << 2)
GROUP_READ = (1 << 3)
GROUP_WRITE = (1 << 4)
GROUP_EXECUTE = (1 << 5)
OTHERS_READ = (1 << 6)
OTHERS_WRITE = (1 << 7)
OTHERS_EXECUTE = (1 << 8)
USER_RWX = USER_READ | USER_WRITE | USER_EXECUTE
GROUP_RWX = GROUP_READ | GROUP_WRITE | GROUP_EXECUTE
OTHERS_RWX = OTHERS_READ | OTHERS_WRITE | OTHERS_EXECUTE

# Defaults
DEFAULT_SSL_CA_CERT = "ca.pem"
DEFAULT_SSL_CA_KEY = "ca-key.pem"
DEFAULT_SSL_SERVER_CERT = "server-cert.pem"
DEFAULT_SSL_SERVER_KEY = "server-key.pem"

# #if defined(_WIN32) || defined(_WIN64)
strcasecmp = _stricmp
# #endif
# #endif  // MY_GLOBAL_INCLUDED
