# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/cel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/cel.h` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : cel.h                                                         *
# *
# Purpose :                                                               *
# *

# #ifndef CEL_H  (preprocessor? i barely know her)
CEL_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

from message import *  # noqa: F403 (it is fine)
from handler import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    # Cel List's flag bit.
    rt2dCELLISTFLAGLOCK = 0x01

    #
    # Typedefs
    @dataclass  # was a struct
    class Rt2dCelList:
        self.cel: "RwSList" = None
        self.flag: "RwUInt32" = None

    #
    # Function prototypes

    extern Rt2dCel *
    _rt2dCelInit(Rt2dCel *cel)

    extern Rt2dCel *
    _rt2dCelDestruct(Rt2dCel *cel)


    extern Rt2dCel *
    _rt2dCelCreate(void)

    RwBool: "extern" = None
    _rt2dCelDestroy(Rt2dCel *cel)

    extern Rt2dCel *
    _rt2dCelCopy(Rt2dCel *dstCel, Rt2dCel *srcCel)


    RwInt32: "extern" = None
    _rt2dCelStreamGetSize(Rt2dMaestro *maestro, Rt2dCel *cel)

    extern Rt2dCel *
    _rt2dCelStreamRead(Rt2dMaestro *maestro, Rt2dCel *cel, RwStream *stream)

    extern Rt2dCel *
    _rt2dCelStreamWrite(Rt2dMaestro *maestro, Rt2dCel *cel, RwStream *stream)


    # 


    extern Rt2dCelList *
    _rt2dCelListInit(Rt2dCelList *celList)

    extern Rt2dCelList *
    _rt2dCelListDestruct(Rt2dCelList *celList)

    extern Rt2dCelList *
    _rt2dCelListCopy(Rt2dCelList *dstCelList, Rt2dCelList *srcCelList)

    RwInt32: "extern" = None
    _rt2dCelListStreamGetSize(Rt2dMaestro *maestro, Rt2dCelList *celList)

    extern Rt2dCelList *
    _rt2dCelListStreamRead(Rt2dMaestro *maestro, Rt2dCelList *celList, RwStream *stream)

    extern Rt2dCelList *
    _rt2dCelListStreamWrite(Rt2dMaestro *maestro, Rt2dCelList *celList, RwStream *stream)


    extern Rt2dCel *
    _rt2dCelListGetCelByIndex(Rt2dCelList *celList, RwInt32 index)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* CEL_H */
