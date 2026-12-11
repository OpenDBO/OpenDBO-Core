# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ldo.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ldo.c` (718 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ldo.c,v 2.138 2015/05/22 17:48:19 roberto Exp $
# Stack and Call structure of Lua
# See Copyright Notice in lua.h

ldo_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import setjmp  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lapi import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lopcodes import *  # noqa: F403 (it is fine)
from lparser import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)
from lundump import *  # noqa: F403 (it is fine)
from lvm import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)



errorstatus = lambda s: ((s) > LUA_YIELD)


#
# {======================================================
# Error-recovery functions
# =======================================================

#
# LUAI_THROW/LUAI_TRY define how Lua does exception handling. By
# default, Lua handles errors with exceptions when compiling as
# C++ code, with _longjmp/_setjmp when asked to use them, and with
# longjmp/setjmp otherwise.
# #if !defined(LUAI_THROW)				/* { */  (preprocessor? i barely know her)

# #if defined(__cplusplus) && !defined(LUA_USE_LONGJMP)	/* { */

# C++ exceptions
LUAI_THROW = lambda L,c: throw(c)
LUAI_TRY = lambda L,c,a: None
try:
    a } catch(...) { if ((c).status == 0) (c).status = -1
luai_jmpbuf = int /* dummy variable */

# #elif defined(LUA_USE_POSIX)				/* }{ */

# in POSIX, try _longjmp/_setjmp (more efficient)
LUAI_THROW = lambda L,c: _longjmp((c).b, 1)
LUAI_TRY = lambda L,c,a: if (_setjmp((c).b) == 0) { a }
luai_jmpbuf = jmp_buf

# #else							/* }{ */

# ISO C handling with long jumps
LUAI_THROW = lambda L,c: longjmp((c).b, 1)
LUAI_TRY = lambda L,c,a: if (setjmp((c).b) == 0) { a }
luai_jmpbuf = jmp_buf

# #endif							/* } */

# #endif							/* } */



# chain list of long jump buffers
@dataclass  # was a struct
class lua_longjmp:
    struct lua_longjmp *previous
    self.b: "luai_jmpbuf" = None
    self.status: "int" = None
    /* error code */


def seterrorobj(L, errcode, oldtop) -> None:
    match errcode:
        case LUA_ERRMEM:
            { /* memory error? */
        setsvalue2s(L, oldtop, G(L).memerrmsg); /* reuse preregistered msg. */
        break
    case LUA_ERRERR:
        setsvalue2s(L, oldtop, luaS_newliteral(L, "error in error handling"))
        break
    case _:
        setobjs2s(L, oldtop, L.top - 1); /* error message on current top */
        break
L.top = oldtop + 1


def luaD_throw(L, errcode) -> "l_noret":
    if L.errorJmp:
        { /* thread has an error handler? */
    L.errorJmp.status = errcode
    /* set status */
    LUAI_THROW(L, L.errorJmp); /* jump to it */
else:
    { /* thread has no error handler */
g = G(L)
L.status = cast_byte(errcode); /* mark it as dead */
if g.mainthread.errorJmp:
    { /* main thread has a handler? */
setobjs2s(L, g.mainthread.top += 1, L.top - 1); /* copy error obj. */
luaD_throw(g.mainthread, errcode); /* re-throw in main thread */
else:
    { /* no handler at all
    abort */
if g.panic:
    { /* panic function? */
seterrorobj(L, errcode, L.top); /* assume EXTRA_STACK */
if L.ci.top < L.top:
    L.ci.top = L.top
    /* pushing msg. can break self invariant */
lua_unlock(L)
g.panic(L); /* call panic function (last chance to jump out) */
abort()


def luaD_rawrunprotected(L, f, ud) -> "int":
    oldnCcalls = L.nCcalls
    struct lua_longjmp lj
    lj.status = LUA_OK
    lj.previous = L.errorJmp
    /* chain error handler */
    L.errorJmp = lj
    LUAI_TRY(L, lj, (*f)(L, ud); )
    L.errorJmp = lj.previous
    /* restore old error handler */
    L.nCcalls = oldnCcalls
    return lj.status

# }======================================================


def correctstack(L, oldstack) -> None:
    ci: "CallInfo" = None
    up: "UpVal" = None
    L.top = (L.top - oldstack) + L.stack
    while True:  # was: for(up = L->openupval; up != NULL; up = up->u.open.next)  TODO(snake): figure out what this loop does
        up.v = (up.v - oldstack) + L.stack
    while True:  # was: for(ci = L->ci; ci != NULL; ci = ci->previous)  TODO(snake): figure out what this loop does
        ci.top = (ci.top - oldstack) + L.stack
        ci.func = (ci.func - oldstack) + L.stack
        if isLua(ci):
            ci.u.l.base = (ci.u.l.base - oldstack) + L.stack


# some space for error handling
ERRORSTACKSIZE = (LUAI_MAXSTACK + 200)


def luaD_reallocstack(L, newsize) -> None:
    oldstack = L.stack
    lim = L.stacksize
    lua_assert(newsize <= LUAI_MAXSTACK or newsize == ERRORSTACKSIZE)
    lua_assert(L.stack_last - L.stack == L.stacksize - EXTRA_STACK)
    luaM_reallocvector(L, L.stack, L.stacksize, newsize, TValue)
    while True:  # was: for(; lim < newsize; lim++)  TODO(snake): figure out what this loop does
        setnilvalue(L.stack + lim); /* erase segment */
    L.stacksize = newsize
    L.stack_last = L.stack + newsize - EXTRA_STACK
    correctstack(L, oldstack)


def luaD_growstack(L, n) -> None:
    size = L.stacksize
    if size > LUAI_MAXSTACK:
        /* error after extra size? */
    luaD_throw(L, LUA_ERRERR)
    else:
        needed = cast_int(L.top - L.stack) + n + EXTRA_STACK
        newsize = 2 * size
        if newsize > LUAI_MAXSTACK:
            newsize = LUAI_MAXSTACK
        if newsize < needed:
            newsize = needed
        if newsize > LUAI_MAXSTACK:
            { /* stack overflow? */
        luaD_reallocstack(L, ERRORSTACKSIZE)
        luaG_runerror(L, "stack overflow")
    else:
        luaD_reallocstack(L, newsize)


def stackinuse(L) -> "int":
    ci: "CallInfo" = None
    lim = L.top
    while True:  # was: for(ci = L->ci; ci != NULL; ci = ci->previous)  TODO(snake): figure out what this loop does
        lua_assert(ci.top <= L.stack_last)
        if lim < ci.top:
            lim = ci.top
    return cast_int(lim - L.stack) + 1; /* part of stack in use */


def luaD_shrinkstack(L) -> None:
    inuse = stackinuse(L)
    goodsize = inuse + (inuse / 8) + 2*EXTRA_STACK
    if goodsize > LUAI_MAXSTACK:
        goodsize = LUAI_MAXSTACK
    if L.stacksize > LUAI_MAXSTACK:
        /* was handling stack overflow? */
    luaE_freeCI(L); /* free all CIs (list grew because of an error) */
    else:
        luaE_shrinkCI(L); /* shrink list */
    if inuse > LUAI_MAXSTACK or /* still handling stack overflow? */ goodsize >= L.stacksize:
        /* would grow instead of shrink? */
    condmovestack(L); /* don't change stack (change only for debugging) */
    else:
        luaD_reallocstack(L, goodsize); /* shrink it */


def luaD_hook(L, event, line) -> None:
    hook = L.hook
    if hook and L.allowhook:
        ci = L.ci
        top = savestack(L, L.top)
        ci_top = savestack(L, ci.top)
        ar: "lua_Debug" = None
        ar.event = event
        ar.currentline = line
        ar.i_ci = ci
        luaD_checkstack(L, LUA_MINSTACK); /* ensure minimum stack size */
        ci.top = L.top + LUA_MINSTACK
        lua_assert(ci.top <= L.stack_last)
        L.allowhook = 0
        /* cannot call hooks inside a hook */
        ci.callstatus |= CIST_HOOKED
        lua_unlock(L)
        (*hook)(L, ar)
        lua_lock(L)
        lua_assert(not L.allowhook)
        L.allowhook = 1
        ci.top = restorestack(L, ci_top)
        L.top = restorestack(L, top)
        ci.callstatus &= ~CIST_HOOKED


def callhook(L, ci) -> None:
    hook = LUA_HOOKCALL
    ci.u.l.savedpc += 1
    /* hooks assume 'pc' is already incremented */
    if isLua(ci.previous) and GET_OPCODE(*(ci.previous.u.l.savedpc - 1)) == OP_TAILCALL:
        ci.callstatus |= CIST_TAIL
        hook = LUA_HOOKTAILCALL
    luaD_hook(L, hook, -1)
    ci.u.l.savedpc -= 1
    /* correct 'pc' */


def adjust_varargs(L, p, actual) -> "StkId":
    i: "int" = None
    nfixargs = p.numparams
    StkId base, fixed
    lua_assert(actual >= nfixargs)
    # move fixed parameters to final position
    luaD_checkstack(L, p.maxstacksize); /* check again for 'base' */
    fixed = L.top - actual
    /* first fixed argument */
    base = L.top
    /* final position of first argument */
    for i in range(0, nfixargs):
        setobjs2s(L, L.top += 1, fixed + i)
        setnilvalue(fixed + i)
    return base


#
# Check whether __call metafield of 'func' is a function. If so, put
# it in stack below original 'func' so that 'luaD_precall' can call
# it. Raise an error if __call metafield is not a function.
def tryfuncTM(L, func) -> None:
    tm = luaT_gettmbyobj(L, func, TM_CALL)
    p: "StkId" = None
    if not ttisfunction(tm):
        luaG_typeerror(L, func, "call")
    # Open a hole inside the stack at 'func'
    while True:  # was: for(p = L->top; p > func; p--)  TODO(snake): figure out what this loop does
        setobjs2s(L, p, p-1)
    L.top += 1
    /* slot ensured by caller */
    setobj2s(L, func, tm); /* tag method is the function to be called */



next_ci = lambda L: (L.ci = (L.ci.next ? L.ci.next : luaE_extendCI(L)))


#
# returns true if function has been executed (C function)
def luaD_precall(L, func, nresults) -> "int":
    f: "lua_CFunction" = None
    ci: "CallInfo" = None
    int n; /* number of arguments or returns (C) */
    funcr = savestack(L, func)
    match ttype(func):
        case LUA_TLCF:
            /* light C function */
        f = fvalue(func)
        raise GotoError('Cfunc')  # python does not do goto. we are sorry.
        case LUA_TCCL:
            { /* C closure */
        f = clCvalue(func).f
        Cfunc:
            pass  # TODO(snake): port the rest of this
        luaC_checkGC(L); /* stack grow uses memory */
        luaD_checkstack(L, LUA_MINSTACK); /* ensure minimum stack size */
        ci = next_ci(L); /* now 'enter' function */
        ci.nresults = nresults
        ci.func = restorestack(L, funcr)
        ci.top = L.top + LUA_MINSTACK
        lua_assert(ci.top <= L.stack_last)
        ci.callstatus = 0
        if L.hookmask & LUA_MASKCALL:
            luaD_hook(L, LUA_HOOKCALL, -1)
        lua_unlock(L)
        n = (*f)(L); /* do the actual call */
        lua_lock(L)
        api_checknelems(L, n)
        luaD_poscall(L, L.top - n, n)
        return 1
    case LUA_TLCL:
        { /* Lua function: prepare its call */
    base: "StkId" = None
    p = clLvalue(func).p
    n = cast_int(L.top - func) - 1; /* number of real arguments */
    luaC_checkGC(L); /* stack grow uses memory */
    luaD_checkstack(L, p.maxstacksize)
    while True:  # was: for(; n < p->numparams; n++)  TODO(snake): figure out what this loop does
        setnilvalue(L.top += 1); /* complete missing arguments */
    if not p.is_vararg:
        func = restorestack(L, funcr)
        base = func + 1
    else:
        base = adjust_varargs(L, p, n)
        func = restorestack(L, funcr); /* previous call can change stack */
    ci = next_ci(L); /* now 'enter' function */
    ci.nresults = nresults
    ci.func = func
    ci.u.l.base = base
    ci.top = base + p.maxstacksize
    lua_assert(ci.top <= L.stack_last)
    ci.u.l.savedpc = p.code
    /* starting point */
    ci.callstatus = CIST_LUA
    L.top = ci.top
    if L.hookmask & LUA_MASKCALL:
        callhook(L, ci)
    return 0
case _:
    { /* not a function */
luaD_checkstack(L, 1); /* ensure space for metamethod */
func = restorestack(L, funcr); /* previous call may change stack */
tryfuncTM(L, func); /* try to get '__call' metamethod */
return luaD_precall(L, func, nresults); /* now it must be a function */


def luaD_poscall(L, firstResult, nres) -> "int":
    res: "StkId" = None
    int wanted, i
    ci = L.ci
    if L.hookmask & (LUA_MASKRET | LUA_MASKLINE):
        if L.hookmask & LUA_MASKRET:
            fr = savestack(L, firstResult); /* hook may change stack */
            luaD_hook(L, LUA_HOOKRET, -1)
            firstResult = restorestack(L, fr)
        L.oldpc = ci.previous.u.l.savedpc
        /* 'oldpc' for caller function */
    res = ci.func
    /* res == final position of 1st result */
    wanted = ci.nresults
    L.ci = ci.previous
    /* back to caller */
    # move results to correct place
    while True:  # was: for(i = wanted; i != 0 && nres-- > 0; i--)  TODO(snake): figure out what this loop does
        setobjs2s(L, res += 1, firstResult += 1)
    while i -= 1 > 0:
        setnilvalue(res += 1)
    L.top = res
    return (wanted - LUA_MULTRET); /* 0 iff wanted == LUA_MULTRET */


#
# Call a function (C or Lua). The function to be called is at *func.
# The arguments are on the stack, right after the function.
# When returns, all the results are on the stack, starting at the original
# function position.
def luaD_call(L, func, nResults, allowyield) -> None:
    if L += 1.nCcalls >= LUAI_MAXCCALLS:
        if L.nCcalls == LUAI_MAXCCALLS:
            luaG_runerror(L, "C stack overflow")
        elif L.nCcalls >= (LUAI_MAXCCALLS + (LUAI_MAXCCALLS>>3)):
            luaD_throw(L, LUA_ERRERR); /* error while handing stack error */
    if not allowyield:
        L.nny += 1
    if not luaD_precall(L, func, nResults):
        /* is a Lua function? */
    luaV_execute(L); /* call it */
    if not allowyield:
        L.nny -= 1
    L.nCcalls -= 1


#
# Completes the execution of an interrupted C function, calling its
# continuation function.
def finishCcall(L, status) -> None:
    ci = L.ci
    n: "int" = None
    # must have a continuation and must be able to call it
    lua_assert(ci.u.c.k != None and L.nny == 0)
    # error status can only happen in a protected call
    lua_assert((ci.callstatus & CIST_YPCALL) or status == LUA_YIELD)
    if ci.callstatus & CIST_YPCALL:
        { /* was inside a pcall? */
    ci.callstatus &= ~CIST_YPCALL
    /* finish 'lua_pcall' */
    L.errfunc = ci.u.c.old_errfunc
# finish 'lua_callk'/'lua_pcall'; CIST_YPCALL and 'errfunc' already
# handled
adjustresults(L, ci.nresults)
# call continuation function
lua_unlock(L)
n = (*ci.u.c.k)(L, status, ci.u.c.ctx)
lua_lock(L)
api_checknelems(L, n)
# finish 'luaD_precall'
luaD_poscall(L, L.top - n, n)


#
# Executes "full continuation" (everything in the stack) of a
# previously interrupted coroutine until the stack is empty (or another
# interruption long-jumps out of the loop). If the coroutine is
# recovering from an error, 'ud' points to the error status, which must
# be passed to the first continuation function (otherwise the default
# status is LUA_YIELD).
def unroll(L, ud) -> None:
    if ud != None:
        /* error status? */
    finishCcall(L, *ud); /* finish 'lua_pcallk' callee */
    while L.ci != L.base_ci:
        { /* something in the stack */
    if not isLua(L.ci):
        /* C function? */
    finishCcall(L, LUA_YIELD); /* complete its execution */
    else:
        { /* Lua function */
    luaV_finishOp(L); /* finish interrupted instruction */
    luaV_execute(L); /* execute down to higher C 'boundary' */


#
# Try to find a suspended protected call (a "recover point") for the
# given thread.
def findpcall(L) -> "CallInfo":
    ci: "CallInfo" = None
    while True:  # was: for(ci = L->ci; ci != NULL; ci = ci->previous)  TODO(snake): figure out what this loop does
        { /* search for a pcall */
    if ci.callstatus & CIST_YPCALL:
        return ci
return None
/* no pending pcall */


#
# Recovers from an error in a coroutine. Finds a recover point (if
# there is one) and completes the execution of the interrupted
# 'luaD_pcall'. If there is no recover point, returns zero.
def recover(L, status) -> "int":
    oldtop: "StkId" = None
    ci = findpcall(L)
    if ci == None:
        return 0
        /* no recovery point */
    # "finish" luaD_pcall
    oldtop = restorestack(L, ci.extra)
    luaF_close(L, oldtop)
    seterrorobj(L, status, oldtop)
    L.ci = ci
    L.allowhook = getoah(ci.callstatus); /* restore original 'allowhook' */
    L.nny = 0
    /* should be zero to be yieldable */
    luaD_shrinkstack(L)
    L.errfunc = ci.u.c.old_errfunc
    return 1
    /* continue running the coroutine */


#
# signal an error in the call to 'resume', not in the execution of the
# coroutine itself. (Such errors should not be handled by any coroutine
# error handler and should not kill the coroutine.)
def resume_error(L, msg, firstArg) -> "l_noret":
    L.top = firstArg
    /* remove args from the stack */
    setsvalue2s(L, L.top, luaS_new(L, msg)); /* push error message */
    api_incr_top(L)
    luaD_throw(L, -1); /* jump back to 'lua_resume' */


#
# Do the work for 'lua_resume' in protected mode. Most of the work
# depends on the status of the coroutine: initial state, suspended
# inside a hook, or regularly suspended (optionally with a continuation
# function), plus erroneous cases: non-suspended coroutine or dead
# coroutine.
def resume(L, ud) -> None:
    nCcalls = L.nCcalls
    n = *(cast(int*, ud)); /* number of arguments */
    firstArg = L.top - n
    /* first argument */
    ci = L.ci
    if nCcalls >= LUAI_MAXCCALLS:
        resume_error(L, "C stack overflow", firstArg)
    if L.status == LUA_OK:
        { /* may be starting a coroutine */
    if ci != L.base_ci:
        /* not in base level? */
    resume_error(L, "cannot resume non-suspended coroutine", firstArg)
    # coroutine is in base level; start running it
    if not luaD_precall(L, firstArg - 1, LUA_MULTRET):
        /* Lua function? */
    luaV_execute(L); /* call it */
elif L.status != LUA_YIELD:
    resume_error(L, "cannot resume dead coroutine", firstArg)
else:
    { /* resuming from previous yield */
L.status = LUA_OK; /* mark that it is running (again) */
ci.func = restorestack(L, ci.extra)
if isLua(ci):
    /* yielded inside a hook? */
luaV_execute(L); /* just continue running Lua code */
else:
    { /* 'common' yield */
if ci.u.c.k != None:
    { /* does it have a continuation function? */
lua_unlock(L)
n = (*ci.u.c.k)(L, LUA_YIELD, ci.u.c.ctx); /* call continuation */
lua_lock(L)
api_checknelems(L, n)
firstArg = L.top - n
/* yield results come from continuation */
luaD_poscall(L, firstArg, n); /* finish 'luaD_precall' */
unroll(L, None); /* run continuation */
lua_assert(nCcalls == L.nCcalls)


def lua_resume(L, from, nargs) -> "LUA_API int":
    status: "int" = None
    oldnny = L.nny
    /* save "number of non-yieldable" calls */
    lua_lock(L)
    luai_userstateresume(L, nargs)
    L.nCcalls = (from) ? from.nCcalls + 1 : 1
    L.nny = 0
    /* allow yields */
    api_checknelems(L, (L.status == LUA_OK) ? nargs + 1 : nargs)
    status = luaD_rawrunprotected(L, resume, nargs)
    if status == -1:
        /* error calling 'lua_resume'? */
    status = LUA_ERRRUN
    else:
        { /* continue running after recoverable errors */
    while errorstatus(status) and recover(L, status):
        # unroll continuation
        status = luaD_rawrunprotected(L, unroll, status)
    if errorstatus(status):
        { /* unrecoverable error? */
    L.status = cast_byte(status); /* mark thread as 'dead' */
    seterrorobj(L, status, L.top); /* push error message */
    L.ci.top = L.top
else:
    lua_assert(status == L.status)
    /* normal end or yield */
L.nny = oldnny
/* restore 'nny' */
L.nCcalls -= 1
lua_assert(L.nCcalls == ((from) ? from.nCcalls : 0))
lua_unlock(L)
return status


def lua_isyieldable(L) -> "LUA_API int":
    return (L.nny == 0)


def lua_yieldk(L, nresults, ctx, k) -> "LUA_API int":
    ci = L.ci
    luai_userstateyield(L, nresults)
    lua_lock(L)
    api_checknelems(L, nresults)
    if L.nny > 0:
        if L != G(L).mainthread:
            luaG_runerror(L, "attempt to yield across a C-call boundary")
        else:
            luaG_runerror(L, "attempt to yield from outside a coroutine")
    L.status = LUA_YIELD
    ci.extra = savestack(L, ci.func); /* save current 'func' */
    if isLua(ci):
        { /* inside a hook? */
    api_check(L, k == None, "hooks cannot continue after yielding")
else:
    if (ci.u.c.k = k) != None:
        /* is there a continuation? */
    ci.u.c.ctx = ctx
    /* save context */
    ci.func = L.top - nresults - 1
    /* protect stack below results */
    luaD_throw(L, LUA_YIELD)
lua_assert(ci.callstatus & CIST_HOOKED); /* must be inside a hook */
lua_unlock(L)
return 0
/* return to 'luaD_hook' */


def luaD_pcall(L, func, u, old_top, ef) -> "int":
    status: "int" = None
    old_ci = L.ci
    old_allowhooks = L.allowhook
    old_nny = L.nny
    old_errfunc = L.errfunc
    L.errfunc = ef
    status = luaD_rawrunprotected(L, func, u)
    if status != LUA_OK:
        { /* an error occurred? */
    oldtop = restorestack(L, old_top)
    luaF_close(L, oldtop); /* close possible pending closures */
    seterrorobj(L, status, oldtop)
    L.ci = old_ci
    L.allowhook = old_allowhooks
    L.nny = old_nny
    luaD_shrinkstack(L)
L.errfunc = old_errfunc
return status



#
# Execute a protected parser.
struct SParser { /* data to 'f_parser' */
z: "ZIO" = None
buff: "Mbuffer" = None
/* dynamic structure used by the scanner */
dyd: "Dyndata" = None
/* dynamic structures used by the parser */
mode: "char" = None
name: "char" = None


def checkmode(L, mode, x) -> None:
    if mode and strchr(mode, x[0]) == None:
        luaO_pushfstring(L, "attempt to load a %s chunk (mode is '%s')", x, mode)
        luaD_throw(L, LUA_ERRSYNTAX)


def f_parser(L, ud) -> None:
    cl: "LClosure" = None
    struct SParser *p = cast(struct SParser *, ud)
    c = zgetc(p.z); /* read first character */
    if c == LUA_SIGNATURE[0]:
        checkmode(L, p.mode, "binary")
        cl = luaU_undump(L, p.z, p.buff, p.name)
    else:
        checkmode(L, p.mode, "text")
        cl = luaY_parser(L, p.z, p.buff, p.dyd, p.name, c)
    lua_assert(cl.nupvalues == cl.p.sizeupvalues)
    luaF_initupvals(L, cl)


def luaD_protectedparser(L, z, name, mode) -> "int":
    struct SParser p
    status: "int" = None
    L.nny += 1
    /* cannot yield during parsing */
    p.z = z
    p.name = name
    p.mode = mode
    p.dyd.actvar.arr = None
    p.dyd.actvar.size = 0
    p.dyd.gt.arr = None
    p.dyd.gt.size = 0
    p.dyd.label.arr = None
    p.dyd.label.size = 0
    luaZ_initbuffer(L, p.buff)
    status = luaD_pcall(L, f_parser, p, savestack(L, L.top), L.errfunc)
    luaZ_freebuffer(L, p.buff)
    luaM_freearray(L, p.dyd.actvar.arr, p.dyd.actvar.size)
    luaM_freearray(L, p.dyd.gt.arr, p.dyd.gt.size)
    luaM_freearray(L, p.dyd.label.arr, p.dyd.label.size)
    L.nny -= 1
    return status
