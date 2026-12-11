# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/maestro.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/maestro.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : maestro.h                                                    *
# *
# Purpose :                                                               *
# *

# #ifndef MAESTRO_H  (preprocessor? i barely know her)
MAESTRO_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

from anim import *  # noqa: F403 (it is fine)
from props import *  # noqa: F403 (it is fine)
from cel import *  # noqa: F403 (it is fine)

from strlabel import *  # noqa: F403 (it is fine)
from message import *  # noqa: F403 (it is fine)
from button import *  # noqa: F403 (it is fine)


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    # Maestro flags
    RT2D_MAESTRO_FLAG_LOCK = 0x01
    RT2D_MAESTRO_FLAG_MSGQUEUE_ACTIVE = 0x02

    # Anim node flags
    RT2D_ANIMNODE_FLAG_STOP = 0x01
    RT2D_ANIMNODE_FLAG_DO_CEL_ACTIONS = 0x02
    RT2D_ANIMNODE_FLAG_VISIBLE = 0x04

    #
    # Global Types

    @dataclass  # was a struct
    class Rt2dMaestroMouseState:
        self.position: "RwV2d" = None
        self.button: "RwInt32" = None

    Rt2dMaestroMouseState = struct Rt2dMaestroMouseState

    Rt2dAnimFlashScript = struct Rt2dAnimFlashScript

    # Message structs as per attached design

    @dataclass  # was a struct
    class Rt2dMaestro:
        self.flag: "RwInt32" = None
        /* Status flag */
        self.version: "RwInt32" = None
        /* Version stamp */

        self.animations: "RwSList" = None
        /* SList of Rt2dAnimNode */
        self.labels: "RwSList" = None
        /* SList of string labelled entities */
        self.buttons: "RwSList" = None
        /* SList of Rt2dButtons */
        self.messageStore: "RwSList" = None
        /* SList of RtMessages */
        self.messageList: "RwSList" = None
        /* SList of message list */
        self.byteBucket: "RwSList" = None
        /* General storage area */
        self.messageQueue: "Rt2dMessageQueue" = None
        /* Queue of message list to be processed */
        self.scene: "Rt2dObject" = None
        /* Scene containing all objects */

        self.messageHandler: "Rt2dMessageHandlerCallBack" = None
        /* Message handler callback. */

        self.prevMouse: "Rt2dMaestroMouseState" = None
        /* Prev mouse state */

        self.invWinH: "RwReal" = None
        /* Camera's view params */
        self.invWinW: "RwReal" = None
        self.winAspectRatio: "RwReal" = None

        self.currAnimIndex: "RwInt32" = None
        /* Current anim index */

        self.bbox: "Rt2dBBox" = None

        Rt2dStateTransData stateTransTable[2][2][2][2]
        /* State transition look up table */

    @dataclass  # was a struct
    class Rt2dAnimNode:
        self.flag: "RwInt32" = None
        self.anim: "Rt2dAnim" = None
        self.props: "Rt2dAnimProps" = None
        self.celList: "Rt2dCelList" = None

        self.parent: "RwInt32" = None
        self.posInParentScene: "RwInt32" = None

    Rt2dAnimNode = struct Rt2dAnimNode

    #
    # Function prototypes

    # typedef Rt2dMaestro *(*Rt2dMaestroAnimNodeCallBack)
    (Rt2dMaestro *maestro, Rt2dAnimNode *animNode, void * pData)


    #
    # Function prototypes
    extern Rt2dMaestro *
    _rt2dMaestroInit(Rt2dMaestro *maestro)

    RwBool: "extern" = None
    _rt2dMaestroDestruct(Rt2dMaestro *maestro)

    #
    #

    extern Rt2dAnimNode *
    _rt2dMaestroGetAnimNodeByIndex(Rt2dMaestro *maestro, RwInt32 index)

    extern Rt2dAnimNode *
    _rt2dAnimNodeInit(Rt2dAnimNode * animNode)

    extern Rt2dAnimNode *
    _rt2dAnimNodeDestruct(Rt2dAnimNode * animNode)

    #
    # Maestro's animations functions.

    extern Rt2dMaestro *
    _rt2dMaestroCreateAnimations(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroDestroyAnimations(Rt2dMaestro *maestro)

    RwInt32: "extern" = None
    _rt2dMaestroAnimationsStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroAnimationsStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroAnimationsStreamWrite(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroForAllAnimNode(Rt2dMaestro *maestro, Rt2dMaestroAnimNodeCallBack callback, void *data)

    extern Rt2dMaestro *
    _rt2dMaestroForAllVisibleAnimNode(Rt2dMaestro *maestro, Rt2dMaestroAnimNodeCallBack callback, void *data)

    #
    # Maestro's scene  functions.

    RwInt32: "extern" = None
    _rt2dMaestroSceneStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroSceneStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroSceneStreamWrite(Rt2dMaestro *maestro, RwStream *stream)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* MAESTRO_H */
