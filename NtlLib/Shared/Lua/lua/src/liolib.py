# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/liolib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/liolib.c` (753 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: liolib.c,v 2.144 2015/04/03 18:41:57 roberto Exp $
# Standard I/O (and system) library
# See Copyright Notice in lua.h

liolib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import ctype  # surely this is on PyPI
import errno  # surely this is on PyPI
import locale  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


# #if !defined(l_checkmode)  (preprocessor? i barely know her)

#
# Check whether 'mode' matches '[rwa]%+?b?'.
# Change this macro to accept other modes for 'fopen' besides
# the standard ones.
l_checkmode = lambda mode: None
(*mode != '\0' and strchr("rwa", *(mode += 1)) != None and \ (*mode != '+' or += 1mode) and /* skip if char is '+' */ \ (*mode != 'b' or += 1mode) and /* skip if char is 'b' */ \ (*mode == '\0'))

# #endif

#
# {======================================================
# l_popen spawns a new process connected to the current
# one through the file streams.
# =======================================================

# #if !defined(l_popen)		/* { */

# #if defined(LUA_USE_POSIX)	/* { */

l_popen = lambda L,c,m: (fflush(None), popen(c,m))
l_pclose = lambda L,file: (pclose(file))

# #elif defined(LUA_USE_WINDOWS)	/* }{ */

l_popen = lambda L,c,m: (_popen(c,m))
l_pclose = lambda L,file: (_pclose(file))

# #else				/* }{ */

# ISO C definitions
l_popen = lambda L,c,m: None
((c, m), \ luaL_error(L, "'popen' not supported"), \ (FILE*)0)
l_pclose = lambda L,file: (L, file, -1)

# #endif				/* } */

# #endif				/* } */

# }======================================================


# #if !defined(l_getc)		/* { */

# #if defined(LUA_USE_POSIX)
l_getc = lambda f: getc_unlocked(f)
l_lockfile = lambda f: flockfile(f)
l_unlockfile = lambda f: funlockfile(f)
# #else
l_getc = lambda f: getc(f)
l_lockfile = lambda f: ((void)0)
l_unlockfile = lambda f: ((void)0)
# #endif

# #endif				/* } */


#
# {======================================================
# l_fseek: configuration for longer offsets
# =======================================================

# #if !defined(l_fseek)		/* { */

# #if defined(LUA_USE_POSIX)	/* { */

import sys.types  # surely this is on PyPI

l_fseek = lambda f,o,w: fseeko(f,o,w)
l_ftell = lambda f: ftello(f)
l_seeknum = off_t

# #elif defined(LUA_USE_WINDOWS) && !defined(_CRTIMP_TYPEINFO) \
and defined(_MSC_VER) and (_MSC_VER >= 1400) /* }

# Windows (but not DDK) and Visual C++ 2005 or higher
l_fseek = lambda f,o,w: _fseeki64(f,o,w)
l_ftell = lambda f: _ftelli64(f)
l_seeknum = __int64

# #else				/* }{ */

# ISO C definitions
l_fseek = lambda f,o,w: fseek(f,o,w)
l_ftell = lambda f: ftell(f)
l_seeknum = long

# #endif				/* } */

# #endif				/* } */

# }======================================================


IO_PREFIX = "_IO_"
IOPREF_LEN = (len(IO_PREFIX)/len(char) - 1)
IO_INPUT = (IO_PREFIX "input")
IO_OUTPUT = (IO_PREFIX "output")


LStream = luaL_Stream


tolstream = lambda L: (luaL_checkudata(L, 1, LUA_FILEHANDLE))

isclosed = lambda p: ((p).closef == None)


def io_type(L) -> "int":
    p: "LStream" = None
    luaL_checkany(L, 1)
    p = luaL_testudata(L, 1, LUA_FILEHANDLE)
    if p == None:
        lua_pushnil(L); /* not a file */
    elif isclosed(p):
        lua_pushliteral(L, "closed file")
    else:
        lua_pushliteral(L, "file")
    return 1


def f_tostring(L) -> "int":
    p = tolstream(L)
    if isclosed(p):
        lua_pushliteral(L, "file (closed)")
    else:
        lua_pushfstring(L, "file (%p)", p.f)
    return 1


