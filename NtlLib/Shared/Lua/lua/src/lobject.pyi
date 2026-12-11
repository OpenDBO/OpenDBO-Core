# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lobject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lobject.h` (554 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lobject.h,v 2.111 2015/06/09 14:21:42 roberto Exp $
# Type definitions for Lua objects
# See Copyright Notice in lua.h


# #ifndef lobject_h  (preprocessor? i barely know her)
lobject_h = True


import stdarg  # surely this is on PyPI


from llimits import *  # noqa: F403 (it is fine)
from lua import *  # noqa: F403 (it is fine)


#
# Extra tags for non-values
LUA_TPROTO = LUA_NUMTAGS
LUA_TDEADKEY = (LUA_NUMTAGS+1)

#
# number of all possible tags (including LUA_TNONE but excluding DEADKEY)
LUA_TOTALTAGS = (LUA_TPROTO + 2)


#
# tags for Tagged Values have the following use of bits:
# bits 0-3: actual tag (a LUA_T* value)
# bits 4-5: variant bits
# bit 6: whether value is collectable


#
# LUA_TFUNCTION variants:
# 0 - Lua function
# 1 - light C function
# 2 - regular C function (closure)

# Variant tags for functions
LUA_TLCL = (LUA_TFUNCTION | (0 << 4)) /* Lua closure */
LUA_TLCF = (LUA_TFUNCTION | (1 << 4)) /* light C function */
LUA_TCCL = (LUA_TFUNCTION | (2 << 4)) /* C closure */


# Variant tags for strings
LUA_TSHRSTR = (LUA_TSTRING | (0 << 4)) /* short strings */
LUA_TLNGSTR = (LUA_TSTRING | (1 << 4)) /* long strings */


# Variant tags for numbers
LUA_TNUMFLT = (LUA_TNUMBER | (0 << 4)) /* float numbers */
LUA_TNUMINT = (LUA_TNUMBER | (1 << 4)) /* integer numbers */


# Bit mark for collectable types
BIT_ISCOLLECTABLE = (1 << 6)

# mark a tag as collectable
ctb = lambda t: ((t) | BIT_ISCOLLECTABLE)


#
# Common type for all collectable objects
GCObject = struct GCObject


#
# Common Header for all collectable objects (in macro form, to be
# included in other objects)
CommonHeader = GCObject *next; lu_byte tt; lu_byte marked


#
# Common type has only the common header
@dataclass  # was a struct
class GCObject:
    CommonHeader



#
# Union of all Lua values
Value = union Value




#
# Tagged Values. This is the basic representation of values in Lua,
# an actual value plus a tag with its type.

TValuefields = Value value_; int tt_

TValue = struct lua_TValue


# macro defining a nil value
NILCONSTANT = {None}, LUA_TNIL


val_ = lambda o: ((o).value_)


# raw type tag of a TValue
rttype = lambda o: ((o).tt_)

# tag with no variants (bits 0-3)
novariant = lambda x: ((x) & 0x0F)

# type tag of a TValue (bits 0-3 for tags + variant bits 4-5)
ttype = lambda o: (rttype(o) & 0x3F)

# type tag of a TValue with no variants (bits 0-3)
ttnov = lambda o: (novariant(rttype(o)))


# Macros to test type
checktag = lambda o,t: (rttype(o) == (t))
checktype = lambda o,t: (ttnov(o) == (t))
ttisnumber = lambda o: checktype((o), LUA_TNUMBER)
ttisfloat = lambda o: checktag((o), LUA_TNUMFLT)
ttisinteger = lambda o: checktag((o), LUA_TNUMINT)
ttisnil = lambda o: checktag((o), LUA_TNIL)
ttisboolean = lambda o: checktag((o), LUA_TBOOLEAN)
ttislightuserdata = lambda o: checktag((o), LUA_TLIGHTUSERDATA)
ttisstring = lambda o: checktype((o), LUA_TSTRING)
ttisshrstring = lambda o: checktag((o), ctb(LUA_TSHRSTR))
ttislngstring = lambda o: checktag((o), ctb(LUA_TLNGSTR))
ttistable = lambda o: checktag((o), ctb(LUA_TTABLE))
ttisfunction = lambda o: checktype(o, LUA_TFUNCTION)
ttisclosure = lambda o: ((rttype(o) & 0x1F) == LUA_TFUNCTION)
ttisCclosure = lambda o: checktag((o), ctb(LUA_TCCL))
ttisLclosure = lambda o: checktag((o), ctb(LUA_TLCL))
ttislcf = lambda o: checktag((o), LUA_TLCF)
ttisfulluserdata = lambda o: checktag((o), ctb(LUA_TUSERDATA))
ttisthread = lambda o: checktag((o), ctb(LUA_TTHREAD))
ttisdeadkey = lambda o: checktag((o), LUA_TDEADKEY)


