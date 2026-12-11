# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/emitter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/emitter.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     emitter.h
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


# #ifndef EMITTER_HDR  (preprocessor? i barely know her)
EMITTER_HDR = True

import rwcore  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)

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

    extern RpPrtStdParticleBatch *
    _rpPrtStdParticleBatchCtor(RpPrtStdParticleBatch *prtBatch)

    extern RpPrtStdParticleBatch *
    _rpPrtStdParticleBatchDtor(RpPrtStdParticleBatch *prtBatch)

    extern RpPrtStdParticleBatch *
    _rpPrtStdParticleBatchCreate(RpPrtStdParticleClass *pClass, RwInt32 maxPrt)

    RwBool: "extern" = None
    _rpPrtStdParticleDestroy(RpPrtStdParticleBatch *prtBatch)

    extern RpPrtStdParticleBatch *
    _rpPrtStdParticleBatchAddBatch(RpPrtStdParticleBatch *prtBatchHead, RpPrtStdParticleBatch *prtBatch)

    # 

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterCtor(RpPrtStdEmitter *prtEmt, void * data)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterDtor(RpPrtStdEmitter *prtEmt)

    # 

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterForAllParticleBatch(RpPrtStdEmitter *prtEmt, RpPrtStdParticleCallBack callback, void *data)


    extern RpPrtStdParticleBatch *
    _rpPrtStdEmitterNewParticleBatch(RpPrtStdEmitter *prtEmt)

    extern RpPrtStdParticleBatch *
    _rpPrtStdEmitterCreateParticleBatch(RpPrtStdEmitter *prtEmt)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterDestroyParticleBatch(RpPrtStdEmitter *prtEmt)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterAddParticleBatch(RpPrtStdEmitter *prtEmt, RpPrtStdParticleBatch *prtBatch)

    # 

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterUpdate(RpAtomic *atomic, RpPrtStdEmitter *prtEmt, void *data)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterRender(RpAtomic *atomic, RpPrtStdEmitter *prtEmt, void *data)

    # 

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterStreamRead(RpAtomic * atomic, RwStream *stream)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterStreamWrite(RpAtomic * atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterStreamGetSize(RpAtomic * atomic, RpPrtStdEmitter *emt, void *data)

    # 

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterGetPropOffset(RpPrtStdEmitter *emt)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif /* EMITTER_HDR */
