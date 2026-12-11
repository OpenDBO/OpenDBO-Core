# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lparser.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lparser.c` (1648 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lparser.c,v 2.147 2014/12/27 20:31:43 roberto Exp $
# Lua Parser
# See Copyright Notice in lua.h

lparser_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lcode import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from llex import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lopcodes import *  # noqa: F403 (it is fine)
from lparser import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)



# maximum number of local variables per function (must be smaller
# than 250, due to the bytecode format)
MAXVARS = 200


hasmultret = lambda k: ((k) == VCALL or (k) == VVARARG)


# because all strings are unified by the scanner, the parser
# can use pointer equality for string equality
eqstr = lambda a,b: ((a) == (b))


#
# nodes for block list (list of active blocks)
@dataclass  # was a struct
class BlockCnt:
    struct BlockCnt *previous
    /* chain */
    self.firstlabel: "int" = None
    /* index of first label in self block */
    self.firstgoto: "int" = None
    /* index of first pending goto in self block */
    self.nactvar: "lu_byte" = None
    /* # active locals outside the block */
    self.upval: "lu_byte" = None
    /* True if some variable in the block is an upvalue */
    self.isloop: "lu_byte" = None
    /* True if 'block' is a loop */



#
# prototypes for recursive non-terminal functions
def statement(ls) -> None: ...
def expr(ls, v) -> None: ...


# semantic error
def semerror(ls, msg) -> "l_noret":
    ls.t.token = 0
    /* remove "near <token>" from final message */
    luaX_syntaxerror(ls, msg)


def error_expected(ls, token) -> "l_noret":
    luaX_syntaxerror(ls, luaO_pushfstring(ls.L, "%s expected", luaX_token2str(ls, token)))


def errorlimit(fs, limit, what) -> "l_noret":
    L = fs.ls.L
    msg: "char" = None
    line = fs.f.linedefined
    where = line == 0
    ? "main function"
    super().__init__()  # was a C++ initializer list: luaO_pushfstring(L, "function at line %d", line)
    msg = luaO_pushfstring(L, "too many %s (limit is %d) in %s", what, limit, where)
    luaX_syntaxerror(fs.ls, msg)


def checklimit(fs, v, l, what) -> None:
    if v > l:
        errorlimit(fs, l, what)


def testnext(ls, c) -> "int":
    if ls.t.token == c:
        luaX_next(ls)
        return 1
    else:
        return 0


def check(ls, c) -> None:
    if ls.t.token != c:
        error_expected(ls, c)


def checknext(ls, c) -> None:
    check(ls, c)
    luaX_next(ls)


check_condition = lambda ls,c,msg: { if (not (c)) luaX_syntaxerror(ls, msg); }



def check_match(ls, what, who, where) -> None:
    if not testnext(ls, what):
        if where == ls.linenumber:
            error_expected(ls, what)
        else:
            luaX_syntaxerror(ls, luaO_pushfstring(ls.L, "%s expected (to close %s at line %d)", luaX_token2str(ls, what), luaX_token2str(ls, who), where))


def str_checkname(ls) -> "TString":
    ts: "TString" = None
    check(ls, TK_NAME)
    ts = ls.t.seminfo.ts
    luaX_next(ls)
    return ts


def init_exp(e, k, i) -> None:
    e.f = e.t = NO_JUMP
    e.k = k
    e.u.info = i


def codestring(ls, e, s) -> None:
    init_exp(e, VK, luaK_stringK(ls.fs, s))


def checkname(ls, e) -> None:
    codestring(ls, e, str_checkname(ls))


def registerlocalvar(ls, varname) -> "int":
    fs = ls.fs
    f = fs.f
    oldsize = f.sizelocvars
    luaM_growvector(ls.L, f.locvars, fs.nlocvars, f.sizelocvars, LocVar, SHRT_MAX, "local variables")
    while oldsize < f.sizelocvars:
        f.locvars[oldsize += 1].varname = None
    f.locvars[fs.nlocvars].varname = varname
    luaC_objbarrier(ls.L, f, varname)
    return fs.nlocvars += 1


def new_localvar(ls, name) -> None:
    fs = ls.fs
    dyd = ls.dyd
    reg = registerlocalvar(ls, name)
    checklimit(fs, dyd.actvar.n + 1 - fs.firstlocal, MAXVARS, "local variables")
    luaM_growvector(ls.L, dyd.actvar.arr, dyd.actvar.n + 1, dyd.actvar.size, Vardesc, MAX_INT, "local variables")
    dyd.actvar.arr[dyd.actvar.n += 1].idx = cast(short, reg)


def new_localvarliteral_(ls, name, sz) -> None:
    new_localvar(ls, luaX_newstring(ls, name, sz))

new_localvarliteral = lambda ls,v: None
new_localvarliteral_(ls, "" v, (len(v)/len(char))-1)


def getlocvar(fs, i) -> "LocVar":
    idx = fs.ls.dyd.actvar.arr[fs.firstlocal + i].idx
    lua_assert(idx < fs.nlocvars)
    return &fs.f.locvars[idx]


def adjustlocalvars(ls, nvars) -> None:
    fs = ls.fs
    fs.nactvar = cast_byte(fs.nactvar + nvars)
    while True:  # was: for(; nvars; nvars--)  TODO(snake): figure out what this loop does
        getlocvar(fs, fs.nactvar - nvars).startpc = fs.pc


def removevars(fs, tolevel) -> None:
    fs.ls.dyd.actvar.n -= fs.nactvar - tolevel
    while fs.nactvar > tolevel:
        getlocvar(fs, fs -= 1.nactvar).endpc = fs.pc


def searchupvalue(fs, name) -> "int":
    i: "int" = None
    up = fs.f.upvalues
    for i in range(0, fs.nups):
        if eqstr(up[i].name, name):
            return i
    return -1
    /* not found */


def newupvalue(fs, name, v) -> "int":
    f = fs.f
    oldsize = f.sizeupvalues
    checklimit(fs, fs.nups + 1, MAXUPVAL, "upvalues")
    luaM_growvector(fs.ls.L, f.upvalues, fs.nups, f.sizeupvalues, Upvaldesc, MAXUPVAL, "upvalues")
    while oldsize < f.sizeupvalues:
        f.upvalues[oldsize += 1].name = None
    f.upvalues[fs.nups].instack = v.k == VLOCAL
    f.upvalues[fs.nups].idx = cast_byte(v.u.info)
    f.upvalues[fs.nups].name = name
    luaC_objbarrier(fs.ls.L, f, name)
    return fs.nups += 1


