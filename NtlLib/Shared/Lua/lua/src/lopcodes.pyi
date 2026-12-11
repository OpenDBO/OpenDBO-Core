# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lopcodes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lopcodes.h` (296 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lopcodes.h,v 1.148 2014/10/25 11:50:46 roberto Exp $
# Opcodes for Lua virtual machine
# See Copyright Notice in lua.h

# #ifndef lopcodes_h  (preprocessor? i barely know her)
lopcodes_h = True

from llimits import *  # noqa: F403 (it is fine)


# ===========================================================================
# We assume that instructions are unsigned numbers.
# All instructions have an opcode in the first 6 bits.
# Instructions can have the following fields:
# 'A' : 8 bits
# 'B' : 9 bits
# 'C' : 9 bits
# 'Ax' : 26 bits ('A', 'B', and 'C' together)
# 'Bx' : 18 bits ('B' and 'C' together)
# 'sBx' : signed Bx
#
# A signed argument is represented in excess K; that is, the number
# value is the unsigned value minus K. K is exactly the maximum value
# for that argument (so that -max is represented by 0, and +max is represented by 2*max), which is half the maximum for the corresponding
# unsigned argument.
# ===========================================================================


class OpMode(IntEnum):
    iABC = auto()
    iABx = auto()
    iAsBx = auto()
    iAx = auto()


#
# size and position of opcode arguments.
SIZE_C = 9
SIZE_B = 9
SIZE_Bx = (SIZE_C + SIZE_B)
SIZE_A = 8
SIZE_Ax = (SIZE_C + SIZE_B + SIZE_A)

SIZE_OP = 6

POS_OP = 0
POS_A = (POS_OP + SIZE_OP)
POS_C = (POS_A + SIZE_A)
POS_B = (POS_C + SIZE_C)
POS_Bx = POS_C
POS_Ax = POS_A


#
# limits for opcode arguments.
# we use (signed) int to manipulate most arguments,
# so they must fit in LUAI_BITSINT-1 bits (-1 for sign)
# #if SIZE_Bx < LUAI_BITSINT-1
MAXARG_Bx = ((1<<SIZE_Bx)-1)
MAXARG_sBx = (MAXARG_Bx>>1) /* 'sBx' is signed */
# #else
MAXARG_Bx = MAX_INT
MAXARG_sBx = MAX_INT
# #endif

# #if SIZE_Ax < LUAI_BITSINT-1
MAXARG_Ax = ((1<<SIZE_Ax)-1)
# #else
MAXARG_Ax = MAX_INT
# #endif


MAXARG_A = ((1<<SIZE_A)-1)
MAXARG_B = ((1<<SIZE_B)-1)
MAXARG_C = ((1<<SIZE_C)-1)


# creates a mask with 'n' 1 bits at position 'p'
MASK1 = lambda n,p: ((~((~(Instruction)0)<<(n)))<<(p))

# creates a mask with 'n' 0 bits at position 'p'
MASK0 = lambda n,p: (~MASK1(n,p))

#
# the following macros help to manipulate instructions

GET_OPCODE = lambda i: (cast(OpCode, ((i)>>POS_OP) & MASK1(SIZE_OP,0)))
SET_OPCODE = lambda i,o: ((i) = (((i)&MASK0(SIZE_OP,POS_OP)) |
((cast(Instruction, o)<<POS_OP)&MASK1(SIZE_OP,POS_OP))))

getarg = lambda i,pos,size: (cast(int, ((i)>>pos) & MASK1(size,0)))
setarg = lambda i,v,pos,size: ((i) = (((i)&MASK0(size,pos)) |
((cast(Instruction, v)<<pos)&MASK1(size,pos))))

GETARG_A = lambda i: getarg(i, POS_A, SIZE_A)
SETARG_A = lambda i,v: setarg(i, v, POS_A, SIZE_A)

GETARG_B = lambda i: getarg(i, POS_B, SIZE_B)
SETARG_B = lambda i,v: setarg(i, v, POS_B, SIZE_B)

GETARG_C = lambda i: getarg(i, POS_C, SIZE_C)
SETARG_C = lambda i,v: setarg(i, v, POS_C, SIZE_C)

