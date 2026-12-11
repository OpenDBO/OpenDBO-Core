# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/pptank.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/pptank.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     ptank.h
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

# #ifndef PTANK_HDR  (preprocessor? i barely know her)
PTANK_HDR = True

import rwcore  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)

#
#
#

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # 

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankCtor(RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankDtor(RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankClone(RpPrtStdEmitterPTank *dstEmtPTank, RpPrtStdEmitterPTank *srcEmtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankGetDataPtr(RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankCreateDataPtr(RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankStreamRead(RwStream *stream, RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitterPTank *
    _rpPrtStdPTankStreamWrite(RwStream *stream, RpPrtStdEmitterPTank *emtPTank)

    RwInt32: "extern" = None
    _rpPrtStdPTankStreamGetSize(RpPrtStdEmitterPTank *emtPTank)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterDestroyPTank(RpPrtStdEmitter *prtEmt)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */


# #endif /* PTANK_HDR */
