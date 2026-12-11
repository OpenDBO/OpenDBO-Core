# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_dbug.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_dbug.h` (246 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MY_DBUG_INCLUDED  (preprocessor? i barely know her)
MY_DBUG_INCLUDED = True

from my_global.h__________________________.__MYSQL_PLUGIN_IMPORT__. import *  # noqa: F403 (it is fine)

# #ifdef  __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    # #if !defined(DBUG_OFF)

    @dataclass  # was a struct
    class _db_stack_frame_:
        self.func: "char" = None
        /* function name of the previous stack frame */
        self.file: "char" = None
        /* filename of the function of previous frame */
        self.level: "uint" = None
        /* self nesting level, highest bit enables tracing */
        struct _db_stack_frame_ *prev
        /* pointer to the previous frame */

    _db_code_state_ = object  # forward declaration (python: "what is a forward declaration")
    extern MYSQL_PLUGIN_IMPORT my_bool _dbug_on_
    extern my_bool _db_keyword_(struct _db_code_state_ *, const char *, int)
    extern int _db_explain_(struct _db_code_state_ *cs, char *buf, size_t len)
    extern int _db_explain_init_(char *buf, size_t len)
    extern int _db_is_pushed_(void)
    extern void _db_setjmp_(void)
    extern void _db_longjmp_(void)
    extern void _db_process_(const char *name)
    extern void _db_push_(const char *control)
    extern void _db_pop_(void)
    extern void _db_set_(const char *control)
    extern void _db_set_init_(const char *control)
    extern void _db_enter_(const char *_func_, const char *_file_, uint _line_, struct _db_stack_frame_ *_stack_frame_)
    extern void _db_return_(uint _line_, struct _db_stack_frame_ *_stack_frame_)
    extern void _db_pargs_(uint _line_,const char *keyword)
    extern int _db_enabled_()
    def _db_doprnt_(format, *args) -> None:
        MY_ATTRIBUTE((format(printf, 1, 2)))
    extern void _db_doputs_(const char *log)
    extern void _db_dump_(uint _line_,const char *keyword, const unsigned char *memory, size_t length)
    extern void _db_end_(void)
    extern void _db_lock_file_(void)
    extern void _db_unlock_file_(void)
    extern FILE *_db_fp_(void)
    extern void _db_flush_()
    extern const char* _db_get_func_(void)

    DBUG_ENTER = lambda a: struct _db_stack_frame_ _db_stack_frame_;
    _db_enter_ (a,__FILE__,__LINE__,_db_stack_frame_)
    DBUG_LEAVE = _db_return_ (__LINE__, _db_stack_frame_)
    DBUG_RETURN = lambda a1: do {DBUG_LEAVE; return(a1);} while(0)
    DBUG_VOID_RETURN = do {DBUG_LEAVE; return;} while(0)
    DBUG_EXECUTE = lambda keyword,a1: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (_db_keyword_(0, (keyword), 0)) { a1 }
    DBUG_EXECUTE_IF = lambda keyword,a1: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if (_db_keyword_(0, (keyword), 1)) { a1 }
    DBUG_EVALUATE = lambda keyword,a1,a2: None
    (_db_keyword_(0,(keyword), 0) ? (a1) : (a2))
    DBUG_EVALUATE_IF = lambda keyword,a1,a2: None
    (_db_keyword_(0,(keyword), 1) ? (a1) : (a2))
    DBUG_PRINT = lambda keyword,arglist: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
    { \
    if _dbug_on_:
        \
    { \
    _db_pargs_(__LINE__,keyword); \
    if _db_enabled_():
        \
    { \
    arglist: "_db_doprnt_" = None
    \
\
\
while 0:

    #
    # An alternate to DBUG_PRINT() macro, which takes a single string
    # as the second argument.
    DBUG_PUTS = lambda keyword,arg: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
if _dbug_on_:
    \
{ \
_db_pargs_(__LINE__,keyword); \
if _db_enabled_():
    \
{ \
_db_doputs_(arg); \
\
\
while 0:

    DBUG_PUSH = lambda a1: _db_push_ (a1)
    DBUG_POP = lambda : _db_pop_ ()
    DBUG_SET = lambda a1: _db_set_ (a1)
    DBUG_SET_INITIAL = lambda a1: _db_set_init_ (a1)
    DBUG_PROCESS = lambda a1: _db_process_(a1)
    DBUG_FILE = _db_fp_()
    DBUG_SETJMP = lambda a1: (_db_setjmp_ (), setjmp (a1))
    DBUG_LONGJMP = lambda a1,a2: (_db_longjmp_ (), longjmp (a1, a2))
    DBUG_DUMP = lambda keyword,a1,a2: _db_dump_(__LINE__,keyword,a1,a2)
    DBUG_END = lambda : _db_end_ ()
    DBUG_LOCK_FILE = _db_lock_file_()
    DBUG_UNLOCK_FILE = _db_unlock_file_()
    DBUG_ASSERT = lambda A: assert(A)
    DBUG_EXPLAIN = lambda buf,len: _db_explain_(0, (buf),(len))
    DBUG_EXPLAIN_INITIAL = lambda buf,len: _db_explain_init_((buf),(len))
    DEBUGGER_OFF = do { _dbug_on_= 0; } while(0)
    DEBUGGER_ON = do { _dbug_on_= 1; } while(0)
    # #ifndef _WIN32
    DBUG_ABORT = lambda : (_db_flush_(), abort())
    # #else
    #
    # Avoid popup with abort/retry/ignore buttons. When BUG#31745 is fixed we can
    # call abort() instead of _exit(2) (now it would cause a "test signal" popup).
    import crtdbg  # surely this is on PyPI
    DBUG_ABORT = lambda : (_db_flush_(),
    _CrtSetReportMode(_CRT_ERROR, _CRTDBG_MODE_FILE),\
_CrtSetReportFile(_CRT_ERROR, _CRTDBG_FILE_STDERR),\
_exit(2))
# #endif
DBUG_CHECK_CRASH = lambda func, op: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { char _dbuf_[255]
    strxnmov(_dbuf_, len(_dbuf_)-1, (func), (op))
    \
def DBUG_EXECUTE_IF(_dbuf_, while):
    DBUG_CRASH_ENTER = lambda func: None
    def DBUG_ENTER(func, _crash_enter):
        DBUG_CRASH_RETURN = lambda val: None
        def DBUG_CHECK_CRASH(_db_get_func_, _crash_return):
            DBUG_CRASH_VOID_RETURN = True
            def DBUG_CHECK_CRASH(_db_get_func_, _crash_return):

                #
                # Make the program fail, without creating a core file.
                # abort() will send SIGABRT which (most likely) generates core.
                # Use SIGKILL instead, which cannot be caught.
                # We also pause the current thread, until the signal is actually delivered.
                # An alternative would be to use _exit(EXIT_FAILURE),
                # but then valgrind would report lots of memory leaks.
                # #ifdef _WIN32
                DBUG_SUICIDE = lambda : DBUG_ABORT()
                # #else
                def _db_suicide_() -> None: ...
def _db_flush_gcov_() -> None: ...
DBUG_SUICIDE = lambda : (_db_flush_(), _db_suicide_())
# #endif

# #else                                           /* No debugger */

DBUG_ENTER = lambda a1: None
DBUG_LEAVE = True
DBUG_RETURN = lambda a1: do { return(a1); } while(0)
DBUG_VOID_RETURN = do { return; } while(0)
DBUG_EXECUTE = lambda keyword,a1: do { } while(0)
DBUG_EXECUTE_IF = lambda keyword,a1: do { } while(0)
DBUG_EVALUATE = lambda keyword,a1,a2: (a2)
DBUG_EVALUATE_IF = lambda keyword,a1,a2: (a2)
DBUG_PRINT = lambda keyword,arglist: do { } while(0)
DBUG_PUTS = lambda keyword,arg: do { } while(0)
DBUG_LOG = lambda keyword,arglist: do { } while(0)
DBUG_PUSH = lambda a1: do { } while(0)
DBUG_SET = lambda a1: do { } while(0)
DBUG_SET_INITIAL = lambda a1: do { } while(0)
DBUG_POP = lambda : do { } while(0)
DBUG_PROCESS = lambda a1: do { } while(0)
DBUG_SETJMP = lambda a1: setjmp(a1)
DBUG_LONGJMP = lambda a1: longjmp(a1)
DBUG_DUMP = lambda keyword,a1,a2: do { } while(0)
DBUG_END = lambda : do { } while(0)
DBUG_ASSERT = lambda A: do { } while(0)
DBUG_LOCK_FILE = do { } while(0)
DBUG_FILE = (stderr)
DBUG_UNLOCK_FILE = do { } while(0)
DBUG_EXPLAIN = lambda buf,len: None
DBUG_EXPLAIN_INITIAL = lambda buf,len: None
DEBUGGER_OFF = do { } while(0)
DEBUGGER_ON = do { } while(0)
DBUG_ABORT = lambda : do { } while(0)
DBUG_CRASH_ENTER = lambda func: None
DBUG_CRASH_RETURN = lambda val: do { return(val); } while(0)
DBUG_CRASH_VOID_RETURN = do { return; } while(0)
DBUG_SUICIDE = lambda : do { } while(0)

# #endif

# #ifdef EXTRA_DEBUG
#
# Sync points allow us to force the server to reach a certain line of code
# and block there until the client tells the server it is ok to go on.
# The client tells the server to block with SELECT GET_LOCK()
# and unblocks it with SELECT RELEASE_LOCK(). Used for debugging difficult
# concurrency problems
DBUG_SYNC_POINT = lambda lock_name,lock_timeout: None
debug_sync_point(lock_name,lock_timeout)
def debug_sync_point(lock_name, lock_timeout) -> None: ...
# #else
DBUG_SYNC_POINT = lambda lock_name,lock_timeout: None
# #endif /* EXTRA_DEBUG */

# #ifdef	__cplusplus
# #endif

# #ifdef __cplusplus
# #if !defined(DBUG_OFF)
import sstream  # surely this is on PyPI

#
# A C++ interface to the DBUG_PUTS macro.  The DBUG_LOG macro also
# takes two arguments.  The first argument is the keyword, as that of the
# DBUG_PRINT.  The 2nd argument 'v' will be passed to a C++ output stream.
# This enables the use of C++ style output stream operator.  In the code, it
# will be used as follows:
#
# DBUG_LOG("blob", "space: " << space_id);
#
# Note: DBUG_PRINT() has a limitation of 1024 bytes for a single
# print out.  This limitation is not there for DBUG_PUTS and DBUG_LOG
# macros.

DBUG_LOG = lambda keyword, v: do {
sout: "std.ostringstream" = None
\
sout << v
\
DBUG_PUTS(keyword, sout.str().c_str()); \
while 0:
    pass  # TODO(snake): port the rest of this
    # #endif /* DBUG_OFF */
    # #endif /* __cplusplus */

    # #endif /* MY_DBUG_INCLUDED */