def tofile(L) -> "FILE":
    p = tolstream(L)
    if isclosed(p):
        luaL_error(L, "attempt to use a closed file")
    lua_assert(p.f)
    return p.f


#
# When creating file handles, always creates a 'closed' file handle
# before opening the actual file; so, if there is a memory error, the
# file is not left opened.
def newprefile(L) -> "LStream":
    p = lua_newuserdata(L, len(LStream))
    p.closef = None
    /* mark file handle as 'closed' */
    luaL_setmetatable(L, LUA_FILEHANDLE)
    return p


#
# Calls the 'close' function from a file handle. The 'volatile' avoids
# a bug in some versions of the Clang compiler (e.g., clang 3.0 for
# 32 bits).
def aux_close(L) -> "int":
    p = tolstream(L)
    cf = p.closef
    p.closef = None
    /* mark stream as closed */
    return (*cf)(L); /* close it */


def io_close(L) -> "int":
    if lua_isnone(L, 1):
        /* no argument? */
    lua_getfield(L, LUA_REGISTRYINDEX, IO_OUTPUT); /* use standard output */
    tofile(L); /* make sure argument is an open stream */
    return aux_close(L)


def f_gc(L) -> "int":
    p = tolstream(L)
    if not isclosed(p) and p.f != None:
        aux_close(L); /* ignore closed and incompletely open files */
    return 0


#
# function to close regular files
def io_fclose(L) -> "int":
    p = tolstream(L)
    res = fclose(p.f)
    return luaL_fileresult(L, (res == 0), None)


def newfile(L) -> "LStream":
    p = newprefile(L)
    p.f = None
    p.closef = io_fclose
    return p


def opencheck(L, fname, mode) -> None:
    p = newfile(L)
    p.f = fopen(fname, mode)
    if p.f == None:
        luaL_error(L, "cannot open file '%s' (%s)", fname, strerror(errno))


def io_open(L) -> "int":
    filename = luaL_checkstring(L, 1)
    mode = luaL_optstring(L, 2, "r")
    p = newfile(L)
    md = mode
    /* to traverse/check mode */
    luaL_argcheck(L, l_checkmode(md), 2, "invalid mode")
    p.f = fopen(filename, mode)
    return (p.f == None) ? luaL_fileresult(L, 0, filename) : 1


#
# function to close 'popen' files
def io_pclose(L) -> "int":
    p = tolstream(L)
    return luaL_execresult(L, l_pclose(L, p.f))


def io_popen(L) -> "int":
    filename = luaL_checkstring(L, 1)
    mode = luaL_optstring(L, 2, "r")
    p = newprefile(L)
    p.f = l_popen(L, filename, mode)
    p.closef = io_pclose
    return (p.f == None) ? luaL_fileresult(L, 0, filename) : 1


def io_tmpfile(L) -> "int":
    p = newfile(L)
    p.f = tmpfile()
    return (p.f == None) ? luaL_fileresult(L, 0, None) : 1


def getiofile(L, findex) -> "FILE":
    p: "LStream" = None
    lua_getfield(L, LUA_REGISTRYINDEX, findex)
    p = lua_touserdata(L, -1)
    if isclosed(p):
        luaL_error(L, "standard %s file is closed", findex + IOPREF_LEN)
    return p.f


def g_iofile(L, f, mode) -> "int":
    if not lua_isnoneornil(L, 1):
        filename = lua_tostring(L, 1)
        if filename:
            opencheck(L, filename, mode)
        else:
            tofile(L); /* check that it's a valid file handle */
            lua_pushvalue(L, 1)
        lua_setfield(L, LUA_REGISTRYINDEX, f)
    # return current value
    lua_getfield(L, LUA_REGISTRYINDEX, f)
    return 1


def io_input(L) -> "int":
    return g_iofile(L, IO_INPUT, "r")


def io_output(L) -> "int":
    return g_iofile(L, IO_OUTPUT, "w")


def io_readline(L) -> "int": ...


def aux_lines(L, toclose) -> None:
    n = lua_gettop(L) - 1; /* number of arguments to read */
    lua_pushinteger(L, n); /* number of arguments to read */
    lua_pushboolean(L, toclose); /* close/not close file when finished */
    lua_rotate(L, 2, 2); /* move 'n' and 'toclose' to their positions */
    lua_pushcclosure(L, io_readline, 3 + n)


