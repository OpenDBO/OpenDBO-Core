# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lgc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lgc.h` (139 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lgc.h,v 2.86 2014/10/25 11:50:46 roberto Exp $
# Garbage Collector
# See Copyright Notice in lua.h

# #ifndef lgc_h  (preprocessor? i barely know her)
lgc_h = True


from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)

#
# Collectable objects may have one of three colors: white, which
# means the object is not marked; gray, which means the
# object is marked, but its references may be not marked; and
# black, which means that the object and all its references are marked.
# The main invariant of the garbage collector, while marking objects,
# is that a black object can never point to a white one. Moreover,
# any gray object must be in a "gray list" (gray, grayagain, weak,
# allweak, ephemeron) so that it can be visited again before finishing
# the collection cycle. These lists have no meaning when the invariant
# is not being enforced (e.g., sweep phase).



# how much to allocate before next GC step
# #if !defined(GCSTEPSIZE)
# ~100 small strings
GCSTEPSIZE = (cast_int(100 * len(TString)))
# #endif


#
# Possible states of the Garbage Collector
GCSpropagate = 0
GCSatomic = 1
GCSswpallgc = 2
GCSswpfinobj = 3
GCSswptobefnz = 4
GCSswpend = 5
GCScallfin = 6
GCSpause = 7


issweepphase = lambda g: None
(GCSswpallgc <= (g).gcstate and (g).gcstate <= GCSswpend)


#
# macro to tell when main invariant (white objects cannot point to black
# ones) must be kept. During a collection, the sweep
# phase may break the invariant, as objects turned white may point to
# still-black objects. The invariant is restored when sweep ends and
# all objects are white again.

keepinvariant = lambda g: ((g).gcstate <= GCSatomic)


#
# some useful bit tricks
resetbits = lambda x,m: ((x) &= cast(lu_byte, ~(m)))
setbits = lambda x,m: ((x) |= (m))
testbits = lambda x,m: ((x) & (m))
bitmask = lambda b: (1<<(b))
bit2mask = lambda b1,b2: (bitmask(b1) | bitmask(b2))
l_setbit = lambda x,b: setbits(x, bitmask(b))
resetbit = lambda x,b: resetbits(x, bitmask(b))
testbit = lambda x,b: testbits(x, bitmask(b))


# Layout for bit use in 'marked' field:
WHITE0BIT = 0 /* object is white (type 0) */
WHITE1BIT = 1 /* object is white (type 1) */
BLACKBIT = 2 /* object is black */
FINALIZEDBIT = 3 /* object has been marked for finalization */
# bit 7 is currently used by tests (luaL_checkmemory)

WHITEBITS = bit2mask(WHITE0BIT, WHITE1BIT)


iswhite = lambda x: testbits((x).marked, WHITEBITS)
isblack = lambda x: testbit((x).marked, BLACKBIT)
isgray = lambda x: /* neither white nor black */
(not testbits((x).marked, WHITEBITS | bitmask(BLACKBIT)))

tofinalize = lambda x: testbit((x).marked, FINALIZEDBIT)

otherwhite = lambda g: ((g).currentwhite ^ WHITEBITS)
isdeadm = lambda ow,m: (not (((m) ^ WHITEBITS) & (ow)))
isdead = lambda g,v: isdeadm(otherwhite(g), (v).marked)

changewhite = lambda x: ((x).marked ^= WHITEBITS)
gray2black = lambda x: l_setbit((x).marked, BLACKBIT)

luaC_white = lambda g: cast(lu_byte, (g).currentwhite & WHITEBITS)


luaC_condGC = lambda L,c: None
luaC_checkGC = lambda L: luaC_condGC(L, luaC_step(L);)


luaC_barrier = lambda L,p,v: {
if iscollectable(v) and isblack(p) and iswhite(gcvalue(v)):
    \
luaC_barrier_(L,obj2gco(p),gcvalue(v)); }

luaC_barrierback = lambda L,p,v: {
if iscollectable(v) and isblack(p) and iswhite(gcvalue(v)):
    \
luaC_barrierback_(L,p); }

luaC_objbarrier = lambda L,p,o: {
if isblack(p) and iswhite(o):
    \
luaC_barrier_(L,obj2gco(p),obj2gco(o)); }

luaC_upvalbarrier = lambda L,uv: None
{ if (iscollectable((uv).v) and not upisopen(uv)) \
luaC_upvalbarrier_(L,uv); }

def luaC_fix(L, o) -> "LUAI_FUNC void": ...
def luaC_freeallobjects(L) -> "LUAI_FUNC void": ...
def luaC_step(L) -> "LUAI_FUNC void": ...
def luaC_runtilstate(L, statesmask) -> "LUAI_FUNC void": ...
def luaC_fullgc(L, isemergency) -> "LUAI_FUNC void": ...
def luaC_newobj(L, tt, sz) -> "LUAI_FUNC GCObject": ...
def luaC_barrier_(L, o, v) -> "LUAI_FUNC void": ...
def luaC_barrierback_(L, o) -> "LUAI_FUNC void": ...
def luaC_upvalbarrier_(L, uv) -> "LUAI_FUNC void": ...
def luaC_checkfinalizer(L, o, mt) -> "LUAI_FUNC void": ...
def luaC_upvdeccount(L, uv) -> "LUAI_FUNC void": ...


# #endif
