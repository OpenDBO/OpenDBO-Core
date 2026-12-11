# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lgc.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lgc.c` (1176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lgc.c,v 2.205 2015/03/25 13:42:19 roberto Exp $
# Garbage Collector
# See Copyright Notice in lua.h

lgc_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)


#
# internal state for collector while inside the atomic phase. The
# collector should never be in this state while running regular code.
GCSinsideatomic = (GCSpause + 1)

#
# cost of sweeping one element (the size of a small object divided
# by some adjust for the sweep speed)
GCSWEEPCOST = ((len(TString) + 4) / 4)

# maximum number of elements to sweep in each single step
GCSWEEPMAX = (cast_int((GCSTEPSIZE / GCSWEEPCOST) / 4))

# cost of calling one finalizer
GCFINALIZECOST = GCSWEEPCOST


#
# macro to adjust 'stepmul': 'stepmul' is actually used like
# 'stepmul / STEPMULADJ' (value chosen by tests)
STEPMULADJ = 200


#
# macro to adjust 'pause': 'pause' is actually used like
# 'pause / PAUSEADJ' (value chosen by tests)
PAUSEADJ = 100


#
# 'makewhite' erases all color bits then sets only the current white
# bit
maskcolors = (~(bitmask(BLACKBIT) | WHITEBITS))
makewhite = lambda g,x: None
(x.marked = cast_byte((x.marked & maskcolors) | luaC_white(g)))

white2gray = lambda x: resetbits(x.marked, WHITEBITS)
black2gray = lambda x: resetbit(x.marked, BLACKBIT)


valiswhite = lambda x: (iscollectable(x) and iswhite(gcvalue(x)))

checkdeadkey = lambda n: lua_assert(not ttisdeadkey(gkey(n)) or ttisnil(gval(n)))


checkconsistency = lambda obj: None
lua_longassert(not iscollectable(obj) or righttt(obj))


markvalue = lambda g,o: { checkconsistency(o);
if valiswhite(o):
    reallymarkobject(g,gcvalue(o))
    }

markobject = lambda g,t: { if (iswhite(t)) reallymarkobject(g, obj2gco(t)); }

#
# mark an object that can be NULL (either because it is really optional,
# or it was stripped as debug info, or inside an uncompleted structure)
markobjectN = lambda g,t: { if markobject(g,t); }

def reallymarkobject(g, o) -> None: ...


#
# {======================================================
# Generic functions
# =======================================================


#
# one after last element in a hash array
gnodelast = lambda h: gnode(h, cast(size_t, sizenode(h)))


#
# link collectable object 'o' into list pointed by 'p'
linkgclist = lambda o,p: ((o).gclist = (p), (p) = obj2gco(o))


#
# if key is not marked, mark its entry as dead (therefore removing it
# from the table)
def removeentry(n) -> None:
    lua_assert(ttisnil(gval(n)))
    if valiswhite(gkey(n)):
        setdeadvalue(wgkey(n)); /* unused and unmarked key; remove it */


#
# tells whether a key or value can be cleared from a weak
# table. Non-collectable objects are never removed from weak
# tables. Strings behave as 'values', so are never removed too. for
# other objects: if really collected, cannot keep them; for objects
# being finalized, keep them in keys, but not in values
def iscleared(g, o) -> "int":
    if not iscollectable(o):
        return 0
    elif ttisstring(o):
        markobject(g, tsvalue(o)); /* strings are 'values', so are never weak */
        return 0
    else:
        return iswhite(gcvalue(o))