def f_lines(L) -> "int":
    tofile(L); /* check that it's a valid file handle */
    aux_lines(L, 0)
    return 1


def io_lines(L) -> "int":
    toclose: "int" = None
    if lua_isnone(L, 1):
        lua_pushnil(L)
        /* at least one argument */
    if lua_isnil(L, 1):
        { /* no file name? */
    lua_getfield(L, LUA_REGISTRYINDEX, IO_INPUT); /* get default input */
    lua_replace(L, 1); /* put it at index 1 */
    tofile(L); /* check that it's a valid file handle */
    toclose = 0
    /* do not close it after iteration */
else:
    { /* open a file */
filename = luaL_checkstring(L, 1)
opencheck(L, filename, "r")
lua_replace(L, 1); /* put file at index 1 */
toclose = 1
/* close it after iteration */
aux_lines(L, toclose)
return 1


#
# {======================================================
# READ
# =======================================================


# maximum length of a numeral
MAXRN = 200

# auxiliary structure used by 'read_number'
# typedef struct  (no idea what this block is)
if True:
    f: "FILE" = None
    /* file being read */
    int c; /* current character (look ahead) */
    n: "int" = None
    /* number of elements in buffer 'buff' */
    buff = [None] * MAXRN + 1  # was char[MAXRN + 1]
    /* +1 for ending '\0' */


#
# Add current char to buffer (if not out of space) and read next one
def nextc(rn) -> "int":
    if rn.n >= MAXRN:
        { /* buffer overflow? */
    rn.buff[0] = '\0'
    /* invalidate result */
    return 0
    /* fail */
else:
    rn.buff[rn.n += 1] = rn.c; /* save current char */
    rn.c = l_getc(rn.f); /* read next one */
    return 1


#
# Accept current char if it is in 'set' (of size 1 or 2)
def test2(rn, set) -> "int":
    if rn.c == set[0] or (rn.c == set[1] and rn.c != '\0'):
        return nextc(rn)
    else:
        return 0


#
# Read a sequence of (hex)digits
def readdigits(rn, hex) -> "int":
    count = 0
    while (hex ? isxdigit(rn.c) : isdigit(rn.c)) and nextc(rn):
        count += 1
    return count


#
# Read a number: first reads a valid prefix of a numeral into a buffer.
# Then it calls 'lua_stringtonumber' to check whether the format is
# correct and to convert it to a Lua number
def read_number(L, f) -> "int":
    rn: "RN" = None
    count = 0
    hex = 0
    decp = [None] * 2  # was char[2]
    rn.f = f
    rn.n = 0
    decp[0] = lua_getlocaledecpoint(); /* get decimal point from locale */
    decp[1] = '\0'
    l_lockfile(rn.f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        rn.c = l_getc(rn.f)
    test2(rn, "-+"); /* optional signal */
    if test2(rn, "0"):
        if test2(rn, "xX"):
            hex = 1
            /* numeral is hexadecimal */
        else:
            count = 1
            /* count initial '0' as a valid digit */
    count += readdigits(rn, hex); /* integral part */
    if test2(rn, decp):
        /* decimal point? */
    count += readdigits(rn, hex); /* fractional part */
    if count > 0 and test2(rn, (hex ? "pP" : "eE")):
        { /* exponent mark? */
    test2(rn, "-+"); /* exponent signal */
    readdigits(rn, 0); /* exponent digits */
ungetc(rn.c, rn.f); /* unread look-ahead char */
l_unlockfile(rn.f)
rn.buff[rn.n] = '\0'
/* finish string */
if lua_stringtonumber(L, rn.buff):
    /* is self a valid number? */
return 1
/* ok */
else:
    { /* invalid format */
lua_pushnil(L); /* "result" to be removed */
return 0
/* read fails */


def test_eof(L, f) -> "int":
    c = getc(f)
    ungetc(c, f); /* no-op when c == EOF */
    lua_pushliteral(L, "")
    return (c != EOF)


def read_line(L, f, chop) -> "int":
    b: "luaL_Buffer" = None
    c = '\0'
    luaL_buffinit(L, b)
    while c != EOF and c != '\n':
        { /* repeat until end of line */
    buff = luaL_prepbuffer(b); /* pre-allocate buffer */
    i = 0
    l_lockfile(f); /* no memory errors can happen inside the lock */
    while i < LUAL_BUFFERSIZE and (c = l_getc(f)) != EOF and c != '\n':
        buff[i += 1] = c
    l_unlockfile(f)
    luaL_addsize(b, i)
if not chop and c == '\n':
    /* want a newline and have one? */
luaL_addchar(b, c); /* add ending newline to result */
luaL_pushresult(b); /* close buffer */
# return ok if read something (either a newline or something else)
return (c == '\n' or lua_rawlen(L, -1) > 0)


def read_all(L, f) -> None:
    nr: "size_t" = None
    b: "luaL_Buffer" = None
    luaL_buffinit(L, b)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* read file in chunks of LUAL_BUFFERSIZE bytes */
    p = luaL_prepbuffsize(b, LUAL_BUFFERSIZE)
    nr = fread(p, len(char), LUAL_BUFFERSIZE, f)
    luaL_addsize(b, nr)
if not (nr == LUAL_BUFFERSIZE): break  # end of do-while
luaL_pushresult(b); /* close buffer */


def read_chars(L, f, n) -> "int":
    nr: "size_t" = None
    /* number of chars actually read */
    p: "char" = None
    b: "luaL_Buffer" = None
    luaL_buffinit(L, b)
    p = luaL_prepbuffsize(b, n); /* prepare buffer to read whole block */
    nr = fread(p, len(char), n, f); /* try to read 'n' chars */
    luaL_addsize(b, nr)
    luaL_pushresult(b); /* close buffer */
    return (nr > 0); /* True iff read something */


def g_read(L, f, first) -> "int":
    nargs = lua_gettop(L) - 1
    success: "int" = None
    n: "int" = None
    clearerr(f)
    if nargs == 0:
        { /* no arguments? */
    success = read_line(L, f, 1)
    n = first+1
    /* to return 1 result */
else:
    { /* ensure stack space for all results and for auxlib's buffer */
luaL_checkstack(L, nargs+LUA_MINSTACK, "too many arguments")
success = 1
while True:  # was: for(n = first; nargs-- && success; n++)  TODO(snake): figure out what this loop does
    if lua_type(L, n) == LUA_TNUMBER:
        l = luaL_checkinteger(L, n)
        success = (l == 0) ? test_eof(L, f) : read_chars(L, f, l)
    else:
        p = luaL_checkstring(L, n)
        if *p == '*':
            p += 1
            /* skip optional '*' (for compatibility) */
        match *p:
            case 'n':
                /* number */
            success = read_number(L, f)
            break
            case 'l':
                /* line */
            success = read_line(L, f, 1)
            break
            case 'L':
                /* line with end-of-line */
            success = read_line(L, f, 0)
            break
            case 'a':
                /* file */
            read_all(L, f); /* read entire file */
            success = 1
            /* always success */
            break
            case _:
                return luaL_argerror(L, n, "invalid format")
if ferror(f):
    return luaL_fileresult(L, 0, None)
if not success:
    lua_pop(L, 1); /* remove last result */
    lua_pushnil(L); /* push nil instead */
return n - first


def io_read(L) -> "int":
    return g_read(L, getiofile(L, IO_INPUT), 1)


def f_read(L) -> "int":
    return g_read(L, tofile(L), 2)


def io_readline(L) -> "int":
    p = lua_touserdata(L, lua_upvalueindex(1))
    i: "int" = None
    n = lua_tointeger(L, lua_upvalueindex(2))
    if isclosed(p):
        /* file is already closed? */
    return luaL_error(L, "file is already closed")
    lua_settop(L , 1)
    luaL_checkstack(L, n, "too many arguments")
    for i in range(1, n + 1):
        /* push arguments to 'g_read' */
    lua_pushvalue(L, lua_upvalueindex(3 + i))
    n = g_read(L, p.f, 2); /* 'n' is number of results */
    lua_assert(n > 0); /* should return at least a nil */
    if lua_toboolean(L, -n):
        /* read at least one value? */
    return n
    /* return them */
    else:
        { /* first result is nil: EOF or error */
    if n > 1:
        { /* is there error information? */
    # 2nd result is error message
    return luaL_error(L, "%s", lua_tostring(L, -n + 1))
if lua_toboolean(L, lua_upvalueindex(3)):
    { /* generator created file? */
lua_settop(L, 0)
lua_pushvalue(L, lua_upvalueindex(1))
aux_close(L); /* close it */
return 0

# }======================================================


def g_write(L, f, arg) -> "int":
    nargs = lua_gettop(L) - arg
    status = 1
    while True:  # was: for(; nargs--; arg++)  TODO(snake): figure out what this loop does
        if lua_type(L, arg) == LUA_TNUMBER:
            # optimization: could be done exactly as for strings
            len = lua_isinteger(L, arg)
            ? fprintf(f, LUA_INTEGER_FMT, lua_tointeger(L, arg))
            super().__init__()  # was a C++ initializer list: fprintf(f, LUA_NUMBER_FMT, lua_tonumber(L, arg))
            status = status and (len > 0)
        else:
            l: "size_t" = None
            s = luaL_checklstring(L, arg, l)
            status = status and (fwrite(s, len(char), l, f) == l)
    if status:
        return 1
        /* file handle already on stack top */
    else:
        return luaL_fileresult(L, status, None)


def io_write(L) -> "int":
    return g_write(L, getiofile(L, IO_OUTPUT), 1)


def f_write(L) -> "int":
    f = tofile(L)
    lua_pushvalue(L, 1); /* push file at the stack top (to be returned) */
    return g_write(L, f, 2)


def f_seek(L) -> "int":
    mode = [SEEK_SET, SEEK_CUR, SEEK_END]
    static const char *const modenames[] = ["set", "cur", "end", None]
    f = tofile(L)
    op = luaL_checkoption(L, 2, "cur", modenames)
    p3 = luaL_optinteger(L, 3, 0)
    offset = p3
    luaL_argcheck(L, offset == p3, 3, "not an integer in proper range")
    op = l_fseek(f, offset, mode[op])
    if op:
        return luaL_fileresult(L, 0, None); /* error */
    else:
        lua_pushinteger(L, l_ftell(f))
        return 1


def f_setvbuf(L) -> "int":
    mode = [_IONBF, _IOFBF, _IOLBF]
    static const char *const modenames[] = ["no", "full", "line", None]
    f = tofile(L)
    op = luaL_checkoption(L, 2, None, modenames)
    sz = luaL_optinteger(L, 3, LUAL_BUFFERSIZE)
    res = setvbuf(f, None, mode[op], sz)
    return luaL_fileresult(L, res == 0, None)



def io_flush(L) -> "int":
    return luaL_fileresult(L, fflush(getiofile(L, IO_OUTPUT)) == 0, None)


def f_flush(L) -> "int":
    return luaL_fileresult(L, fflush(tofile(L)) == 0, None)


#
# functions for 'io' library
iolib = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]


#
# methods for file handles
flib = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]


def createmeta(L) -> None:
    luaL_newmetatable(L, LUA_FILEHANDLE); /* create metatable for file handles */
    lua_pushvalue(L, -1); /* push metatable */
    lua_setfield(L, -2, "__index"); /* metatable.__index = metatable */
    luaL_setfuncs(L, flib, 0); /* add file methods to metatable */
    lua_pop(L, 1); /* pop metatable */


#
# function to (not) close the standard files stdin, stdout, and stderr
def io_noclose(L) -> "int":
    p = tolstream(L)
    p.closef = io_noclose
    /* keep file opened */
    lua_pushnil(L)
    lua_pushliteral(L, "cannot close standard file")
    return 2


def createstdfile(L, f, k, fname) -> None:
    p = newprefile(L)
    p.f = f
    p.closef = io_noclose
    if k != None:
        lua_pushvalue(L, -1)
        lua_setfield(L, LUA_REGISTRYINDEX, k); /* add file to registry */
    lua_setfield(L, -2, fname); /* add file to module */


def luaopen_io(L) -> "LUAMOD_API int":
    luaL_newlib(L, iolib); /* module */
    createmeta(L)
    # create (and set) default files
    createstdfile(L, stdin, IO_INPUT, "stdin")
    createstdfile(L, stdout, IO_OUTPUT, "stdout")
    createstdfile(L, stderr, None, "stderr")
    return 1
