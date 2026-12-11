# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/fastflit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/fastflit.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _FASTFLIT_H  (preprocessor? i barely know her)
_FASTFLIT_H = True

# #if (defined(_M_IX86) && !defined(__GNUC__))
static: "__inline" = None
def Double2int(x) -> "int":
    res: "int" = None

    __asm FLD QWord Ptr[x]
    __asm FISTP DWord Ptr[res]

    return (res)
# #else
Double2int = lambda X: ((X))
# #endif

# #if (defined(_M_IX86) && !defined(__GNUC__))
static: "__inline" = None
def Float2int(x) -> "int":
    res: "int" = None

    __asm FLD DWord Ptr[x]
    __asm FISTP DWord Ptr[res]

    return (res)
# #else
Float2int = lambda X: ((X))
# #endif

# #if (defined(_M_IX86) && !defined(__GNUC__))
# Warning: Only use where no other fpu stuff happens

static: "__inline" = None
def startRcip(x) -> None:
    one = 1.0

    __asm FLD DWord Ptr[one]
    __asm FDIV DWord Ptr[x]

static: "__inline" = None
def endRcip() -> "float":
    res: "float" = None

    __asm FSTP DWord Ptr[res]

    return (res)
# #else
static: "__inline" = None
def startRcip(x) -> None:
    pass  # TODO(snake): port the rest of this
    # x64: use division instead

static: "__inline" = None
def endRcip() -> "float":
    return 0.0  # placeholder
# #endif

# An alternate float to int

# This has a limited bit count 22, so watch out in FLOAT2FIX etc
AltFloat2int = lambda A: (((IntAdjTmp=((A)+12582912.0))),(*(IntAdjTmp)-0x4b400000))

# A table based reciprocal

RECIPRES = 14

# #if (RECIPRES > 23)
# #error Only 23 bits of mantissa are avaliable for reciprocal table
# #endif /* (RECIPRES > 23) */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    _rw4reciptable = [None] * 1<<(RECIPRES)  # was int[1<<(RECIPRES)]

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# We use add here so that if the mantissa was 1.0, we can bump the exp
TableRecip = lambda DST, SRC: None
*(unsigned int*)&(DST) = \
_rw4reciptable[(((*(unsigned int *)&(SRC))&0x007fffff)>>(23-RECIPRES))] \
+ (0x7e800000 - ((*(unsigned int*)&(SRC))&0xff800000))

# #endif /* _FASTFLIT_H */