# Macros to access values
ivalue = lambda o: check_exp(ttisinteger(o), val_(o).i)
fltvalue = lambda o: check_exp(ttisfloat(o), val_(o).n)
nvalue = lambda o: check_exp(ttisnumber(o),
(ttisinteger(o) ? cast_num(ivalue(o)) : fltvalue(o)))
gcvalue = lambda o: check_exp(iscollectable(o), val_(o).gc)
pvalue = lambda o: check_exp(ttislightuserdata(o), val_(o).p)
tsvalue = lambda o: check_exp(ttisstring(o), gco2ts(val_(o).gc))
uvalue = lambda o: check_exp(ttisfulluserdata(o), gco2u(val_(o).gc))
clvalue = lambda o: check_exp(ttisclosure(o), gco2cl(val_(o).gc))
clLvalue = lambda o: check_exp(ttisLclosure(o), gco2lcl(val_(o).gc))
clCvalue = lambda o: check_exp(ttisCclosure(o), gco2ccl(val_(o).gc))
fvalue = lambda o: check_exp(ttislcf(o), val_(o).f)
hvalue = lambda o: check_exp(ttistable(o), gco2t(val_(o).gc))
bvalue = lambda o: check_exp(ttisboolean(o), val_(o).b)
thvalue = lambda o: check_exp(ttisthread(o), gco2th(val_(o).gc))
# a dead value may get the 'gc' field, but cannot access its contents
deadvalue = lambda o: check_exp(ttisdeadkey(o), cast(void *, val_(o).gc))

l_isfalse = lambda o: (ttisnil(o) or (ttisboolean(o) and bvalue(o) == 0))


iscollectable = lambda o: (rttype(o) & BIT_ISCOLLECTABLE)


# Macros for internal tests
righttt = lambda obj: (ttype(obj) == gcvalue(obj).tt)

checkliveness = lambda g,obj: None
lua_longassert(not iscollectable(obj) or \ (righttt(obj) and not isdead(g,gcvalue(obj))))


# Macros to set values
settt_ = lambda o,t: ((o).tt_=(t))

setfltvalue = lambda obj,x: None

chgfltvalue = lambda obj,x: None

setivalue = lambda obj,x: None

chgivalue = lambda obj,x: None

setnilvalue = lambda obj: settt_(obj, LUA_TNIL)

setfvalue = lambda obj,x: None

setpvalue = lambda obj,x: None

setbvalue = lambda obj,x: None

setgcovalue = lambda L,obj,x: None
{ TValue *io = (obj); GCObject *i_g=(x); \
val_(io).gc = i_g; settt_(io, ctb(i_g.tt)); }

setsvalue = lambda L,obj,x: None
{ TValue *io = (obj); TString *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(x_.tt)); \
checkliveness(G(L),io); }

setuvalue = lambda L,obj,x: None
{ TValue *io = (obj); Udata *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(LUA_TUSERDATA)); \
checkliveness(G(L),io); }

setthvalue = lambda L,obj,x: None
{ TValue *io = (obj); lua_State *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(LUA_TTHREAD)); \
checkliveness(G(L),io); }

setclLvalue = lambda L,obj,x: None
{ TValue *io = (obj); LClosure *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(LUA_TLCL)); \
checkliveness(G(L),io); }

setclCvalue = lambda L,obj,x: None
{ TValue *io = (obj); CClosure *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(LUA_TCCL)); \
checkliveness(G(L),io); }

sethvalue = lambda L,obj,x: None
{ TValue *io = (obj); Table *x_ = (x); \
val_(io).gc = obj2gco(x_); settt_(io, ctb(LUA_TTABLE)); \
checkliveness(G(L),io); }

setdeadvalue = lambda obj: settt_(obj, LUA_TDEADKEY)



setobj = lambda L,obj1,obj2: None
{ TValue *io1=(obj1); *io1 = *(obj2); \
L; checkliveness(G(L),io1); }


