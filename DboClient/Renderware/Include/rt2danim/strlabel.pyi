# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/strlabel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/strlabel.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : strlabel.h                                                    *
# *
# Purpose :                                                               *
# *

# #ifndef STRLABEL_H  (preprocessor? i barely know her)
STRLABEL_H = True

#
# Includes
import rwcore  # surely this is on PyPI

from rt2danim import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    #
    # Global Types


    #
    # Function prototypes

    extern Rt2dStringLabel *
    _rt2dStringLabelInit(Rt2dStringLabel *strLabel)

    RwBool: "extern" = None
    _rt2dStringLabelDestruct(Rt2dStringLabel *strLabel)



    extern Rt2dStringLabel *
    _rt2dStringLabelCreate( void )

    RwBool: "extern" = None
    _rt2dStringLabelDestroy(Rt2dStringLabel *strLabel)



    RwUInt32: "extern" = None
    _rt2dStringLabelStreamGetSize(Rt2dMaestro *maestro, Rt2dStringLabel *strLabel)

    extern Rt2dStringLabel *
    _rt2dStringLabelStreamRead(Rt2dMaestro *maestro, Rt2dStringLabel *strLabel, RwStream *stream)

    extern Rt2dStringLabel *
    _rt2dStringLabelStreamWrite(Rt2dMaestro *maestro, Rt2dStringLabel *strLabel, RwStream *stream)

    #
    # Maestro string label functions.

    extern Rt2dMaestro *
    _rt2dMaestroCreateStringLabels(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroDestroyStringLabels(Rt2dMaestro *maestro)

    RwUInt32: "extern" = None
    _rt2dMaestroStringLabelsStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroStringLabelsStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroStringLabelsStreamWrite(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dStringLabel *
    _rt2dMaestroFindStringLabel(Rt2dMaestro *maestro, RwChar *lookupName, RwInt32 *index)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* STRLABEL_H */