GETARG_Bx = lambda i: getarg(i, POS_Bx, SIZE_Bx)
SETARG_Bx = lambda i,v: setarg(i, v, POS_Bx, SIZE_Bx)

GETARG_Ax = lambda i: getarg(i, POS_Ax, SIZE_Ax)
SETARG_Ax = lambda i,v: setarg(i, v, POS_Ax, SIZE_Ax)

GETARG_sBx = lambda i: (GETARG_Bx(i)-MAXARG_sBx)
SETARG_sBx = lambda i,b: SETARG_Bx((i),cast(unsigned int, (b)+MAXARG_sBx))


CREATE_ABC = lambda o,a,b,c: ((cast(Instruction, o)<<POS_OP)
| (cast(Instruction, a)<<POS_A) \
| (cast(Instruction, b)<<POS_B) \
| (cast(Instruction, c)<<POS_C))

CREATE_ABx = lambda o,a,bc: ((cast(Instruction, o)<<POS_OP)
| (cast(Instruction, a)<<POS_A) \
| (cast(Instruction, bc)<<POS_Bx))

CREATE_Ax = lambda o,a: ((cast(Instruction, o)<<POS_OP)
| (cast(Instruction, a)<<POS_Ax))


#
# Macros to operate RK indices

# this bit 1 means constant (0 means register)
BITRK = (1 << (SIZE_B - 1))

# test whether value is a constant
ISK = lambda x: ((x) & BITRK)

# gets the index of the constant
INDEXK = lambda r: ((r) & ~BITRK)

MAXINDEXRK = (BITRK - 1)

# code a constant index as a RK value
RKASK = lambda x: ((x) | BITRK)


#
# invalid register that fits in 8 bits
NO_REG = MAXARG_A


#
# R(x) - register
# Kst(x) - constant (in constant table)
# RK(x) == if ISK(x) then Kst(INDEXK(x)) else R(x)


#
# grep "ORDER OP" if you change these enums

# typedef enum  (no idea what this block is)
if True:
    # ----------------------------------------------------------------------
    # name		args	description
    # ------------------------------------------------------------------------
    OP_MOVE,/* A B R(A) := R(B) */
    OP_LOADK,/* A Bx R(A) := Kst(Bx) */
    OP_LOADKX,/* A R(A) := Kst(extra arg) */
    OP_LOADBOOL,/* A B C R(A) := B; if pc += 1 */
    OP_LOADNIL,/* A B R(A), R(A+1), ..., R(A+B) := nil */
    OP_GETUPVAL,/* A B R(A) := UpValue[B] */

    OP_GETTABUP,/* A B C R(A) := UpValue[B][RK(C)] */
    OP_GETTABLE,/* A B C R(A) := R(B)[RK(C)] */

    OP_SETTABUP,/* A B C UpValue[A][RK(B)] := RK(C) */
    OP_SETUPVAL,/* A B UpValue[B] := R(A) */
    OP_SETTABLE,/* A B C R(A)[RK(B)] := RK(C) */

    OP_NEWTABLE,/* A B C R(A) := [] (size = B,C) */

    OP_SELF,/* A B C R(A+1) := R(B); R(A) := R(B)[RK(C)] */

    OP_ADD,/* A B C R(A) := RK(B) + RK(C) */
    OP_SUB,/* A B C R(A) := RK(B) - RK(C) */
    OP_MUL,/* A B C R(A) := RK(B) * RK(C) */
    OP_MOD,/* A B C R(A) := RK(B) % RK(C) */
    OP_POW,/* A B C R(A) := RK(B) ^ RK(C) */
    OP_DIV,/* A B C R(A) := RK(B) / RK(C) */
    OP_IDIV,/* A B C R(A) := RK(B)  # RK(C)				*/
    OP_BAND,/* A B C R(A) := RK(B) & RK(C) */
    OP_BOR,/* A B C R(A) := RK(B) | RK(C) */
    OP_BXOR,/* A B C R(A) := RK(B) ~ RK(C) */
    OP_SHL,/* A B C R(A) := RK(B) << RK(C) */
    OP_SHR,/* A B C R(A) := RK(B) >> RK(C) */
    OP_UNM,/* A B R(A) := -R(B) */
    OP_BNOT,/* A B R(A) := ~R(B) */
    OP_NOT,/* A B R(A) := not R(B) */
    OP_LEN,/* A B R(A) := length of R(B) */

    OP_CONCAT,/* A B C R(A) := R(B).. ... ..R(C) */

    OP_JMP,/* A sBx pc+=sBx; if close all upvalues >= R(A - 1) */
    OP_EQ,/* A B C if ((RK(B) == RK(C)) ~= A) then pc += 1 */
    OP_LT,/* A B C if ((RK(B) < RK(C)) ~= A) then pc += 1 */
    OP_LE,/* A B C if ((RK(B) <= RK(C)) ~= A) then pc += 1 */

    OP_TEST,/* A C if not (R(A) <=> C) then pc += 1 */
    OP_TESTSET,/* A B C if (R(B) <=> C) then R(A) := Relse pc += 1 */

    OP_CALL,/* A B C R(A), ... ,R(A+C-2) := R(R(A+1), ... ,R(A+B-1)) */
    OP_TAILCALL,/* A B C return R(R(A+1), ... ,R(A+B-1)) */
    OP_RETURN,/* A B return R(A), ... ,R(A+B-2) (see note) */

    OP_FORLOOP,/* A sBx R(A)+=R(A+2)
    if R(A) <?= R(A+1) then
    OP_FORPREP,/* A sBx R(A)-=R(A+2); pc+=sBx */

    OP_TFORCALL,/* A C R(A+3), ... ,R(A+2+C) := R(R(A+1), R(A+2)); */
    OP_TFORLOOP,/* A sBx if R(A+1) ~= nil then

    OP_SETLIST,/* A B C R(A)[(C-1)*FPF+i] := R(A+i), 1 <= i <= B */

    OP_CLOSURE,/* A Bx R(A) := closure(KPROTO[Bx]) */

    OP_VARARG,/* A B R(A), R(A+1), ..., R(A+B-2) = vararg */

    OP_EXTRAARG/* Ax extra argument for previous opcode */