#
# barrier that moves collector forward, that is, mark the white object
# being pointed by a black object. (If in sweep phase, clear the black
# object to white [sweep it] to avoid other barrier calls for this
# same object.)
def luaC_barrier_(L, o, v) -> None:
    g = G(L)
    lua_assert(isblack(o) and iswhite(v) and not isdead(g, v) and not isdead(g, o))
    if keepinvariant(g):
        /* must keep invariant? */
    reallymarkobject(g, v); /* restore invariant */
    else:
        { /* sweep phase */
    lua_assert(issweepphase(g))
    makewhite(g, o); /* mark main obj. as white to avoid other barriers */


#
# barrier that moves collector backward, that is, mark the black object
# pointing to a white object as gray again.
def luaC_barrierback_(L, t) -> None:
    g = G(L)
    lua_assert(isblack(t) and not isdead(g, t))
    black2gray(t); /* make table gray (again) */
    linkgclist(t, g.grayagain)


#
# barrier for assignments to closed upvalues. Because upvalues are
# shared among closures, it is impossible to know the color of all
# closures pointing to it. So, we assume that the object being assigned
# must be marked.
def luaC_upvalbarrier_(L, uv) -> None:
    g = G(L)
    o = gcvalue(uv.v)
    lua_assert(not upisopen(uv)); /* ensured by macro luaC_upvalbarrier */
    if keepinvariant(g):
        markobject(g, o)


def luaC_fix(L, o) -> None:
    g = G(L)
    lua_assert(g.allgc == o); /* object must be 1st in 'allgc' listnot */
    white2gray(o); /* they will be gray forever */
    g.allgc = o.next
    /* remove object from 'allgc' list */
    o.next = g.fixedgc
    /* link it to 'fixedgc' list */
    g.fixedgc = o


#
# create a new collectable object (with given type and size) and link
# it to 'allgc' list.
def luaC_newobj(L, tt, sz) -> "GCObject":
    g = G(L)
    o = cast(GCObject *, luaM_newobject(L, novariant(tt), sz))
    o.marked = luaC_white(g)
    o.tt = tt
    o.next = g.allgc
    g.allgc = o
    return o

# }======================================================



#
# {======================================================
# Mark functions
# =======================================================


#
# mark an object. Userdata, strings, and closed upvalues are visited
# and turned black here. Other objects are marked gray and added
# to appropriate list to be visited (and turned black) later. (Open
# upvalues are already linked in 'headuv' list.)
def reallymarkobject(g, o) -> None:
    reentry:
        pass  # TODO(snake): port the rest of this
    white2gray(o)
    match o.tt:
        case LUA_TSHRSTR:
            gray2black(o)
            g.GCmemtrav += sizelstring(gco2ts(o).shrlen)
            break
        case LUA_TLNGSTR:
            gray2black(o)
            g.GCmemtrav += sizelstring(gco2ts(o).u.lnglen)
            break
        case LUA_TUSERDATA:
            uvalue: "TValue" = None
            markobjectN(g, gco2u(o).metatable); /* mark its metatable */
            gray2black(o)
            g.GCmemtrav += sizeudata(gco2u(o))
            getuservalue(g.mainthread, gco2u(o), uvalue)
            if valiswhite(uvalue):
                { /* markvalue(g, uvalue)
                */
            o = gcvalue(uvalue)
            raise GotoError('reentry')  # python does not do goto. we are sorry.
        break
    case LUA_TLCL:
        linkgclist(gco2lcl(o), g.gray)
        break
    case LUA_TCCL:
        linkgclist(gco2ccl(o), g.gray)
        break
    case LUA_TTABLE:
        linkgclist(gco2t(o), g.gray)
        break
    case LUA_TTHREAD:
        linkgclist(gco2th(o), g.gray)
        break
    case LUA_TPROTO:
        linkgclist(gco2p(o), g.gray)
        break
    case _:
        lua_assert(0)
        break


#
# mark metamethods for basic types
def markmt(g) -> None:
    i: "int" = None
    for i in range(0, LUA_NUMTAGS):
        markobjectN(g, g.mt[i])


#
# mark all objects in list of being-finalized
def markbeingfnz(g) -> None:
    o: "GCObject" = None
    while True:  # was: for(o = g->tobefnz; o != NULL; o = o->next)  TODO(snake): figure out what this loop does
        markobject(g, o)


#
# Mark all values stored in marked open upvalues from non-marked threads.
# (Values from marked threads were already marked when traversing the
# thread.) Remove from the list threads that no longer have upvalues and
# not-marked threads.
def remarkupvals(g) -> None:
    thread: "lua_State" = None
    p = &g.twups
    while (thread = *p) != None:
        lua_assert(not isblack(thread)); /* threads are never black */
        if isgray(thread) and thread.openupval != None:
            p = thread.twups
            /* keep marked thread with upvalues in the list */
        else:
            { /* thread is not marked or without upvalues */
        uv: "UpVal" = None
        *p = thread.twups
        /* remove thread from the list */
        thread.twups = thread
        /* mark that it is out of list */
        while True:  # was: for(uv = thread->openupval; uv != NULL; uv = uv->u.open.next)  TODO(snake): figure out what this loop does
            if uv.u.open.touched:
                markvalue(g, uv.v); /* remark upvalue's value */
                uv.u.open.touched = 0


#
# mark root set and reset all gray lists, to start a new collection
def restartcollection(g) -> None:
    g.gray = g.grayagain = None
    g.weak = g.allweak = g.ephemeron = None
    markobject(g, g.mainthread)
    markvalue(g, g.l_registry)
    markmt(g)
    markbeingfnz(g); /* mark any finalizing object left from previous cycle */

# }======================================================


#
# {======================================================
# Traverse functions
# =======================================================

#
# Traverse a table with weak values and link it to proper list. During
# propagate phase, keep it in 'grayagain' list, to be revisited in the
# atomic phase. In the atomic phase, if table has any white value,
# put it in 'weak' list, to be cleared.
def traverseweakvalue(g, h) -> None:
    Node *n, *limit = gnodelast(h)
    # if there is array part, assume it may have white values (it is not
    # worth traversing it now just to check)
    hasclears = (h.sizearray > 0)
    for n in range(gnode(h, 0), limit):
        { /* traverse hash part */
    checkdeadkey(n)
    if ttisnil(gval(n)):
        /* entry is empty? */
    removeentry(n); /* remove it */
    else:
        lua_assert(not ttisnil(gkey(n)))
        markvalue(g, gkey(n)); /* mark key */
        if not hasclears and iscleared(g, gval(n)):
            /* is there a white value? */
        hasclears = 1
        /* table will have to be cleared */
if g.gcstate == GCSpropagate:
    linkgclist(h, g.grayagain); /* must retraverse it in atomic phase */
elif hasclears:
    linkgclist(h, g.weak); /* has to be cleared later */


#
# Traverse an ephemeron table and link it to proper list. Returns true
# iff any object was marked during this traversal (which implies that
# convergence has to continue). During propagation phase, keep table
# in 'grayagain' list, to be visited again in the atomic phase. In
# the atomic phase, if table has any white->white entry, it has to
# be revisited during ephemeron convergence (as that key may turn
# black). Otherwise, if it has any white key, table has to be cleared
# (in the atomic phase).
def traverseephemeron(g, h) -> "int":
    marked = 0
    /* True if an object is marked in self traversal */
    hasclears = 0
    /* True if table has white keys */
    hasww = 0
    /* True if table has entry "white-key -> white-value" */
    Node *n, *limit = gnodelast(h)
    i: "int" = None
    # traverse array part
    for i in range(0, h.sizearray):
        if valiswhite(h.array[i]):
            marked = 1
            reallymarkobject(g, gcvalue(h.array[i]))
    # traverse hash part
    for n in range(gnode(h, 0), limit):
        checkdeadkey(n)
        if ttisnil(gval(n)):
            /* entry is empty? */
        removeentry(n); /* remove it */
        elif iscleared(g, gkey(n)):
            { /* key is not marked (yet)? */
        hasclears = 1
        /* table must be cleared */
        if valiswhite(gval(n)):
            /* value not marked yet? */
        hasww = 1
        /* white-white entry */
    elif valiswhite(gval(n)):
        { /* value not marked yet? */
    marked = 1
    reallymarkobject(g, gcvalue(gval(n))); /* mark it now */
# link table into proper list
if g.gcstate == GCSpropagate:
    linkgclist(h, g.grayagain); /* must retraverse it in atomic phase */
elif hasww:
    /* table has white.white entries? */
linkgclist(h, g.ephemeron); /* have to propagate again */
elif hasclears:
    /* table has white keys? */
linkgclist(h, g.allweak); /* may have to clean white keys */
return marked


def traversestrongtable(g, h) -> None:
    Node *n, *limit = gnodelast(h)
    i: "int" = None
    for i in range(0, h.sizearray):
        /* traverse array part */
    markvalue(g, h.array[i])
    for n in range(gnode(h, 0), limit):
        { /* traverse hash part */
    checkdeadkey(n)
    if ttisnil(gval(n)):
        /* entry is empty? */
    removeentry(n); /* remove it */
    else:
        lua_assert(not ttisnil(gkey(n)))
        markvalue(g, gkey(n)); /* mark key */
        markvalue(g, gval(n)); /* mark value */


def traversetable(g, h) -> "lu_mem":
    const char *weakkey, *weakvalue
    mode = gfasttm(g, h.metatable, TM_MODE)
    markobjectN(g, h.metatable)
    if mode and ttisstring(mode) and /* is there a weak mode? */ ((weakkey = strchr(svalue(mode), 'k')), (weakvalue = strchr(svalue(mode), 'v')), (weakkey or weakvalue)):
        { /* is really weak? */
    black2gray(h); /* keep table gray */
    if not weakkey:
        /* strong keys? */
    traverseweakvalue(g, h)
    elif not weakvalue:
        /* strong values? */
    traverseephemeron(g, h)
    else:
        /* all weak */
    linkgclist(h, g.allweak); /* nothing to traverse now */
else:
    /* not weak */
traversestrongtable(g, h)
return len(Table) + len(TValue) * h.sizearray +
len(Node) * cast(size_t, sizenode(h))


#
# Traverse a prototype. (While a prototype is being build, its
# arrays can be larger than needed; the extra slots are filled with
# NULL, so the use of 'markobjectN')
def traverseproto(g, f) -> "int":
    i: "int" = None
    if f.cache and iswhite(f.cache):
        f.cache = None
        /* allow cache to be collected */
    markobjectN(g, f.source)
    for i in range(0, f.sizek):
        /* mark literals */
    markvalue(g, f.k[i])
    for i in range(0, f.sizeupvalues):
        /* mark upvalue names */
    markobjectN(g, f.upvalues[i].name)
    for i in range(0, f.sizep):
        /* mark nested protos */
    markobjectN(g, f.p[i])
    for i in range(0, f.sizelocvars):
        /* mark local-variable names */
    markobjectN(g, f.locvars[i].varname)
    return len(Proto) + len(Instruction) * f.sizecode +
    len(Proto *) * f.sizep +
    len(TValue) * f.sizek +
    len(int) * f.sizelineinfo +
    len(LocVar) * f.sizelocvars +
    len(Upvaldesc) * f.sizeupvalues


def traverseCclosure(g, cl) -> "lu_mem":
    i: "int" = None
    for i in range(0, cl.nupvalues):
        /* mark its upvalues */
    markvalue(g, cl.upvalue[i])
    return sizeCclosure(cl.nupvalues)

#
# open upvalues point to values in a thread, so those values should
# be marked when the thread is traversed except in the atomic phase
# (because then the value cannot be changed by the thread and the
# thread may not be traversed again)
def traverseLclosure(g, cl) -> "lu_mem":
    i: "int" = None
    markobjectN(g, cl.p); /* mark its prototype */
    for i in range(0, cl.nupvalues):
        { /* mark its upvalues */
    uv = cl.upvals[i]
    if uv != None:
        if upisopen(uv) and g.gcstate != GCSinsideatomic:
            uv.u.open.touched = 1
            /* can be marked in 'remarkupvals' */
        else:
            markvalue(g, uv.v)
return sizeLclosure(cl.nupvalues)


def traversethread(g, th) -> "lu_mem":
    o = th.stack
    if o == None:
        return 1
        /* stack not completely built yet */
    lua_assert(g.gcstate == GCSinsideatomic or th.openupval == None or isintwups(th))
    while True:  # was: for(; o < th->top; o++)  TODO(snake): figure out what this loop does
        /* mark live elements in the stack */
    markvalue(g, o)
    if g.gcstate == GCSinsideatomic:
        { /* final traversal? */
    lim = th.stack + th.stacksize
    /* real end of stack */
    while True:  # was: for(; o < lim; o++)  TODO(snake): figure out what this loop does
        /* clear not-marked stack slice */
    setnilvalue(o)
    # 'remarkupvals' may have removed thread from 'twups' list
    if not isintwups(th) and th.openupval != None:
        th.twups = g.twups
        /* link it back to the list */
        g.twups = th
elif g.gckind != KGC_EMERGENCY:
    luaD_shrinkstack(th); /* do not change stack in emergency cycle */
return (len(lua_State) + len(TValue) * th.stacksize)


#
# traverse one gray object, turning it to black (except for threads,
# which are always gray).
def propagatemark(g) -> None:
    size: "lu_mem" = None
    o = g.gray
    lua_assert(isgray(o))
    gray2black(o)
    match o.tt:
        case LUA_TTABLE:
            h = gco2t(o)
            g.gray = h.gclist
            /* remove from 'gray' list */
            size = traversetable(g, h)
            break
        case LUA_TLCL:
            cl = gco2lcl(o)
            g.gray = cl.gclist
            /* remove from 'gray' list */
            size = traverseLclosure(g, cl)
            break
        case LUA_TCCL:
            cl = gco2ccl(o)
            g.gray = cl.gclist
            /* remove from 'gray' list */
            size = traverseCclosure(g, cl)
            break
        case LUA_TTHREAD:
            th = gco2th(o)
            g.gray = th.gclist
            /* remove from 'gray' list */
            linkgclist(th, g.grayagain); /* insert into 'grayagain' list */
            black2gray(o)
            size = traversethread(g, th)
            break
        case LUA_TPROTO:
            p = gco2p(o)
            g.gray = p.gclist
            /* remove from 'gray' list */
            size = traverseproto(g, p)
            break
        case _:
            lua_assert(0)
            return
    g.GCmemtrav += size


def propagateall(g) -> None:
    while g.gray:
        propagatemark(g)


def convergeephemerons(g) -> None:
    changed: "int" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        w: "GCObject" = None
        next = g.ephemeron
        /* get ephemeron list */
        g.ephemeron = None
        /* tables may return to self list when traversed */
        changed = 0
        while (w = next) != None:
            next = gco2t(w).gclist
            if traverseephemeron(g, gco2t(w)):
                { /* traverse marked some value? */
            propagateall(g); /* propagate changes */
            changed = 1
            /* will have to revisit all ephemeron tables */
if not (changed): break  # end of do-while

# }======================================================


#
# {======================================================
# Sweep Functions
# =======================================================


#
# clear entries with unmarked keys from all weaktables in list 'l' up
# to element 'f'
def clearkeys(g, l, f) -> None:
    while True:  # was: for(; l != f; l = gco2t(l)->gclist)  TODO(snake): figure out what this loop does
        h = gco2t(l)
        Node *n, *limit = gnodelast(h)
        for n in range(gnode(h, 0), limit):
            if not ttisnil(gval(n)) and (iscleared(g, gkey(n))):
                setnilvalue(gval(n)); /* remove value ... */
                removeentry(n); /* and remove entry from table */


#
# clear entries with unmarked values from all weaktables in list 'l' up
# to element 'f'
def clearvalues(g, l, f) -> None:
    while True:  # was: for(; l != f; l = gco2t(l)->gclist)  TODO(snake): figure out what this loop does
        h = gco2t(l)
        Node *n, *limit = gnodelast(h)
        i: "int" = None
        for i in range(0, h.sizearray):
            o = &h.array[i]
            if iscleared(g, o):
                /* value was collected? */
            setnilvalue(o); /* remove value */
        for n in range(gnode(h, 0), limit):
            if not ttisnil(gval(n)) and iscleared(g, gval(n)):
                setnilvalue(gval(n)); /* remove value ... */
                removeentry(n); /* and remove entry from table */


def luaC_upvdeccount(L, uv) -> None:
    lua_assert(uv.refcount > 0)
    uv.refcount -= 1
    if uv.refcount == 0 and not upisopen(uv):
        luaM_free(L, uv)


def freeLclosure(L, cl) -> None:
    i: "int" = None
    for i in range(0, cl.nupvalues):
        uv = cl.upvals[i]
        if uv:
            luaC_upvdeccount(L, uv)
    luaM_freemem(L, cl, sizeLclosure(cl.nupvalues))


def freeobj(L, o) -> None:
    match o.tt:
        case LUA_TPROTO:
            luaF_freeproto(L, gco2p(o))
            break
        case LUA_TLCL:
            freeLclosure(L, gco2lcl(o))
            break
        case LUA_TCCL:
            luaM_freemem(L, o, sizeCclosure(gco2ccl(o).nupvalues))
            break
        case LUA_TTABLE:
            luaH_free(L, gco2t(o))
            break
        case LUA_TTHREAD:
            luaE_freethread(L, gco2th(o))
            break
        case LUA_TUSERDATA:
            luaM_freemem(L, o, sizeudata(gco2u(o)))
            break
        case LUA_TSHRSTR:
            luaS_remove(L, gco2ts(o)); /* remove it from hash table */
        luaM_freemem(L, o, sizelstring(gco2ts(o).shrlen))
        break
        case LUA_TLNGSTR:
            luaM_freemem(L, o, sizelstring(gco2ts(o).u.lnglen))
            break
        case _:
            lua_assert(0)


sweepwholelist = lambda L,p: sweeplist(L,p,MAX_LUMEM)
def sweeplist(L, p, count) -> "GCObject": ...


#
# sweep at most 'count' elements from a list of GCObjects erasing dead
# objects, where a dead object is one marked with the old (non current)
# white; change all non-dead objects back to white, preparing for next
# collection cycle. Return where to continue the traversal or NULL if
# list is finished.
def sweeplist(L, p, count) -> "GCObject":
    g = G(L)
    ow = otherwhite(g)
    white = luaC_white(g); /* current white */
    while *p != None and count -= 1 > 0:
        curr = *p
        marked = curr.marked
        if isdeadm(ow, marked):
            { /* is 'curr' dead? */
        *p = curr.next
        /* remove 'curr' from list */
        freeobj(L, curr); /* erase 'curr' */
    else:
        { /* change mark to 'white' */
    curr.marked = cast_byte((marked & maskcolors) | white)
    p = curr.next
    /* go to next element */
return (*p == None) ? None : p


#
# sweep a list until a live object (or end of list)
def sweeptolive(L, p, n) -> "GCObject":
    old = p
    i = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i += 1
        p = sweeplist(L, p, 1)
    if not (p == old): break  # end of do-while
    if n:
        *n += i
    return p

# }======================================================


#
# {======================================================
# Finalization
# =======================================================

#
# If possible, free concatenation buffer and shrink string table
def checkSizes(L, g) -> None:
    if g.gckind != KGC_EMERGENCY:
        olddebt = g.GCdebt
        luaZ_freebuffer(L, g.buff); /* free concatenation buffer */
        if g.strt.nuse < g.strt.size / 4:
            /* string table too big? */
        luaS_resize(L, g.strt.size / 2); /* shrink it a little */
        g.GCestimate += g.GCdebt - olddebt
        /* update estimate */


def udata2finalize(g) -> "GCObject":
    o = g.tobefnz
    /* get first element */
    lua_assert(tofinalize(o))
    g.tobefnz = o.next
    /* remove it from 'tobefnz' list */
    o.next = g.allgc
    /* return it to 'allgc' list */
    g.allgc = o
    resetbit(o.marked, FINALIZEDBIT); /* object is "normal" again */
    if issweepphase(g):
        makewhite(g, o); /* "sweep" object */
    return o


def dothecall(L, ud) -> None:
    UNUSED(ud)
    luaD_call(L, L.top - 2, 0, 0)


def GCTM(L, propagateerrors) -> None:
    g = G(L)
    tm: "TValue" = None
    v: "TValue" = None
    setgcovalue(L, v, udata2finalize(g))
    tm = luaT_gettmbyobj(L, v, TM_GC)
    if tm != None and ttisfunction(tm):
        { /* is there a finalizer? */
    status: "int" = None
    oldah = L.allowhook
    running = g.gcrunning
    L.allowhook = 0
    /* stop debug hooks during GC metamethod */
    g.gcrunning = 0
    /* avoid GC steps */
    setobj2s(L, L.top, tm); /* push finalizer... */
    setobj2s(L, L.top + 1, v); /* ... and its argument */
    L.top += 2; /* and (next line) call the finalizer */
    status = luaD_pcall(L, dothecall, None, savestack(L, L.top - 2), 0)
    L.allowhook = oldah
    /* restore hooks */
    g.gcrunning = running; /* restore state */
    if status != LUA_OK and propagateerrors:
        { /* error while running __gc? */
    if status == LUA_ERRRUN:
        { /* is there an error object? */
    msg = (ttisstring(L.top - 1))
    ? svalue(L.top - 1)
    super().__init__()  # was a C++ initializer list: "no message"
    luaO_pushfstring(L, "error in __gc metamethod (%s)", msg)
    status = LUA_ERRGCMM
    /* error in __gc metamethod */
luaD_throw(L, status); /* re-throw error */


#
# call a few (up to 'g->gcfinnum') finalizers
def runafewfinalizers(L) -> "int":
    g = G(L)
    i: "int" = None
    lua_assert(not g.tobefnz or g.gcfinnum > 0)
    while True:  # was: for(i = 0; g->tobefnz && i < g->gcfinnum; i++)  TODO(snake): figure out what this loop does
        GCTM(L, 1); /* call one finalizer */
    g.gcfinnum = (not g.tobefnz) ? 0 /* nothing more to finalize? */
    super().__init__()  # was a C++ initializer list: g->gcfinnum * 2;  /* else call a few more next time */
    return i


#
# call all pending finalizers
def callallpendingfinalizers(L, propagateerrors) -> None:
    g = G(L)
    while g.tobefnz:
        GCTM(L, propagateerrors)


#
# find last 'next' field in list 'p' list (to add elements in its end)
def findlast(p) -> "GCObject":
    while *p != None:
        p = &(*p).next
    return p


#
# move all unreachable objects (or 'all' objects) that need
# finalization from list 'finobj' to list 'tobefnz' (to be finalized)
def separatetobefnz(g, all) -> None:
    curr: "GCObject" = None
    p = &g.finobj
    lastnext = findlast(g.tobefnz)
    while (curr = *p) != None:
        { /* traverse all finalizable objects */
    lua_assert(tofinalize(curr))
    if not (iswhite(curr) or all):
        /* not being collected? */
    p = curr.next
    /* don't bother with it */
    else:
        *p = curr.next
        /* remove 'curr' from 'finobj' list */
        curr.next = *lastnext
        /* link at the end of 'tobefnz' list */
        *lastnext = curr
        lastnext = curr.next


#
# if object 'o' has a finalizer, remove it from 'allgc' list (must
# search the list to find it) and link it in 'finobj' list.
def luaC_checkfinalizer(L, o, mt) -> None:
    g = G(L)
    if tofinalize(o) or /* obj. is already marked... */ gfasttm(g, mt, TM_GC) == None:
        /* or has no finalizer? */
    return
    /* nothing to be done */
    else:
        { /* move 'o' to 'finobj' list */
    p: "GCObject" = None
    if issweepphase(g):
        makewhite(g, o); /* "sweep" object 'o' */
        if g.sweepgc == o.next:
            /* should not remove 'sweepgc' object */
        g.sweepgc = sweeptolive(L, g.sweepgc, None); /* change 'sweepgc' */
    # search for pointer pointing to 'o'
    while True:  # was: for(p = &g->allgc; *p != o; p = &(*p)->next)  TODO(snake): figure out what this loop does
        /* empty */
    *p = o.next
    /* remove 'o' from 'allgc' list */
    o.next = g.finobj
    /* link it in 'finobj' list */
    g.finobj = o
    l_setbit(o.marked, FINALIZEDBIT); /* mark it as such */

# }======================================================



#
# {======================================================
# GC control
# =======================================================


#
# Set a reasonable "time" to wait before starting a new GC cycle; cycle
# will start when memory use hits threshold. (Division by 'estimate'
# should be OK: it cannot be zero (because Lua cannot even start with
# less than PAUSEADJ bytes).
def setpause(g) -> None:
    l_mem threshold, debt
    estimate = g.GCestimate / PAUSEADJ
    /* adjust 'estimate' */
    lua_assert(estimate > 0)
    threshold = (g.gcpause < MAX_LMEM / estimate) /* overflow? */
    ? estimate * g.gcpause /* no overflow */
    super().__init__()  # was a C++ initializer list: MAX_LMEM;  /* overflow; truncate to maximum */
    debt = gettotalbytes(g) - threshold
    luaE_setdebt(g, debt)


#
# Enter first sweep phase.
# The call to 'sweeptolive' makes pointer point to an object inside
# the list (instead of to the header), so that the real sweep do not
# need to skip objects created between "now" and the start of the real
# sweep.
# Returns how many objects it swept.
def entersweep(L) -> "int":
    g = G(L)
    n = 0
    g.gcstate = GCSswpallgc
    lua_assert(g.sweepgc == None)
    g.sweepgc = sweeptolive(L, g.allgc, n)
    return n


def luaC_freeallobjects(L) -> None:
    g = G(L)
    separatetobefnz(g, 1); /* separate all objects with finalizers */
    lua_assert(g.finobj == None)
    callallpendingfinalizers(L, 0)
    lua_assert(g.tobefnz == None)
    g.currentwhite = WHITEBITS
    /* self "white" makes all objects look dead */
    g.gckind = KGC_NORMAL
    sweepwholelist(L, g.finobj)
    sweepwholelist(L, g.allgc)
    sweepwholelist(L, g.fixedgc); /* collect fixed objects */
    lua_assert(g.strt.nuse == 0)


def atomic(L) -> "l_mem":
    g = G(L)
    work: "l_mem" = None
    GCObject *origweak, *origall
    grayagain = g.grayagain
    /* save original list */
    lua_assert(g.ephemeron == None and g.weak == None)
    lua_assert(not iswhite(g.mainthread))
    g.gcstate = GCSinsideatomic
    g.GCmemtrav = 0
    /* start counting work */
    markobject(g, L); /* mark running thread */
    # registry and global metatables may be changed by API
    markvalue(g, g.l_registry)
    markmt(g); /* mark global metatables */
    # remark occasional upvalues of (maybe) dead threads
    remarkupvals(g)
    propagateall(g); /* propagate changes */
    work = g.GCmemtrav; /* stop counting (do not recount 'grayagain') */
    g.gray = grayagain
    propagateall(g); /* traverse 'grayagain' list */
    g.GCmemtrav = 0
    /* restart counting */
    convergeephemerons(g)
    # at this point, all strongly accessible objects are marked.
    # Clear values from weak tables, before checking finalizers
    clearvalues(g, g.weak, None)
    clearvalues(g, g.allweak, None)
    origweak = g.weak
    origall = g.allweak
    work += g.GCmemtrav; /* stop counting (objects being finalized) */
    separatetobefnz(g, 0); /* separate objects to be finalized */
    g.gcfinnum = 1
    /* there may be objects to be finalized */
    markbeingfnz(g); /* mark objects that will be finalized */
    propagateall(g); /* remark, to propagate 'resurrection' */
    g.GCmemtrav = 0
    /* restart counting */
    convergeephemerons(g)
    # at this point, all resurrected objects are marked.
    # remove dead objects from weak tables
    clearkeys(g, g.ephemeron, None); /* clear keys from all ephemeron tables */
    clearkeys(g, g.allweak, None); /* clear keys from all 'allweak' tables */
    # clear values from resurrected weak tables
    clearvalues(g, g.weak, origweak)
    clearvalues(g, g.allweak, origall)
    luaS_clearcache(g)
    g.currentwhite = cast_byte(otherwhite(g)); /* flip current white */
    work += g.GCmemtrav
    /* complete counting */
    return work
    /* estimate of memory marked by 'atomic' */


def sweepstep(L, g, nextstate, nextlist) -> "lu_mem":
    if g.sweepgc:
        olddebt = g.GCdebt
        g.sweepgc = sweeplist(L, g.sweepgc, GCSWEEPMAX)
        g.GCestimate += g.GCdebt - olddebt
        /* update estimate */
        if g.sweepgc:
            /* is there still something to sweep? */
        return (GCSWEEPMAX * GCSWEEPCOST)
    # else enter next state
    g.gcstate = nextstate
    g.sweepgc = nextlist
    return 0


def singlestep(L) -> "lu_mem":
    g = G(L)
    match g.gcstate:
        case GCSpause:
            g.GCmemtrav = g.strt.size * len(GCObject*)
            restartcollection(g)
            g.gcstate = GCSpropagate
            return g.GCmemtrav
        case GCSpropagate:
            g.GCmemtrav = 0
            lua_assert(g.gray)
            propagatemark(g)
            if g.gray == None:
                /* no more gray objects? */
            g.gcstate = GCSatomic
            /* finish propagate phase */
            return g.GCmemtrav
            /* memory traversed in self step */
        case GCSatomic:
            work: "lu_mem" = None
            sw: "int" = None
            propagateall(g); /* make sure gray list is empty */
            work = atomic(L); /* work is what was traversed by 'atomic' */
            sw = entersweep(L)
            g.GCestimate = gettotalbytes(g); /* first estimate */
            return work + sw * GCSWEEPCOST
        case GCSswpallgc:
            { /* sweep "regular" objects */
        return sweepstep(L, g, GCSswpfinobj, g.finobj)
    case GCSswpfinobj:
        { /* sweep objects with finalizers */
    return sweepstep(L, g, GCSswptobefnz, g.tobefnz)
case GCSswptobefnz:
    { /* sweep objects to be finalized */
return sweepstep(L, g, GCSswpend, None)
case GCSswpend:
    { /* finish sweeps */
makewhite(g, g.mainthread); /* sweep main thread */
checkSizes(L, g)
g.gcstate = GCScallfin
return 0
case GCScallfin:
    { /* call remaining finalizers */
if g.tobefnz and g.gckind != KGC_EMERGENCY:
    n = runafewfinalizers(L)
    return (n * GCFINALIZECOST)
else:
    { /* emergency mode or no more finalizers */
g.gcstate = GCSpause
/* finish collection */
return 0
case _:
    lua_assert(0)
    return 0


#
# advances the garbage collector until it reaches a state allowed
# by 'statemask'
def luaC_runtilstate(L, statesmask) -> None:
    g = G(L)
    while not testbit(statesmask, g.gcstate):
        singlestep(L)


#
# get GC debt and convert it from Kb to 'work units' (avoid zero debt
# and overflows)
def getdebt(g) -> "l_mem":
    debt = g.GCdebt
    stepmul = g.gcstepmul
    debt = (debt / STEPMULADJ) + 1
    debt = (debt < MAX_LMEM / stepmul) ? debt * stepmul : MAX_LMEM
    return debt

#
# performs a basic GC step when collector is running
def luaC_step(L) -> None:
    g = G(L)
    debt = getdebt(g); /* GC deficit (be paid now) */
    if not g.gcrunning:
        { /* not running? */
    luaE_setdebt(g, -GCSTEPSIZE * 10); /* avoid being called too often */
    return
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { /* repeat until pause or enough "credit" (negative debt) */
work = singlestep(L); /* perform one single step */
debt -= work
if not (debt > -GCSTEPSIZE and g.gcstate != GCSpause): break  # end of do-while
if g.gcstate == GCSpause:
    setpause(g); /* pause until next cycle */
else:
    debt = (debt / g.gcstepmul) * STEPMULADJ; /* convert 'work units' to Kb */
    luaE_setdebt(g, debt)
    runafewfinalizers(L)


#
# Performs a full GC cycle; if 'isemergency', set a flag to avoid
# some operations which could change the interpreter state in some
# unexpected ways (running finalizers and shrinking some structures).
# Before running the collection, check 'keepinvariant'; if it is true,
# there may be some objects marked as black, so the collector has
# to sweep all objects to turn them back to white (as white has not
# changed, nothing will be collected).
def luaC_fullgc(L, isemergency) -> None:
    g = G(L)
    lua_assert(g.gckind == KGC_NORMAL)
    if isemergency:
        g.gckind = KGC_EMERGENCY
        /* set flag */
    if keepinvariant(g):
        { /* black objects? */
    entersweep(L); /* sweep everything to turn them back to white */
# finish any pending sweep phase to start a new cycle
luaC_runtilstate(L, bitmask(GCSpause))
luaC_runtilstate(L, ~bitmask(GCSpause)); /* start collection */
luaC_runtilstate(L, bitmask(GCScallfin)); /* run up to finalizers */
# estimate must be correct after a full GC cycle
lua_assert(g.GCestimate == gettotalbytes(g))
luaC_runtilstate(L, bitmask(GCSpause)); /* finish collection */
g.gckind = KGC_NORMAL
setpause(g)

# }======================================================
