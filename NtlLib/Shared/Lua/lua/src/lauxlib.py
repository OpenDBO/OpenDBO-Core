# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lauxlib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lauxlib.c` (973 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lauxlib.c,v 1.280 2015/02/03 17:38:24 roberto Exp $
# Auxiliary functions for building Lua libraries
# See Copyright Notice in lua.h

lauxlib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import errno  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI


# This file uses only the official API of Lua.
# Any function declared here could be written as an application function.

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)


#
# {======================================================
# Traceback
# =======================================================


LEVELS1 = 12 /* size of the first part of the stack */
LEVELS2 = 10 /* size of the second part of the stack */



#
# search for 'objidx' in table at index -1.
# return 1 + string at top if find a good name.
def findfield(L, objidx, level) -> "int":
    if level == 0 or not lua_istable(L, -1):
        return 0
        /* not found */
    lua_pushnil(L); /* start 'next' loop */
    while lua_next(L, -2):
        { /* for each pair in table */
    if lua_type(L, -2) == LUA_TSTRING:
        { /* ignore non-string keys */
    if lua_rawequal(L, objidx, -1):
        { /* found object? */
    lua_pop(L, 1); /* remove value (but keep name) */
    return 1
elif findfield(L, objidx, level - 1):
    { /* try recursively */
lua_remove(L, -2); /* remove table (but keep name) */
lua_pushliteral(L, ".")
lua_insert(L, -2); /* place '.' between the two names */
lua_concat(L, 3)
return 1
lua_pop(L, 1); /* remove value */
return 0
/* not found */


#
# Search for a name for a function in all loaded modules
# (registry._LOADED).
def pushglobalfuncname(L, ar) -> "int":
    top = lua_gettop(L)
    lua_getinfo(L, "f", ar); /* push function */
    lua_getfield(L, LUA_REGISTRYINDEX, "_LOADED")
    if findfield(L, top + 1, 2):
        name = lua_tostring(L, -1)
        if strncmp(name, "_G.", 3) == 0:
            { /* name start with '_G.'? */
        lua_pushstring(L, name + 3); /* push name without prefix */
        lua_remove(L, -2); /* remove original name */
    lua_copy(L, -1, top + 1); /* move name to proper place */
    lua_pop(L, 2); /* remove pushed values */
    return 1
else:
    lua_settop(L, top); /* remove function and global table */
    return 0


def pushfuncname(L, ar) -> None:
    if pushglobalfuncname(L, ar):
        { /* try first a global name */
    lua_pushfstring(L, "function '%s'", lua_tostring(L, -1))
    lua_remove(L, -2); /* remove name */
elif *ar.namewhat != '\0':
    /* is there a name from code? */
lua_pushfstring(L, "%s '%s'", ar.namewhat, ar.name); /* use it */
elif *ar.what == 'm':
    /* main? */
lua_pushliteral(L, "main chunk")
elif *ar.what != 'C':
    /* for Lua functions, use <file:line> */
lua_pushfstring(L, "function <%s:%d>", ar.short_src, ar.linedefined)
else:
    /* nothing left... */
lua_pushliteral(L, "?")


def countlevels(L) -> "int":
    ar: "lua_Debug" = None
    li = 1, le = 1
    # find an upper bound
    while lua_getstack(L, le, ar):
        li = le
        le *= 2
    # do a binary search
    while li < le:
        m = (li + le)/2
        if lua_getstack(L, m, ar):
            li = m + 1
        else:
            le = m
    return le - 1


def luaL_traceback(L, L1, msg, level) -> "LUALIB_API void":
    ar: "lua_Debug" = None
    top = lua_gettop(L)
    numlevels = countlevels(L1)
    mark = (numlevels > LEVELS1 + LEVELS2) ? LEVELS1 : 0
    if msg:
        lua_pushfstring(L, "%s\n", msg)
    lua_pushliteral(L, "stack traceback:")
    while lua_getstack(L1, level += 1, ar):
        if level == mark:
            { /* too many levels? */
        lua_pushliteral(L, "\n\t..."); /* add a '...' */
        level = numlevels - LEVELS2
        /* and skip to last ones */
    else:
        lua_getinfo(L1, "Slnt", ar)
        lua_pushfstring(L, "\n\t%s:", ar.short_src)
        if ar.currentline > 0:
            lua_pushfstring(L, "%d:", ar.currentline)
        lua_pushliteral(L, " in ")
        pushfuncname(L, ar)
        if ar.istailcall:
            lua_pushliteral(L, "\n\t(...tail calls...)")
        lua_concat(L, lua_gettop(L) - top)
lua_concat(L, lua_gettop(L) - top)

# }======================================================


#
# {======================================================
# Error-report functions
# =======================================================

def luaL_argerror(L, arg, extramsg) -> "LUALIB_API int":
    ar: "lua_Debug" = None
    if not lua_getstack(L, 0, ar):
        /* no stack frame? */
    return luaL_error(L, "bad argument #%d (%s)", arg, extramsg)
    lua_getinfo(L, "n", ar)
    if strcmp(ar.namewhat, "method") == 0:
        arg -= 1
        /* do not count 'self' */
        if arg == 0:
            /* error is in the self argument itself? */
        return luaL_error(L, "calling '%s' on bad self (%s)", ar.name, extramsg)
    if ar.name == None:
        ar.name = (pushglobalfuncname(L, ar)) ? lua_tostring(L, -1) : "?"
    return luaL_error(L, "bad argument #%d to '%s' (%s)", arg, ar.name, extramsg)


def typeerror(L, arg, tname) -> "int":
    msg: "char" = None
    typearg: "char" = None
    /* name for the type of the actual argument */
    if luaL_getmetafield(L, arg, "__name") == LUA_TSTRING:
        typearg = lua_tostring(L, -1); /* use the given type name */
    elif lua_type(L, arg) == LUA_TLIGHTUSERDATA:
        typearg = "light userdata"
        /* special name for messages */
    else:
        typearg = luaL_typename(L, arg); /* standard name */
    msg = lua_pushfstring(L, "%s expected, got %s", tname, typearg)
    return luaL_argerror(L, arg, msg)


def tag_error(L, arg, tag) -> None:
    typeerror(L, arg, lua_typename(L, tag))


def luaL_where(L, level) -> "LUALIB_API void":
    ar: "lua_Debug" = None
    if lua_getstack(L, level, ar):
        { /* check function at level */
    lua_getinfo(L, "Sl", ar); /* get info about it */
    if ar.currentline > 0:
        { /* is there info? */
    lua_pushfstring(L, "%s:%d: ", ar.short_src, ar.currentline)
    return
lua_pushliteral(L, ""); /* else, no information available... */


def luaL_error(L, fmt, *args) -> "LUALIB_API int":
    argp: "va_list" = None
    va_start(argp, fmt)
    luaL_where(L, 1)
    lua_pushvfstring(L, fmt, argp)
    va_end(argp)
    lua_concat(L, 2)
    return lua_error(L)


def luaL_fileresult(L, stat, fname) -> "LUALIB_API int":
    en = errno
    /* calls to Lua API may change self value */
    if stat:
        lua_pushboolean(L, 1)
        return 1
    else:
        lua_pushnil(L)
        if fname:
            lua_pushfstring(L, "%s: %s", fname, strerror(en))
        else:
            lua_pushstring(L, strerror(en))
        lua_pushinteger(L, en)
        return 3


# #if !defined(l_inspectstat)	/* { */  (preprocessor? i barely know her)

# #if defined(LUA_USE_POSIX)

import sys.wait  # surely this is on PyPI

#
# use appropriate macros to interpret 'pclose' return status
l_inspectstat = lambda stat,what: None
if WIFEXITED(stat):
    stat = WEXITSTATUS(stat)
elif WIFSIGNALED(stat):
    stat = WTERMSIG(stat)
    what = "signal"

# #else

l_inspectstat = lambda stat,what: /* no op */

# #endif

# #endif				/* } */


def luaL_execresult(L, stat) -> "LUALIB_API int":
    what = "exit"
    /* type of termination */
    if stat == -1:
        /* error? */
    return luaL_fileresult(L, 0, None)
    else:
        l_inspectstat(stat, what); /* interpret result */
        if *what == 'e' and stat == 0:
            /* successful termination? */
        lua_pushboolean(L, 1)
        else:
            lua_pushnil(L)
        lua_pushstring(L, what)
        lua_pushinteger(L, stat)
        return 3
        /* return True/nil,what,code */

# }======================================================


#
# {======================================================
# Userdata's metatable manipulation
# =======================================================

def luaL_newmetatable(L, tname) -> "LUALIB_API int":
    if luaL_getmetatable(L, tname) != LUA_TNIL:
        /* name already in use? */
    return 0
    /* leave previous value on top, but return 0 */
    lua_pop(L, 1)
    lua_newtable(L); /* create metatable */
    lua_pushstring(L, tname)
    lua_setfield(L, -2, "__name"); /* metatable.__name = tname */
    lua_pushvalue(L, -1)
    lua_setfield(L, LUA_REGISTRYINDEX, tname); /* registry.name = metatable */
    return 1


def luaL_setmetatable(L, tname) -> "LUALIB_API void":
    luaL_getmetatable(L, tname)
    lua_setmetatable(L, -2)


def luaL_testudata(L, ud, tname) -> "LUALIB_API void":
    p = lua_touserdata(L, ud)
    if p != None:
        { /* value is a userdata? */
    if lua_getmetatable(L, ud):
        { /* does it have a metatable? */
    luaL_getmetatable(L, tname); /* get correct metatable */
    if not lua_rawequal(L, -1, -2):
        /* not the same? */
    p = None
    /* value is a userdata with wrong metatable */
    lua_pop(L, 2); /* remove both metatables */
    return p
return None
/* value is not a userdata with a metatable */


def luaL_checkudata(L, ud, tname) -> "LUALIB_API void":
    p = luaL_testudata(L, ud, tname)
    if p == None:
        typeerror(L, ud, tname)
    return p

# }======================================================


#
# {======================================================
# Argument check functions
# =======================================================

def luaL_checkoption(L, arg, def, lst) -> "LUALIB_API int":
    name = (def) ? luaL_optstring(L, arg, def) :
        pass  # TODO(snake): port the rest of this
    luaL_checkstring(L, arg)
    i: "int" = None
    while True:  # was: for(i=0; lst[i]; i++)  TODO(snake): figure out what this loop does
        if strcmp(lst[i], name) == 0:
            return i
    return luaL_argerror(L, arg, lua_pushfstring(L, "invalid option '%s'", name))


def luaL_checkstack(L, space, msg) -> "LUALIB_API void":
    # keep some extra space to run error routines, if needed
    extra = LUA_MINSTACK
    if not lua_checkstack(L, space + extra):
        if msg:
            luaL_error(L, "stack overflow (%s)", msg)
        else:
            luaL_error(L, "stack overflow")


def luaL_checktype(L, arg, t) -> "LUALIB_API void":
    if lua_type(L, arg) != t:
        tag_error(L, arg, t)


def luaL_checkany(L, arg) -> "LUALIB_API void":
    if lua_type(L, arg) == LUA_TNONE:
        luaL_argerror(L, arg, "value expected")


def luaL_checklstring(L, arg, len) -> "LUALIB_API const char":
    s = lua_tolstring(L, arg, len)
    if not s:
        tag_error(L, arg, LUA_TSTRING)
    return s


def luaL_optlstring(L, arg, def, len) -> "LUALIB_API const char":
    if lua_isnoneornil(L, arg):
        if len:
            *len = (def ? strlen(def) : 0)
        return def
    else:
        return luaL_checklstring(L, arg, len)


def luaL_checknumber(L, arg) -> "LUALIB_API lua_Number":
    isnum: "int" = None
    d = lua_tonumberx(L, arg, isnum)
    if not isnum:
        tag_error(L, arg, LUA_TNUMBER)
    return d


def luaL_optnumber(L, arg, def) -> "LUALIB_API lua_Number":
    return luaL_opt(L, luaL_checknumber, arg, def)


def interror(L, arg) -> None:
    if lua_isnumber(L, arg):
        luaL_argerror(L, arg, "number has no integer representation")
    else:
        tag_error(L, arg, LUA_TNUMBER)


def luaL_checkinteger(L, arg) -> "LUALIB_API lua_Integer":
    isnum: "int" = None
    d = lua_tointegerx(L, arg, isnum)
    if not isnum:
        interror(L, arg)
    return d


def luaL_optinteger(L, arg, def) -> "LUALIB_API lua_Integer":
    return luaL_opt(L, luaL_checkinteger, arg, def)

# }======================================================


#
# {======================================================
# Generic Buffer manipulation
# =======================================================

#
# check whether buffer is using a userdata on the stack as a temporary
# buffer
buffonstack = lambda B: ((B).b != (B).initb)


#
# returns a pointer to a free area with at least 'sz' bytes
def luaL_prepbuffsize(B, sz) -> "LUALIB_API char":
    L = B.L
    if B.size - B.n < sz:
        { /* not enough space? */
    newbuff: "char" = None
    newsize = B.size * 2
    /* double buffer size */
    if newsize - B.n < sz:
        /* not big enough? */
    newsize = B.n + sz
    if newsize < B.n or newsize - B.n < sz:
        luaL_error(L, "buffer too large")
    # create larger buffer
    newbuff = lua_newuserdata(L, newsize * len(char))
    # move content to new buffer
    memcpy(newbuff, B.b, B.n * len(char))
    if buffonstack(B):
        lua_remove(L, -2); /* remove old buffer */
    B.b = newbuff
    B.size = newsize
return &B.b[B.n]


def luaL_addlstring(B, s, l) -> "LUALIB_API void":
    b = luaL_prepbuffsize(B, l)
    memcpy(b, s, l * len(char))
    luaL_addsize(B, l)


def luaL_addstring(B, s) -> "LUALIB_API void":
    luaL_addlstring(B, s, strlen(s))


def luaL_pushresult(B) -> "LUALIB_API void":
    L = B.L
    lua_pushlstring(L, B.b, B.n)
    if buffonstack(B):
        lua_remove(L, -2); /* remove old buffer */


def luaL_pushresultsize(B, sz) -> "LUALIB_API void":
    luaL_addsize(B, sz)
    luaL_pushresult(B)


def luaL_addvalue(B) -> "LUALIB_API void":
    L = B.L
    l: "size_t" = None
    s = lua_tolstring(L, -1, l)
    if buffonstack(B):
        lua_insert(L, -2); /* put value below buffer */
    luaL_addlstring(B, s, l)
    lua_remove(L, (buffonstack(B)) ? -2 : -1); /* remove value */


def luaL_buffinit(L, B) -> "LUALIB_API void":
    B.L = L
    B.b = B.initb
    B.n = 0
    B.size = LUAL_BUFFERSIZE


def luaL_buffinitsize(L, B, sz) -> "LUALIB_API char":
    luaL_buffinit(L, B)
    return luaL_prepbuffsize(B, sz)

# }======================================================


#
# {======================================================
# Reference system
# =======================================================

# index of free-list header
freelist = 0


def luaL_ref(L, t) -> "LUALIB_API int":
    ref: "int" = None
    if lua_isnil(L, -1):
        lua_pop(L, 1); /* remove from stack */
        return LUA_REFNIL
        /* 'nil' has a unique fixed reference */
    t = lua_absindex(L, t)
    lua_rawgeti(L, t, freelist); /* get first free element */
    ref = lua_tointeger(L, -1); /* ref = t[freelist] */
    lua_pop(L, 1); /* remove it from stack */
    if ref != 0:
        { /* any free element? */
    lua_rawgeti(L, t, ref); /* remove it from list */
    lua_rawseti(L, t, freelist); /* (t[freelist] = t[ref]) */
else:
    /* no free elements */
ref = lua_rawlen(L, t) + 1; /* get a reference */
lua_rawseti(L, t, ref)
return ref


def luaL_unref(L, t, ref) -> "LUALIB_API void":
    if ref >= 0:
        t = lua_absindex(L, t)
        lua_rawgeti(L, t, freelist)
        lua_rawseti(L, t, ref); /* t[ref] = t[freelist] */
        lua_pushinteger(L, ref)
        lua_rawseti(L, t, freelist); /* t[freelist] = ref */

# }======================================================


#
# {======================================================
# Load functions
# =======================================================

@dataclass  # was a struct
class LoadF:
    self.n: "int" = None
    /* number of pre-read characters */
    self.f: "FILE" = None
    /* file being read */
    self.buff = [None] * BUFSIZ  # was char[BUFSIZ]
    /* area for reading file */


def getF(L, ud, size) -> "char":
    lf = ud
    L; /* not used */
    if lf.n > 0:
        { /* are there pre-read characters to be read? */
    *size = lf.n; /* return them (chars already in buffer) */
    lf.n = 0
    /* no more pre-read characters */
else:
    { /* read a block from file */
# 'fread' can return > 0 *and* set the EOF flag. If next call to
# 'getF' called 'fread', it might still wait for user input.
# The next check avoids this problem.
if feof(lf.f):
    return None
*size = fread(lf.buff, 1, len(lf.buff), lf.f); /* read block */
return lf.buff


def errfile(L, what, fnameindex) -> "int":
    serr = strerror(errno)
    filename = lua_tostring(L, fnameindex) + 1
    lua_pushfstring(L, "cannot %s %s: %s", what, filename, serr)
    lua_remove(L, fnameindex)
    return LUA_ERRFILE


def skipBOM(lf) -> "int":
    p = "\xEF\xBB\xBF"
    /* Utf8 BOM mark */
    c: "int" = None
    lf.n = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        c = getc(lf.f)
        if c == EOF or c != *(const unsigned char *)p += 1:
            return c
        lf.buff[lf.n += 1] = c; /* to be read by the parser */
    if not (*p != '\0'): break  # end of do-while
    lf.n = 0
    /* prefix matched
    discard it */
    return getc(lf.f); /* return next character */


#
# reads the first character of file 'f' and skips an optional BOM mark
# in its beginning plus its first line if it starts with '#'. Returns
# true if it skipped the first line.  In any case, '*cp' has the
# first "valid" character of the file (after the optional BOM and
# a first-line comment).
def skipcomment(lf, cp) -> "int":
    c = *cp = skipBOM(lf)
    if c == '#':
        { /* first line is a comment (Unix exec. file)? */
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* skip first line */
    c = getc(lf.f)
if not (c != EOF and c != '\n'): break  # end of do-while
*cp = getc(lf.f); /* skip end-of-line, if present */
return 1
/* there was a comment */
else:
    return 0
    /* no comment */


def luaL_loadfilex(L, filename, mode) -> "LUALIB_API int":
    lf: "LoadF" = None
    int status, readstatus
    c: "int" = None
    fnameindex = lua_gettop(L) + 1; /* index of filename on the stack */
    if filename == None:
        lua_pushliteral(L, "=stdin")
        lf.f = stdin
    else:
        lua_pushfstring(L, "@%s", filename)
        lf.f = fopen(filename, "r")
        if lf.f == None:
            return errfile(L, "open", fnameindex)
    if skipcomment(lf, c):
        /* read initial portion */
    lf.buff[lf.n += 1] = '\n'
    /* add line to correct line numbers */
    if c == LUA_SIGNATURE[0] and filename:
        { /* binary file? */
    lf.f = freopen(filename, "rb", lf.f); /* reopen in binary mode */
    if lf.f == None:
        return errfile(L, "reopen", fnameindex)
    skipcomment(lf, c); /* re-read initial portion */
if c != EOF:
    lf.buff[lf.n += 1] = c; /* 'c' is the first character of the stream */
status = lua_load(L, getF, lf, lua_tostring(L, -1), mode)
readstatus = ferror(lf.f)
if filename:
    fclose(lf.f)
    /* close file (even in case of errors) */
if readstatus:
    lua_settop(L, fnameindex); /* ignore results from 'lua_load' */
    return errfile(L, "read", fnameindex)
lua_remove(L, fnameindex)
return status


@dataclass  # was a struct
class LoadS:
    self.s: "char" = None
    self.size: "size_t" = None


def getS(L, ud, size) -> "char":
    ls = ud
    L; /* not used */
    if ls.size == 0:
        return None
    *size = ls.size
    ls.size = 0
    return ls.s


def luaL_loadbufferx(L, buff, size, name, mode) -> "LUALIB_API int":
    ls: "LoadS" = None
    ls.s = buff
    ls.size = size
    return lua_load(L, getS, ls, name, mode)


def luaL_loadstring(L, s) -> "LUALIB_API int":
    return luaL_loadbuffer(L, s, strlen(s), s)

# }======================================================



def luaL_getmetafield(L, obj, event) -> "LUALIB_API int":
    if not lua_getmetatable(L, obj):
        /* no metatable? */
    return LUA_TNIL
    else:
        tt: "int" = None
        lua_pushstring(L, event)
        tt = lua_rawget(L, -2)
        if tt == LUA_TNIL:
            /* is metafield nil? */
        lua_pop(L, 2); /* remove metatable and metafield */
        else:
            lua_remove(L, -2); /* remove only metatable */
        return tt
        /* return metafield type */


def luaL_callmeta(L, obj, event) -> "LUALIB_API int":
    obj = lua_absindex(L, obj)
    if luaL_getmetafield(L, obj, event) == LUA_TNIL:
        /* no metafield? */
    return 0
    lua_pushvalue(L, obj)
    lua_call(L, 1, 1)
    return 1


def luaL_len(L, idx) -> "LUALIB_API lua_Integer":
    l: "lua_Integer" = None
    isnum: "int" = None
    lua_len(L, idx)
    l = lua_tointegerx(L, -1, isnum)
    if not isnum:
        luaL_error(L, "object length is not an integer")
    lua_pop(L, 1); /* remove object */
    return l


def luaL_tolstring(L, idx, len) -> "LUALIB_API const char":
    if not luaL_callmeta(L, idx, "__tostring"):
        { /* no metafield? */
    match lua_type(L, idx):
        case LUA_TNUMBER:
            if lua_isinteger(L, idx):
                lua_pushfstring(L, "%I", lua_tointeger(L, idx))
            else:
                lua_pushfstring(L, "%f", lua_tonumber(L, idx))
            break
        case LUA_TSTRING:
            lua_pushvalue(L, idx)
        break
        case LUA_TBOOLEAN:
            lua_pushstring(L, (lua_toboolean(L, idx) ? "true" : "false"))
        break
        case LUA_TNIL:
            lua_pushliteral(L, "nil")
        break
        case _:
            lua_pushfstring(L, "%s: %p", luaL_typename(L, idx), lua_topointer(L, idx))
        break
return lua_tolstring(L, -1, len)


#
# {======================================================
# Compatibility with 5.1 module functions
# =======================================================
# #if defined(LUA_COMPAT_MODULE)

def luaL_findtable(L, idx, fname, szhint) -> "char":
    e: "char" = None
    if idx:
        lua_pushvalue(L, idx)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e = strchr(fname, '.')
        if e == None:
            e = fname + strlen(fname)
        lua_pushlstring(L, fname, e - fname)
        if lua_rawget(L, -2) == LUA_TNIL:
            { /* no such field? */
        lua_pop(L, 1); /* remove self nil */
        lua_createtable(L, 0, (*e == '.' ? 1 : szhint)); /* table for field */
        lua_pushlstring(L, fname, e - fname)
        lua_pushvalue(L, -2)
        lua_settable(L, -4); /* set table into field */
    elif not lua_istable(L, -1):
        { /* field has a non-table value? */
    lua_pop(L, 2); /* remove table and value */
    return fname
    /* return problematic part of the name */
lua_remove(L, -2); /* remove previous table */
fname = e + 1
if not (*e == '.'): break  # end of do-while
return None


#
# Count number of elements in a luaL_Reg list.
def libsize(l) -> "int":
    size = 0
    while True:  # was: for(; l && l->name; l++)  TODO(snake): figure out what this loop does
        size += 1
    return size


#
# Find or create a module table with a given name. The function
# first looks at the _LOADED table and, if that fails, try a
# global variable with that name. In any case, leaves on the stack
# the module table.
def luaL_pushmodule(L, modname, sizehint) -> "LUALIB_API void":
    luaL_findtable(L, LUA_REGISTRYINDEX, "_LOADED", 1); /* get _LOADED table */
    if lua_getfield(L, -1, modname) != LUA_TTABLE:
        { /* no _LOADED[modname]? */
    lua_pop(L, 1); /* remove previous result */
    # try global variable (and create one if it does not exist)
    lua_pushglobaltable(L)
    if luaL_findtable(L, 0, modname, sizehint) != None:
        luaL_error(L, "name conflict for module '%s'", modname)
    lua_pushvalue(L, -1)
    lua_setfield(L, -3, modname); /* _LOADED[modname] = table */
lua_remove(L, -2); /* remove _LOADED table */


def luaL_openlib(L, libname, l, nup) -> "LUALIB_API void":
    luaL_checkversion(L)
    if libname:
        luaL_pushmodule(L, libname, libsize(l)); /* get/create library table */
        lua_insert(L, -(nup + 1)); /* move library table to below upvalues */
    if l:
        luaL_setfuncs(L, l, nup)
    else:
        lua_pop(L, nup); /* remove upvalues */

# #endif
# }======================================================

#
# set functions from list 'l' into table at top - 'nup'; each
# function gets the 'nup' elements at the top as upvalues.
# Returns with only the table at the stack.
def luaL_setfuncs(L, l, nup) -> "LUALIB_API void":
    luaL_checkstack(L, nup, "too many upvalues")
    while True:  # was: for(; l->name != NULL; l++)  TODO(snake): figure out what this loop does
        { /* fill the table with given functions */
    i: "int" = None
    for i in range(0, nup):
        /* copy upvalues to the top */
    lua_pushvalue(L, -nup)
    lua_pushcclosure(L, l.func, nup); /* closure with those upvalues */
    lua_setfield(L, -(nup + 2), l.name)
lua_pop(L, nup); /* remove upvalues */


#
# ensure that stack[idx][fname] has a table and push that table
# into the stack
def luaL_getsubtable(L, idx, fname) -> "LUALIB_API int":
    if lua_getfield(L, idx, fname) == LUA_TTABLE:
        return 1
        /* table already there */
    else:
        lua_pop(L, 1); /* remove previous result */
        idx = lua_absindex(L, idx)
        lua_newtable(L)
        lua_pushvalue(L, -1); /* copy to be left at top */
        lua_setfield(L, idx, fname); /* assign table to field */
        return 0
        /* False, because did not find table there */


#
# Stripped-down 'require': After checking "loaded" table, calls 'openf'
# to open a module, registers the result in 'package.loaded' table and,
# if 'glb' is true, also registers the result in the global table.
# Leaves resulting module on the top.
def luaL_requiref(L, modname, openf, glb) -> "LUALIB_API void":
    luaL_getsubtable(L, LUA_REGISTRYINDEX, "_LOADED")
    lua_getfield(L, -1, modname); /* _LOADED[modname] */
    if not lua_toboolean(L, -1):
        { /* package not already loaded? */
    lua_pop(L, 1); /* remove field */
    lua_pushcfunction(L, openf)
    lua_pushstring(L, modname); /* argument to open function */
    lua_call(L, 1, 1); /* call 'openf' to open module */
    lua_pushvalue(L, -1); /* make copy of module (call result) */
    lua_setfield(L, -3, modname); /* _LOADED[modname] = module */
lua_remove(L, -2); /* remove _LOADED table */
if glb:
    lua_pushvalue(L, -1); /* copy of module */
    lua_setglobal(L, modname); /* _G[modname] = module */


def luaL_gsub(L, s, p, r) -> "LUALIB_API const char":
    wild: "char" = None
    l = strlen(p)
    b: "luaL_Buffer" = None
    luaL_buffinit(L, b)
    while (wild = strstr(s, p)) != None:
        luaL_addlstring(b, s, wild - s); /* push prefix */
        luaL_addstring(b, r); /* push replacement in place of pattern */
        s = wild + l
        /* continue after 'p' */
    luaL_addstring(b, s); /* push last suffix */
    luaL_pushresult(b)
    return lua_tostring(L, -1)


def l_alloc(ud, ptr, osize, nsize) -> None:
    ud; osize; /* not used */
    if nsize == 0:
        free(ptr)
        return None
    else:
        return realloc(ptr, nsize)


def panic(L) -> "int":
    lua_writestringerror("PANIC: unprotected error in call to Lua API (%s)\n", lua_tostring(L, -1))
    return 0
    /* return to Lua to abort */


def luaL_newstate() -> "LUALIB_API lua_State":
    L = lua_newstate(l_alloc, None)
    if L:
        lua_atpanic(L, panic)
    return L


def luaL_checkversion_(L, ver, sz) -> "LUALIB_API void":
    v = lua_version(L)
    if sz != LUAL_NUMSIZES:
        /* check numeric types */
    luaL_error(L, "core and library have incompatible numeric types")
    if v != lua_version(None):
        luaL_error(L, "multiple Lua VMs detected")
    elif *v != ver:
        luaL_error(L, "version mismatch: app. needs %f, Lua core provides %f", ver, *v)
