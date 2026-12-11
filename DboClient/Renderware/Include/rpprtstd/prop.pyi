# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/prop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/prop.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtprop.c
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

# #ifndef PROP_HDR  (preprocessor? i barely know her)
PROP_HDR = True

import rwcore  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)

#
#
#

#
#
#

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */


    extern RpPrtStdPropertyTable *
    _rpPrtStdPropTabAdd(RpPrtStdPropertyTable *propTabHead, RpPrtStdPropertyTable *propTab)

    RwBool: "extern" = None
    _rpPrtStdPropTabCompareProp(RpPrtStdPropertyTable *propTab, RwInt32 numProp, RwInt32 *propID, RwInt32 *propStride)

    extern RpPrtStdPropertyTable *
    _rpPrtStdPropTabCtor(RpPrtStdPropertyTable *prtPropTab)

    extern RpPrtStdPropertyTable *
    _rpPrtStdPropTabDtor(RpPrtStdPropertyTable *prtPropTab)


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# #endif /* PROP_HDR */
