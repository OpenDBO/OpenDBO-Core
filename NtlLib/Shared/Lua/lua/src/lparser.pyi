# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lparser.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lparser.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lparser.h,v 1.74 2014/10/25 11:50:46 roberto Exp $
# Lua Parser
# See Copyright Notice in lua.h

# #ifndef lparser_h  (preprocessor? i barely know her)
lparser_h = True

from llimits import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


#
# Expression descriptor

# typedef enum  (no idea what this block is)
if True:
    VVOID, /* no value */
    VNIL,
    VTRUE,
    VFALSE,
    VK, /* info = index of constant in 'k' */
    VKFLT, /* nval = numerical float value */
    VKINT, /* nval = numerical integer value */
    VNONRELOC, /* info = result register */
    VLOCAL, /* info = local register */
    VUPVAL, /* info = index of upvalue in 'upvalues' */
    VINDEXED, /* t = table register/upvalue
    idx = index R/K */
    VJMP, /* info = instruction pc */
    VRELOCABLE, /* info = instruction pc */
    VCALL, /* info = instruction pc */
    VVARARG /* info = instruction pc */


vkisvar = lambda k: (VLOCAL <= (k) and (k) <= VINDEXED)
vkisinreg = lambda k: ((k) == VNONRELOC or (k) == VLOCAL)

@dataclass  # was a struct
class expdesc:
    self.k: "expkind" = None
    # union  (no idea what this block is)
    if True:
        struct { /* for indexed variables (VINDEXED) */
        short idx; /* index (R/K) */
        lu_byte t; /* table (register or upvalue) */
        lu_byte vt; /* whether 't' is register or upvalue (VUPVAL) */
    self.info: "int" = None
    /* for generic use */
    self.nval: "lua_Number" = None
    /* for VKFLT */
    self.ival: "lua_Integer" = None
    /* for VKINT */
t: "int" = None
/* patch list of 'exit when true' */
f: "int" = None
/* patch list of 'exit when false' */


# description of active local variable
@dataclass  # was a struct
class Vardesc:
    self.idx: "short" = None
    /* variable index in stack */


# description of pending goto statements and label statements
@dataclass  # was a struct
class Labeldesc:
    self.name: "TString" = None
    /* label identifier */
    self.pc: "int" = None
    /* position in code */
    self.line: "int" = None
    /* line where it appeared */
    self.nactvar: "lu_byte" = None
    /* local level where it appears in current block */


# list of labels or gotos
@dataclass  # was a struct
class Labellist:
    self.arr: "Labeldesc" = None
    /* array */
    self.n: "int" = None
    /* number of entries in use */
    self.size: "int" = None
    /* array size */


# dynamic structures used by the parser
@dataclass  # was a struct
class Dyndata:
    struct { /* list of active local variables */
    self.arr: "Vardesc" = None
    self.n: "int" = None
    self.size: "int" = None
gt: "Labellist" = None
/* list of pending gotos */
label: "Labellist" = None
/* list of active labels */


# control of blocks
BlockCnt: "struct" = None
/* defined in lparser.c */


# state needed to generate code for a given function
@dataclass  # was a struct
class FuncState:
    self.f: "Proto" = None
    /* current function header */
    struct FuncState *prev
    /* enclosing function */
    struct LexState *ls
    /* lexical state */
    struct BlockCnt *bl
    /* chain of current blocks */
    int pc; /* next position to code (equivalent to 'ncode') */
    self.lasttarget: "int" = None
    /* 'label' of last 'jump label' */
    self.jpc: "int" = None
    /* list of pending jumps to 'pc' */
    self.nk: "int" = None
    /* number of elements in 'k' */
    self.np: "int" = None
    /* number of elements in 'p' */
    int firstlocal; /* index of first local var (in Dyndata array) */
    self.nlocvars: "short" = None
    /* number of elements in 'f->locvars' */
    self.nactvar: "lu_byte" = None
    /* number of active local variables */
    self.nups: "lu_byte" = None
    /* number of upvalues */
    self.freereg: "lu_byte" = None
    /* first free register */


def luaY_parser(L, z, buff, dyd, name, firstchar) -> "LUAI_FUNC LClosure": ...


# #endif
