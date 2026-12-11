# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/struct.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/struct.c` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# START OF STRUCT.REN

# #ifdef PREFIX  (preprocessor? i barely know her)
PASTE = lambda A, B: A ## B
XPASTE = lambda A, B: PASTE(A, B)
# #ifdef __R5900__
XPREFIX = lambda WORD, PR: XPASTE(PR,WORD)
# #else /* __R5900__ */
XPREFIX = lambda WORD, PR: XPASTE(_Pro, XPASTE(PR, WORD))
# #endif /* __R5900__ */
SCOPE = lambda WORD: XPREFIX(WORD, PREFIX)
# Convience defines
SB = SCOPE(sb)
EDGE = SCOPE(edge)
# #else /* PREFIX */
# Old behavior
SCOPE = lambda WORD: WORD
# #endif /* PREFIX */

# provide default implementations of all macros
# #ifndef INTERP_COUNT_REALP
INTERP_COUNT_REALP = 0
# #endif
# #ifndef INTERP_COUNT_REAL
INTERP_COUNT_REAL = 0
# #endif
# #ifndef INTERP_COUNT_FIXED
INTERP_COUNT_FIXED = 0
# #endif
# #if INTERP_COUNT_REALP > 0
# #ifndef INTERP_Q
INTERP_Q = True
# #endif
# #endif

# #ifndef TRIDECL
TRIDECL = True
# #endif

# #ifdef REALPROXY
RealProxy = RwReal
# #else
RealProxy = RwFixed
# #endif

# declare custom rasterisation structures
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    # #ifdef INTERP_Q
    q: "RwReal" = None
    # #endif
    # #if INTERP_COUNT_REALP > 0
    rp = [None] * INTERP_COUNT_REALP  # was RwReal[INTERP_COUNT_REALP]
    # #endif
    # #if INTERP_COUNT_REAL > 0
    r = [None] * INTERP_COUNT_REAL  # was RwReal[INTERP_COUNT_REAL]
    # #endif
    dummy: "int" = None
def SCOPE(arg0): ...

# #ifdef INTERP_Q
REALVECTORLEN = (1+INTERP_COUNT_REALP+INTERP_COUNT_REAL)
# #else
REALVECTORLEN = (INTERP_COUNT_REALP+INTERP_COUNT_REAL)
# #endif
# typedef union
if True:  # scoped block (python does not have those, so here is an if)
    all = [None] * REALVECTORLEN+1  # was RwReal[REALVECTORLEN+1]
    SCOPEpart
def SCOPE(arg0): ...

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    # #if INTERP_COUNT_REALP > 0
    rp = [None] * INTERP_COUNT_REALP  # was RealProxy[INTERP_COUNT_REALP]
    # #endif
    # #if INTERP_COUNT_REAL > 0
    r = [None] * INTERP_COUNT_REAL  # was RealProxy[INTERP_COUNT_REAL]
    # #endif
    dummy: "int" = None
def SCOPE(arg0): ...

REALVECTORPROXYLEN = (INTERP_COUNT_REALP+INTERP_COUNT_REAL)
# typedef union
if True:  # scoped block (python does not have those, so here is an if)
    all = [None] * REALVECTORPROXYLEN+1  # was RealProxy[REALVECTORPROXYLEN+1]
    SCOPEpart
def SCOPE(arg0): ...

FIXEDVECTORLEN = (INTERP_COUNT_FIXED)
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    all = [None] * FIXEDVECTORLEN+1  # was RwFixed[FIXEDVECTORLEN+1]
def SCOPE(arg0): ...

# typedef struct SCOPE(edgeBlocktag)
if True:  # scoped block (python does not have those, so here is an if)
    RwReal x,dxdy
    y: "RwReal" = None
    dy: "RwReal" = None
    dfy: "RwFixed" = None

    SCOPEv
    SCOPEdvdy

    SCOPEfv
    SCOPEdfvdy
def SCOPE(arg0): ...

# typedef struct SCOPE(scanBlocktag)
if True:  # scoped block (python does not have those, so here is an if)
    RwFixed left,dleft,right,dright

    # interpolated interior values
    SCOPEv
    SCOPEdvdx
    SCOPEdvdy

    # intra-segment interpolators (fixedpoint)
    SCOPEseg_v
    SCOPEseg_dvdx
    seg_round = [None] * INTERP_COUNT_REALP+1  # was RwFixed[INTERP_COUNT_REALP+1]

    SCOPEseg_fv
    SCOPEseg_dfvdx
    SCOPEseg_dfvdy

    # #ifdef DITHER
    dithline: "long" = None
    # #endif
    # destination state
    TRIDECL
def SCOPE(arg0): ...
