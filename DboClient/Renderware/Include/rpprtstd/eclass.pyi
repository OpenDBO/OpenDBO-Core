# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/eclass.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/eclass.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     elass.h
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

# #ifndef ECLASS_HDR  (preprocessor? i barely know her)
ECLASS_HDR = True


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

    extern RpPrtStdEmitter *
    _rpPrtStdEmtDefaultCB(RpAtomic *atomic, RpPrtStdEmitter *prtEmt, void *data)

    # 

    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassCtor(RpPrtStdEmitterClass *eClass)


    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassDtor(RpPrtStdEmitterClass *eClass)


    # 

    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassCreate( void )

    RwBool: "extern" = None
    _rpPrtStdEClassDestroy(RpPrtStdEmitterClass *eClass)

    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassAdd(RpPrtStdEmitterClass *eClassHead, RpPrtStdEmitterClass *eClass)

    # 

    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassSetCallBack(RpPrtStdEmitterClass *eClass, RpPrtStdEmitterCallBackCode emtCBCode, RpPrtStdEmitterCallBack emtCB)

    extern RpPrtStdEmitterClass *
    _rpPrtStdEClassGetCallBack(RpPrtStdEmitterClass *eClass, RpPrtStdEmitterCallBackCode emtCBCode, RpPrtStdEmitterCallBack *emtCB)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif /* EcLASS_HDR */