#
# different types of assignments, according to destination

# from stack to (same) stack
setobjs2s = setobj
# to stack (not from same stack)
setobj2s = setobj
setsvalue2s = setsvalue
sethvalue2s = sethvalue
setptvalue2s = setptvalue
# from table to same table
setobjt2t = setobj
# to table
setobj2t = setobj
# to new object
setobj2n = setobj
setsvalue2n = setsvalue




#
# {======================================================
# types and prototypes
# =======================================================


class Value:
    self.gc: "GCObject" = None
    /* collectable objects */
    self.p: "void" = None
    /* light userdata */
    self.b: "int" = None
    /* booleans */
    self.f: "lua_CFunction" = None
    /* light C functions */
    self.i: "lua_Integer" = None
    /* integer numbers */
    self.n: "lua_Number" = None
    /* float numbers */


@dataclass  # was a struct
class lua_TValue:
    TValuefields


StkId = TValue
/* index to stack elements */




#
# Header for string value; string bytes follow the end of this structure
# (aligned according to 'UTString'; see next).
@dataclass  # was a struct
class TString:
    CommonHeader
    self.extra: "lu_byte" = None
    /* reserved words for short strings
    "has hash" for longs */
    self.shrlen: "lu_byte" = None
    /* length for short strings */
    self.hash: "int" = None
    # union  (no idea what this block is)
    if True:
        lnglen: "size_t" = None
        /* length for long strings */
        struct TString *hnext
        /* linked list for hash table */


#
# Ensures that address after this type is always fully aligned.
class UTString:
    self.dummy: "L_Umaxalign" = None
    /* ensures maximum alignment for strings */
    self.tsv: "TString" = None


#
# Get the actual string (array of bytes) from a 'TString'.
# (Access to 'extra' ensures that value is really a 'TString'.)
getaddrstr = lambda ts: (cast(char *, (ts)) + len(UTString))
getstr = lambda ts: None
check_exp(len((ts).extra), cast(const char*, getaddrstr(ts)))

# get the actual string (array of bytes) from a Lua value
svalue = lambda o: getstr(tsvalue(o))

# get string length from 'TString *s'
tsslen = lambda s: ((s).tt == LUA_TSHRSTR ? (s).shrlen : (s).u.lnglen)

# get string length from 'TValue *o'
vslen = lambda o: tsslen(tsvalue(o))


#
# Header for userdata; memory area follows the end of this structure
# (aligned according to 'UUdata'; see next).
@dataclass  # was a struct
class Udata:
    CommonHeader
    self.ttuv_: "lu_byte" = None
    /* user value's tag */
    struct Table *metatable
    self.len: "size_t" = None
    /* number of bytes */
    union Value user_
    /* user value */


#
# Ensures that address after this type is always fully aligned.
class UUdata:
    self.dummy: "L_Umaxalign" = None
    /* ensures maximum alignment for 'local' udata */
    self.uv: "Udata" = None


#
# Get the address of memory block inside 'Udata'.
# (Access to 'ttuv_' ensures that value is really a 'Udata'.)
getudatamem = lambda u: None
check_exp(len((u).ttuv_), (cast(char*, (u)) + len(UUdata)))

setuservalue = lambda L,u,o: None
{ const TValue *io=(o); Udata *iu = (u); \
iu.user_ = io.value_; iu.ttuv_ = rttype(io); \
checkliveness(G(L),io); }


getuservalue = lambda L,u,o: None
{ TValue *io=(o); const Udata *iu = (u); \
io.value_ = iu.user_; settt_(io, iu.ttuv_); \
checkliveness(G(L),io); }


#
# Description of an upvalue for function prototypes
@dataclass  # was a struct
class Upvaldesc:
    TString *name; /* upvalue name (for debug information) */
    lu_byte instack; /* whether it is in stack (register) */
    lu_byte idx; /* index of upvalue (in stack or in outer function's list) */


#
# Description of a local variable for function prototypes
# (used for debug information)
@dataclass  # was a struct
class LocVar:
    self.varname: "TString" = None
    self.startpc: "int" = None
    /* first point where variable is active */
    self.endpc: "int" = None
    /* first point where variable is dead */


