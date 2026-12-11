# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/message.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/message.h` (261 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : message.h                                                      *
# *
# Purpose :                                                               *
# *

# #ifndef MESSAGE_H  (preprocessor? i barely know her)
MESSAGE_H = True

#
# Includes
import rwcore  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Defines

    RT2D_MESSAGE_MAX_STATES = 64
    RT2D_MESSAGE_MAX_STATE_TRANSITIONS = 64

    RT2D_MESSAGE_MAX_MESSAGES = 17

    RT2D_MESSAGE_DEFAULT_MAX_QUEUE = 64

    #
    # Global Types

    @dataclass  # was a struct
    class Rt2dMessageList:
        self.messageIdx: "RwInt32" = None
        self.length: "RwInt32" = None

    @dataclass  # was a struct
    class Rt2dMessageDescrip:
        self.funcStreamGetSize: "Rt2dMessageStreamGetSizeCallBack" = None
        self.funcStreamRead: "Rt2dMessageStreamReadCallBack" = None
        self.funcStreamWrite: "Rt2dMessageStreamWriteCallBack" = None

    Rt2dMessageDescrip = struct Rt2dMessageDescrip

    @dataclass  # was a struct
    class Rt2dMessageQueue:
        self.messageQueue: "Rt2dMessage" = None
        self.messageTop: "RwInt32" = None
        self.messageBot: "RwInt32" = None
        self.size: "RwUInt32" = None

    Rt2dMessageQueue = struct Rt2dMessageQueue

    #
    # Global vars
    _rt2dMessageDescripTable = [None] * RT2D_MESSAGE_MAX_MESSAGES  # was Rt2dMessageDescrip[RT2D_MESSAGE_MAX_MESSAGES]

    #
    # Function prototypes

    # Message descrip table initialisation.
    extern Rt2dMessageDescrip *
    _rt2dMessageDescripTableInit(Rt2dMessageDescrip *messageDescripTable)


    Rt2dMessageStreamGetSizeCallBack: "extern" = None
    _rt2dMessageTypeGetStreamGetSizeCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType )

    extern Rt2dMessageDescrip *
    _rt2dMessageTypeSetStreamGetSizeCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType, Rt2dMessageStreamGetSizeCallBack funcStreamGetSize )


    Rt2dMessageStreamReadCallBack: "extern" = None
    _rt2dMessageTypeGetStreamReadCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType )

    extern Rt2dMessageDescrip *
    _rt2dMessageTypeSetStreamReadCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType, Rt2dMessageStreamReadCallBack funcStreamRead )


    Rt2dMessageStreamWriteCallBack: "extern" = None
    _rt2dMessageTypeGetStreamWriteCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType )

    extern Rt2dMessageDescrip *
    _rt2dMessageTypeSetStreamWriteCallBack( Rt2dMessageDescrip *messageDescripTable, Rt2dMessageType messageType, Rt2dMessageStreamWriteCallBack funcStreamWrite )

    # Message functions.

    extern Rt2dMessage *
    _rt2dMessageInit(Rt2dMessage *message)

    extern Rt2dMessage *
    _rt2dMessageDestruct(Rt2dMessage *message)

    extern Rt2dMessage *
    _rt2dMessageCreate(void)

    RwBool: "extern" = None
    _rt2dMessageDestroy(Rt2dMessage *message)

    # Special message functions.

    extern Rt2dMessage *
    _rt2dMessageSpecialMessageTellTarget( Rt2dMaestro *maestro, Rt2dMessage *message, RwInt32 currAnim, void *pData)

    # Message streaming functions.

    RwInt32: "extern" = None
    _rt2dMessageStreamGetSize( Rt2dMaestro *maestro, Rt2dMessage *message)

    extern Rt2dMessage *
    _rt2dMessageStreamWrite( Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)

    extern Rt2dMessage *
    _rt2dMessageStreamRead( Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)


    # Default callbacks for the message descript table.

    RwInt32: "extern" = None
    _rt2dMessageStreamGetSizeDefaultCallBack( Rt2dMaestro *maestro, Rt2dMessage *message)

    extern Rt2dMessage *
    _rt2dMessageStreamWriteDefaultCallBack( Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)

    extern Rt2dMessage *
    _rt2dMessageStreamReadDefaultCallBack( Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)


    # Message store functions.

    extern RwSList *
    _rt2dMessageStoreCreate(void)

    RwBool: "extern" = None
    _rt2dMessageStoreDestroy(RwSList *messageStore)

    extern RwSList *
    _rt2dMessageStoreAddMessages( RwSList *messageStore, Rt2dMessage *message, RwInt32 length, RwInt32 *idx)

    extern Rt2dMessage *
    _rt2dMessageStoreGetMessageByIndex(RwSList *messageStore, RwInt32 idx)

    #
    # Maestro's message functions.

    extern Rt2dMaestro *
    _rt2dMaestroCreateMessageList(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroDestroyMessageList(Rt2dMaestro *maestro)


    RwInt32: "extern" = None
    _rt2dMaestroMessageListStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroMessageListStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroMessageListStreamWrite(Rt2dMaestro *maestro, RwStream *stream)


    extern Rt2dMessage *
    _rt2dMaestroMessageListGetByIndex(Rt2dMaestro *maestro, RwInt32 index)

    extern Rt2dMaestro *
    _rt2dMaestroMessageListPostByIndex(Rt2dMaestro *maestro, RwInt32 index)


    RwInt32: "extern" = None
    _rt2dMaestroMessageStoreStreamGetSize(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroMessageStoreStreamRead(Rt2dMaestro *maestro, RwStream *stream)

    extern Rt2dMaestro *
    _rt2dMaestroMessageStoreStreamWrite(Rt2dMaestro *maestro, RwStream *stream)

    #
    # Message queue functions.

    extern Rt2dMessageQueue *
    _rt2dMessageQueueInit(Rt2dMessageQueue *messageQueue)

    extern Rt2dMessageQueue *
    _rt2dMessageQueueDestruct(Rt2dMessageQueue *messageQueue)

    extern Rt2dMessageQueue *
    _rt2dMessageQueueCreate(void)

    RwBool: "extern" = None
    _rt2dMessageQueueDestroy(Rt2dMessageQueue *messageQueue)

    extern Rt2dMessageQueue *
    _rt2dMessageQueueAddMessages( Rt2dMaestro *maestro, Rt2dMessageQueue *messageQueue, Rt2dMessage *message, RwInt32 num, RwInt32 currAnim)

    extern Rt2dMessage *
    _rt2dMessageQueueGetMessage(Rt2dMessageQueue *messageStore)

    #
    # Maestro's queue functions.

    extern Rt2dMaestro *
    _rt2dMaestroCreateMessageQueue(Rt2dMaestro *maestro)

    extern Rt2dMaestro *
    _rt2dMaestroDestroyMessageQueue(Rt2dMaestro *maestro)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* MESSAGE_H */
