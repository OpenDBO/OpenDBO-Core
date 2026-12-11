# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/pclass.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/pclass.h` (111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     pclass.h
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


# #ifndef PCLASS_HDR  (preprocessor? i barely know her)
PCLASS_HDR = True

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
    _rpPrtStdPrtBatchDefaultCB(RpPrtStdEmitter *prtEmt, RpPrtStdParticleBatch *prtBatch, void *data)

    # 

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassCtor(RpPrtStdParticleClass *pClass)

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassDtor(RpPrtStdParticleClass *pClass)


    # 

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassCreate( void )

    RwBool: "extern" = None
    _rpPrtStdPClassDestroy(RpPrtStdParticleClass *pClass)

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassAdd(RpPrtStdParticleClass *pClassHead, RpPrtStdParticleClass *pClass)

    # 

    extern RpPrtStdParticleBatch *
    _rpPrtStdPClassCreateParticleBatch(RpPrtStdParticleClass *pClass, RwInt32 numPrt)

    extern RpPrtStdParticleBatch *
    _rpPrtStdPClassDestroyParticleBatch(RpPrtStdParticleClass *pClass, RpPrtStdParticleBatch *prtBatch, void *data)

    # 

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassSetCallBack(RpPrtStdParticleClass *pClass, RpPrtStdParticleCallBackCode prtCBCode, RpPrtStdParticleCallBack prtCB)

    extern RpPrtStdParticleClass *
    _rpPrtStdPClassGetCallBack(RpPrtStdParticleClass *pClass, RpPrtStdParticleCallBackCode prtCBCode, RpPrtStdParticleCallBack *prtCB)


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif /* PCLASS_HDR */
