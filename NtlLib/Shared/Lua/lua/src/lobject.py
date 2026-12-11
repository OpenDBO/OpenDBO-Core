# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lobject.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lobject.c` (480 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lobject.c,v 2.104 2015/04/11 18:30:08 roberto Exp $
# Some generic functions over Lua objects
# See Copyright Notice in lua.h

lobject_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import locale  # surely this is on PyPI
import math  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lctype import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from lvm import *  # noqa: F403 (it is fine)



LUAI_DDEF const TValue luaO_nilobject_ = [NILCONSTANT]


#
# converts an integer to a "floating point byte", represented as
# (eeeeexxx), where the real value is (1xxx) * 2^(eeeee - 1) if
# eeeee != 0 and (xxx) otherwise.
def luaO_int2fb(x) -> "int":
    e = 0
    /* exponent */
    if x < 8:
        return x
    while x >= (8 << 4):
        { /* coarse steps */
    x = (x + 0xf) >> 4; /* x = ceil(x / 16) */
    e += 4
while x >= (8 << 1):
    { /* fine steps */
x = (x + 1) >> 1; /* x = ceil(x / 2) */
e += 1
return ((e+1) << 3) | (cast_int(x) - 8)


# converts back
def luaO_fb2int(x) -> "int":
    e = (x >> 3) & 0x1f
    if e == 0:
        return x
    else:
        return ((x & 7) + 8) << (e - 1)


#
# Computes ceil(log2(x))
def luaO_ceillog2(x) -> "int":
    log_2 = [ /* log_2[i] = ceil(log2(i - 1)) */
    0,1,2,2,3,3,3,3,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,
    6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,
    7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,
    7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,
    8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,
    8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,
    8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,
    8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8
l = 0
x -= 1
while x >= 256:
    l += 8
    x >>= 8
return l + log_2[x]


def intarith(L, op, v1, v2) -> "lua_Integer":
    match op:
        case LUA_OPADD:
            return intop(+, v1, v2)
        case LUA_OPSUB:
            return intop(-, v1, v2)
        case LUA_OPMUL:
            return intop(*, v1, v2)
        case LUA_OPMOD:
            return luaV_mod(L, v1, v2)
        case LUA_OPIDIV:
            return luaV_div(L, v1, v2)
        case LUA_OPBAND:
            return intop(&, v1, v2)
        case LUA_OPBOR:
            return intop(|, v1, v2)
        case LUA_OPBXOR:
            return intop(^, v1, v2)
        case LUA_OPSHL:
            return luaV_shiftl(v1, v2)
        case LUA_OPSHR:
            return luaV_shiftl(v1, -v2)
        case LUA_OPUNM:
            return intop(-, 0, v1)
        case LUA_OPBNOT:
            return intop(^, ~l_castS2U(0), v1)
        case _:
            lua_assert(0)
            return 0


def numarith(L, op, v1, v2) -> "lua_Number":
    match op:
        case LUA_OPADD:
            return luai_numadd(L, v1, v2)
        case LUA_OPSUB:
            return luai_numsub(L, v1, v2)
        case LUA_OPMUL:
            return luai_nummul(L, v1, v2)
        case LUA_OPDIV:
            return luai_numdiv(L, v1, v2)
        case LUA_OPPOW:
            return luai_numpow(L, v1, v2)
        case LUA_OPIDIV:
            return luai_numidiv(L, v1, v2)
        case LUA_OPUNM:
            return luai_numunm(L, v1)
        case LUA_OPMOD:
            m: "lua_Number" = None
            luai_nummod(L, v1, v2, m)
            return m
        case _:
            lua_assert(0)
            return 0


def luaO_arith(L, op, p1, p2, res) -> None:
    match op:
        case LUA_OPBAND:
            case LUA_OPBOR: case LUA_OPBXOR:
                pass  # TODO(snake): port the rest of this
        case LUA_OPSHL:
            case LUA_OPSHR:
                pass  # TODO(snake): port the rest of this
        case LUA_OPBNOT:
            { /* operate only on integers */
        i1: "lua_Integer" = None
        i2: "lua_Integer" = None
        if tointeger(p1, i1) and tointeger(p2, i2):
            setivalue(res, intarith(L, op, i1, i2))
            return
        else:
            break
            /* go to the end */
    case LUA_OPDIV:
        case LUA_OPPOW: { /* operate only on floats */
    n1: "lua_Number" = None
    n2: "lua_Number" = None
    if tonumber(p1, n1) and tonumber(p2, n2):
        setfltvalue(res, numarith(L, op, n1, n2))
        return
    else:
        break
        /* go to the end */
case _:
    { /* other operations */
n1: "lua_Number" = None
n2: "lua_Number" = None
if ttisinteger(p1) and ttisinteger(p2):
    setivalue(res, intarith(L, op, ivalue(p1), ivalue(p2)))
    return
elif tonumber(p1, n1) and tonumber(p2, n2):
    setfltvalue(res, numarith(L, op, n1, n2))
    return
else:
    break
    /* go to the end */
# could not perform raw operation; try metamethod
lua_assert(L != None); /* should not fail when folding (compile time) */
luaT_trybinTM(L, p1, p2, res, cast(TMS, (op - LUA_OPADD) + TM_ADD))


def luaO_hexavalue(c) -> "int":
    if lisdigit(c):
        return c - '0'
    else:
        return (ltolower(c) - 'a') + 10


def isneg(s) -> "int":
    if **s == '-':
        (*s)++
        return 1
    elif **s == '+':
        (*s)++
    return 0



#
# {==================================================================
# Lua's implementation for 'lua_strx2number'
# ===================================================================

# #if !defined(lua_strx2number)  (preprocessor? i barely know her)

# maximum number of significant digits to read (to avoid overflows
# even with single floats)
MAXSIGDIG = 30

#
# convert an hexadecimal numeric string to a number, following
# C99 specification for 'strtod'
def lua_strx2number(s, endptr) -> "lua_Number":
    dot = lua_getlocaledecpoint()
    r = 0.0; /* result (accumulator) */
    sigdig = 0
    /* number of significant digits */
    nosigdig = 0
    /* number of non-significant digits */
    e = 0
    /* exponent correction */
    neg: "int" = None
    /* 1 if number is negative */
    hasdot = 0
    /* True after seen a dot */
    *endptr = cast(char *, s); /* nothing is valid yet */
    while lisspace(cast_uchar(*s)):
        s += 1
        /* skip initial spaces */
    neg = isneg(s); /* check signal */
    if not (*s == '0' and (*(s + 1) == 'x' or *(s + 1) == 'X')):
        /* check '0x' */
    return 0.0; /* invalid format (no '0x') */
    while True:  # was: for(s += 2; ; s++)  TODO(snake): figure out what this loop does
        { /* skip '0x' and read numeral */
    if *s == dot:
        if hasdot:
            break
            /* second dot? stop loop */
        else:
            hasdot = 1
    elif lisxdigit(cast_uchar(*s)):
        if sigdig == 0 and *s == '0':
            /* non-significant digit (zero)? */
        nosigdig += 1
        elif sigdig += 1 <= MAXSIGDIG:
            /* can read it without overflow? */
        r = (r * cast_num(16.0)) + luaO_hexavalue(*s)
        else:
            e += 1
            /* too many digits
            ignore, but still count for exponent */
        if hasdot:
            e -= 1
            /* decimal digit? correct exponent */
    else:
        break
        /* neither a dot nor a digit */
if nosigdig + sigdig == 0:
    /* no digits? */
return 0.0
/* invalid format */
*endptr = cast(char *, s); /* valid up to here */
e *= 4
/* each digit multiplies/divides value by 2^4 */
if *s == 'p' or *s == 'P':
    { /* exponent part? */
exp1 = 0
/* exponent value */
neg1: "int" = None
/* exponent signal */
s += 1
/* skip 'p' */
neg1 = isneg(s); /* signal */
if not lisdigit(cast_uchar(*s)):
    return 0.0
    /* invalid
    must have at least one digit */
while lisdigit(cast_uchar(*s)):
    /* read exponent */
exp1 = exp1 * 10 + *(s += 1) - '0'
if neg1:
    exp1 = -exp1
e += exp1
*endptr = cast(char *, s); /* valid up to here */
if neg:
    r = -r
return l_mathop(r, e)

# #endif
# }======================================================


def l_str2d(s, result) -> "char":
    endptr: "char" = None
    if strpbrk(s, "nN"):
        /* reject 'inf' and 'nan' */
    return None
    elif strpbrk(s, "xX"):
        /* hex? */
    *result = lua_strx2number(s, endptr)
    else:
        *result = lua_str2number(s, endptr)
    if endptr == s:
        return None
        /* nothing recognized */
    while lisspace(cast_uchar(*endptr)):
        endptr += 1
    return (*endptr == '\0' ? endptr : None); /* OK if no trailing characters */


def l_str2int(s, result) -> "char":
    a = 0
    empty = 1
    neg: "int" = None
    while lisspace(cast_uchar(*s)):
        s += 1
        /* skip initial spaces */
    neg = isneg(s)
    if s[0] == '0' and (s[1] == 'x' or s[1] == 'X'):
        { /* hex? */
    s += 2
    /* skip '0x' */
    while True:  # was: for(; lisxdigit(cast_uchar(*s)); s++)  TODO(snake): figure out what this loop does
        a = a * 16 + luaO_hexavalue(*s)
        empty = 0
else:
    { /* decimal */
while True:  # was: for(; lisdigit(cast_uchar(*s)); s++)  TODO(snake): figure out what this loop does
    a = a * 10 + *s - '0'
    empty = 0
while lisspace(cast_uchar(*s)):
    s += 1
    /* skip trailing spaces */
if empty or *s != '\0':
    return None
    /* something wrong in the numeral */
else:
    *result = l_castU2S((neg) ? 0 - a : a)
    return s


def luaO_str2num(s, o) -> "size_t":
    i: "lua_Integer" = None
    n: "lua_Number" = None
    e: "char" = None
    if (e = l_str2int(s, i)) != None:
        { /* try as an integer */
    setivalue(o, i)
elif (e = l_str2d(s, n)) != None:
    { /* else try as a float */
setfltvalue(o, n)
else:
    return 0
    /* conversion failed */
return (e - s) + 1; /* success; return string size */


def luaO_utf8esc(buff, x) -> "int":
    n = 1; /* number of bytes put in buffer (backwards) */
    lua_assert(x <= 0x10FFFF)
    if x < 0x80:
        /* ascii? */
    buff[UTF8BUFFSZ - 1] = cast(char, x)
    else:
        { /* need continuation bytes */
    mfb = 0x3f
    /* maximum that fits in first byte */
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* add continuation bytes */
    buff[UTF8BUFFSZ - (n += 1)] = cast(char, 0x80 | (x & 0x3f))
    x >>= 6
    /* remove added bits */
    mfb >>= 1
    /* now there is one less bit available in first byte */
while x > mfb:
    /* still needs continuation byte? */
buff[UTF8BUFFSZ - n] = cast(char, (~mfb << 1) | x); /* add first byte */
return n


# maximum length of the conversion of a number to a string
MAXNUMBER2STR = 50


#
# Convert a number object to a string
def luaO_tostring(L, obj) -> None:
    buff = [None] * MAXNUMBER2STR  # was char[MAXNUMBER2STR]
    len: "size_t" = None
    lua_assert(ttisnumber(obj))
    if ttisinteger(obj):
        len = lua_integer2str(buff, ivalue(obj))
    else:
        len = lua_number2str(buff, fltvalue(obj))
        # #if !defined(LUA_COMPAT_FLOATSTRING)
        if buff[strspn(buff, "-0123456789")] == '\0':
            { /* looks like an int? */
        buff[len += 1] = lua_getlocaledecpoint()
        buff[len += 1] = '0'
        /* adds '.0' to result */
    # #endif
setsvalue2s(L, obj, luaS_newlstr(L, buff, len))


def pushstr(L, str, l) -> None:
    setsvalue2s(L, L.top += 1, luaS_newlstr(L, str, l))


# this function handles only '%d', '%c', '%f', '%p', and '%s'
# conventional formats, plus Lua-specific '%I' and '%U'
def luaO_pushvfstring(L, fmt, argp) -> "char":
    n = 0
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        e = strchr(fmt, '%')
        if e == None:
            break
        luaD_checkstack(L, 2); /* fmt + item */
        pushstr(L, fmt, e - fmt)
        match *(e+1):
            case 's':
                s = va_arg(argp, char *)
                if s == None:
                    s = "(null)"
                pushstr(L, s, strlen(s))
                break
            case 'c':
                buff = cast(char, va_arg(argp, int))
                if lisprint(cast_uchar(buff)):
                    pushstr(L, buff, 1)
                else:
                    /* non-printable character
                    print its code */
                luaO_pushfstring(L, "<\\%d>", cast_uchar(buff))
                break
            case 'd':
                setivalue(L.top += 1, va_arg(argp, int))
                luaO_tostring(L, L.top - 1)
                break
            case 'I':
                setivalue(L.top += 1, cast(lua_Integer, va_arg(argp, l_uacInt)))
                luaO_tostring(L, L.top - 1)
                break
            case 'f':
                setfltvalue(L.top += 1, cast_num(va_arg(argp, l_uacNumber)))
                luaO_tostring(L, L.top - 1)
                break
            case 'p':
                char buff[4*len(void *) + 8]; /* should be enough space for a '%p' */
                l = sprintf(buff, "%p", va_arg(argp, void *))
                pushstr(L, buff, l)
                break
            case 'U':
                buff = [None] * UTF8BUFFSZ  # was char[UTF8BUFFSZ]
                l = luaO_utf8esc(buff, cast(long, va_arg(argp, long)))
                pushstr(L, buff + UTF8BUFFSZ - l, l)
                break
            case '%':
                pushstr(L, "%", 1)
                break
            case _:
                luaG_runerror(L, "invalid option '%%%c' to 'lua_pushfstring'", *(e + 1))
        n += 2
        fmt = e+2
    luaD_checkstack(L, 1)
    pushstr(L, fmt, strlen(fmt))
    if n > 0:
        luaV_concat(L, n + 1)
    return svalue(L.top - 1)


def luaO_pushfstring(L, fmt, *args) -> "char":
    msg: "char" = None
    argp: "va_list" = None
    va_start(argp, fmt)
    msg = luaO_pushvfstring(L, fmt, argp)
    va_end(argp)
    return msg


# number of chars of a literal string without the ending \0
LL = lambda x: (len(x)/len(char) - 1)

RETS = "..."
PRE = "[string \""
POS = "\"]"

addstr = lambda a,b,l: ( memcpy(a,b,(l) * len(char)), a += (l) )

def luaO_chunkid(out, source, bufflen) -> None:
    l = strlen(source)
    if *source == '=':
        { /* 'literal' source */
    if l <= bufflen:
        /* small enough? */
    memcpy(out, source + 1, l * len(char))
    else:
        { /* truncate it */
    addstr(out, source + 1, bufflen - 1)
    *out = '\0'
elif *source == '@':
    { /* file name */
if l <= bufflen:
    /* small enough? */
memcpy(out, source + 1, l * len(char))
else:
    { /* add '...' before rest of name */
addstr(out, RETS, LL(RETS))
bufflen -= LL(RETS)
memcpy(out, source + 1 + l - bufflen, bufflen * len(char))
else:
    { /* string
    format as [string "source"] */
nl = strchr(source, '\n'); /* find first line (if any) */
addstr(out, PRE, LL(PRE)); /* add prefix */
bufflen -= LL(PRE RETS POS) + 1; /* save space for prefix+suffix+'\0' */
if l < bufflen and nl == None:
    { /* small one-line source? */
addstr(out, source, l); /* keep it */
else:
    if nl != None:
        l = nl - source
        /* stop at first newline */
    if l > bufflen:
        l = bufflen
    addstr(out, source, l)
    addstr(out, RETS, LL(RETS))
memcpy(out, POS, (LL(POS) + 1) * len(char))
