# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lstrlib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lstrlib.c` (1515 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lstrlib.c,v 1.229 2015/05/20 17:39:23 roberto Exp $
# Standard library for string operations and pattern-matching
# See Copyright Notice in lua.h

lstrlib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import ctype  # surely this is on PyPI
import float  # surely this is on PyPI
import limits  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


#
# maximum number of captures that a pattern can do during
# pattern-matching. This limit is arbitrary.
# #if !defined(LUA_MAXCAPTURES)  (preprocessor? i barely know her)
LUA_MAXCAPTURES = 32
# #endif


# macro to 'unsign' a character
uchar = lambda c: ((c))


#
# Some sizes are better limited to fit in 'int', but must also fit in
# 'size_t'. (We assume that 'lua_Integer' cannot be smaller than 'int'.)
MAXSIZE = True
(len(size_t) < len(int) ? (~(size_t)0) : (INT_MAX))




def str_len(L) -> "int":
    l: "size_t" = None
    luaL_checklstring(L, 1, l)
    lua_pushinteger(L, l)
    return 1


# translate a relative string position: negative means back from end
def posrelat(pos, len) -> "lua_Integer":
    if pos >= 0:
        return pos
    elif 0 - pos > len:
        return 0
    else:
        return len + pos + 1


def str_sub(L) -> "int":
    l: "size_t" = None
    s = luaL_checklstring(L, 1, l)
    start = posrelat(luaL_checkinteger(L, 2), l)
    end = posrelat(luaL_optinteger(L, 3, -1), l)
    if start < 1:
        start = 1
    if end > l:
        end = l
    if start <= end:
        lua_pushlstring(L, s + start - 1, (end - start) + 1)
    else:
        lua_pushliteral(L, "")
    return 1


def str_reverse(L) -> "int":
    size_t l, i
    b: "luaL_Buffer" = None
    s = luaL_checklstring(L, 1, l)
    p = luaL_buffinitsize(L, b, l)
    for i in range(0, l):
        p[i] = s[l - i - 1]
    luaL_pushresultsize(b, l)
    return 1


def str_lower(L) -> "int":
    l: "size_t" = None
    i: "size_t" = None
    b: "luaL_Buffer" = None
    s = luaL_checklstring(L, 1, l)
    p = luaL_buffinitsize(L, b, l)
    for i in range(0, l):
        p[i] = tolower(uchar(s[i]))
    luaL_pushresultsize(b, l)
    return 1


def str_upper(L) -> "int":
    l: "size_t" = None
    i: "size_t" = None
    b: "luaL_Buffer" = None
    s = luaL_checklstring(L, 1, l)
    p = luaL_buffinitsize(L, b, l)
    for i in range(0, l):
        p[i] = toupper(uchar(s[i]))
    luaL_pushresultsize(b, l)
    return 1