NUM_OPCODES = (cast(int, OP_EXTRAARG) + 1)



# ===========================================================================
# Notes:
# (*) In OP_CALL, if (B == 0) then B = top. If (C == 0), then 'top' is
# set to last_result+1, so next open instruction (OP_CALL, OP_RETURN, OP_SETLIST) may use 'top'.
#
# (*) In OP_VARARG, if (B == 0) then use actual number of varargs and
# set top (like in OP_CALL with C == 0).
#
# (*) In OP_RETURN, if (B == 0) then return up to 'top'.
#
# (*) In OP_SETLIST, if (B == 0) then B = 'top'; if (C == 0) then next
# 'instruction' is EXTRAARG(real C).
#
# (*) In OP_LOADKX, the next 'instruction' is always EXTRAARG.
#
# (*) For comparisons, A specifies what condition the test should accept
# (true or false).
#
# (*) All 'skips' (pc++) assume that next instruction is a jump.
#
# ===========================================================================


#
# masks for instruction properties. The format is:
# bits 0-1: op mode
# bits 2-3: C arg mode
# bits 4-5: B arg mode
# bit 6: instruction set register A
# bit 7: operator is a test (next instruction must be a jump)

class OpArgMask(IntEnum):
    OpArgN = auto()
    /* argument is not used */ = auto()
    OpArgU = auto()
    /* argument is used */ = auto()
    OpArgR = auto()
    /* argument is a register or a jump offset */ = auto()
    OpArgK   /* argument is a constant or register/constant */ = auto()

LUAI_DDEC const lu_byte luaP_opmodes[NUM_OPCODES]

getOpMode = lambda m: (cast(enum OpMode, luaP_opmodes[m] & 3))
getBMode = lambda m: (cast(enum OpArgMask, (luaP_opmodes[m] >> 4) & 3))
getCMode = lambda m: (cast(enum OpArgMask, (luaP_opmodes[m] >> 2) & 3))
testAMode = lambda m: (luaP_opmodes[m] & (1 << 6))
testTMode = lambda m: (luaP_opmodes[m] & (1 << 7))


LUAI_DDEC const char *const luaP_opnames[NUM_OPCODES+1]
/* opcode names */


# number of list items to accumulate before a SETLIST instruction
LFIELDS_PER_FLUSH = 50


# #endif
