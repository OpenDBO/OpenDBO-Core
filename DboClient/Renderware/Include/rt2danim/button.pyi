# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/button.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/button.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : button.h                                                      *
# *
# Purpose :                                                               *
# *

# #ifndef BUTTON_H  (preprocessor? i barely know her)
BUTTON_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    RT2D_BUTTON_STATE_FLAG_OVER = 0x01
    RT2D_BUTTON_STATE_FLAG_LEFTBUTTON = 0x02
    RT2D_BUTTON_STATE_FLAG_RIGHTBUTTON = 0X04

    class Rt2dButtonObject(IntEnum):
        rt2dANIMBUTTONOBJECTPICKREGION = 0
        rt2dANIMBUTTONOBJECTUP = auto()
        rt2dANIMBUTTONOBJECTDOWN = auto()
        rt2dANIMBUTTONOBJECTOVER = auto()

        rt2dANIMBUTTONOBJECTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

    Rt2dButtonObject = enum Rt2dButtonObject

    @dataclass  # was a struct
    class Rt2dStateTransData:
        self.transState: "RwInt32" = None
        /* Button state transition action list index */

        self.buttonUpImg: "RwInt32" = None
        /* Button state image visibility flag. */
        self.buttonDownImg: "RwInt32" = None
        self.buttonOverImg: "RwInt32" = None

    Rt2dStateTransData = struct Rt2dStateTransData

    #
    # Global Types


    @dataclass  # was a struct
    class Rt2dButton:
        self.strLabelIndex: "RwInt32" = None
        /* Index to name stored in string label. */
        self.objectIndex: "RwInt32" = None
        /* Index within scene. */

        self.stateFlag: "RwUInt32" = None
        self.buttonState: "RwUInt32" = None
        self.actionListForStateTransition = [None] * RT2D_BUTTON_MAX_STATE_TRANSITIONS  # was RwInt32[RT2D_BUTTON_MAX_STATE_TRANSITIONS]

    #
    # Function prototypes

    extern Rt2dButton *
    _rt2dButtonInit(Rt2dButton *button)

    extern Rt2dButton *
    _rt2dButtonDestruct(Rt2dButton *button)

    extern Rt2dButton *
    _rt2dButtonCreate(void)

    RwBool: "extern" = None
    _rt2dButtonDestroy(Rt2dButton *button)

    RwUInt32: "extern" = None
    _rt2dButtonStreamGetSize(Rt2dMaestro *maestro, Rt2dButton *button, RwInt32 stateCount, RwInt32 transCount)

    extern Rt2dButton *
    _rt2dButtonStreamWrite(Rt2dMaestro *maestro, Rt2dButton *button, RwStream *stream, RwInt32 stateCount, RwInt32 transCount)

    extern Rt2dButton *
    _rt2dButtonStreamRead(Rt2dMaestro *maestro, Rt2dButton *button, RwStream *stream, RwInt32 stateCount, RwInt32 transCount)

    #
    # Maestro's buttons functions.

    extern Rt2dMaestro *
    _rt2dMaestroCreateButtons(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroDestroyButtons(Rt2dMaestro *maestro)

    RwUInt32: "extern" = None
    _rt2dMaestroButtonsStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroButtonsStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroButtonsStreamWrite(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dButton *
    _rt2dMaestroGetButtonByIndex(Rt2dMaestro *maestro, RwInt32 index)

    extern Rt2dButton *
    _rt2dButtonReset(Rt2dButton *button, Rt2dObject *scene)

    extern Rt2dStateTransData *
    _rt2dStateTransTableInit(Rt2dStateTransData stateTransTable[2][2][2][2])

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* BUTTON_H */
