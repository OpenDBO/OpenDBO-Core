# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/llex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/llex.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: llex.h,v 1.78 2014/10/29 15:38:24 roberto Exp $
# Lexical Analyzer
# See Copyright Notice in lua.h

# #ifndef llex_h  (preprocessor? i barely know her)
llex_h = True

from lobject import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


FIRST_RESERVED = 257


# #if !defined(LUA_ENV)
LUA_ENV = "_ENV"
# #endif


#
# WARNING: if you change the order of this enumeration,
# grep "ORDER RESERVED"
class RESERVED(IntEnum):
    # terminal symbols denoted by reserved words
    TK_AND = FIRST_RESERVED
    TK_BREAK = auto()
    TK_DO = auto()
    TK_ELSE = auto()
    TK_ELSEIF = auto()
    TK_END = auto()
    TK_FALSE = auto()
    TK_FOR = auto()
    TK_FUNCTION = auto()
    TK_GOTO = auto()
    TK_IF = auto()
    TK_IN = auto()
    TK_LOCAL = auto()
    TK_NIL = auto()
    TK_NOT = auto()
    TK_OR = auto()
    TK_REPEAT = auto()
    TK_RETURN = auto()
    TK_THEN = auto()
    TK_TRUE = auto()
    TK_UNTIL = auto()
    TK_WHILE = auto()
    # other terminal symbols
    TK_IDIV = auto()
    TK_CONCAT = auto()
    TK_DOTS = auto()
    TK_EQ = auto()
    TK_GE = auto()
    TK_LE = auto()
    TK_NE = auto()
    TK_SHL = auto()
    TK_SHR = auto()
    TK_DBCOLON = auto()
    TK_EOS = auto()
    TK_FLT = auto()
    TK_INT = auto()
    TK_NAME = auto()
    TK_STRING = auto()

# number of reserved words
NUM_RESERVED = (cast(int, TK_WHILE-FIRST_RESERVED+1))


# typedef union  (no idea what this block is)
if True:
    r: "lua_Number" = None
    i: "lua_Integer" = None
    ts: "TString" = None
/* semantics information */


@dataclass  # was a struct
class Token:
    self.token: "int" = None
    self.seminfo: "SemInfo" = None


# state of the lexer plus state of the parser when shared by all
# functions
@dataclass  # was a struct
class LexState:
    int current; /* current character (charint) */
    self.linenumber: "int" = None
    /* input line counter */
    self.lastline: "int" = None
    /* line of last token 'consumed' */
    self.t: "Token" = None
    /* current token */
    self.lookahead: "Token" = None
    /* look ahead token */
    struct FuncState *fs; /* current function (parser) */
    struct lua_State *L
    self.z: "ZIO" = None
    /* input stream */
    self.buff: "Mbuffer" = None
    /* buffer for tokens */
    self.h: "Table" = None
    /* to avoid collection/reuse strings */
    struct Dyndata *dyd
    /* dynamic structures used by the parser */
    self.source: "TString" = None
    /* current source name */
    self.envn: "TString" = None
    /* environment variable name */
    self.decpoint: "char" = None
    /* locale decimal point */


def luaX_init(L) -> "LUAI_FUNC void": ...
def luaX_setinput(L, ls, z, source, firstchar) -> "LUAI_FUNC void": ...
def luaX_newstring(ls, str, l) -> "LUAI_FUNC TString": ...
def luaX_next(ls) -> "LUAI_FUNC void": ...
def luaX_lookahead(ls) -> "LUAI_FUNC int": ...
def luaX_syntaxerror(ls, s) -> "LUAI_FUNC l_noret": ...
def luaX_token2str(ls, token) -> "LUAI_FUNC const char": ...


# #endif
