# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtadvvars.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtadvvars.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtadvvars.h
#
# Abstract : Basic Particle Engine in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#


# #ifndef PRTADVVARS_HDR  (preprocessor? i barely know her)
PRTADVVARS_HDR = True

import rwcore  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI

from rpprtadv import *  # noqa: F403 (it is fine)

#
#
#


RPPRTADVPROP = lambda _ptr, _offset: None
(((_ptr)) + (_offset))

CONSTRPPRTADVPROP = lambda _ptr, _offset: None
(((_ptr)) + (_offset))

RPPRTADVATOMICPROP = lambda _ptr, _offset: None
(*(((_ptr)) + (_offset)))

CONSTRPPRTADVATOMICPROP = lambda _ptr, _offset: None
(*(((_ptr)) + (_offset)))


#
#
#

RpPrtAdvGlobalVars = struct RpPrtAdvGlobalVars

@dataclass  # was a struct
class RpPrtAdvGlobalVars:
    self.engineOffset: "RwInt32" = None
    /* Offset into global data */
    self.atmOffset: "RwInt32" = None
    /* Offset into global data */

    # Offset cache

    self.emtPropTabCurr: "RpPrtStdPropertyTable" = None
    self.prtPropTabCurr: "RpPrtStdPropertyTable" = None
    self.emtPropTab2: "RpPrtStdPropertyTable" = None

    self.offsetEmtStd: "RwInt32" = None
    self.offsetEmtPrtCol: "RwInt32" = None
    self.offsetEmtPrtTex: "RwInt32" = None
    self.offsetEmtPrtSize: "RwInt32" = None
    self.offsetEmtPTank: "RwInt32" = None
    self.offsetEmtPrtOffset: "RwInt32" = None
    self.offsetEmtPrtChain: "RwInt32" = None
    self.offsetEmtPrtEmitter: "RwInt32" = None
    self.offsetEmtStd2: "RwInt32" = None
    self.offsetEmtPrtMultiCol: "RwInt32" = None
    self.offsetEmtPrtMultiTex: "RwInt32" = None
    self.offsetEmtPrtMultiTexStep: "RwInt32" = None
    self.offsetEmtPrtMultiSize: "RwInt32" = None

    self.offsetPrtPos: "RwInt32" = None
    self.offsetPrtStd: "RwInt32" = None
    self.offsetPrtCol: "RwInt32" = None
    self.offsetPrtTex: "RwInt32" = None
    self.offsetPrtSize: "RwInt32" = None
    self.offsetPrtVel: "RwInt32" = None
    self.offsetPrtTime: "RwInt32" = None
    self.offsetPrtChain: "RwInt32" = None
    self.offsetPrtEmitter: "RwInt32" = None
    self.offsetPrtMultiCol: "RwInt32" = None
    self.offsetPrtMultiTex: "RwInt32" = None
    self.offsetPrtMultiTexStep: "RwInt32" = None
    self.offsetPrtMultiSize: "RwInt32" = None

    self.offsetEmtPtList: "RwInt32" = None
    self.offsetEmtCircle: "RwInt32" = None
    self.offsetEmtSphere: "RwInt32" = None

    self.idxPrtPos: "RwInt32" = None
    self.idxPrtStd: "RwInt32" = None
    self.idxPrtCol: "RwInt32" = None
    self.idxPrtTex: "RwInt32" = None
    self.idxPrtSize: "RwInt32" = None
    self.idxPrtVel: "RwInt32" = None
    self.idxPrtTime: "RwInt32" = None
    self.idxPrtChain: "RwInt32" = None
    self.idxPrtEmitter: "RwInt32" = None
    self.idxPrtMultiCol: "RwInt32" = None
    self.idxPrtMultiTex: "RwInt32" = None
    self.idxPrtMultiSize: "RwInt32" = None


rpPrtAdvGlobals: "RpPrtAdvGlobalVars" = None

#
#
#

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    extern RpPrtStdEmitter *
    _rpPrtAdvEmitterGetPropOffset(RpPrtStdEmitter * emt)


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif /* PRTADVVARS_HDR */
