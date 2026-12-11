# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lvm.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lvm.c` (1275 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lvm.c,v 2.245 2015/06/09 15:53:35 roberto Exp $
# Lua virtual machine
# See Copyright Notice in lua.h

lvm_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)

import float  # surely this is on PyPI
import limits  # surely this is on PyPI
import math  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lopcodes import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)
from lvm import *  # noqa: F403 (it is fine)


# limit for table tag-method chains (to avoid loops)
MAXTAGLOOP = 2000



#
# 'l_intfitsf' checks whether a given integer can be converted to a
# float without rounding. Used in comparisons. Left undefined if
# all integers fit in a float precisely.
# #if !defined(l_intfitsf)  (preprocessor? i barely know her)

# number of bits in the mantissa of a float
NBM = (l_mathlim(MANT_DIG))

#
# Check whether some integers may not fit in a float, that is, whether
# (maxinteger >> NBM) > 0 (that implies (1 << NBM) <= maxinteger).
# (The shifts are done in parts to avoid shifting by more than the size
# of an integer. In a worst case, NBM == 113 for long double and
# sizeof(integer) == 32.)
# #if ((((LUA_MAXINTEGER >> (NBM / 4)) >> (NBM / 4)) >> (NBM / 4)) \
>> (NBM - (3 * (NBM / 4)))) > 0

l_intfitsf = lambda i: None
(-((lua_Integer)1 << NBM) <= (i) and (i) <= ((lua_Integer)1 << NBM))

# #endif

# #endif



#
# Try to convert a value to a float. The float case is already handled
# by the macro 'tonumber'.
def luaV_tonumber_(obj, n) -> "int":
    v: "TValue" = None
    if ttisinteger(obj):
        *n = cast_num(ivalue(obj))
        return 1
    elif cvt2num(obj) and /* string convertible to number? */ luaO_str2num(svalue(obj), v) == vslen(obj) + 1:
        *n = nvalue(v); /* convert result of 'luaO_str2num' to a float */
        return 1
    else:
        return 0
        /* conversion failed */