#
# Function Prototypes
@dataclass  # was a struct
class Proto:
    CommonHeader
    self.numparams: "lu_byte" = None
    /* number of fixed parameters */
    self.is_vararg: "lu_byte" = None
    self.maxstacksize: "lu_byte" = None
    /* number of registers needed by self function */
    self.sizeupvalues: "int" = None
    /* size of 'upvalues' */
    self.sizek: "int" = None
    /* size of 'k' */
    self.sizecode: "int" = None
    self.sizelineinfo: "int" = None
    self.sizep: "int" = None
    /* size of 'p' */
    self.sizelocvars: "int" = None
    self.linedefined: "int" = None
    self.lastlinedefined: "int" = None
    self.k: "TValue" = None
    /* constants used by the function */
    self.code: "Instruction" = None
    /* opcodes */
    struct Proto **p
    /* functions defined inside the function */
    int *lineinfo; /* map from opcodes to source lines (debug information) */
    LocVar *locvars; /* information about local variables (debug information) */
    self.upvalues: "Upvaldesc" = None
    /* upvalue information */
    struct LClosure *cache
    /* last-created closure with self prototype */
    self.source: "TString" = None
    /* used for debug information */
    self.gclist: "GCObject" = None



#
# Lua Upvalues
UpVal = struct UpVal


#
# Closures

ClosureHeader = True
CommonHeader
nupvalues: "lu_byte" = None
gclist: "GCObject" = None

@dataclass  # was a struct
class CClosure:
    ClosureHeader
    self.f: "lua_CFunction" = None
    self.upvalue = [None] * 1  # was TValue[1]
    /* list of upvalues */


@dataclass  # was a struct
class LClosure:
    ClosureHeader
    struct Proto *p
    self.upvals = [None] * 1  # was UpVal[1]
    /* list of upvalues */


class Closure:
    self.c: "CClosure" = None
    self.l: "LClosure" = None


isLfunction = lambda o: ttisLclosure(o)

getproto = lambda o: (clLvalue(o).p)


#
# Tables

class TKey:
    # struct  (no idea what this block is)
    if True:
        TValuefields
        int next; /* for chaining (offset for next node) */
    self.tvk: "TValue" = None


# copy a value into a key without messing up field 'next'
setnodekey = lambda L,key,obj: None
{ TKey *k_=(key); const TValue *io_=(obj); \
k_.nk.value_ = io_.value_
k_.nk.tt_ = io_.tt_
\
L; checkliveness(G(L),io_); }


@dataclass  # was a struct
class Node:
    self.i_val: "TValue" = None
    self.i_key: "TKey" = None


@dataclass  # was a struct
class Table:
    CommonHeader
    lu_byte flags; /* 1<<p means tagmethodis not present */
    self.lsizenode: "lu_byte" = None
    /* log2 of size of 'node' array */
    self.sizearray: "int" = None
    /* size of 'array' array */
    self.array: "TValue" = None
    /* array part */
    self.node: "Node" = None
    self.lastfree: "Node" = None
    /* any free position is before self position */
    struct Table *metatable
    self.gclist: "GCObject" = None



#
# 'module' operation for hashing (size is always a power of 2)
lmod = lambda s,size: None
(check_exp((size&(size-1))==0, (cast(int, (s) & ((size)-1)))))


twoto = lambda x: (1<<(x))
sizenode = lambda t: (twoto((t).lsizenode))


#
# (address of) a fixed nil value
luaO_nilobject = (luaO_nilobject_)


LUAI_DDEC const TValue luaO_nilobject_

# size of buffer for 'luaO_utf8esc' function
UTF8BUFFSZ = 8

def luaO_int2fb(x) -> "LUAI_FUNC int": ...
def luaO_fb2int(x) -> "LUAI_FUNC int": ...
def luaO_utf8esc(buff, x) -> "LUAI_FUNC int": ...
def luaO_ceillog2(x) -> "LUAI_FUNC int": ...
def luaO_arith(L, op, p1, p2, res) -> "LUAI_FUNC void": ...
def luaO_str2num(s, o) -> "LUAI_FUNC size_t": ...
def luaO_hexavalue(c) -> "LUAI_FUNC int": ...
def luaO_tostring(L, obj) -> "LUAI_FUNC void": ...
def luaO_pushvfstring(L, fmt, argp) -> "LUAI_FUNC const char": ...
def luaO_pushfstring(L, fmt, *args) -> "LUAI_FUNC const char": ...
def luaO_chunkid(out, source, len) -> "LUAI_FUNC void": ...


# #endif