def str_rep(L) -> "int":
    size_t l, lsep
    s = luaL_checklstring(L, 1, l)
    n = luaL_checkinteger(L, 2)
    sep = luaL_optlstring(L, 3, "", lsep)
    if n <= 0:
        lua_pushliteral(L, "")
    elif l + lsep < l or l + lsep > MAXSIZE / n:
        /* may overflow? */
    return luaL_error(L, "resulting string too large")
    else:
        totallen = n * l + (n - 1) * lsep
        b: "luaL_Buffer" = None
        p = luaL_buffinitsize(L, b, totallen)
        while n -= 1 > 1:
            { /* first n-1 copies (followed by separator) */
        memcpy(p, s, l * len(char)); p += l
        if lsep > 0:
            { /* empty 'memcpy' is not that cheap */
        memcpy(p, sep, lsep * len(char))
        p += lsep
memcpy(p, s, l * len(char)); /* last copy (not followed by separator) */
luaL_pushresultsize(b, totallen)
return 1


def str_byte(L) -> "int":
    l: "size_t" = None
    s = luaL_checklstring(L, 1, l)
    posi = posrelat(luaL_optinteger(L, 2, 1), l)
    pose = posrelat(luaL_optinteger(L, 3, posi), l)
    int n, i
    if posi < 1:
        posi = 1
    if pose > l:
        pose = l
    if posi > pose:
        return 0
        /* empty interval
        return no values */
    if pose - posi >= INT_MAX:
        /* arithmetic overflow? */
    return luaL_error(L, "string slice too long")
    n = (pose - posi) + 1
    luaL_checkstack(L, n, "string slice too long")
    for i in range(0, n):
        lua_pushinteger(L, uchar(s[posi+i-1]))
    return n


def str_char(L) -> "int":
    n = lua_gettop(L); /* number of arguments */
    i: "int" = None
    b: "luaL_Buffer" = None
    p = luaL_buffinitsize(L, b, n)
    for i in range(1, n + 1):
        c = luaL_checkinteger(L, i)
        luaL_argcheck(L, uchar(c) == c, i, "value out of range")
        p[i - 1] = uchar(c)
    luaL_pushresultsize(b, n)
    return 1


def writer(L, b, size, B) -> "int":
    L
    luaL_addlstring(B, b, size)
    return 0


def str_dump(L) -> "int":
    b: "luaL_Buffer" = None
    strip = lua_toboolean(L, 2)
    luaL_checktype(L, 1, LUA_TFUNCTION)
    lua_settop(L, 1)
    luaL_buffinit(L,b)
    if lua_dump(L, writer, b, strip) != 0:
        return luaL_error(L, "unable to dump given function")
    luaL_pushresult(b)
    return 1



#
# {======================================================
# PATTERN MATCHING
# =======================================================


CAP_UNFINISHED = (-1)
CAP_POSITION = (-2)


@dataclass  # was a struct
class MatchState:
    int matchdepth; /* control for recursive depth (to avoid C stack overflow) */
    self.src_init: "char" = None
    /* init of source string */
    const char *src_end; /* end ('\0') of source string */
    const char *p_end; /* end ('\0') of pattern */
    self.L: "lua_State" = None
    int level; /* total number of captures (finished or unfinished) */
    # struct  (no idea what this block is)
    if True:
        init: "char" = None
        len: "ptrdiff_t" = None
    capture[LUA_MAXCAPTURES]


# recursive function
def match(ms, s, p) -> "char": ...


# maximum recursion depth for 'match'
# #if !defined(MAXCCALLS)
MAXCCALLS = 200
# #endif


L_ESC = '%'
SPECIALS = "^$*+?.([%-"


def check_capture(ms, l) -> "int":
    l -= '1'
    if l < 0 or l >= ms.level or ms.capture[l].len == CAP_UNFINISHED:
        return luaL_error(ms.L, "invalid capture index %%%d", l + 1)
    return l


def capture_to_close(ms) -> "int":
    level = ms.level
    while True:  # was: for(level--; level>=0; level--)  TODO(snake): figure out what this loop does
        if ms.capture[level].len == CAP_UNFINISHED:
            return level
    return luaL_error(ms.L, "invalid pattern capture")


def classend(ms, p) -> "char":
    match *p += 1:
        case L_ESC:
            if p == ms.p_end:
                luaL_error(ms.L, "malformed pattern (ends with '%%')")
            return p+1
        case '[':
            if *p == '^':
                p += 1
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                { /* look for a ']' */
            if p == ms.p_end:
                luaL_error(ms.L, "malformed pattern (missing ']')")
            if *(p += 1) == L_ESC and p < ms.p_end:
                p += 1; /* skip escapes (e.g. '%]') */
        if not (*p != ']'): break  # end of do-while
        return p+1
    case _:
        return p


def match_class(c, cl) -> "int":
    res: "int" = None
    match tolower(cl):
        case 'a':
            res = isalpha(c)
            break
        case 'c':
            res = iscntrl(c)
            break
        case 'd':
            res = isdigit(c)
            break
        case 'g':
            res = isgraph(c)
            break
        case 'l':
            res = islower(c)
            break
        case 'p':
            res = ispunct(c)
            break
        case 's':
            res = isspace(c)
            break
        case 'u':
            res = isupper(c)
            break
        case 'w':
            res = isalnum(c)
            break
        case 'x':
            res = isxdigit(c)
            break
        case 'z':
            res = (c == 0)
            break
            /* deprecated option */
        case _:
            return (cl == c)
    return (islower(cl) ? res : not res)


def matchbracketclass(c, p, ec) -> "int":
    sig = 1
    if *(p+1) == '^':
        sig = 0
        p += 1
        /* skip the '^' */
    while p += 1 < ec:
        if *p == L_ESC:
            p += 1
            if match_class(c, uchar(*p)):
                return sig
        elif (*(p+1) == '-') and (p+2 < ec):
            p+=2
            if uchar(*(p-2)) <= c and c <= uchar(*p):
                return sig
        elif uchar(*p) == c:
            return sig
    return not sig


def singlematch(ms, s, p, ep) -> "int":
    if s >= ms.src_end:
        return 0
    else:
        c = uchar(*s)
        match *p:
            case '.':
                return 1
                /* matches any char */
            case L_ESC:
                return match_class(c, uchar(*(p+1)))
            case '[':
                return matchbracketclass(c, p, ep-1)
            case _:
                return (uchar(*p) == c)


def matchbalance(ms, s, p) -> "char":
    if p >= ms.p_end - 1:
        luaL_error(ms.L, "malformed pattern (missing arguments to '%%b')")
    if *s != *p:
        return None
    else:
        b = *p
        e = *(p+1)
        cont = 1
        while s += 1 < ms.src_end:
            if *s == e:
                if cont -= 1 == 0:
                    return s+1
            elif *s == b:
                cont += 1
    return None
    /* string ends out of balance */


def max_expand(ms, s, p, ep) -> "char":
    i = 0
    /* counts maximum expand for item */
    while singlematch(ms, s + i, p, ep):
        i += 1
    # keeps trying to match with the maximum repetitions
    while i>=0:
        res = match(ms, (s+i), ep+1)
        if res:
            return res
        i -= 1
        /* else didn't match
        reduce 1 repetition to try again */
    return None


def min_expand(ms, s, p, ep) -> "char":
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        res = match(ms, s, ep+1)
        if res != None:
            return res
        elif singlematch(ms, s, p, ep):
            s += 1
            /* try with one more repetition */
        else:
            return None


def start_capture(ms, s, p, what) -> "char":
    res: "char" = None
    level = ms.level
    if level >= LUA_MAXCAPTURES:
        luaL_error(ms.L, "too many captures")
    ms.capture[level].init = s
    ms.capture[level].len = what
    ms.level = level+1
    if (res=match(ms, s, p)) == None:
        /* match failed? */
    ms.level -= 1
    /* undo capture */
    return res


def end_capture(ms, s, p) -> "char":
    l = capture_to_close(ms)
    res: "char" = None
    ms.capture[l].len = s - ms.capture[l].init
    /* close capture */
    if (res = match(ms, s, p)) == None:
        /* match failed? */
    ms.capture[l].len = CAP_UNFINISHED
    /* undo capture */
    return res


def match_capture(ms, s, l) -> "char":
    len: "size_t" = None
    l = check_capture(ms, l)
    len = ms.capture[l].len
    if (ms.src_end-s) >= len and memcmp(ms.capture[l].init, s, len) == 0:
        return s+len
    else:
        return None


def match(ms, s, p) -> "char":
    if ms.matchdepth -= 1 == 0:
        luaL_error(ms.L, "pattern too complex")
    init: /* using goto's to optimize tail recursion */
    if p != ms.p_end:
        { /* end of pattern? */
    match *p:
        case '(':
            { /* start capture */ if (*(p + 1) == ')') /* position capture? */
        s = start_capture(ms, s, p + 2, CAP_POSITION)
        else:
            s = start_capture(ms, s, p + 1, CAP_UNFINISHED)
        break
    case ')':
        { /* end capture */
    s = end_capture(ms, s, p + 1)
    break
case '$':
    if (p + 1) != ms.p_end:
        /* is the '$' the last char in pattern? */
    raise GotoError('dflt')  # python does not do goto. we are sorry.
    /* no
    go to default */
    s = (s == ms.src_end) ? s : None; /* check end of string */
    break
case L_ESC:
    { /* escaped sequences not in the format class[*+?-]? */
match *(p + 1):
    case 'b':
        { /* balanced string? */
    s = matchbalance(ms, s, p + 2)
    if s != None:
        p += 4; goto init; /* return match(ms, s, p + 4); */
    /* else fail (s == None) */
    break
case 'f':
    { /* frontier? */
ep: "char" = None
previous: "char" = None
p += 2
if *p != '[':
    luaL_error(ms.L, "missing '[' after '%%f' in pattern")
ep = classend(ms, p); /* points to what is next */
previous = (s == ms.src_init) ? '\0' : *(s - 1)
if not matchbracketclass(uchar(previous), p, ep - 1) and matchbracketclass(uchar(*s), p, ep - 1):
    p = ep; goto init; /* return match(ms, s, ep); */
s = None
/* match failed */
break
case '0':
    case '1': case '2': case '3':
        pass  # TODO(snake): port the rest of this
case '4':
    case '5': case '6': case '7':
        pass  # TODO(snake): port the rest of this
case '8':
    case '9': { /* capture results (%0-%9)? */
s = match_capture(ms, s, uchar(*(p + 1)))
if s != None:
    p += 2; goto init; /* return match(ms, s, p + 2) */
break
case _:
    raise GotoError('dflt')  # python does not do goto. we are sorry.
break
case _:
    dflt: { /* pattern class plus optional suffix */
ep = classend(ms, p); /* points to optional suffix */
# does not match at least once?
if not singlematch(ms, s, p, ep):
    if *ep == '*' or *ep == '?' or *ep == '-':
        { /* accept empty? */
    p = ep + 1; goto init; /* return match(ms, s, ep + 1); */
else:
    /* '+' or no suffix */
s = None
/* fail */
else:
    { /* matched once */
match *ep:
    { /* handle optional suffix */
case '?':
    { /* optional */
res: "char" = None
if (res = match(ms, s + 1, ep + 1)) != None:
    s = res
else:
    p = ep + 1; goto init; /* else return match(ms, s, ep + 1); */
break
case '+':
    /* 1 or more repetitions */
s += 1
/* 1 match already done */
# FALLTHROUGH
case '*':
    /* 0 or more repetitions */
s = max_expand(ms, s, p, ep)
break
case '-':
    /* 0 or more repetitions (minimum) */
s = min_expand(ms, s, p, ep)
break
case _:
    /* no suffix */
s += 1; p = ep; goto init; /* return match(ms, s + 1, ep); */
break
ms.matchdepth += 1
return s



def lmemfind(s1, l1, s2, l2) -> "char":
    if l2 == 0:
        return s1
        /* empty strings are everywhere */
    elif l2 > l1:
        return None
        /* avoids a negative 'l1' */
    else:
        init: "char" = None
        /* to search for a '*s2' inside 's1' */
        l2 -= 1
        /* 1st char will be checked by 'memchr' */
        l1 = l1-l2
        /* 's2' cannot be found after that */
        while l1 > 0 and (init = memchr(s1, *s2, l1)) != None:
            init += 1
            /* 1st char is already checked */
            if memcmp(init, s2+1, l2) == 0:
                return init-1
            else:
                { /* correct 'l1' and 's1' to try again */
            l1 -= init-s1
            s1 = init
    return None
    /* not found */


def push_onecapture(ms, i, s, e) -> None:
    if i >= ms.level:
        if i == 0:
            /* ms.level == 0, too */
        lua_pushlstring(ms.L, s, e - s); /* add whole match */
        else:
            luaL_error(ms.L, "invalid capture index %%%d", i + 1)
    else:
        l = ms.capture[i].len
        if l == CAP_UNFINISHED:
            luaL_error(ms.L, "unfinished capture")
        if l == CAP_POSITION:
            lua_pushinteger(ms.L, (ms.capture[i].init - ms.src_init) + 1)
        else:
            lua_pushlstring(ms.L, ms.capture[i].init, l)


def push_captures(ms, s, e) -> "int":
    i: "int" = None
    nlevels = (ms.level == 0 and s) ? 1 : ms.level
    luaL_checkstack(ms.L, nlevels, "too many captures")
    for i in range(0, nlevels):
        push_onecapture(ms, i, s, e)
    return nlevels
    /* number of strings pushed */


# check whether pattern has no special characters
def nospecials(p, l) -> "int":
    upto = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if strpbrk(p + upto, SPECIALS):
            return 0
            /* pattern has a special character */
        upto += strlen(p + upto) + 1; /* may have more after \0 */
    if not (upto <= l): break  # end of do-while
    return 1
    /* no special chars found */


def str_find_aux(L, find) -> "int":
    size_t ls, lp
    s = luaL_checklstring(L, 1, ls)
    p = luaL_checklstring(L, 2, lp)
    init = posrelat(luaL_optinteger(L, 3, 1), ls)
    if init < 1:
        init = 1
    elif init > ls + 1:
        { /* start after string's end? */
    lua_pushnil(L); /* cannot find anything */
    return 1
# explicit request or no special characters?
if find and (lua_toboolean(L, 4) or nospecials(p, lp)):
    # do a plain search
    s2 = lmemfind(s + init - 1, ls - init + 1, p, lp)
    if s2:
        lua_pushinteger(L, (s2 - s) + 1)
        lua_pushinteger(L, (s2 - s) + lp)
        return 2
else:
    ms: "MatchState" = None
    s1 = s + init - 1
    anchor = (*p == '^')
    if anchor:
        p += 1
        lp -= 1
        /* skip anchor character */
    ms.L = L
    ms.matchdepth = MAXCCALLS
    ms.src_init = s
    ms.src_end = s + ls
    ms.p_end = p + lp
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        res: "char" = None
        ms.level = 0
        lua_assert(ms.matchdepth == MAXCCALLS)
        if (res=match(ms, s1, p)) != None:
            if find:
                lua_pushinteger(L, (s1 - s) + 1); /* start */
                lua_pushinteger(L, res - s); /* end */
                return push_captures(ms, None, 0) + 2
            else:
                return push_captures(ms, s1, res)
    if not (s1 += 1 < ms.src_end and not anchor): break  # end of do-while
lua_pushnil(L); /* not found */
return 1


def str_find(L) -> "int":
    return str_find_aux(L, 1)


def str_match(L) -> "int":
    return str_find_aux(L, 0)


def gmatch_aux(L) -> "int":
    ms: "MatchState" = None
    size_t ls, lp
    s = lua_tolstring(L, lua_upvalueindex(1), ls)
    p = lua_tolstring(L, lua_upvalueindex(2), lp)
    src: "char" = None
    ms.L = L
    ms.matchdepth = MAXCCALLS
    ms.src_init = s
    ms.src_end = s+ls
    ms.p_end = p + lp
    for src in range(s + lua_tointeger(L, lua_upvalueindex(3)), ms.src_end + 1):
        e: "char" = None
        ms.level = 0
        lua_assert(ms.matchdepth == MAXCCALLS)
        if (e = match(ms, src, p)) != None:
            newstart = e-s
            if e == src:
                newstart += 1
                /* empty match? go at least one position */
            lua_pushinteger(L, newstart)
            lua_replace(L, lua_upvalueindex(3))
            return push_captures(ms, src, e)
    return 0
    /* not found */


def gmatch(L) -> "int":
    luaL_checkstring(L, 1)
    luaL_checkstring(L, 2)
    lua_settop(L, 2)
    lua_pushinteger(L, 0)
    lua_pushcclosure(L, gmatch_aux, 3)
    return 1


def add_s(ms, b, s, e) -> None:
    size_t l, i
    L = ms.L
    news = lua_tolstring(L, 3, l)
    for i in range(0, l):
        if news[i] != L_ESC:
            luaL_addchar(b, news[i])
        else:
            i += 1
            /* skip ESC */
            if not isdigit(uchar(news[i])):
                if news[i] != L_ESC:
                    luaL_error(L, "invalid use of '%c' in replacement string", L_ESC)
                luaL_addchar(b, news[i])
            elif news[i] == '0':
                luaL_addlstring(b, s, e - s)
            else:
                push_onecapture(ms, news[i] - '1', s, e)
                luaL_tolstring(L, -1, None); /* if number, convert it to string */
                lua_remove(L, -2); /* remove original value */
                luaL_addvalue(b); /* add capture to accumulated result */


def add_value(ms, b, s, e, tr) -> None:
    L = ms.L
    match tr:
        case LUA_TFUNCTION:
            n: "int" = None
            lua_pushvalue(L, 3)
            n = push_captures(ms, s, e)
            lua_call(L, n, 1)
            break
        case LUA_TTABLE:
            push_onecapture(ms, 0, s, e)
            lua_gettable(L, 3)
            break
        case _:
            { /* LUA_TNUMBER or LUA_TSTRING */
        add_s(ms, b, s, e)
        return
if not lua_toboolean(L, -1):
    { /* nil or False? */
lua_pop(L, 1)
lua_pushlstring(L, s, e - s); /* keep original text */
elif not lua_isstring(L, -1):
    luaL_error(L, "invalid replacement value (a %s)", luaL_typename(L, -1))
luaL_addvalue(b); /* add result to accumulator */


def str_gsub(L) -> "int":
    size_t srcl, lp
    src = luaL_checklstring(L, 1, srcl)
    p = luaL_checklstring(L, 2, lp)
    tr = lua_type(L, 3)
    max_s = luaL_optinteger(L, 4, srcl + 1)
    anchor = (*p == '^')
    n = 0
    ms: "MatchState" = None
    b: "luaL_Buffer" = None
    luaL_argcheck(L, tr == LUA_TNUMBER or tr == LUA_TSTRING or tr == LUA_TFUNCTION or tr == LUA_TTABLE, 3, "string/function/table expected")
    luaL_buffinit(L, b)
    if anchor:
        p += 1
        lp -= 1
        /* skip anchor character */
    ms.L = L
    ms.matchdepth = MAXCCALLS
    ms.src_init = src
    ms.src_end = src+srcl
    ms.p_end = p + lp
    while n < max_s:
        e: "char" = None
        ms.level = 0
        lua_assert(ms.matchdepth == MAXCCALLS)
        e = match(ms, src, p)
        if e:
            n += 1
            add_value(ms, b, src, e, tr)
        if e and e>src:
            /* non empty match? */
        src = e
        /* skip it */
        elif src < ms.src_end:
            luaL_addchar(b, *src += 1)
        else:
            break
        if anchor:
            break
    luaL_addlstring(b, src, ms.src_end-src)
    luaL_pushresult(b)
    lua_pushinteger(L, n); /* number of substitutions */
    return 2

# }======================================================



#
# {======================================================
# STRING FORMAT
# =======================================================

# #if !defined(lua_number2strx)	/* { */

#
# Hexadecimal floating-point formatter

import locale  # surely this is on PyPI
import math  # surely this is on PyPI

SIZELENMOD = (len(LUA_NUMBER_FRMLEN)/len(char))


#
# Number of bits that goes into the first digit. It can be any value
# between 1 and 4; the following definition tries to align the number
# to nibble boundaries by making what is left after that first digit a
# multiple of 4.
L_NBFD = ((l_mathlim(MANT_DIG) - 1)%4 + 1)


#
# Add integer part of 'x' to buffer and return new 'x'
def adddigit(buff, n, x) -> "lua_Number":
    dd = l_mathop(x); /* get integer part from 'x' */
    d = dd
    buff[n] = (d < 10 ? d + '0' : d - 10 + 'a'); /* add to buffer */
    return x - dd
    /* return what is left */


def num2straux(buff, x) -> "int":
    if x != x or x == HUGE_VAL or x == -HUGE_VAL:
        /* inf or NaN? */
    return sprintf(buff, LUA_NUMBER_FMT, x); /* equal to '%g' */
    elif x == 0:
        { /* can be -0... */
    sprintf(buff, LUA_NUMBER_FMT, x)
    strcat(buff, "x0p+0"); /* reuses '0/-0' from 'sprintf'... */
    return strlen(buff)
else:
    e: "int" = None
    m = l_mathop(x, e); /* 'x' fraction and exponent */
    n = 0
    /* character count */
    if m < 0:
        { /* is number negative? */
    buff[n += 1] = '-'
    /* add signal */
    m = -m
    /* make it positive */
buff[n += 1] = '0'
buff[n += 1] = 'x'
/* add "0x" */
m = adddigit(buff, n += 1, m * (1 << L_NBFD)); /* add first digit */
e -= L_NBFD
/* self digit goes before the radix point */
if m > 0:
    { /* more digits? */
buff[n += 1] = lua_getlocaledecpoint(); /* add radix point */
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { /* add as many digits as needed */
m = adddigit(buff, n += 1, m * 16)
if not (m > 0): break  # end of do-while
n += sprintf(buff + n, "p%+d", e); /* add exponent */
return n


def lua_number2strx(L, buff, fmt, x) -> "int":
    n = num2straux(buff, x)
    if fmt[SIZELENMOD] == 'A':
        i: "int" = None
        for i in range(0, n):
            buff[i] = toupper(uchar(buff[i]))
    elif fmt[SIZELENMOD] != 'a':
        luaL_error(L, "modifiers for format '%%a'/'%%A' not implemented")
    return n

# #endif				/* } */


#
# Maximum size of each formatted item. This maximum size is produced
# by format('%.99f', minfloat), and is equal to 99 + 2 ('-' and '.') +
# number of decimal digits to represent minfloat.
MAX_ITEM = (120 + l_mathlim(MAX_10_EXP))


# valid flags in a format specification
FLAGS = "-+ #0"

#
# maximum size of each format specification (such as "%-099.99d")
MAX_FORMAT = 32


def addquoted(L, b, arg) -> None:
    l: "size_t" = None
    s = luaL_checklstring(L, arg, l)
    luaL_addchar(b, '"')
    while l -= 1:
        if *s == '"' or *s == '\\' or *s == '\n':
            luaL_addchar(b, '\\')
            luaL_addchar(b, *s)
        elif *s == '\0' or iscntrl(uchar(*s)):
            buff = [None] * 10  # was char[10]
            if not isdigit(uchar(*(s+1))):
                sprintf(buff, "\\%d", uchar(*s))
            else:
                sprintf(buff, "\\%03d", uchar(*s))
            luaL_addstring(b, buff)
        else:
            luaL_addchar(b, *s)
        s += 1
    luaL_addchar(b, '"')

def scanformat(L, strfrmt, form) -> "char":
    p = strfrmt
    while *p != '\0' and strchr(FLAGS, *p) != None:
        p += 1
        /* skip flags */
    if (p - strfrmt) >= len(FLAGS)/len(char):
        luaL_error(L, "invalid format (repeated flags)")
    if isdigit(uchar(*p)):
        p += 1
        /* skip width */
    if isdigit(uchar(*p)):
        p += 1
        /* (2 digits at most) */
    if *p == '.':
        p += 1
        if isdigit(uchar(*p)):
            p += 1
            /* skip precision */
        if isdigit(uchar(*p)):
            p += 1
            /* (2 digits at most) */
    if isdigit(uchar(*p)):
        luaL_error(L, "invalid format (width or precision too long)")
    *(form += 1) = '%'
    memcpy(form, strfrmt, ((p - strfrmt) + 1) * len(char))
    form += (p - strfrmt) + 1
    *form = '\0'
    return p


#
# add length modifier into formats
def addlenmod(form, lenmod) -> None:
    l = strlen(form)
    lm = strlen(lenmod)
    spec = form[l - 1]
    strcpy(form + l - 1, lenmod)
    form[l + lm - 1] = spec
    form[l + lm] = '\0'


def str_format(L) -> "int":
    top = lua_gettop(L)
    arg = 1
    sfl: "size_t" = None
    strfrmt = luaL_checklstring(L, arg, sfl)
    strfrmt_end = strfrmt+sfl
    b: "luaL_Buffer" = None
    luaL_buffinit(L, b)
    while strfrmt < strfrmt_end:
        if *strfrmt != L_ESC:
            luaL_addchar(b, *strfrmt += 1)
        elif *strfrmt += 1 == L_ESC:
            luaL_addchar(b, *strfrmt += 1); /* %% */
        else:
            { /* format item */
        char form[MAX_FORMAT]; /* to store the format ('%...') */
        buff = luaL_prepbuffsize(b, MAX_ITEM); /* to put formatted item */
        nb = 0
        /* number of bytes in added item */
        if arg += 1 > top:
            luaL_argerror(L, arg, "no value")
        strfrmt = scanformat(L, strfrmt, form)
        match *strfrmt += 1:
            case 'c':
                nb = sprintf(buff, form, luaL_checkinteger(L, arg))
                break
            case 'd':
                case 'i':
                    pass  # TODO(snake): port the rest of this
            case 'o':
                case 'u': case 'x': case 'X':
                    pass  # TODO(snake): port the rest of this
                n = luaL_checkinteger(L, arg)
                addlenmod(form, LUA_INTEGER_FRMLEN)
                nb = sprintf(buff, form, n)
                break
            case 'a':
                case 'A':
                    pass  # TODO(snake): port the rest of this
            addlenmod(form, LUA_NUMBER_FRMLEN)
            nb = lua_number2strx(L, buff, form, luaL_checknumber(L, arg))
            break
            case 'e':
                case 'E': case 'f':
                    pass  # TODO(snake): port the rest of this
            case 'g':
                case 'G':
                    pass  # TODO(snake): port the rest of this
                addlenmod(form, LUA_NUMBER_FRMLEN)
                nb = sprintf(buff, form, luaL_checknumber(L, arg))
                break
            case 'q':
                addquoted(L, b, arg)
                break
            case 's':
                l: "size_t" = None
                s = luaL_tolstring(L, arg, l)
                if not strchr(form, '.') and l >= 100:
                    # no precision and string is too long to be formatted;
                    # keep original string
                    luaL_addvalue(b)
                else:
                    nb = sprintf(buff, form, s)
                    lua_pop(L, 1); /* remove result from 'luaL_tolstring' */
                break
            case _:
                { /* also treat cases 'pnLlh' */
            return luaL_error(L, "invalid option '%%%c' to 'format'", *(strfrmt - 1))
    luaL_addsize(b, nb)
luaL_pushresult(b)
return 1

# }======================================================


#
# {======================================================
# PACK/UNPACK
# =======================================================


# value used for padding
# #if !defined(LUA_PACKPADBYTE)
LUA_PACKPADBYTE = 0x00
# #endif

# maximum size for the binary representation of an integer
MAXINTSIZE = 16

# number of bits in a character
NB = CHAR_BIT

# mask for one character (NB 1's)
MC = ((1 << NB) - 1)

# size of a lua_Integer
SZINT = (len(lua_Integer))


# dummy union to get native endianness
# static const union  (no idea what this block is)
if True:
    dummy: "int" = None
    little: "char" = None
    /* True iff machine is little endian */
nativeendian = [1]


# dummy structure to get native alignment requirements
@dataclass  # was a struct
class cD:
    self.c: "char" = None
    union

MAXALIGN = (offsetof(struct cD, u))


#
# Union for serializing floats
class Ftypes:
    self.f: "float" = None
    self.d: "double" = None
    self.n: "lua_Number" = None
    char buff[5 * len(lua_Number)]; /* enough for any float type */


#
# information to pack/unpack stuff
@dataclass  # was a struct
class Header:
    self.L: "lua_State" = None
    self.islittle: "int" = None
    self.maxalign: "int" = None


#
# options for pack/unpack
class KOption(IntEnum):
    Kint = auto()
    /* signed integers */ = auto()
    Kuint = auto()
    /* unsigned integers */ = auto()
    Kfloat = auto()
    /* floating-point numbers */ = auto()
    Kchar = auto()
    /* fixed-length strings */ = auto()
    Kstring = auto()
    /* strings with prefixed length */ = auto()
    Kzstr = auto()
    /* zero-terminated strings */ = auto()
    Kpadding = auto()
    /* padding */ = auto()
    Kpaddalign = auto()
    /* padding for alignment */ = auto()
    Knop		/* no-op (configuration or spaces) */ = auto()


#
# Read an integer numeral from string 'fmt' or return 'df' if
# there is no numeral
def digit(c) -> "int":
    return '0' <= c and c <= '9'

def getnum(fmt, df) -> "int":
    if not digit(**fmt):
        /* no number? */
    return df
    /* return default value */
    else:
        a = 0
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            a = a*10 + (*((*fmt)++) - '0')
        if not (digit(**fmt) and a <= (MAXSIZE - 9)/10): break  # end of do-while
        return a


#
# Read an integer numeral and raises an error if it is larger
# than the maximum size for integers.
def getnumlimit(h, fmt, df) -> "int":
    sz = getnum(fmt, df)
    if sz > MAXINTSIZE or sz <= 0:
        luaL_error(h.L, "integral size (%d) out of limits [1,%d]", sz, MAXINTSIZE)
    return sz


#
# Initialize Header
def initheader(L, h) -> None:
    h.L = L
    h.islittle = nativeendian.little
    h.maxalign = 1


#
# Read and classify next option. 'size' is filled with option's size.
def getoption(h, fmt, size) -> "KOption":
    opt = *((*fmt)++)
    *size = 0
    /* default */
    match opt:
        case 'b':
            *size = len(char)
            return Kint
        case 'B':
            *size = len(char)
            return Kuint
        case 'h':
            *size = len(short)
            return Kint
        case 'H':
            *size = len(short)
            return Kuint
        case 'l':
            *size = len(long)
            return Kint
        case 'L':
            *size = len(long)
            return Kuint
        case 'j':
            *size = len(lua_Integer)
            return Kint
        case 'J':
            *size = len(lua_Integer)
            return Kuint
        case 'T':
            *size = len(size_t)
            return Kuint
        case 'f':
            *size = len(float)
            return Kfloat
        case 'd':
            *size = len(double)
            return Kfloat
        case 'n':
            *size = len(lua_Number)
            return Kfloat
        case 'i':
            *size = getnumlimit(h, fmt, len(int))
            return Kint
        case 'I':
            *size = getnumlimit(h, fmt, len(int))
            return Kuint
        case 's':
            *size = getnumlimit(h, fmt, len(size_t))
            return Kstring
        case 'c':
            *size = getnum(fmt, -1)
        if *size == -1:
            luaL_error(h.L, "missing size for format option 'c'")
        return Kchar
        case 'z':
            return Kzstr
        case 'x':
            *size = 1
            return Kpadding
        case 'X':
            return Kpaddalign
        case ' ':
            break
        case '<':
            h.islittle = 1
            break
        case '>':
            h.islittle = 0
            break
        case '=':
            h.islittle = nativeendian.little
            break
        case '!':
            h.maxalign = getnumlimit(h, fmt, MAXALIGN)
            break
        case _:
            luaL_error(h.L, "invalid format option '%c'", opt)
    return Knop


#
# Read, classify, and fill other details about the next option.
# 'psize' is filled with option's size, 'notoalign' with its
# alignment requirements.
# Local variable 'size' gets the size to be aligned. (Kpadal option
# always gets its full alignment, other options are limited by
# the maximum alignment ('maxalign'). Kchar option needs no alignment
# despite its size.
def getdetails(h, totalsize, fmt, psize, ntoalign) -> "KOption":
    opt = getoption(h, fmt, psize)
    align = *psize
    /* usually, alignment follows size */
    if opt == Kpaddalign:
        { /* 'X' gets alignment from following option */
    if **fmt == '\0' or getoption(h, fmt, align) == Kchar or align == 0:
        luaL_argerror(h.L, 1, "invalid next option for option 'X'")
if align <= 1 or opt == Kchar:
    /* need no alignment? */
*ntoalign = 0
else:
    if align > h.maxalign:
        /* enforce maximum alignment */
    align = h.maxalign
    if (align & (align - 1)) != 0:
        /* is 'align' not a power of 2? */
    luaL_argerror(h.L, 1, "format asks for alignment not power of 2")
    *ntoalign = (align - (totalsize & (align - 1))) & (align - 1)
return opt


#
# Pack integer 'n' with 'size' bytes and 'islittle' endianness.
# The final 'if' handles the case when 'size' is larger than
# the size of a Lua integer, correcting the extra sign-extension
# bytes if necessary (by default they would be zeros).
def packint(b, n, islittle, size, neg) -> None:
    buff = luaL_prepbuffsize(b, size)
    i: "int" = None
    buff[islittle ? 0 : size - 1] = (n & MC); /* first byte */
    for i in range(1, size):
        n >>= NB
        buff[islittle ? i : size - 1 - i] = (n & MC)
    if neg and size > SZINT:
        { /* negative number need sign extension? */
    for i in range(SZINT, size):
        /* correct extra bytes */
    buff[islittle ? i : size - 1 - i] = MC
luaL_addsize(b, size); /* add result to buffer */


#
# Copy 'size' bytes from 'src' to 'dest', correcting endianness if
# given 'islittle' is different from native endianness.
def copywithendian(dest, src, size, islittle) -> None:
    if islittle == nativeendian.little:
        while size -= 1 != 0:
            *(dest += 1) = *(src += 1)
    else:
        dest += size - 1
        while size -= 1 != 0:
            *(dest -= 1) = *(src += 1)


def str_pack(L) -> "int":
    b: "luaL_Buffer" = None
    h: "Header" = None
    fmt = luaL_checkstring(L, 1); /* format string */
    arg = 1
    /* current argument to pack */
    totalsize = 0
    /* accumulate total size of result */
    initheader(L, h)
    lua_pushnil(L); /* mark to separate arguments from string buffer */
    luaL_buffinit(L, b)
    while *fmt != '\0':
        int size, ntoalign
        opt = getdetails(h, totalsize, fmt, size, ntoalign)
        totalsize += ntoalign + size
        while ntoalign -= 1 > 0:
            luaL_addchar(b, LUA_PACKPADBYTE); /* fill alignment */
        arg += 1
        match opt:
            case Kint:
                { /* signed integers */
            n = luaL_checkinteger(L, arg)
            if size < SZINT:
                { /* need overflow check? */
            lim = (lua_Integer)1 << ((size * NB) - 1)
            luaL_argcheck(L, -lim <= n and n < lim, arg, "integer overflow")
        packint(b, n, h.islittle, size, (n < 0))
        break
    case Kuint:
        { /* unsigned integers */
    n = luaL_checkinteger(L, arg)
    if size < SZINT:
        /* need overflow check? */
    luaL_argcheck(L, n < ((lua_Unsigned)1 << (size * NB)), arg, "unsigned overflow")
    packint(b, n, h.islittle, size, 0)
    break
case Kfloat:
    { /* floating-point options */
u: "Ftypes" = None
buff = luaL_prepbuffsize(b, size)
n = luaL_checknumber(L, arg); /* get argument */
if size == len(u.f):
    u.f = n
    /* copy it into 'u' */
elif size == len(u.d):
    u.d = n
else:
    u.n = n
# move 'u' to final result, correcting endianness if needed
copywithendian(buff, u.buff, size, h.islittle)
luaL_addsize(b, size)
break
case Kchar:
    { /* fixed-size string */
len: "size_t" = None
s = luaL_checklstring(L, arg, len)
luaL_argcheck(L, len == size, arg, "wrong length")
luaL_addlstring(b, s, size)
break
case Kstring:
    { /* strings with length count */
len: "size_t" = None
s = luaL_checklstring(L, arg, len)
luaL_argcheck(L, size >= len(size_t) or len < ((size_t)1 << (size * NB)), arg, "string length does not fit in given size")
packint(b, len, h.islittle, size, 0); /* pack length */
luaL_addlstring(b, s, len)
totalsize += len
break
case Kzstr:
    { /* zero-terminated string */
len: "size_t" = None
s = luaL_checklstring(L, arg, len)
luaL_argcheck(L, strlen(s) == len, arg, "string contains zeros")
luaL_addlstring(b, s, len)
luaL_addchar(b, '\0'); /* add zero at the end */
totalsize += len + 1
break
case Kpadding:
    luaL_addchar(b, LUA_PACKPADBYTE)
    /* FALLTHROUGH */
case Kpaddalign:
    case Knop:
        pass  # TODO(snake): port the rest of this
arg -= 1
/* undo increment */
break
luaL_pushresult(b)
return 1


def str_packsize(L) -> "int":
    h: "Header" = None
    fmt = luaL_checkstring(L, 1); /* format string */
    totalsize = 0
    /* accumulate total size of result */
    initheader(L, h)
    while *fmt != '\0':
        int size, ntoalign
        opt = getdetails(h, totalsize, fmt, size, ntoalign)
        size += ntoalign
        /* total space used by option */
        luaL_argcheck(L, totalsize <= MAXSIZE - size, 1, "format result too large")
        totalsize += size
        match opt:
            case Kstring:
                /* strings with length count */
            case Kzstr:
                /* zero-terminated string */
            luaL_argerror(L, 1, "variable-length format")
            break
            case _:
                break
    lua_pushinteger(L, totalsize)
    return 1


#
# Unpack an integer with 'size' bytes and 'islittle' endianness.
# If size is smaller than the size of a Lua integer and integer
# is signed, must do sign extension (propagating the sign to the
# higher bits); if size is larger than the size of a Lua integer,
# it must check the unread bytes to see whether they do not cause an
# overflow.
def unpackint(L, str, islittle, size, issigned) -> "lua_Integer":
    res = 0
    i: "int" = None
    limit = (size <= SZINT) ? size : SZINT
    while True:  # was: for(i = limit - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
        res <<= NB
        res |= str[islittle ? i : size - 1 - i]
    if size < SZINT:
        { /* real size smaller than lua_Integer? */
    if issigned:
        { /* needs sign extension? */
    mask = (lua_Unsigned)1 << (size*NB - 1)
    res = ((res ^ mask) - mask); /* do sign extension */
elif size > SZINT:
    { /* must check unread bytes */
mask = (not issigned or res >= 0) ? 0 : MC
for i in range(limit, size):
    if str[islittle ? i : size - 1 - i] != mask:
        luaL_error(L, "%d-byte integer does not fit into Lua Integer", size)
return res


def str_unpack(L) -> "int":
    h: "Header" = None
    fmt = luaL_checkstring(L, 1)
    ld: "size_t" = None
    data = luaL_checklstring(L, 2, ld)
    pos = posrelat(luaL_optinteger(L, 3, 1), ld) - 1
    n = 0
    /* number of results */
    luaL_argcheck(L, pos <= ld, 3, "initial position out of string")
    initheader(L, h)
    while *fmt != '\0':
        int size, ntoalign
        opt = getdetails(h, pos, fmt, size, ntoalign)
        if ntoalign + size > ~pos or pos + ntoalign + size > ld:
            luaL_argerror(L, 2, "data string too short")
        pos += ntoalign
        /* skip alignment */
        # stack space for item + next position
        luaL_checkstack(L, 2, "too many results")
        n += 1
        match opt:
            case Kint:
                case Kuint:
                    res = unpackint(L, data + pos, h.islittle, size, (opt == Kint))
                    lua_pushinteger(L, res)
                    break
            case Kfloat:
                u: "Ftypes" = None
                num: "lua_Number" = None
                copywithendian(u.buff, data + pos, size, h.islittle)
                if size == len(u.f):
                    num = u.f
                elif size == len(u.d):
                    num = u.d
                else:
                    num = u.n
                lua_pushnumber(L, num)
                break
            case Kchar:
                lua_pushlstring(L, data + pos, size)
                break
            case Kstring:
                len = unpackint(L, data + pos, h.islittle, size, 0)
                luaL_argcheck(L, pos + len + size <= ld, 2, "data string too short")
                lua_pushlstring(L, data + pos + size, len)
                pos += len
                /* skip string */
                break
            case Kzstr:
                len = strlen(data + pos)
                lua_pushlstring(L, data + pos, len)
                pos += len + 1
                /* skip string plus final '\0' */
                break
            case Kpaddalign:
                case Kpadding: case Knop:
                    pass  # TODO(snake): port the rest of this
            n -= 1
            /* undo increment */
            break
        pos += size
    lua_pushinteger(L, pos + 1); /* next position */
    return n + 1

# }======================================================


strlib = [  # initializer list, now a list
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
    ,
    ,
    ,
    ,
    ,
    ,
    ]


def createmetatable(L) -> None:
    lua_createtable(L, 0, 1); /* table to be metatable for strings */
    lua_pushliteral(L, ""); /* dummy string */
    lua_pushvalue(L, -2); /* copy table */
    lua_setmetatable(L, -2); /* set table as metatable for strings */
    lua_pop(L, 1); /* pop dummy string */
    lua_pushvalue(L, -2); /* get string library */
    lua_setfield(L, -2, "__index"); /* metatable.__index = string */
    lua_pop(L, 1); /* pop metatable */


#
# Open string library
def luaopen_string(L) -> "LUAMOD_API int":
    luaL_newlib(L, strlib)
    createmetatable(L)
    return 1