#
# try to convert a value to an integer, rounding according to 'mode':
# mode == 0: accepts only integral values
# mode == 1: takes the floor of the number
# mode == 2: takes the ceil of the number
def luaV_tointeger(obj, p, mode) -> "int":
    v: "TValue" = None
    again:
        pass  # TODO(snake): port the rest of this
    if ttisfloat(obj):
        n = fltvalue(obj)
        f = l_floor(n)
        if n != f:
            { /* not an integral value? */
        if mode == 0:
            return 0
            /* fails if mode demands integral value */
        elif mode > 1:
            /* needs ceil? */
        f += 1; /* convert floor to ceil (remember: n != f) */
    return lua_numbertointeger(f, p)
elif ttisinteger(obj):
    *p = ivalue(obj)
    return 1
elif cvt2num(obj) and luaO_str2num(svalue(obj), v) == vslen(obj) + 1:
    obj = v
    raise GotoError('again')  # python does not do goto. we are sorry.
    /* convert result from 'luaO_str2num' to an integer */
return 0
/* conversion failed */


#
# Try to convert a 'for' limit to an integer, preserving the
# semantics of the loop.
# (The following explanation assumes a non-negative step; it is valid
# for negative steps mutatis mutandis.)
# If the limit can be converted to an integer, rounding down, that is
# it.
# Otherwise, check whether the limit can be converted to a number.  If
# the number is too large, it is OK to set the limit as LUA_MAXINTEGER,
# which means no limit.  If the number is too negative, the loop
# should not run, because any initial integer value is larger than the
# limit. So, it sets the limit to LUA_MININTEGER. 'stopnow' corrects
# the extreme case when the initial value is LUA_MININTEGER, in which
# case the LUA_MININTEGER limit would still run the loop once.
def forlimit(obj, p, step, stopnow) -> "int":
    *stopnow = 0
    /* usually, let loops run */
    if not luaV_tointeger(obj, p, (step < 0 ? 2 : 1)):
        { /* not fit in integer? */
    n: "lua_Number" = None
    /* try to convert to float */
    if not tonumber(obj, n):
        /* cannot convert to float? */
    return 0
    /* not a number */
    if luai_numlt(0, n):
        { /* if True, float is larger than max integer */
    *p = LUA_MAXINTEGER
    if step < 0:
        *stopnow = 1
else:
    { /* float is smaller than min integer */
*p = LUA_MININTEGER
if step >= 0:
    *stopnow = 1
return 1


#
# Main function for table access (invoking metamethods if needed).
# Compute 'val = t[key]'
def luaV_gettable(L, t, key, val) -> None:
    loop: "int" = None
    /* counter to avoid infinite loops */
    for loop in range(0, MAXTAGLOOP):
        tm: "TValue" = None
        if ttistable(t):
            { /* 't' is a table? */
        h = hvalue(t)
        res = luaH_get(h, key); /* do a primitive get */
        if not ttisnil(res) or /* result is not nil? */ (tm = fasttm(L, h.metatable, TM_INDEX)) == None:
            { /* or no TM? */
        setobj2s(L, val, res); /* result is the raw get */
        return
    # else will try metamethod
elif ttisnil(tm = luaT_gettmbyobj(L, t, TM_INDEX)):
    luaG_typeerror(L, t, "index"); /* no metamethod */
if ttisfunction(tm):
    { /* metamethod is a function */
luaT_callTM(L, tm, t, key, val, 1)
return
t = tm
/* else repeat access over 'tm' */
luaG_runerror(L, "gettable chain too long; possible loop")


#
# Main function for table assignment (invoking metamethods if needed).
# Compute 't[key] = val'
def luaV_settable(L, t, key, val) -> None:
    loop: "int" = None
    /* counter to avoid infinite loops */
    for loop in range(0, MAXTAGLOOP):
        tm: "TValue" = None
        if ttistable(t):
            { /* 't' is a table? */
        h = hvalue(t)
        oldval = cast(TValue *, luaH_get(h, key))
        # if previous value is not nil, there must be a previous entry
        # in the table; a metamethod has no relevance
        if not ttisnil(oldval) or /* previous value is nil; must check the metamethod */ ((tm = fasttm(L, h.metatable, TM_NEWINDEX)) == None and /* no metamethod; is there a previous entry in the table? */ (oldval != luaO_nilobject or /* no previous entry; must create one. (The next test is always True; we only need the assignment.) */ (oldval = luaH_newkey(L, h, key), 1))):
            # no metamethod and (now) there is an entry with given key
            setobj2t(L, oldval, val); /* assign value to that entry */
            invalidateTMcache(h)
            luaC_barrierback(L, h, val)
            return
        # else will try the metamethod
    else:
        /* not a table
        check metamethod */
    if ttisnil(tm = luaT_gettmbyobj(L, t, TM_NEWINDEX)):
        luaG_typeerror(L, t, "index")
    # try the metamethod
    if ttisfunction(tm):
        luaT_callTM(L, tm, t, key, val, 0)
        return
    t = tm
    /* else repeat assignment over 'tm' */
luaG_runerror(L, "settable chain too long; possible loop")


#
# Compare two strings 'ls' x 'rs', returning an integer smaller-equal-
# -larger than zero if 'ls' is smaller-equal-larger than 'rs'.
# The code is a little tricky because it allows '\0' in the strings
# and it uses 'strcoll' (to respect locales) for each segments
# of the strings.
def l_strcmp(ls, rs) -> "int":
    l = getstr(ls)
    ll = tsslen(ls)
    r = getstr(rs)
    lr = tsslen(rs)
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        { /* for each segment */
    temp = strcoll(l, r)
    if temp != 0:
        /* not equal? */
    return temp
    /* done */
    else:
        { /* strings are equal up to a '\0' */
    len = strlen(l); /* index of first '\0' in both strings */
    if len == lr:
        /* 'rs' is finished? */
    return (len == ll) ? 0 : 1; /* check 'ls' */
    elif len == ll:
        /* 'ls' is finished? */
    return -1; /* 'ls' is smaller than 'rs' ('rs' is not finished) */
    # both strings longer than 'len'; go on comparing after the '\0'
    len += 1
    l += len
    ll -= len
    r += len
    lr -= len


#
# Check whether integer 'i' is less than float 'f'. If 'i' has an
# exact representation as a float ('l_intfitsf'), compare numbers as
# floats. Otherwise, if 'f' is outside the range for integers, result
# is trivial. Otherwise, compare them as integers. (When 'i' has no
# float representation, either 'f' is "far away" from 'i' or 'f' has
# no precision left for a fractional part; either way, how 'f' is
# truncated is irrelevant.) When 'f' is NaN, comparisons must result
# in false.
def LTintfloat(i, f) -> "int":
    # #if defined(l_intfitsf)
    if not l_intfitsf(i):
        if f >= -cast_num(LUA_MININTEGER):
            /* -minint == maxint + 1 */
        return 1
        /* f >= maxint + 1 > i */
        elif f > cast_num(LUA_MININTEGER):
            /* minint < f <= maxint ? */
        return (i < cast(lua_Integer, f)); /* compare them as integers */
        else:
            /* f <= minint <= i (or 'f' is NaN) -. not(i < f) */
        return 0
    # #endif
    return luai_numlt(cast_num(i), f); /* compare them as floats */


#
# Check whether integer 'i' is less than or equal to float 'f'.
# See comments on previous function.
def LEintfloat(i, f) -> "int":
    # #if defined(l_intfitsf)
    if not l_intfitsf(i):
        if f >= -cast_num(LUA_MININTEGER):
            /* -minint == maxint + 1 */
        return 1
        /* f >= maxint + 1 > i */
        elif f >= cast_num(LUA_MININTEGER):
            /* minint <= f <= maxint ? */
        return (i <= cast(lua_Integer, f)); /* compare them as integers */
        else:
            /* f < minint <= i (or 'f' is NaN) -. not(i <= f) */
        return 0
    # #endif
    return luai_numle(cast_num(i), f); /* compare them as floats */


#
# Return 'l < r', for numbers.
def LTnum(l, r) -> "int":
    if ttisinteger(l):
        li = ivalue(l)
        if ttisinteger(r):
            return li < ivalue(r); /* both are integers */
        else:
            /* 'l' is int and 'r' is float */
        return LTintfloat(li, fltvalue(r)); /* l < r ? */
    else:
        lf = fltvalue(l); /* 'l' must be float */
        if ttisfloat(r):
            return luai_numlt(lf, fltvalue(r)); /* both are float */
        elif luai_numisnan(lf):
            /* 'r' is int and 'l' is float */
        return 0
        /* NaN < i is always False */
        else:
            /* without NaN, (l < r) <-. not(r <= l) */
        return not LEintfloat(ivalue(r), lf); /* not (r <= l) ? */


#
# Return 'l <= r', for numbers.
def LEnum(l, r) -> "int":
    if ttisinteger(l):
        li = ivalue(l)
        if ttisinteger(r):
            return li <= ivalue(r); /* both are integers */
        else:
            /* 'l' is int and 'r' is float */
        return LEintfloat(li, fltvalue(r)); /* l <= r ? */
    else:
        lf = fltvalue(l); /* 'l' must be float */
        if ttisfloat(r):
            return luai_numle(lf, fltvalue(r)); /* both are float */
        elif luai_numisnan(lf):
            /* 'r' is int and 'l' is float */
        return 0
        /* NaN <= i is always False */
        else:
            /* without NaN, (l <= r) <-. not(r < l) */
        return not LTintfloat(ivalue(r), lf); /* not (r < l) ? */


#
# Main operation less than; return 'l < r'.
def luaV_lessthan(L, l, r) -> "int":
    res: "int" = None
    if ttisnumber(l) and ttisnumber(r):
        /* both operands are numbers? */
    return LTnum(l, r)
    elif ttisstring(l) and ttisstring(r):
        /* both are strings? */
    return l_strcmp(tsvalue(l), tsvalue(r)) < 0
    elif (res = luaT_callorderTM(L, l, r, TM_LT)) < 0:
        /* no metamethod? */
    luaG_ordererror(L, l, r); /* error */
    return res


#
# Main operation less than or equal to; return 'l <= r'. If it needs
# a metamethod and there is no '__le', try '__lt', based on
# l <= r iff !(r < l) (assuming a total order). If the metamethod
# yields during this substitution, the continuation has to know
# about it (to negate the result of r<l); bit CIST_LEQ in the call
# status keeps that information.
def luaV_lessequal(L, l, r) -> "int":
    res: "int" = None
    if ttisnumber(l) and ttisnumber(r):
        /* both operands are numbers? */
    return LEnum(l, r)
    elif ttisstring(l) and ttisstring(r):
        /* both are strings? */
    return l_strcmp(tsvalue(l), tsvalue(r)) <= 0
    elif (res = luaT_callorderTM(L, l, r, TM_LE)) >= 0:
        /* try 'le' */
    return res
    else:
        { /* try 'lt': */
    L.ci.callstatus |= CIST_LEQ
    /* mark it is doing 'lt' for 'le' */
    res = luaT_callorderTM(L, r, l, TM_LT)
    L.ci.callstatus ^= CIST_LEQ
    /* clear mark */
    if res < 0:
        luaG_ordererror(L, l, r)
    return not res
    /* result is negated */


#
# Main operation for equality of Lua values; return 't1 == t2'.
# L == NULL means raw equality (no metamethods)
def luaV_equalobj(L, t1, t2) -> "int":
    tm: "TValue" = None
    if ttype(t1) != ttype(t2):
        { /* not the same variant? */
    if ttnov(t1) != ttnov(t2) or ttnov(t1) != LUA_TNUMBER:
        return 0
        /* only numbers can be equal with different variants */
    else:
        { /* two numbers with different variants */
    lua_Integer i1, i2
    /* compare them as integers */
    return (tointeger(t1, i1) and tointeger(t2, i2) and i1 == i2)
# values have same type and same variant
match ttype(t1):
    case LUA_TNIL:
        return 1
    case LUA_TNUMINT:
        return (ivalue(t1) == ivalue(t2))
    case LUA_TNUMFLT:
        return luai_numeq(fltvalue(t1), fltvalue(t2))
    case LUA_TBOOLEAN:
        return bvalue(t1) == bvalue(t2)
        /* True must be 1 not not */
    case LUA_TLIGHTUSERDATA:
        return pvalue(t1) == pvalue(t2)
    case LUA_TLCF:
        return fvalue(t1) == fvalue(t2)
    case LUA_TSHRSTR:
        return eqshrstr(tsvalue(t1), tsvalue(t2))
    case LUA_TLNGSTR:
        return luaS_eqlngstr(tsvalue(t1), tsvalue(t2))
    case LUA_TUSERDATA:
        if uvalue(t1) == uvalue(t2):
            return 1
        elif L == None:
            return 0
        tm = fasttm(L, uvalue(t1).metatable, TM_EQ)
        if tm == None:
            tm = fasttm(L, uvalue(t2).metatable, TM_EQ)
        break
        /* will try TM */
    case LUA_TTABLE:
        if hvalue(t1) == hvalue(t2):
            return 1
        elif L == None:
            return 0
        tm = fasttm(L, hvalue(t1).metatable, TM_EQ)
        if tm == None:
            tm = fasttm(L, hvalue(t2).metatable, TM_EQ)
        break
        /* will try TM */
    case _:
        return gcvalue(t1) == gcvalue(t2)
if tm == None:
    /* no TM? */
return 0
/* objects are different */
luaT_callTM(L, tm, t1, t2, L.top, 1); /* call TM */
return not l_isfalse(L.top)


# macro used by 'luaV_concat' to ensure that element at 'o' is a string
tostring = lambda L,o: None
(ttisstring(o) or (cvt2str(o) and (luaO_tostring(L, o), 1)))

isemptystr = lambda o: (ttisshrstring(o) and tsvalue(o).shrlen == 0)

#
# Main operation for concatenation: concat 'total' values in the stack,
# from 'L->top - total' up to 'L->top - 1'.
def luaV_concat(L, total) -> None:
    lua_assert(total >= 2)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        top = L.top
        n = 2; /* number of elements handled in self pass (at least 2) */
        if not (ttisstring(top-2) or cvt2str(top-2)) or not tostring(L, top-1):
            luaT_trybinTM(L, top-2, top-1, top-2, TM_CONCAT)
        elif isemptystr(top - 1):
            /* second operand is empty? */
        cast_void(tostring(L, top - 2)); /* result is first operand */
        elif isemptystr(top - 2):
            { /* first operand is an empty string? */
        setobjs2s(L, top - 2, top - 1); /* result is second op. */
    else:
        # at least two non-empty string values; get as many as possible
        tl = vslen(top - 1)
        buffer: "char" = None
        i: "int" = None
        # collect total length
        for i in range(1, total and tostring(L, top-i-1)):
            l = vslen(top - i - 1)
            if l >= (MAX_SIZE/len(char)) - tl:
                luaG_runerror(L, "string length overflow")
            tl += l
        buffer = luaZ_openspace(L, G(L).buff, tl)
        tl = 0
        n = i
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { /* copy all strings to buffer */
        l = vslen(top - i)
        memcpy(buffer+tl, svalue(top-i), l * len(char))
        tl += l
    if not (i -= 1 > 0): break  # end of do-while
    setsvalue2s(L, top-n, luaS_newlstr(L, buffer, tl)); /* create result */
total -= n-1
/* got 'n' strings to create 1 */
L.top -= n-1
/* popped 'n' strings and pushed one */
while total > 1:
    /* repeat until only 1 result left */


#
# Main operation 'ra' = #rb'.
def luaV_objlen(L, ra, rb) -> None:
    tm: "TValue" = None
    match ttype(rb):
        case LUA_TTABLE:
            h = hvalue(rb)
            tm = fasttm(L, h.metatable, TM_LEN)
            if tm:
                break
                /* metamethod? break switch to call it */
            setivalue(ra, luaH_getn(h)); /* else primitive len */
            return
        case LUA_TSHRSTR:
            setivalue(ra, tsvalue(rb).shrlen)
            return
        case LUA_TLNGSTR:
            setivalue(ra, tsvalue(rb).u.lnglen)
            return
        case _:
            { /* try metamethod */
        tm = luaT_gettmbyobj(L, rb, TM_LEN)
        if ttisnil(tm):
            /* no metamethod? */
        luaG_typeerror(L, rb, "get length of")
        break
luaT_callTM(L, tm, rb, rb, ra, 1)


#
# Integer division; return 'm // n', that is, floor(m/n).
# C division truncates its result (rounds towards zero).
# 'floor(q) == trunc(q)' when 'q >= 0' or when 'q' is integer,
# otherwise 'floor(q) == trunc(q) - 1'.
def luaV_div(L, m, n) -> "lua_Integer":
    if l_castS2U(n) + 1 <= 1:
        { /* special cases: -1 or 0 */
    if n == 0:
        luaG_runerror(L, "attempt to divide by zero")
    return intop(-, 0, m); /* n==-1; avoid overflow with 0x80000...  #-1 */
else:
    q = m / n
    /* perform C division */
    if (m ^ n) < 0 and m % n != 0:
        /* 'm/n' would be negative non-integer? */
    q -= 1
    /* correct result for different rounding */
    return q


#
# Integer modulus; return 'm % n'. (Assume that C '%' with
# negative operands follows C99 behavior. See previous comment
# about luaV_div.)
def luaV_mod(L, m, n) -> "lua_Integer":
    if l_castS2U(n) + 1 <= 1:
        { /* special cases: -1 or 0 */
    if n == 0:
        luaG_runerror(L, "attempt to perform 'n%%0'")
    return 0
    /* m % -1 == 0
    avoid overflow with 0x80000...%-1 */
else:
    r = m % n
    if r != 0 and (m ^ n) < 0:
        /* 'm/n' would be non-integer negative? */
    r += n
    /* correct result for different rounding */
    return r


# number of bits in an integer
NBITS = cast_int(len(lua_Integer) * CHAR_BIT)

#
# Shift left operation. (Shift right just negates 'y'.)
def luaV_shiftl(x, y) -> "lua_Integer":
    if y < 0:
        { /* shift right? */
    if y <= -NBITS:
        return 0
    else:
        return intop(>>, x, -y)
else:
    { /* shift left */
if y >= NBITS:
    return 0
else:
    return intop(<<, x, y)


#
# check whether cached closure in prototype 'p' may be reused, that is,
# whether there is a cached closure with the same upvalues needed by
# new closure to be created.
def getcached(p, encup, base) -> "LClosure":
    c = p.cache
    if c != None:
        { /* is there a cached closure? */
    nup = p.sizeupvalues
    uv = p.upvalues
    i: "int" = None
    for i in range(0, nup):
        { /* check whether it has right upvalues */
    v = uv[i].instack ? base + uv[i].idx : encup[uv[i].idx].v
    if c.upvals[i].v != v:
        return None
        /* wrong upvalue
        cannot reuse closure */
return c; /* return cached closure (or None if no cached closure) */


#
# create a new Lua closure, push it in the stack, and initialize
# its upvalues. Note that the closure is not cached if prototype is
# already black (which means that 'cache' was already cleared by the
# GC).
def pushclosure(L, p, encup, base, ra) -> None:
    nup = p.sizeupvalues
    uv = p.upvalues
    i: "int" = None
    ncl = luaF_newLclosure(L, nup)
    ncl.p = p
    setclLvalue(L, ra, ncl); /* anchor closure in stack */
    for i in range(0, nup):
        { /* fill in its upvalues */
    if uv[i].instack:
        /* upvalue refers to local variable? */
    ncl.upvals[i] = luaF_findupval(L, base + uv[i].idx)
    else:
        /* get upvalue from enclosing function */
    ncl.upvals[i] = encup[uv[i].idx]
    ncl.upvals[i].refcount += 1
    # new closure is white, so we do not need a barrier here
if not isblack(p):
    /* cache will not break GC invariant? */
p.cache = ncl
/* save it on cache for reuse */


#
# finish execution of an opcode interrupted by an yield
def luaV_finishOp(L) -> None:
    ci = L.ci
    base = ci.u.l.base
    inst = *(ci.u.l.savedpc - 1); /* interrupted instruction */
    op = GET_OPCODE(inst)
    match op:
        { /* finish its execution */
    case OP_ADD:
        case OP_SUB: case OP_MUL: case OP_DIV: case OP_IDIV:
            pass  # TODO(snake): port the rest of this
    case OP_BAND:
        case OP_BOR: case OP_BXOR: case OP_SHL: case OP_SHR:
            pass  # TODO(snake): port the rest of this
    case OP_MOD:
        case OP_POW:
            pass  # TODO(snake): port the rest of this
    case OP_UNM:
        case OP_BNOT: case OP_LEN:
            pass  # TODO(snake): port the rest of this
    case OP_GETTABUP:
        case OP_GETTABLE: case OP_SELF:
            pass  # TODO(snake): port the rest of this
        setobjs2s(L, base + GETARG_A(inst), L -= 1.top)
        break
    case OP_LE:
        case OP_LT: case OP_EQ:
            pass  # TODO(snake): port the rest of this
        res = not l_isfalse(L.top - 1)
        L.top -= 1
        if ci.callstatus & CIST_LEQ:
            { /* "<=" using "<" instead? */
        lua_assert(op == OP_LE)
        ci.callstatus ^= CIST_LEQ
        /* clear mark */
        res = not res
        /* negate result */
    lua_assert(GET_OPCODE(*ci.u.l.savedpc) == OP_JMP)
    if res != GETARG_A(inst):
        /* condition failed? */
    ci.u.l.savedpc += 1
    /* skip jump instruction */
    break
case OP_CONCAT:
    top = L.top - 1
    /* top when 'luaT_trybinTM' was called */
    b = GETARG_B(inst); /* first element to concatenate */
    total = cast_int(top - 1 - (base + b)); /* yet to concatenate */
    setobj2s(L, top - 2, top); /* put TM result in proper position */
    if total > 1:
        { /* are there elements to concat? */
    L.top = top - 1; /* top is one after last element (at top-2) */
    luaV_concat(L, total); /* concat them (may yield again) */
# move final result to final position
setobj2s(L, ci.u.l.base + GETARG_A(inst), L.top - 1)
L.top = ci.top
/* restore top */
break
case OP_TFORCALL:
    lua_assert(GET_OPCODE(*ci.u.l.savedpc) == OP_TFORLOOP)
    L.top = ci.top
    /* correct top */
    break
case OP_CALL:
    if GETARG_C(inst) - 1 >= 0:
        /* nresults >= 0? */
    L.top = ci.top
    /* adjust results */
    break
case OP_TAILCALL:
    case OP_SETTABUP: case OP_SETTABLE:
        pass  # TODO(snake): port the rest of this
break
case _:
    lua_assert(0)




#
# {==================================================================
# Function 'luaV_execute': main interpreter loop
# ===================================================================


#
# some macros for common tasks in 'luaV_execute'

# #if !defined(luai_runtimecheck)
luai_runtimecheck = lambda L, c: /* void */
# #endif


RA = lambda i: (base+GETARG_A(i))
# to be used after possible stack reallocation
RB = lambda i: check_exp(getBMode(GET_OPCODE(i)) == OpArgR, base+GETARG_B(i))
RC = lambda i: check_exp(getCMode(GET_OPCODE(i)) == OpArgR, base+GETARG_C(i))
RKB = lambda i: check_exp(getBMode(GET_OPCODE(i)) == OpArgK,
def ISK(i):
    RKC = lambda i: check_exp(getCMode(GET_OPCODE(i)) == OpArgK,
    def ISK(i):
        KBx = lambda i: None
        (k + (GETARG_Bx(i) != 0 ? GETARG_Bx(i) - 1 : GETARG_Ax(*ci.u.l.savedpc += 1)))


# execute a jump instruction
dojump = lambda ci,i,e: None
{ int a = GETARG_A(i); \
if a > 0:
    luaF_close(L, ci.u.l.base + a - 1)
    \
ci.u.l.savedpc += GETARG_sBx(i) + e; }

# for test instructions, execute the jump instruction that follows it
donextjump = lambda ci: { i = *ci.u.l.savedpc; dojump(ci, i, 1); }


Protect = lambda x: { {x;}; base = ci.u.l.base; }

checkGC = lambda L,c: None
Protect( luaC_condGC(L,


vmdispatch = lambda o: switch(o)
vmcase = lambda l: case l:
    pass  # TODO(snake): port the rest of this
vmbreak = break

def luaV_execute(L) -> None:
    ci = L.ci
    cl: "LClosure" = None
    k: "TValue" = None
    base: "StkId" = None
    newframe: /* reentry point when frame changes (call/return) */
    lua_assert(ci == L.ci)
    cl = clLvalue(ci.func)
    k = cl.p.k
    base = ci.u.l.base
    # main loop of interpreter
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        i = *(ci.u.l.savedpc += 1)
        ra: "StkId" = None
        if (L.hookmask & (LUA_MASKLINE | LUA_MASKCOUNT)) and (L -= 1.hookcount == 0 or L.hookmask & LUA_MASKLINE):
            Protect(luaG_traceexec(L))
        # WARNING: several calls may realloc the stack and invalidate 'ra'
        ra = RA(i)
        lua_assert(base == ci.u.l.base)
        lua_assert(base <= L.top and L.top < L.stack + L.stacksize)
        # vmdispatch (GET_OPCODE(i))  (no idea what this block is)
        if True:
            # vmcase(OP_MOVE)  (no idea what this block is)
            if True:
                setobjs2s(L, ra, RB(i))
                vmbreak
            # vmcase(OP_LOADK)  (no idea what this block is)
            if True:
                rb = k + GETARG_Bx(i)
                setobj2s(L, ra, rb)
                vmbreak
            # vmcase(OP_LOADKX)  (no idea what this block is)
            if True:
                rb: "TValue" = None
                lua_assert(GET_OPCODE(*ci.u.l.savedpc) == OP_EXTRAARG)
                rb = k + GETARG_Ax(*ci.u.l.savedpc += 1)
                setobj2s(L, ra, rb)
                vmbreak
            # vmcase(OP_LOADBOOL)  (no idea what this block is)
            if True:
                setbvalue(ra, GETARG_B(i))
                if GETARG_C(i):
                    ci.u.l.savedpc += 1
                    /* skip next instruction (if C) */
                vmbreak
            # vmcase(OP_LOADNIL)  (no idea what this block is)
            if True:
                b = GETARG_B(i)
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    setnilvalue(ra += 1)
                if not (b -= 1): break  # end of do-while
                vmbreak
            # vmcase(OP_GETUPVAL)  (no idea what this block is)
            if True:
                b = GETARG_B(i)
                setobj2s(L, ra, cl.upvals[b].v)
                vmbreak
            # vmcase(OP_GETTABUP)  (no idea what this block is)
            if True:
                b = GETARG_B(i)
                Protect(luaV_gettable(L, cl.upvals[b].v, RKC(i), ra))
                vmbreak
            # vmcase(OP_GETTABLE)  (no idea what this block is)
            if True:
                Protect(luaV_gettable(L, RB(i), RKC(i), ra))
                vmbreak
            # vmcase(OP_SETTABUP)  (no idea what this block is)
            if True:
                a = GETARG_A(i)
                Protect(luaV_settable(L, cl.upvals[a].v, RKB(i), RKC(i)))
                vmbreak
            # vmcase(OP_SETUPVAL)  (no idea what this block is)
            if True:
                uv = cl.upvals[GETARG_B(i)]
                setobj(L, uv.v, ra)
                luaC_upvalbarrier(L, uv)
                vmbreak
            # vmcase(OP_SETTABLE)  (no idea what this block is)
            if True:
                Protect(luaV_settable(L, ra, RKB(i), RKC(i)))
                vmbreak
            # vmcase(OP_NEWTABLE)  (no idea what this block is)
            if True:
                b = GETARG_B(i)
                c = GETARG_C(i)
                t = luaH_new(L)
                sethvalue(L, ra, t)
                if b != 0 or c != 0:
                    luaH_resize(L, t, luaO_fb2int(b), luaO_fb2int(c))
                checkGC(L, ra + 1)
                vmbreak
            # vmcase(OP_SELF)  (no idea what this block is)
            if True:
                rb = RB(i)
                setobjs2s(L, ra+1, rb)
                Protect(luaV_gettable(L, rb, RKC(i), ra))
                vmbreak
            # vmcase(OP_ADD)  (no idea what this block is)
            if True:
                rb = RKB(i)
                rc = RKC(i)
                nb: "lua_Number" = None
                nc: "lua_Number" = None
                if ttisinteger(rb) and ttisinteger(rc):
                    ib = ivalue(rb); lua_Integer ic = ivalue(rc)
                    setivalue(ra, intop(+, ib, ic))
                elif tonumber(rb, nb) and tonumber(rc, nc):
                    setfltvalue(ra, luai_numadd(L, nb, nc))
                else:
                    Protect(luaT_trybinTM(L, rb, rc, ra, TM_ADD))
                vmbreak
            # vmcase(OP_SUB)  (no idea what this block is)
            if True:
                rb = RKB(i)
                rc = RKC(i)
                nb: "lua_Number" = None
                nc: "lua_Number" = None
                if ttisinteger(rb) and ttisinteger(rc):
                    ib = ivalue(rb); lua_Integer ic = ivalue(rc)
                    setivalue(ra, intop(-, ib, ic))
                elif tonumber(rb, nb) and tonumber(rc, nc):
                    setfltvalue(ra, luai_numsub(L, nb, nc))
                else:
                    Protect(luaT_trybinTM(L, rb, rc, ra, TM_SUB))
                vmbreak
            # vmcase(OP_MUL)  (no idea what this block is)
            if True:
                rb = RKB(i)
                rc = RKC(i)
                nb: "lua_Number" = None
                nc: "lua_Number" = None
                if ttisinteger(rb) and ttisinteger(rc):
                    ib = ivalue(rb); lua_Integer ic = ivalue(rc)
                    setivalue(ra, intop(*, ib, ic))
                elif tonumber(rb, nb) and tonumber(rc, nc):
                    setfltvalue(ra, luai_nummul(L, nb, nc))
                else:
                    Protect(luaT_trybinTM(L, rb, rc, ra, TM_MUL))
                vmbreak
            vmcase(OP_DIV) { /* float division (always with floats) */
            rb = RKB(i)
            rc = RKC(i)
            nb: "lua_Number" = None
            nc: "lua_Number" = None
            if tonumber(rb, nb) and tonumber(rc, nc):
                setfltvalue(ra, luai_numdiv(L, nb, nc))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_DIV))
            vmbreak
        # vmcase(OP_BAND)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            ib: "lua_Integer" = None
            ic: "lua_Integer" = None
            if tointeger(rb, ib) and tointeger(rc, ic):
                setivalue(ra, intop(&, ib, ic))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_BAND))
            vmbreak
        # vmcase(OP_BOR)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            ib: "lua_Integer" = None
            ic: "lua_Integer" = None
            if tointeger(rb, ib) and tointeger(rc, ic):
                setivalue(ra, intop(|, ib, ic))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_BOR))
            vmbreak
        # vmcase(OP_BXOR)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            ib: "lua_Integer" = None
            ic: "lua_Integer" = None
            if tointeger(rb, ib) and tointeger(rc, ic):
                setivalue(ra, intop(^, ib, ic))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_BXOR))
            vmbreak
        # vmcase(OP_SHL)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            ib: "lua_Integer" = None
            ic: "lua_Integer" = None
            if tointeger(rb, ib) and tointeger(rc, ic):
                setivalue(ra, luaV_shiftl(ib, ic))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_SHL))
            vmbreak
        # vmcase(OP_SHR)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            ib: "lua_Integer" = None
            ic: "lua_Integer" = None
            if tointeger(rb, ib) and tointeger(rc, ic):
                setivalue(ra, luaV_shiftl(ib, -ic))
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_SHR))
            vmbreak
        # vmcase(OP_MOD)  (no idea what this block is)
        if True:
            rb = RKB(i)
            rc = RKC(i)
            nb: "lua_Number" = None
            nc: "lua_Number" = None
            if ttisinteger(rb) and ttisinteger(rc):
                ib = ivalue(rb); lua_Integer ic = ivalue(rc)
                setivalue(ra, luaV_mod(L, ib, ic))
            elif tonumber(rb, nb) and tonumber(rc, nc):
                m: "lua_Number" = None
                luai_nummod(L, nb, nc, m)
                setfltvalue(ra, m)
            else:
                Protect(luaT_trybinTM(L, rb, rc, ra, TM_MOD))
            vmbreak
        vmcase(OP_IDIV) { /* floor division */
        rb = RKB(i)
        rc = RKC(i)
        nb: "lua_Number" = None
        nc: "lua_Number" = None
        if ttisinteger(rb) and ttisinteger(rc):
            ib = ivalue(rb); lua_Integer ic = ivalue(rc)
            setivalue(ra, luaV_div(L, ib, ic))
        elif tonumber(rb, nb) and tonumber(rc, nc):
            setfltvalue(ra, luai_numidiv(L, nb, nc))
        else:
            Protect(luaT_trybinTM(L, rb, rc, ra, TM_IDIV))
        vmbreak
    # vmcase(OP_POW)  (no idea what this block is)
    if True:
        rb = RKB(i)
        rc = RKC(i)
        nb: "lua_Number" = None
        nc: "lua_Number" = None
        if tonumber(rb, nb) and tonumber(rc, nc):
            setfltvalue(ra, luai_numpow(L, nb, nc))
        else:
            Protect(luaT_trybinTM(L, rb, rc, ra, TM_POW))
        vmbreak
    # vmcase(OP_UNM)  (no idea what this block is)
    if True:
        rb = RB(i)
        nb: "lua_Number" = None
        if ttisinteger(rb):
            ib = ivalue(rb)
            setivalue(ra, intop(-, 0, ib))
        elif tonumber(rb, nb):
            setfltvalue(ra, luai_numunm(L, nb))
        else:
            Protect(luaT_trybinTM(L, rb, rb, ra, TM_UNM))
        vmbreak
    # vmcase(OP_BNOT)  (no idea what this block is)
    if True:
        rb = RB(i)
        ib: "lua_Integer" = None
        if tointeger(rb, ib):
            setivalue(ra, intop(^, ~l_castS2U(0), ib))
        else:
            Protect(luaT_trybinTM(L, rb, rb, ra, TM_BNOT))
        vmbreak
    # vmcase(OP_NOT)  (no idea what this block is)
    if True:
        rb = RB(i)
        res = l_isfalse(rb); /* next assignment may change self value */
        setbvalue(ra, res)
        vmbreak
    # vmcase(OP_LEN)  (no idea what this block is)
    if True:
        Protect(luaV_objlen(L, ra, RB(i)))
        vmbreak
    # vmcase(OP_CONCAT)  (no idea what this block is)
    if True:
        b = GETARG_B(i)
        c = GETARG_C(i)
        rb: "StkId" = None
        L.top = base + c + 1
        /* mark the end of concat operands */
        Protect(luaV_concat(L, c - b + 1))
        ra = RA(i); /* 'luav_concat' may invoke TMs and move the stack */
        rb = base + b
        setobjs2s(L, ra, rb)
        checkGC(L, (ra >= rb ? ra + 1 : rb))
        L.top = ci.top
        /* restore top */
        vmbreak
    # vmcase(OP_JMP)  (no idea what this block is)
    if True:
        dojump(ci, i, 0)
        vmbreak
    # vmcase(OP_EQ)  (no idea what this block is)
    if True:
        rb = RKB(i)
        rc = RKC(i)
        def Protect(rc=GETARG_A(i)) ci.u.l.savedpc += 1; else donextjump(ci);):
            vmbreak
    # vmcase(OP_LT)  (no idea what this block is)
    if True:
        def Protect(i=GETARG_A(i)) ci.u.l.savedpc += 1; else donextjump(ci);):
            vmbreak
    # vmcase(OP_LE)  (no idea what this block is)
    if True:
        def Protect(i=GETARG_A(i)) ci.u.l.savedpc += 1; else donextjump(ci);):
            vmbreak
    # vmcase(OP_TEST)  (no idea what this block is)
    if True:
        if GETARG_C(i) ? l_isfalse(ra) : not l_isfalse(ra):
            ci.u.l.savedpc += 1
        else:
            donextjump(ci)
        vmbreak
    # vmcase(OP_TESTSET)  (no idea what this block is)
    if True:
        rb = RB(i)
        if GETARG_C(i) ? l_isfalse(rb) : not l_isfalse(rb):
            ci.u.l.savedpc += 1
        else:
            setobjs2s(L, ra, rb)
            donextjump(ci)
        vmbreak
    # vmcase(OP_CALL)  (no idea what this block is)
    if True:
        b = GETARG_B(i)
        nresults = GETARG_C(i) - 1
        if b != 0:
            L.top = ra+b
            /* else previous instruction set top */
        if luaD_precall(L, ra, nresults):
            { /* C function? */
        if nresults >= 0:
            L.top = ci.top
            /* adjust results */
        base = ci.u.l.base
    else:
        { /* Lua function */
    ci = L.ci
    ci.callstatus |= CIST_REENTRY
    raise GotoError('newframe')  # python does not do goto. we are sorry.
    /* restart luaV_execute over Lua function */
vmbreak
# vmcase(OP_TAILCALL)  (no idea what this block is)
if True:
    b = GETARG_B(i)
    if b != 0:
        L.top = ra+b
        /* else previous instruction set top */
    lua_assert(GETARG_C(i) - 1 == LUA_MULTRET)
    if luaD_precall(L, ra, LUA_MULTRET):
        /* C function? */
    base = ci.u.l.base
    else:
        # tail call: put called frame (n) in place of caller one (o)
        nci = L.ci
        /* called frame */
        oci = nci.previous
        /* caller frame */
        nfunc = nci.func
        /* called function */
        ofunc = oci.func
        /* caller function */
        # last stack slot filled by 'precall'
        lim = nci.u.l.base + getproto(nfunc).numparams
        aux: "int" = None
        # close all upvalues from previous call
        if cl.p.sizep > 0:
            luaF_close(L, oci.u.l.base)
        # move new frame into old one
        while True:  # was: for(aux = 0; nfunc + aux < lim; aux++)  TODO(snake): figure out what this loop does
            setobjs2s(L, ofunc + aux, nfunc + aux)
        oci.u.l.base = ofunc + (nci.u.l.base - nfunc); /* correct base */
        oci.top = L.top = ofunc + (L.top - nfunc); /* correct top */
        oci.u.l.savedpc = nci.u.l.savedpc
        oci.callstatus |= CIST_TAIL
        /* function was tail called */
        ci = L.ci = oci
        /* remove frame */
        lua_assert(L.top == oci.u.l.base + getproto(ofunc).maxstacksize)
        raise GotoError('newframe')  # python does not do goto. we are sorry.
        /* restart luaV_execute over Lua function */
    vmbreak
# vmcase(OP_RETURN)  (no idea what this block is)
if True:
    b = GETARG_B(i)
    if cl.p.sizep > 0:
        luaF_close(L, base)
    b = luaD_poscall(L, ra, (b != 0 ? b - 1 : L.top - ra))
    if not (ci.callstatus & CIST_REENTRY):
        /* 'ci' still the called one */
    return
    /* external invocation: return */
    else:
        { /* invocation via reentry: continue execution */
    ci = L.ci
    if b:
        L.top = ci.top
    lua_assert(isLua(ci))
    lua_assert(GET_OPCODE(*((ci).u.l.savedpc - 1)) == OP_CALL)
    raise GotoError('newframe')  # python does not do goto. we are sorry.
    /* restart luaV_execute over Lua function */
# vmcase(OP_FORLOOP)  (no idea what this block is)
if True:
    if ttisinteger(ra):
        { /* integer loop? */
    step = ivalue(ra + 2)
    idx = ivalue(ra) + step; /* increment index */
    limit = ivalue(ra + 1)
    if (0 < step) ? (idx <= limit) : (limit <= idx):
        ci.u.l.savedpc += GETARG_sBx(i); /* jump back */
        chgivalue(ra, idx); /* update internal index... */
        setivalue(ra + 3, idx); /* ...and external index */
else:
    { /* floating loop */
step = fltvalue(ra + 2)
idx = luai_numadd(L, fltvalue(ra), step); /* inc. index */
limit = fltvalue(ra + 1)
if luai_numlt(0, step) ? luai_numle(idx, limit) : luai_numle(limit, idx):
    ci.u.l.savedpc += GETARG_sBx(i); /* jump back */
    chgfltvalue(ra, idx); /* update internal index... */
    setfltvalue(ra + 3, idx); /* ...and external index */
vmbreak
# vmcase(OP_FORPREP)  (no idea what this block is)
if True:
    init = ra
    plimit = ra + 1
    pstep = ra + 2
    ilimit: "lua_Integer" = None
    stopnow: "int" = None
    if ttisinteger(init) and ttisinteger(pstep) and forlimit(plimit, ilimit, ivalue(pstep), stopnow):
        # all values are integer
        initv = (stopnow ? 0 : ivalue(init))
        setivalue(plimit, ilimit)
        setivalue(init, initv - ivalue(pstep))
    else:
        { /* try making all values floats */
    ninit: "lua_Number" = None
    nlimit: "lua_Number" = None
    nstep: "lua_Number" = None
    if not tonumber(plimit, nlimit):
        luaG_runerror(L, "'for' limit must be a number")
    setfltvalue(plimit, nlimit)
    if not tonumber(pstep, nstep):
        luaG_runerror(L, "'for' step must be a number")
    setfltvalue(pstep, nstep)
    if not tonumber(init, ninit):
        luaG_runerror(L, "'for' initial value must be a number")
    setfltvalue(init, luai_numsub(L, ninit, nstep))
ci.u.l.savedpc += GETARG_sBx(i)
vmbreak
# vmcase(OP_TFORCALL)  (no idea what this block is)
if True:
    cb = ra + 3
    /* call base */
    setobjs2s(L, cb+2, ra+2)
    setobjs2s(L, cb+1, ra+1)
    setobjs2s(L, cb, ra)
    L.top = cb + 3; /* func. + 2 args (state and index) */
    Protect(luaD_call(L, cb, GETARG_C(i), 1))
    L.top = ci.top
    i = *(ci.u.l.savedpc += 1); /* go to next instruction */
    ra = RA(i)
    lua_assert(GET_OPCODE(i) == OP_TFORLOOP)
    raise GotoError('l_tforloop')  # python does not do goto. we are sorry.
# vmcase(OP_TFORLOOP)  (no idea what this block is)
if True:
    l_tforloop:
        pass  # TODO(snake): port the rest of this
    if not ttisnil(ra + 1):
        { /* continue loop? */
    setobjs2s(L, ra, ra + 1); /* save control variable */
    ci.u.l.savedpc += GETARG_sBx(i); /* jump back */
vmbreak
# vmcase(OP_SETLIST)  (no idea what this block is)
if True:
    n = GETARG_B(i)
    c = GETARG_C(i)
    last: "int" = None
    h: "Table" = None
    if n == 0:
        n = cast_int(L.top - ra) - 1
    if c == 0:
        lua_assert(GET_OPCODE(*ci.u.l.savedpc) == OP_EXTRAARG)
        c = GETARG_Ax(*ci.u.l.savedpc += 1)
    luai_runtimecheck(L, ttistable(ra))
    h = hvalue(ra)
    last = ((c-1)*LFIELDS_PER_FLUSH) + n
    if last > h.sizearray:
        /* needs more space? */
    luaH_resizearray(L, h, last); /* pre-allocate it at once */
    while True:  # was: for(; n > 0; n--)  TODO(snake): figure out what this loop does
        val = ra+n
        luaH_setint(L, h, last -= 1, val)
        luaC_barrierback(L, h, val)
    L.top = ci.top; /* correct top (in case of previous open call) */
    vmbreak
# vmcase(OP_CLOSURE)  (no idea what this block is)
if True:
    p = cl.p.p[GETARG_Bx(i)]
    ncl = getcached(p, cl.upvals, base); /* cached closure */
    if ncl == None:
        /* no match? */
    pushclosure(L, p, cl.upvals, base, ra); /* create a one */
    else:
        setclLvalue(L, ra, ncl); /* push cashed closure */
    checkGC(L, ra + 1)
    vmbreak
# vmcase(OP_VARARG)  (no idea what this block is)
if True:
    b = GETARG_B(i) - 1
    j: "int" = None
    n = cast_int(base - ci.func) - cl.p.numparams - 1
    if b < 0:
        { /* B == 0? */
    b = n
    /* get all var. arguments */
    Protect(luaD_checkstack(L, n))
    ra = RA(i); /* previous call may change the stack */
    L.top = ra + n
for j in range(0, b):
    if j < n:
        setobjs2s(L, ra + j, base - n + j)
    else:
        setnilvalue(ra + j)
vmbreak
# vmcase(OP_EXTRAARG)  (no idea what this block is)
if True:
    lua_assert(0)
    vmbreak

# }==================================================================
