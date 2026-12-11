# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lcode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lcode.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lcode.h,v 1.63 2013/12/30 20:47:58 roberto Exp $
# Code generator for Lua
# See Copyright Notice in lua.h

# #ifndef lcode_h  (preprocessor? i barely know her)
lcode_h = True

from llex import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lopcodes import *  # noqa: F403 (it is fine)
from lparser import *  # noqa: F403 (it is fine)


#
# Marks the end of a patch list. It is an invalid value both as an absolute
# address, and as a list link (would link an element to itself).
NO_JUMP = (-1)


#
# grep "ORDER OPR" if you change these enums  (ORDER OP)
class BinOpr(IntEnum):
    OPR_ADD = auto()
    OPR_SUB = auto()
    OPR_MUL = auto()
    OPR_MOD = auto()
    OPR_POW = auto()
    OPR_DIV = auto()
    OPR_IDIV = auto()
    OPR_BAND = auto()
    OPR_BOR = auto()
    OPR_BXOR = auto()
    OPR_SHL = auto()
    OPR_SHR = auto()
    OPR_CONCAT = auto()
    OPR_EQ = auto()
    OPR_LT = auto()
    OPR_LE = auto()
    OPR_NE = auto()
    OPR_GT = auto()
    OPR_GE = auto()
    OPR_AND = auto()
    OPR_OR = auto()
    OPR_NOBINOPR = auto()


class UnOpr(IntEnum):
    OPR_MINUS = auto()
    OPR_BNOT = auto()
    OPR_NOT = auto()
    OPR_LEN = auto()
    OPR_NOUNOPR = auto()


getcode = lambda fs,e: ((fs).f.code[(e).u.info])

luaK_codeAsBx = lambda fs,o,A,sBx: luaK_codeABx(fs,o,A,(sBx)+MAXARG_sBx)

luaK_setmultret = lambda fs,e: luaK_setreturns(fs, e, LUA_MULTRET)

luaK_jumpto = lambda fs,t: luaK_patchlist(fs, luaK_jump(fs), t)

def luaK_codeABx(fs, o, A, Bx) -> "LUAI_FUNC int": ...
def luaK_codeABC(fs, o, A, B, C) -> "LUAI_FUNC int": ...
def luaK_codek(fs, reg, k) -> "LUAI_FUNC int": ...
def luaK_fixline(fs, line) -> "LUAI_FUNC void": ...
def luaK_nil(fs, from, n) -> "LUAI_FUNC void": ...
def luaK_reserveregs(fs, n) -> "LUAI_FUNC void": ...
def luaK_checkstack(fs, n) -> "LUAI_FUNC void": ...
def luaK_stringK(fs, s) -> "LUAI_FUNC int": ...
def luaK_intK(fs, n) -> "LUAI_FUNC int": ...
def luaK_dischargevars(fs, e) -> "LUAI_FUNC void": ...
def luaK_exp2anyreg(fs, e) -> "LUAI_FUNC int": ...
def luaK_exp2anyregup(fs, e) -> "LUAI_FUNC void": ...
def luaK_exp2nextreg(fs, e) -> "LUAI_FUNC void": ...
def luaK_exp2val(fs, e) -> "LUAI_FUNC void": ...
def luaK_exp2RK(fs, e) -> "LUAI_FUNC int": ...
def luaK_self(fs, e, key) -> "LUAI_FUNC void": ...
def luaK_indexed(fs, t, k) -> "LUAI_FUNC void": ...
def luaK_goiftrue(fs, e) -> "LUAI_FUNC void": ...
def luaK_goiffalse(fs, e) -> "LUAI_FUNC void": ...
def luaK_storevar(fs, var, e) -> "LUAI_FUNC void": ...
def luaK_setreturns(fs, e, nresults) -> "LUAI_FUNC void": ...
def luaK_setoneret(fs, e) -> "LUAI_FUNC void": ...
def luaK_jump(fs) -> "LUAI_FUNC int": ...
def luaK_ret(fs, first, nret) -> "LUAI_FUNC void": ...
def luaK_patchlist(fs, list, target) -> "LUAI_FUNC void": ...
def luaK_patchtohere(fs, list) -> "LUAI_FUNC void": ...
def luaK_patchclose(fs, list, level) -> "LUAI_FUNC void": ...
def luaK_concat(fs, l1, l2) -> "LUAI_FUNC void": ...
def luaK_getlabel(fs) -> "LUAI_FUNC int": ...
def luaK_prefix(fs, op, v, line) -> "LUAI_FUNC void": ...
def luaK_infix(fs, op, v) -> "LUAI_FUNC void": ...
def luaK_posfix(fs, op, v1, v2, line) -> "LUAI_FUNC void": ...
def luaK_setlist(fs, base, nelems, tostore) -> "LUAI_FUNC void": ...


# #endif