def searchvar(fs, n) -> "int":
    i: "int" = None
    while True:  # was: for(i = cast_int(fs->nactvar) - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
        if eqstr(n, getlocvar(fs, i).varname):
            return i
    return -1
    /* not found */


#
# Mark block where variable at given level was defined
# (to emit close instructions later).
def markupval(fs, level) -> None:
    bl = fs.bl
    while bl.nactvar > level:
        bl = bl.previous
    bl.upval = 1


#
# Find variable with given name 'n'. If it is an upvalue, add this
# upvalue into all intermediate functions.
def singlevaraux(fs, n, var, base) -> "int":
    if fs == None:
        /* no more levels? */
    return VVOID
    /* default is global */
    else:
        v = searchvar(fs, n); /* look up locals at current level */
        if v >= 0:
            { /* found? */
        init_exp(var, VLOCAL, v); /* variable is local */
        if not base:
            markupval(fs, v); /* local will be used as an upval */
        return VLOCAL
    else:
        { /* not found as local at current level
        try upvalues */
    idx = searchupvalue(fs, n); /* try existing upvalues */
    if idx < 0:
        { /* not found? */
    if singlevaraux(fs.prev, n, var, 0) == VVOID:
        /* try upper levels */
    return VVOID
    /* not found
    is a global */
    # else was LOCAL or UPVAL
    idx = newupvalue(fs, n, var); /* will be a upvalue */
init_exp(var, VUPVAL, idx)
return VUPVAL


def singlevar(ls, var) -> None:
    varname = str_checkname(ls)
    fs = ls.fs
    if singlevaraux(fs, varname, var, 1) == VVOID:
        { /* global name? */
    key: "expdesc" = None
    singlevaraux(fs, ls.envn, var, 1); /* get environment variable */
    lua_assert(var.k == VLOCAL or var.k == VUPVAL)
    codestring(ls, key, varname); /* key is variable name */
    luaK_indexed(fs, var, key); /* env[varname] */


def adjust_assign(ls, nvars, nexps, e) -> None:
    fs = ls.fs
    extra = nvars - nexps
    if hasmultret(e.k):
        extra += 1
        /* includes call itself */
        if extra < 0:
            extra = 0
        luaK_setreturns(fs, e, extra); /* last exp. provides the difference */
        if extra > 1:
            luaK_reserveregs(fs, extra-1)
    else:
        if e.k != VVOID:
            luaK_exp2nextreg(fs, e)
            /* close last expression */
        if extra > 0:
            reg = fs.freereg
            luaK_reserveregs(fs, extra)
            luaK_nil(fs, reg, extra)


def enterlevel(ls) -> None:
    L = ls.L
    L += 1.nCcalls
    checklimit(ls.fs, L.nCcalls, LUAI_MAXCCALLS, "C levels")


leavelevel = lambda ls: ((ls).L.nCcalls -= 1)


def closegoto(ls, g, label) -> None:
    i: "int" = None
    fs = ls.fs
    gl = &ls.dyd.gt
    gt = &gl.arr[g]
    lua_assert(eqstr(gt.name, label.name))
    if gt.nactvar < label.nactvar:
        vname = getlocvar(fs, gt.nactvar).varname
        msg = luaO_pushfstring(ls.L, "<goto %s> at line %d jumps into the scope of local '%s'", getstr(gt.name), gt.line, getstr(vname))
        semerror(ls, msg)
    luaK_patchlist(fs, gt.pc, label.pc)
    # remove goto from pending list
    for i in range(g, gl.n - 1):
        gl.arr[i] = gl.arr[i + 1]
    gl.n -= 1


#
# try to close a goto with existing labels; this solves backward jumps
def findlabel(ls, g) -> "int":
    i: "int" = None
    bl = ls.fs.bl
    dyd = ls.dyd
    gt = &dyd.gt.arr[g]
    # check labels in current block for a match
    for i in range(bl.firstlabel, dyd.label.n):
        lb = &dyd.label.arr[i]
        if eqstr(lb.name, gt.name):
            { /* correct label? */
        if gt.nactvar > lb.nactvar and (bl.upval or dyd.label.n > bl.firstlabel):
            luaK_patchclose(ls.fs, gt.pc, lb.nactvar)
        closegoto(ls, g, lb); /* close it */
        return 1
return 0
/* label not found
cannot close goto */


def newlabelentry(ls, l, name, line, pc) -> "int":
    n = l.n
    luaM_growvector(ls.L, l.arr, n, l.size, Labeldesc, SHRT_MAX, "labels/gotos")
    l.arr[n].name = name
    l.arr[n].line = line
    l.arr[n].nactvar = ls.fs.nactvar
    l.arr[n].pc = pc
    l.n = n + 1
    return n


#
# check whether new label 'lb' matches any pending gotos in current
# block; solves forward jumps
def findgotos(ls, lb) -> None:
    gl = &ls.dyd.gt
    i = ls.fs.bl.firstgoto
    while i < gl.n:
        if eqstr(gl.arr[i].name, lb.name):
            closegoto(ls, i, lb)
        else:
            i += 1


#
# export pending gotos to outer level, to check them against
# outer labels; if the block being exited has upvalues, and
# the goto exits the scope of any variable (which can be the
# upvalue), close those variables being exited.
def movegotosout(fs, bl) -> None:
    i = bl.firstgoto
    gl = &fs.ls.dyd.gt
    # correct pending gotos to current block and try to close it
    # with visible labels
    while i < gl.n:
        gt = &gl.arr[i]
        if gt.nactvar > bl.nactvar:
            if bl.upval:
                luaK_patchclose(fs, gt.pc, bl.nactvar)
            gt.nactvar = bl.nactvar
        if not findlabel(fs.ls, i):
            i += 1
            /* move to next one */


def enterblock(fs, bl, isloop) -> None:
    bl.isloop = isloop
    bl.nactvar = fs.nactvar
    bl.firstlabel = fs.ls.dyd.label.n
    bl.firstgoto = fs.ls.dyd.gt.n
    bl.upval = 0
    bl.previous = fs.bl
    fs.bl = bl
    lua_assert(fs.freereg == fs.nactvar)


#
# create a label named 'break' to resolve break statements
def breaklabel(ls) -> None:
    n = luaS_new(ls.L, "break")
    l = newlabelentry(ls, ls.dyd.label, n, 0, ls.fs.pc)
    findgotos(ls, ls.dyd.label.arr[l])

#
# generates an error for an undefined 'goto'; choose appropriate
# message when label name is a reserved word (which can only be 'break')
def undefgoto(ls, gt) -> "l_noret":
    msg = isreserved(gt.name)
    ? "<%s> at line %d not inside a loop"
    super().__init__()  # was a C++ initializer list: "no visible label '%s' for <goto> at line %d"
    msg = luaO_pushfstring(ls.L, msg, getstr(gt.name), gt.line)
    semerror(ls, msg)


def leaveblock(fs) -> None:
    bl = fs.bl
    ls = fs.ls
    if bl.previous and bl.upval:
        # create a 'jump to here' to close upvalues
        j = luaK_jump(fs)
        luaK_patchclose(fs, j, bl.nactvar)
        luaK_patchtohere(fs, j)
    if bl.isloop:
        breaklabel(ls); /* close pending breaks */
    fs.bl = bl.previous
    removevars(fs, bl.nactvar)
    lua_assert(bl.nactvar == fs.nactvar)
    fs.freereg = fs.nactvar
    /* free registers */
    ls.dyd.label.n = bl.firstlabel
    /* remove local labels */
    if bl.previous:
        /* inner block? */
    movegotosout(fs, bl); /* update pending gotos to outer block */
    elif bl.firstgoto < ls.dyd.gt.n:
        /* pending gotos in outer block? */
    undefgoto(ls, ls.dyd.gt.arr[bl.firstgoto]); /* error */


#
# adds a new prototype into list of prototypes
def addprototype(ls) -> "Proto":
    clp: "Proto" = None
    L = ls.L
    fs = ls.fs
    f = fs.f
    /* prototype of current function */
    if fs.np >= f.sizep:
        oldsize = f.sizep
        luaM_growvector(L, f.p, fs.np, f.sizep, Proto *, MAXARG_Bx, "functions")
        while oldsize < f.sizep:
            f.p[oldsize += 1] = None
    f.p[fs.np += 1] = clp = luaF_newproto(L)
    luaC_objbarrier(L, f, clp)
    return clp


#
# codes instruction to create new closure in parent function.
# The OP_CLOSURE instruction must use the last available register,
# so that, if it invokes the GC, the GC knows which registers
# are in use at that time.
def codeclosure(ls, v) -> None:
    fs = ls.fs.prev
    init_exp(v, VRELOCABLE, luaK_codeABx(fs, OP_CLOSURE, 0, fs.np - 1))
    luaK_exp2nextreg(fs, v); /* fix it at the last register */


def open_func(ls, fs, bl) -> None:
    f: "Proto" = None
    fs.prev = ls.fs
    /* linked list of funcstates */
    fs.ls = ls
    ls.fs = fs
    fs.pc = 0
    fs.lasttarget = 0
    fs.jpc = NO_JUMP
    fs.freereg = 0
    fs.nk = 0
    fs.np = 0
    fs.nups = 0
    fs.nlocvars = 0
    fs.nactvar = 0
    fs.firstlocal = ls.dyd.actvar.n
    fs.bl = None
    f = fs.f
    f.source = ls.source
    f.maxstacksize = 2
    /* registers 0/1 are always valid */
    enterblock(fs, bl, 0)


def close_func(ls) -> None:
    L = ls.L
    fs = ls.fs
    f = fs.f
    luaK_ret(fs, 0, 0); /* final return */
    leaveblock(fs)
    luaM_reallocvector(L, f.code, f.sizecode, fs.pc, Instruction)
    f.sizecode = fs.pc
    luaM_reallocvector(L, f.lineinfo, f.sizelineinfo, fs.pc, int)
    f.sizelineinfo = fs.pc
    luaM_reallocvector(L, f.k, f.sizek, fs.nk, TValue)
    f.sizek = fs.nk
    luaM_reallocvector(L, f.p, f.sizep, fs.np, Proto *)
    f.sizep = fs.np
    luaM_reallocvector(L, f.locvars, f.sizelocvars, fs.nlocvars, LocVar)
    f.sizelocvars = fs.nlocvars
    luaM_reallocvector(L, f.upvalues, f.sizeupvalues, fs.nups, Upvaldesc)
    f.sizeupvalues = fs.nups
    lua_assert(fs.bl == None)
    ls.fs = fs.prev
    luaC_checkGC(L)



# ============================================================
# GRAMMAR RULES
# ============================================================


#
# check whether current token is in the follow set of a block.
# 'until' closes syntactical blocks, but do not close scope,
# so it is handled in separate.
def block_follow(ls, withuntil) -> "int":
    match ls.t.token:
        case TK_ELSE:
            case TK_ELSEIF:
                pass  # TODO(snake): port the rest of this
        case TK_END:
            case TK_EOS:
                pass  # TODO(snake): port the rest of this
        return 1
        case TK_UNTIL:
            return withuntil
        case _:
            return 0


def statlist(ls) -> None:
    # statlist -> { stat [';'] }
    while not block_follow(ls, 1):
        if ls.t.token == TK_RETURN:
            statement(ls)
            return
            /* 'return' must be last statement */
        statement(ls)


def fieldsel(ls, v) -> None:
    # fieldsel -> ['.' | ':'] NAME
    fs = ls.fs
    key: "expdesc" = None
    luaK_exp2anyregup(fs, v)
    luaX_next(ls); /* skip the dot or colon */
    checkname(ls, key)
    luaK_indexed(fs, v, key)


def yindex(ls, v) -> None:
    # index -> '[' expr ']'
    luaX_next(ls); /* skip the '[' */
    expr(ls, v)
    luaK_exp2val(ls.fs, v)
    checknext(ls, ']')


#
# {======================================================================
# Rules for Constructors
# =======================================================================


@dataclass  # was a struct
class ConsControl:
    self.v: "expdesc" = None
    /* last list item read */
    self.t: "expdesc" = None
    /* table descriptor */
    self.nh: "int" = None
    /* total number of 'record' elements */
    self.na: "int" = None
    /* total number of array elements */
    self.tostore: "int" = None
    /* number of array elements pending to be stored */


def recfield(ls, cc) -> None:
    # recfield -> (NAME | '['exp1']') = exp1
    fs = ls.fs
    reg = ls.fs.freereg
    expdesc key, val
    rkkey: "int" = None
    if ls.t.token == TK_NAME:
        checklimit(fs, cc.nh, MAX_INT, "items in a constructor")
        checkname(ls, key)
    else:
        /* ls.t.token == '[' */
    yindex(ls, key)
    cc.nh += 1
    checknext(ls, '=')
    rkkey = luaK_exp2RK(fs, key)
    expr(ls, val)
    luaK_codeABC(fs, OP_SETTABLE, cc.t.u.info, rkkey, luaK_exp2RK(fs, val))
    fs.freereg = reg; /* free registers */


def closelistfield(fs, cc) -> None:
    if cc.v.k == VVOID:
        return
        /* there is no list item */
    luaK_exp2nextreg(fs, cc.v)
    cc.v.k = VVOID
    if cc.tostore == LFIELDS_PER_FLUSH:
        luaK_setlist(fs, cc.t.u.info, cc.na, cc.tostore); /* flush */
        cc.tostore = 0
        /* no more items pending */


def lastlistfield(fs, cc) -> None:
    if cc.tostore == 0:
        return
    if hasmultret(cc.v.k):
        luaK_setmultret(fs, cc.v)
        luaK_setlist(fs, cc.t.u.info, cc.na, LUA_MULTRET)
        cc.na -= 1; /* do not count last expression (unknown number of elements) */
    else:
        if cc.v.k != VVOID:
            luaK_exp2nextreg(fs, cc.v)
        luaK_setlist(fs, cc.t.u.info, cc.na, cc.tostore)


def listfield(ls, cc) -> None:
    # listfield -> exp
    expr(ls, cc.v)
    checklimit(ls.fs, cc.na, MAX_INT, "items in a constructor")
    cc.na += 1
    cc.tostore += 1


def field(ls, cc) -> None:
    # field -> listfield | recfield
    match ls.t.token:
        case TK_NAME:
            { /* may be 'listfield' or 'recfield' */
        if luaX_lookahead(ls) != '=':
            /* expression? */
        listfield(ls, cc)
        else:
            recfield(ls, cc)
        break
    case '[':
        recfield(ls, cc)
        break
    case _:
        listfield(ls, cc)
        break


def constructor(ls, t) -> None:
    # constructor -> '{' [ field { sep field } [sep] ] '}'
    # sep -> ',' | ';'
    fs = ls.fs
    line = ls.linenumber
    pc = luaK_codeABC(fs, OP_NEWTABLE, 0, 0, 0)
    struct ConsControl cc
    cc.na = cc.nh = cc.tostore = 0
    cc.t = t
    init_exp(t, VRELOCABLE, pc)
    init_exp(cc.v, VVOID, 0); /* no value (yet) */
    luaK_exp2nextreg(ls.fs, t); /* fix it at stack top */
    checknext(ls, '{')
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        lua_assert(cc.v.k == VVOID or cc.tostore > 0)
        if ls.t.token == '}':
            break
        closelistfield(fs, cc)
        field(ls, cc)
    if not (testnext(ls, ',') or testnext(ls, ';')): break  # end of do-while
    check_match(ls, '}', '
    lastlistfield(fs, cc)
    SETARG_B(fs.f.code[pc], luaO_int2fb(cc.na)); /* set initial array size */
    SETARG_C(fs.f.code[pc], luaO_int2fb(cc.nh)); /* set initial table size */

# }======================================================================



def parlist(ls) -> None:
    # parlist -> [ param { ',' param } ]
    fs = ls.fs
    f = fs.f
    nparams = 0
    f.is_vararg = 0
    if ls.t.token != ':
        ') {  /* is 'parlist' not empty? */
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        match ls.t.token:
            case TK_NAME:
                { /* param . NAME */
            new_localvar(ls, str_checkname(ls))
            nparams += 1
            break
        case TK_DOTS:
            { /* param . '...' */
        luaX_next(ls)
        f.is_vararg = 1
        break
    case _:
        luaX_syntaxerror(ls, "<name> or '...' expected")
if not (not f.is_vararg and testnext(ls, ',')): break  # end of do-while
adjustlocalvars(ls, nparams)
f.numparams = cast_byte(fs.nactvar)
luaK_reserveregs(fs, fs.nactvar); /* reserve register for parameters */


def body(ls, e, ismethod, line) -> None:
    # body ->  '(' parlist ')' block END
    new_fs: "FuncState" = None
    bl: "BlockCnt" = None
    new_fs.f = addprototype(ls)
    new_fs.f.linedefined = line
    open_func(ls, new_fs, bl)
    checknext(ls, '('); if (ismethod)
    statlist(ls)
    new_fs.f.lastlinedefined = ls.linenumber
    check_match(ls, TK_END, TK_FUNCTION, line)
    codeclosure(ls, e)
    close_func(ls)


def explist(ls, v) -> "int":
    # explist -> expr { ',' expr }
    n = 1
    /* at least one expression */
    expr(ls, v)
    while testnext(ls, ','):
        luaK_exp2nextreg(ls.fs, v)
        expr(ls, v)
        n += 1
    return n


def funcargs(ls, f, line) -> None:
    fs = ls.fs
    args: "expdesc" = None
    int base, nparams
    match ls.t.token:
        case '(':
            { /* funcargs . '(' [ explist ] ')' */ luaX_next(ls)
            if (ls.t.token == ')') /* arg list is empty? */
        args.k = VVOID
        else:
            explist(ls, args)
            luaK_setmultret(fs, args)
        check_match(ls, ')', '(', line)
        break
    case '{':
        { /* funcargs . constructor */
    constructor(ls, args)
    break
case TK_STRING:
    { /* funcargs . STRING */
codestring(ls, args, ls.t.seminfo.ts)
luaX_next(ls); /* must use 'seminfo' before 'next' */
break
case _:
    luaX_syntaxerror(ls, "function arguments expected")
lua_assert(f.k == VNONRELOC)
base = f.u.info
/* base register for call */
if hasmultret(args.k):
    nparams = LUA_MULTRET
    /* open call */
else:
    if args.k != VVOID:
        luaK_exp2nextreg(fs, args); /* close last argument */
    nparams = fs.freereg - (base+1)
init_exp(f, VCALL, luaK_codeABC(fs, OP_CALL, base, nparams+1, 2))
luaK_fixline(fs, line)
fs.freereg = (base+1); /* call remove function and arguments and leaves
(unless changed) one result */




#
# {======================================================================
# Expression parsing
# =======================================================================


def primaryexp(ls, v) -> None:
    # primaryexp -> NAME | '(' expr ')'
    match ls.t.token:
        case '(':
            { int line = ls.linenumber
            luaX_next(ls)
            expr(ls, v)
            check_match(ls, ')', '(', line)
            luaK_dischargevars(ls.fs, v)
            return
            } case TK_NAME: { singlevar(ls, v)
            return
            } default: { luaX_syntaxerror(ls, "unexpected symbol")
            } } } static void suffixedexp (LexState *ls, expdesc *v) { /* suffixedexp . primaryexp { '.' NAME | '[' exp ']' | ':' NAME funcargs | funcargs } */ FuncState *fs = ls.fs
            line = ls.linenumber
            primaryexp(ls, v)
            for (
            ) { switch (ls.t.token) { case '.': { /* fieldsel */ fieldsel(ls, v)
            break
            } case '[': { /* '[' exp1 ']' */ expdesc key
            luaK_exp2anyregup(fs, v)
            yindex(ls, key)
            luaK_indexed(fs, v, key)
            break
            } case ':': { /* ':' NAME funcargs */ expdesc key
            luaX_next(ls)
            checkname(ls, key)
            luaK_self(fs, v, key)
            funcargs(ls, v, line)
            break
            } case '(': case TK_STRING: case '{': { /* funcargs */ luaK_exp2nextreg(fs, v)
            funcargs(ls, v, line)
            break
            } default: return
            } } } static void simpleexp (LexState *ls, expdesc *v) { /* simpleexp . FLT | INT | STRING | NIL | True | False | ... | constructor | FUNCTION body | suffixedexp */ switch (ls.t.token) { case TK_FLT: { init_exp(v, VKFLT, 0)
            v.u.nval = ls.t.seminfo.r
            break
            } case TK_INT: { init_exp(v, VKINT, 0)
            v.u.ival = ls.t.seminfo.i
            break
            } case TK_STRING: { codestring(ls, v, ls.t.seminfo.ts)
            break
            } case TK_NIL: { init_exp(v, VNIL, 0)
            break
            } case TK_TRUE: { init_exp(v, VTRUE, 0)
            break
            } case TK_FALSE: { init_exp(v, VFALSE, 0)
            break
            } case TK_DOTS: { /* vararg */ FuncState *fs = ls.fs
            check_condition(ls, fs.f.is_vararg, "cannot use '...' outside a vararg function")
            init_exp(v, VVARARG, luaK_codeABC(fs, OP_VARARG, 0, 1, 0))
            break
            } case '{': { /* constructor */ constructor(ls, v)
            return
            } case TK_FUNCTION: { luaX_next(ls)
            body(ls, v, 0, ls.linenumber)
            return
            } default: { suffixedexp(ls, v)
            return
            } } luaX_next(ls)
            } static UnOpr getunopr (int op) { switch (op) { case TK_NOT: return OPR_NOT
            case '-': return OPR_MINUS
            case '~': return OPR_BNOT
            case '#': return OPR_LEN
            default: return OPR_NOUNOPR
            } } static BinOpr getbinopr (int op) { switch (op) { case '+': return OPR_ADD
            case '-': return OPR_SUB
            case '*': return OPR_MUL
            case '%': return OPR_MOD
            case '^': return OPR_POW
            case '/': return OPR_DIV
            case TK_IDIV: return OPR_IDIV
            case '&': return OPR_BAND
            case '|': return OPR_BOR
            case '~': return OPR_BXOR
            case TK_SHL: return OPR_SHL
            case TK_SHR: return OPR_SHR
            case TK_CONCAT: return OPR_CONCAT
            case TK_NE: return OPR_NE
            case TK_EQ: return OPR_EQ
            case '<': return OPR_LT
            case TK_LE: return OPR_LE
            case '>': return OPR_GT
            case TK_GE: return OPR_GE
            case TK_AND: return OPR_AND
            case TK_OR: return OPR_OR
            default: return OPR_NOBINOPR
            } } static const struct { lu_byte left
            /* left priority for each binary operator */ lu_byte right
            /* right priority */ } priority[] = { /* ORDER OPR */ {10, 10}, {10, 10}, /* '+' '-' */ {11, 11}, {11, 11}, /* '*' '%' */ {14, 13}, /* '^' (right associative) */ {11, 11}, {11, 11}, /* '/' '//' */ {6, 6}, {4, 4}, {5, 5}, /* '&' '|' '~' */ {7, 7}, {7, 7}, /* '<<' '>>' */ {9, 8}, /* '..' (right associative) */ {3, 3}, {3, 3}, {3, 3}, /* ==, <, <= */ {3, 3}, {3, 3}, {3, 3}, /* ~=, >, >= */ {2, 2}, {1, 1} /* and, or */ }
            #define UNARY_PRIORITY 12 /* priority for unary operators */ /* ** subexpr . (simpleexp | unop subexpr) { binop subexpr } ** where 'binop' is any binary operator with a priority higher than 'limit' */ static BinOpr subexpr (LexState *ls, expdesc *v, int limit) { BinOpr op
            uop: "UnOpr" = None
            enterlevel(ls)
            uop = getunopr(ls.t.token)
            if (uop != OPR_NOUNOPR) { int line = ls.linenumber
            luaX_next(ls)
            subexpr(ls, v, UNARY_PRIORITY)
            luaK_prefix(ls.fs, uop, v, line)
            } else simpleexp(ls, v)
            /* expand while operators have priorities higher than 'limit' */ op = getbinopr(ls.t.token)
            while (op != OPR_NOBINOPR and priority[op].left > limit)
            v2: "expdesc" = None
            nextop: "BinOpr" = None
            line = ls.linenumber
            luaX_next(ls)
            luaK_infix(ls.fs, op, v)
            # read sub-expression with higher priority
            nextop = subexpr(ls, v2, priority[op].right)
            luaK_posfix(ls.fs, op, v, v2, line)
            op = nextop
        leavelevel(ls)
        return op
        /* return first untreated operator */


    def expr(ls, v) -> None:
        subexpr(ls, v, 0)

    # }====================================================================



    #
    # {======================================================================
    # Rules for Statements
    # =======================================================================


    def block(ls) -> None:
        # block -> statlist
        fs = ls.fs
        bl: "BlockCnt" = None
        enterblock(fs, bl, 0)
        statlist(ls)
        leaveblock(fs)


    #
    # structure to chain all variables in the left-hand side of an
    # assignment
    @dataclass  # was a struct
    class LHS_assign:
        struct LHS_assign *prev
        expdesc v; /* variable (global, local, upvalue, or indexed) */


    #
    # check whether, in an assignment to an upvalue/local variable, the
    # upvalue/local variable is begin used in a previous assignment to a
    # table. If so, save original upvalue/local value in a safe place and
    # use this safe copy in the previous assignment.
    def check_conflict(ls, lh, v) -> None:
        fs = ls.fs
        extra = fs.freereg
        /* eventual position to save local variable */
        conflict = 0
        while True:  # was: for(; lh; lh = lh->prev)  TODO(snake): figure out what this loop does
            { /* check all previous assignments */
        if lh.v.k == VINDEXED:
            { /* assigning to a table? */
        # table is the upvalue/local being assigned now?
        if lh.v.u.ind.vt == v.k and lh.v.u.ind.t == v.u.info:
            conflict = 1
            lh.v.u.ind.vt = VLOCAL
            lh.v.u.ind.t = extra; /* previous assignment will use safe copy */
        # index is the local being assigned? (index cannot be upvalue)
        if v.k == VLOCAL and lh.v.u.ind.idx == v.u.info:
            conflict = 1
            lh.v.u.ind.idx = extra; /* previous assignment will use safe copy */
if conflict:
    # copy upvalue/local value to a temporary (in position 'extra')
    op = v.k == VLOCAL ? OP_MOVE : OP_GETUPVAL
    luaK_codeABC(fs, op, extra, v.u.info, 0)
    luaK_reserveregs(fs, 1)


def assignment(ls, lh, nvars) -> None:
    e: "expdesc" = None
    check_condition(ls, vkisvar(lh.v.k), "syntax error")
    if testnext(ls, ','):
        { /* assignment . ',' suffixedexp assignment */
    struct LHS_assign nv
    nv.prev = lh
    suffixedexp(ls, nv.v)
    if nv.v.k != VINDEXED:
        check_conflict(ls, lh, nv.v)
    checklimit(ls.fs, nvars + ls.L.nCcalls, LUAI_MAXCCALLS, "C levels")
    assignment(ls, nv, nvars+1)
else:
    { /* assignment . '=' explist */
nexps: "int" = None
checknext(ls, '=')
nexps = explist(ls, e)
if nexps != nvars:
    adjust_assign(ls, nvars, nexps, e)
    if nexps > nvars:
        ls.fs.freereg = ls.fs.freereg - (nexps - nvars); /* remove extra values */
else:
    luaK_setoneret(ls.fs, e); /* close last expression */
    luaK_storevar(ls.fs, lh.v, e)
    return
    /* avoid default */
init_exp(e, VNONRELOC, ls.fs.freereg-1); /* default assignment */
luaK_storevar(ls.fs, lh.v, e)


def cond(ls) -> "int":
    # cond -> exp
    v: "expdesc" = None
    expr(ls, v); /* read condition */
    if v.k == VNIL:
        v.k = VFALSE
        /* 'falses' are all equal here */
    luaK_goiftrue(ls.fs, v)
    return v.f


def gotostat(ls, pc) -> None:
    line = ls.linenumber
    label: "TString" = None
    g: "int" = None
    if testnext(ls, TK_GOTO):
        label = str_checkname(ls)
    else:
        luaX_next(ls); /* skip break */
        label = luaS_new(ls.L, "break")
    g = newlabelentry(ls, ls.dyd.gt, label, line, pc)
    findlabel(ls, g); /* close it if label already defined */


# check for repeated labels on the same block
def checkrepeated(fs, ll, label) -> None:
    i: "int" = None
    for i in range(fs.bl.firstlabel, ll.n):
        if eqstr(label, ll.arr[i].name):
            msg = luaO_pushfstring(fs.ls.L, "label '%s' already defined on line %d", getstr(label), ll.arr[i].line)
            semerror(fs.ls, msg)


# skip no-op statements
def skipnoopstat(ls) -> None:
    while ls.t.token == ';' or ls.t.token == TK_DBCOLON:
        statement(ls)


def labelstat(ls, label, line) -> None:
    # label -> '::' NAME '::'
    fs = ls.fs
    ll = &ls.dyd.label
    l: "int" = None
    /* index of label being created */
    checkrepeated(fs, ll, label); /* check for repeated labels */
    checknext(ls, TK_DBCOLON); /* skip double colon */
    # create new entry for this label
    l = newlabelentry(ls, ll, label, line, fs.pc)
    skipnoopstat(ls); /* skip other no-op statements */
    if block_follow(ls, 0):
        { /* label is last no-op statement in the block? */
    # assume that locals are already out of scope
    ll.arr[l].nactvar = fs.bl.nactvar
findgotos(ls, ll.arr[l])


def whilestat(ls, line) -> None:
    # whilestat -> WHILE cond DO block END
    fs = ls.fs
    whileinit: "int" = None
    condexit: "int" = None
    bl: "BlockCnt" = None
    luaX_next(ls); /* skip WHILE */
    whileinit = luaK_getlabel(fs)
    condexit = cond(ls)
    enterblock(fs, bl, 1)
    checknext(ls, TK_DO)
    block(ls)
    luaK_jumpto(fs, whileinit)
    check_match(ls, TK_END, TK_WHILE, line)
    leaveblock(fs)
    luaK_patchtohere(fs, condexit); /* False conditions finish the loop */


def repeatstat(ls, line) -> None:
    # repeatstat -> REPEAT block UNTIL cond
    condexit: "int" = None
    fs = ls.fs
    repeat_init = luaK_getlabel(fs)
    BlockCnt bl1, bl2
    enterblock(fs, bl1, 1); /* loop block */
    enterblock(fs, bl2, 0); /* scope block */
    luaX_next(ls); /* skip REPEAT */
    statlist(ls)
    check_match(ls, TK_UNTIL, TK_REPEAT, line)
    condexit = cond(ls); /* read condition (inside scope block) */
    if bl2.upval:
        /* upvalues? */
    luaK_patchclose(fs, condexit, bl2.nactvar)
    leaveblock(fs); /* finish scope */
    luaK_patchlist(fs, condexit, repeat_init); /* close the loop */
    leaveblock(fs); /* finish loop */


def exp1(ls) -> "int":
    e: "expdesc" = None
    reg: "int" = None
    expr(ls, e)
    luaK_exp2nextreg(ls.fs, e)
    lua_assert(e.k == VNONRELOC)
    reg = e.u.info
    return reg


def forbody(ls, base, line, nvars, isnum) -> None:
    # forbody -> DO block
    bl: "BlockCnt" = None
    fs = ls.fs
    int prep, endfor
    adjustlocalvars(ls, 3); /* control variables */
    checknext(ls, TK_DO)
    prep = isnum ? luaK_codeAsBx(fs, OP_FORPREP, base, NO_JUMP) : luaK_jump(fs)
    enterblock(fs, bl, 0); /* scope for declared variables */
    adjustlocalvars(ls, nvars)
    luaK_reserveregs(fs, nvars)
    block(ls)
    leaveblock(fs); /* end of scope for declared variables */
    luaK_patchtohere(fs, prep)
    if isnum:
        /* numeric for? */
    endfor = luaK_codeAsBx(fs, OP_FORLOOP, base, NO_JUMP)
    else:
        { /* generic for */
    luaK_codeABC(fs, OP_TFORCALL, base, 0, nvars)
    luaK_fixline(fs, line)
    endfor = luaK_codeAsBx(fs, OP_TFORLOOP, base + 2, NO_JUMP)
luaK_patchlist(fs, endfor, prep + 1)
luaK_fixline(fs, line)


def fornum(ls, varname, line) -> None:
    # fornum -> NAME = exp1,exp1[,exp1] forbody
    fs = ls.fs
    base = fs.freereg
    new_localvarliteral(ls, "(for index)")
    new_localvarliteral(ls, "(for limit)")
    new_localvarliteral(ls, "(for step)")
    new_localvar(ls, varname)
    checknext(ls, '=')
    exp1(ls); /* initial value */
    checknext(ls, ',')
    exp1(ls); /* limit */
    if testnext(ls, ','):
        exp1(ls); /* optional step */
    else:
        { /* default step = 1 */
    luaK_codek(fs, fs.freereg, luaK_intK(fs, 1))
    luaK_reserveregs(fs, 1)
forbody(ls, base, line, 1, 1)


def forlist(ls, indexname) -> None:
    # forlist -> NAME {,NAME} IN explist forbody
    fs = ls.fs
    e: "expdesc" = None
    nvars = 4
    /* gen, state, control, plus at least one declared var */
    line: "int" = None
    base = fs.freereg
    # create control variables
    new_localvarliteral(ls, "(for generator)")
    new_localvarliteral(ls, "(for state)")
    new_localvarliteral(ls, "(for control)")
    # create declared variables
    new_localvar(ls, indexname)
    while testnext(ls, ','):
        new_localvar(ls, str_checkname(ls))
        nvars += 1
    checknext(ls, TK_IN)
    line = ls.linenumber
    adjust_assign(ls, 3, explist(ls, e), e)
    luaK_checkstack(fs, 3); /* extra space to call generator */
    forbody(ls, base, line, nvars - 3, 0)


def forstat(ls, line) -> None:
    # forstat -> FOR (fornum | forlist) END
    fs = ls.fs
    varname: "TString" = None
    bl: "BlockCnt" = None
    enterblock(fs, bl, 1); /* scope for loop and control variables */
    luaX_next(ls); /* skip 'for' */
    varname = str_checkname(ls); /* first variable name */
    match ls.t.token:
        case '=':
            fornum(ls, varname, line)
            break
        case ',':
            case TK_IN: forlist(ls, varname)
            break
        case _:
            luaX_syntaxerror(ls, "'=' or 'in' expected")
    check_match(ls, TK_END, TK_FOR, line)
    leaveblock(fs); /* loop scope ('break' jumps to self point) */


def test_then_block(ls, escapelist) -> None:
    # test_then_block -> [IF | ELSEIF] cond THEN block
    bl: "BlockCnt" = None
    fs = ls.fs
    v: "expdesc" = None
    int jf; /* instruction to skip 'then' code (if condition is False) */
    luaX_next(ls); /* skip IF or ELSEIF */
    expr(ls, v); /* read condition */
    checknext(ls, TK_THEN)
    if ls.t.token == TK_GOTO or ls.t.token == TK_BREAK:
        luaK_goiffalse(ls.fs, v); /* will jump to label if condition is True */
        enterblock(fs, bl, 0); /* must enter block before 'goto' */
        gotostat(ls, v.t); /* handle goto/break */
        skipnoopstat(ls); /* skip other no-op statements */
        if block_follow(ls, 0):
            { /* 'goto' is the entire block? */
        leaveblock(fs)
        return
        /* and that is it */
    else:
        /* must skip over 'then' part if condition is False */
    jf = luaK_jump(fs)
else:
    { /* regular case (not goto/break) */
luaK_goiftrue(ls.fs, v); /* skip over block if condition is False */
enterblock(fs, bl, 0)
jf = v.f
statlist(ls); /* 'then' part */
leaveblock(fs)
if ls.t.token == TK_ELSE or ls.t.token == TK_ELSEIF:
    /* followed by 'else'/'elseif'? */
luaK_concat(fs, escapelist, luaK_jump(fs)); /* must jump over it */
luaK_patchtohere(fs, jf)


def ifstat(ls, line) -> None:
    # ifstat -> IF cond THEN block {ELSEIF cond THEN block} [ELSE block] END
    fs = ls.fs
    escapelist = NO_JUMP
    /* exit list for finished parts */
    test_then_block(ls, escapelist); /* IF cond THEN block */
    while ls.t.token == TK_ELSEIF:
        test_then_block(ls, escapelist); /* ELSEIF cond THEN block */
    if testnext(ls, TK_ELSE):
        block(ls); /* 'else' part */
    check_match(ls, TK_END, TK_IF, line)
    luaK_patchtohere(fs, escapelist); /* patch escape list to 'if' end */


def localfunc(ls) -> None:
    b: "expdesc" = None
    fs = ls.fs
    new_localvar(ls, str_checkname(ls)); /* local variable */
    adjustlocalvars(ls, 1); /* enter its scope */
    body(ls, b, 0, ls.linenumber); /* function created in next register */
    # debug information will only see the variable after this point!
    getlocvar(fs, b.u.info).startpc = fs.pc


def localstat(ls) -> None:
    # stat -> LOCAL NAME {',' NAME} ['=' explist]
    nvars = 0
    nexps: "int" = None
    e: "expdesc" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        new_localvar(ls, str_checkname(ls))
        nvars += 1
    if not (testnext(ls, ',')): break  # end of do-while
    if testnext(ls, '='):
        nexps = explist(ls, e)
    else:
        e.k = VVOID
        nexps = 0
    adjust_assign(ls, nvars, nexps, e)
    adjustlocalvars(ls, nvars)


def funcname(ls, v) -> "int":
    # funcname -> NAME {fieldsel} [':' NAME]
    ismethod = 0
    singlevar(ls, v)
    while ls.t.token == '.':
        fieldsel(ls, v)
    if ls.t.token == ':':
        ismethod = 1
        fieldsel(ls, v)
    return ismethod


def funcstat(ls, line) -> None:
    # funcstat -> FUNCTION funcname body
    ismethod: "int" = None
    expdesc v, b
    luaX_next(ls); /* skip FUNCTION */
    ismethod = funcname(ls, v)
    body(ls, b, ismethod, line)
    luaK_storevar(ls.fs, v, b)
    luaK_fixline(ls.fs, line); /* definition "happens" in the first line */


def exprstat(ls) -> None:
    # stat -> func | assignment
    fs = ls.fs
    struct LHS_assign v
    suffixedexp(ls, v.v)
    if ls.t.token == '=' or ls.t.token == ',':
        { /* stat . assignment ? */
    v.prev = None
    assignment(ls, v, 1)
else:
    { /* stat . func */
check_condition(ls, v.v.k == VCALL, "syntax error")
SETARG_C(getcode(fs, v.v), 1); /* call statement uses no results */


def retstat(ls) -> None:
    # stat -> RETURN [explist] [';']
    fs = ls.fs
    e: "expdesc" = None
    int first, nret
    /* registers with returned values */
    if block_follow(ls, 1) or ls.t.token == ';':
        first = nret = 0
        /* return no values */
    else:
        nret = explist(ls, e); /* optional return values */
        if hasmultret(e.k):
            luaK_setmultret(fs, e)
            if e.k == VCALL and nret == 1:
                { /* tail call? */
            SET_OPCODE(getcode(fs,e), OP_TAILCALL)
            lua_assert(GETARG_A(getcode(fs,e)) == fs.nactvar)
        first = fs.nactvar
        nret = LUA_MULTRET
        /* return all values */
    else:
        if nret == 1:
            /* only one single value? */
        first = luaK_exp2anyreg(fs, e)
        else:
            luaK_exp2nextreg(fs, e); /* values must go to the stack */
            first = fs.nactvar
            /* return all active values */
            lua_assert(nret == fs.freereg - first)
luaK_ret(fs, first, nret)
testnext(ls, ';'); /* skip optional semicolon */


def statement(ls) -> None:
    line = ls.linenumber
    /* may be needed for error messages */
    enterlevel(ls)
    match ls.t.token:
        case ';':
            { /* stat . '
            ' (empty statement) */
        luaX_next(ls); /* skip ';' */
        break
    case TK_IF:
        { /* stat . ifstat */
    ifstat(ls, line)
    break
case TK_WHILE:
    { /* stat . whilestat */
whilestat(ls, line)
break
case TK_DO:
    { /* stat . DO block END */
luaX_next(ls); /* skip DO */
block(ls)
check_match(ls, TK_END, TK_DO, line)
break
case TK_FOR:
    { /* stat . forstat */
forstat(ls, line)
break
case TK_REPEAT:
    { /* stat . repeatstat */
repeatstat(ls, line)
break
case TK_FUNCTION:
    { /* stat . funcstat */
funcstat(ls, line)
break
case TK_LOCAL:
    { /* stat . localstat */
luaX_next(ls); /* skip LOCAL */
if testnext(ls, TK_FUNCTION):
    /* local function? */
localfunc(ls)
else:
    localstat(ls)
break
case TK_DBCOLON:
    { /* stat . label */
luaX_next(ls); /* skip double colon */
labelstat(ls, str_checkname(ls), line)
break
case TK_RETURN:
    { /* stat . retstat */
luaX_next(ls); /* skip RETURN */
retstat(ls)
break
case TK_BREAK:
    /* stat . breakstat */
case TK_GOTO:
    { /* stat . 'goto' NAME */
gotostat(ls, luaK_jump(ls.fs))
break
case _:
    { /* stat . func | assignment */
exprstat(ls)
break
lua_assert(ls.fs.f.maxstacksize >= ls.fs.freereg and ls.fs.freereg >= ls.fs.nactvar)
ls.fs.freereg = ls.fs.nactvar
/* free registers */
leavelevel(ls)

# }======================================================================


#
# compiles the main function, which is a regular vararg function with an
# upvalue named LUA_ENV
def mainfunc(ls, fs) -> None:
    bl: "BlockCnt" = None
    v: "expdesc" = None
    open_func(ls, fs, bl)
    fs.f.is_vararg = 1
    /* main function is always vararg */
    init_exp(v, VLOCAL, 0); /* create and... */
    newupvalue(fs, ls.envn, v); /* ...set environment upvalue */
    luaX_next(ls); /* read first token */
    statlist(ls); /* parse main body */
    check(ls, TK_EOS)
    close_func(ls)


def luaY_parser(L, z, buff, dyd, name, firstchar) -> "LClosure":
    lexstate: "LexState" = None
    funcstate: "FuncState" = None
    cl = luaF_newLclosure(L, 1); /* create main closure */
    setclLvalue(L, L.top, cl); /* anchor it (to avoid being collected) */
    incr_top(L)
    lexstate.h = luaH_new(L); /* create table for scanner */
    sethvalue(L, L.top, lexstate.h); /* anchor it */
    incr_top(L)
    funcstate.f = cl.p = luaF_newproto(L)
    funcstate.f.source = luaS_new(L, name); /* create and anchor TString */
    lua_assert(iswhite(funcstate.f)); /* do not need barrier here */
    lexstate.buff = buff
    lexstate.dyd = dyd
    dyd.actvar.n = dyd.gt.n = dyd.label.n = 0
    luaX_setinput(L, lexstate, z, funcstate.f.source, firstchar)
    mainfunc(lexstate, funcstate)
    lua_assert(not funcstate.prev and funcstate.nups == 1 and not lexstate.fs)
    # all scopes should be correctly finished
    lua_assert(dyd.actvar.n == 0 and dyd.gt.n == 0 and dyd.label.n == 0)
    L.top -= 1
    /* remove scanner's table */
    return cl
    /* closure is on the stack, too */
