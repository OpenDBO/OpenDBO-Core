# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtemt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtemt.h` (87 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtemt.h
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

# #ifndef PRTEMT_HDR  (preprocessor? i barely know her)
PRTEMT_HDR = True

import rwcore  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI

from rpprtadv import *  # noqa: F403 (it is fine)



#
#
#
#



#
#
#
#

#
#
#
#

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # 


    extern RpPrtStdPropertyTable *
    _rpPrtStdEmitterStandardPropertyTableCreate( void )

    extern RpPrtStdPropertyTable *
    _rpPrtStdParticleStandardPropertyTableCreate( void )

    # From prtstd/emitter.h
    extern RpPrtStdEmitter *
    _rpPrtStdEmitterUpdate(RpAtomic *atomic, RpPrtStdEmitter *prtEmt, void *data)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterGetPropOffset(RpPrtStdEmitter *emt)


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */


# #endif /* PRTEMT_HDR */
