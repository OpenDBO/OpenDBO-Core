# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/rt2danim.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/rt2danim.h` (1113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rt2danim.h                                                    *
# *
# Purpose : .                                                             *
# *

# #ifndef RT2DANIM_H  (preprocessor? i barely know her)
RT2DANIM_H = True

#
# \defgroup rt2danim Rt2dAnim (inc. Maestro)
# \ingroup 2dtools
#
# A toolkit to coordinate the display, storage and manipulation of 2D
# animations.

#
# \defgroup rt2danimsub Rt2dAnim
# \ingroup rt2danim
#
# Animation functions

#
# \defgroup rt2dmaestro Rt2dMaestro
# \ingroup rt2danim
#
# Maestro functions

#
# \defgroup rt2dstringlabel Rt2dStringLabel
# \ingroup rt2danim
#
# String labels

#
# \defgroup rt2dmessage Rt2dMessage
# \ingroup rt2danim
#
# Messages

#
# \defgroup rt2dbutton Rt2dButton
# \ingroup rt2danim
#
# Buttons

#
# \defgroup rt2dcel Rt2dCel
# \ingroup rt2danim
#
# Cels

#
# Includes

import rwcore  # surely this is on PyPI
from rt2danim.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)
from rt2d import *  # noqa: F403 (it is fine)
from rpcriter import *  # noqa: F403 (it is fine)
#
# Defines

#
# Global Types

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RT2D_BUTTON_MAX_STATES = 4
    RT2D_BUTTON_MAX_STATE_TRANSITIONS = 32

    # Button state flags.

    rt2dANIMBUTTONSTATEPICKREGION = 0x0001
    rt2dANIMBUTTONSTATEUP = 0x0002
    rt2dANIMBUTTONSTATEDOWN = 0x0004
    rt2dANIMBUTTONSTATEOVER = 0x0008

    rt2dANIMBUTTONSTATEIDLETOOVERUP = 0x0010
    rt2dANIMBUTTONSTATEOVERUPTOIDLE = 0x0020
    rt2dANIMBUTTONSTATEOVERUPTOOVERDOWN = 0x0040
    rt2dANIMBUTTONSTATEOVERDOWNTOOVERUP = 0x0080
    rt2dANIMBUTTONSTATEOVERDOWNTOOUTDOWN = 0x0100
    rt2dANIMBUTTONSTATEOUTDOWNTOOVERDOWN = 0x0200
    rt2dANIMBUTTONSTATEOUTDOWNTOIDLE = 0x0400
    rt2dANIMBUTTONSTATEIDLETOOVERDOWN = 0x0800
    rt2dANIMBUTTONSTATEOVERDOWNTOIDLE = 0x1000


    # Mask to separate trans state in state flag.
    rt2dANIMBUTTONSTATEMASK = True
    (rt2dANIMBUTTONSTATEPICKREGION | \ rt2dANIMBUTTONSTATEPICKUP | \ rt2dANIMBUTTONSTATEPICKDOWN | \ rt2dANIMBUTTONSTATEPICKOVER)

    # Basic enumerations

    #
    # \ingroup rt2dmessage
    # \ref Rt2dMessageType, this type represents the different types of
    # messages that are available.

    class Rt2dMessageType(IntEnum):
        rt2dMESSAGETYPENULL = 0
        /**< Empty message. */ = auto()
        rt2dMESSAGETYPEPLAY = auto()
        /**< Play animation. */ = auto()
        rt2dMESSAGETYPESTOP = auto()
        /**< Stop animation. */ = auto()
        rt2dMESSAGETYPENEXTFRAME = auto()
        /**< Advance to next frame. */ = auto()
        rt2dMESSAGETYPEPREVFRAME = auto()
        /**< Rewind to previouse frame. */ = auto()
        rt2dMESSAGETYPEGOTOFRAME = auto()
        /**< Advance to frame by index. */ = auto()
        rt2dMESSAGETYPEGOTOLABEL = auto()
        /**< Advance to frame by label. */ = auto()
        rt2dMESSAGETYPEGETURL = auto()
        /**< Get URL */ = auto()
        rt2dMESSAGETYPEDOACTION = auto()
        /*   Perform action. */ = auto()
        rt2dMESSAGETYPEFOREIGN = auto()
        /**< Application specific message. */ = auto()
        rt2dMESSAGETYPEMOUSEMOVETO = auto()
        /**< Move mouse. */ = auto()
        rt2dMESSAGETYPEMOUSEBUTTONSTATE = auto()
        /**< Mouse button up or down. */ = auto()
        rt2dMESSAGETYPESPECIALTELLTARGET = auto()
        /*   Change target while queueing */ = auto()
        rt2dMESSAGETYPEBUTTONBYLABEL = auto()
        /**< Mouse button transition by label */ = auto()
        rt2dMESSAGETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

    Rt2dMessageType = enum Rt2dMessageType

    #
    # \ingroup rt2dstringlabel
    # \ref Rt2dStringLabelType, this type represents the different types of
    # object that can be labelled in the maestro's label table.

    class Rt2dStringLabelType(IntEnum):
        rt2dANIMLABELTYPENONE = 0
        rt2dANIMLABELTYPEANIM = auto()
        /**< Animation label. */ = auto()
        rt2dANIMLABELTYPEFRAME = auto()
        /**< Frame or cel label. */ = auto()
        rt2dANIMLABELTYPEBUTTON = auto()
        /**< Button label. */ = auto()
        rt2dANIMLABELTYPEFOREIGN = auto()
        /**< Application specific. */ = auto()
        rt2dANIMLABELTYPESHAPE = auto()
        /**< Shape label. */ = auto()
        rt2dANIMLABELTYPEURL = auto()
        /**< URL label. */ = auto()
        rt2dANIMLABELTYPEENUMSIZEINT = RWFORCEENUMSIZEINT

    Rt2dStringLabelType = enum Rt2dStringLabelType

    # Basic animation structures

    #
    # \ingroup rt2danimsub
    # \struct Rt2dAnimProps
    # Structure describing the current state of a scene.
    # This should be considered an opaque type. Use the
    # Rt2dAnim API functions to access.
    Rt2dAnimProps = struct Rt2dAnimProps

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameList
    # Structure describing an entire list of keyframes
    # This should be considered an opaque type. Use the
    # Rt2dKeyFrameList API functions to access.
    Rt2dKeyFrameList = struct Rt2dKeyFrameList

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameSet
    # structure describing a set of keyframe actions to be applied to a 2D object.
    # This should be considered an opaque type. Use the
    # Rt2dAnim API functions to access.
    Rt2dKeyFrameSet = struct Rt2dKeyFrameSet

    #
    # \ingroup rt2danimsub
    # \struct Rt2dAnimObjectUpdate
    # Structure describing an unoptimized update to an object
    # This should be considered an opaque type. Use the
    # Rt2dAnim API functions to access.
    Rt2dAnimObjectUpdate = struct Rt2dAnimObjectUpdate

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameTransform
    # Structure describing a transform change to a 2d object.
    # This should be considered an opaque type. Use the
    # Rt2dAnim API functions to access.
    Rt2dKeyFrameTransform = struct Rt2dKeyFrameTransform

    #
    # Typedef for struct Rt2dKeyFrameColor describing a color
    # change to a 2d object.
    Rt2dKeyFrameColor = struct Rt2dKeyFrameColor

    #
    # Structure describing a displayable or depth change to a 2d object.
    Rt2dKeyFrameShow = struct Rt2dKeyFrameShow

    #
    # Structure describing a morph change to a 2d object.
    Rt2dKeyFrameMorph = struct Rt2dKeyFrameMorph

    #
    # \ingroup rt2danimsub
    # \struct Rt2dAnim
    # Structure describing a 2d animation.
    # This should be considered an opaque type. Use the
    # Rt2dAnim API functions to access.
    Rt2dAnim = struct Rt2dAnim

    #
    # \ingroup rt2dbutton
    # \struct Rt2dButton
    # Structure describing a button.
    # This should be considered an opaque type. Use the
    # Rt2dButton API functions to access.
    Rt2dButton = struct Rt2dButton

    #
    # \ingroup rt2dcel
    # \struct Rt2dCel
    # Structure describing a cel.
    # This should be considered an opaque type. Use the
    # Rt2dCel API functions to access.
    Rt2dCel = struct Rt2dCel

    #
    # \ingroup rt2dcel
    # \struct Rt2dCelList
    # Structure describing a cel list.
    # This should be considered an opaque type. Use the
    # Rt2dCel API functions to access.
    Rt2dCelList = struct Rt2dCelList

    #
    # \ingroup rt2dmaestro
    # \struct Rt2dMaestro
    # Structure describing a maestro.
    # This should be considered an opaque type. Use the
    # Rt2dMaestro API functions to access.
    Rt2dMaestro = struct Rt2dMaestro

    #
    # Structure describing a message.
    Rt2dMessage = struct Rt2dMessage

    #
    # \ingroup rt2dmessage
    # \struct Rt2dMessageList
    # Structure describing a message.
    # This should be considered an opaque type. Use the
    # Rt2dMessage API functions to access.
    Rt2dMessageList = struct Rt2dMessageList

    #
    # \ingroup rt2dstringlabel
    # \struct Rt2dStringLabel
    # Structure used to store and access named data, either internal or user.
    # A type and a name may be used to access internal and user data.
    #
    # This should be considered an opaque type. Use the
    # Rt2dStringLabel API functions to access.
    Rt2dStringLabel = struct Rt2dStringLabel

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrame
    # structure describing a transforming action
    @dataclass  # was a struct
    class Rt2dKeyFrameTransform:
        self.matrix: "RwMatrix" = None
        /**< Transform to be applied */ /*64*/

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameColor
    # Structure describing a color
    # change to a 2d object.
    @dataclass  # was a struct
    class Rt2dKeyFrameColor:
        self.color: "RwRGBAReal" = None
        /**< Color value for a keyframe */ /*16*/

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameShow
    # Structure describing a show/hide change and a depth change to a 2d object.
    @dataclass  # was a struct
    class Rt2dKeyFrameShow:
        self.show: "RwBool" = None
        /**< visibility flag */ /*4*/
        RwInt32 depth; /**< Depth order (reverse-z) */ /*4*/
        self.pad1 = [None] * 8  # was RwUInt8[8]
        /**< Alignment padding */ /*8*/

    #
    # \ingroup rt2danimsub
    # \struct Rt2dKeyFrameMorph
    # Structure describing a morph change to a 2d object.
    @dataclass  # was a struct
    class Rt2dKeyFrameMorph:
        self.source: "Rt2dObject" = None
        /**< start object */ /*4*/
        self.destination: "Rt2dObject" = None
        /**< end object */ /*4*/
        RwReal alpha; /**< interpolation value (0.0-1.0) */ /*4*/
        self.pad1: "RwInt32" = None
        /**< Alignment padding */ /*4*/

    #
    # \ingroup rt2dmessage
    # \struct Rt2dMessage
    # Structure describing a message. A message must have a valid message type, (\ref Rt2dMessageType)
    # and animation index. The animation index identifies which animation the message applies to.
    # A -1 indicates the currently active animation. A message can have none, one or two additional
    # \ref RwInt32 parameters, depending on the message type.
    @dataclass  # was a struct
    class Rt2dMessage:
        self.messageType: "RwUInt32" = None
        /**< message identifier
        (\ref Rt2dMessageType) */
        self.index: "RwInt32" = None
        /**< animation to apply any
        actions to */
        RwInt32 intParam1; /**< first param (message dependant) */
        RwInt32 intParam2; /**< second param (message dependant) */

    _rt2dMessageGetMessageTypeMacro = lambda _message: None
    ((_message).messageType)

    _rt2dMessageSetMessageTypeMacro = lambda _message, _messageType: None
    ((_message).messageType = (_messageType))

    _rt2dMessageGetIndexMacro = lambda _message: None
    ((_message).index)

    _rt2dMessageSetIndexMacro = lambda _message, _index: None
    ((_message).index = (_index))

    _rt2dMessageSetParamMacro = lambda _message, _param1, _param2: None
    MACRO_START \
    { \
    ((_message).intParam1 = (_param1)); \
    ((_message).intParam2 = (_param2)); \
\
MACRO_STOP

_rt2dMessageGetParamMacro = lambda _message, _param1, _param2: None
MACRO_START \
{ \
(*(_param1) = (_message).intParam1); \
(*(_param2) = (_message).intParam2); \
\
MACRO_STOP

#
# structure containing label information. The entityType identifies the type
# of the label. The label's name is stored as an index
# in common storage area. The entityType and name of the label are used as keys
# during a search. Additional internal and user data can be stored with the
# label.

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class Rt2dStringLabel:
    self.entityType: "RwUInt32" = None
    /* type of the label
    (see Rt2dStringLabelType) */
    self.nameIndex: "RwInt32" = None
    /* index of name in internal data
    area */
    self.internalData: "void" = None
    /* internal data */
    self.userData: "void" = None
    /* customizable data */


# #endif /* (!defined(DOXYGEN)) */

_rt2dStringLabelGetStringLabelTypeMacro = lambda _strLabel: None
((_strLabel).entityType)

_rt2dStringLabelSetStringLabelTypeMacro = lambda _strLabel, _entityType: None
((_strLabel).entityType = (_entityType))

_rt2dStringLabelGetNameIndexMacro = lambda _strLabel: None
((_strLabel).nameIndex)

_rt2dStringLabelSetNameIndexMacro = lambda _strLabel, _index: None
((_strLabel).nameIndex = (_index))

_rt2dStringLabelGetInternalDataMacro = lambda _strLabel: None
((_strLabel).internalData)

_rt2dStringLabelSetInternalDataMacro = lambda _strLabel, _internalData: None
((_strLabel).internalData = (_internalData))

_rt2dStringLabelGetUserDataMacro = lambda _strLabel: None
((_strLabel).userData)

_rt2dStringLabelSetUserDataMacro = lambda _strLabel, _userData: None
((_strLabel).userData = (_userData))

#
# structure containing cel information. The name of the cel is stored as an
# index into a label table. The buttons in the cel are stored as indices. These
# reference a list of buttons held by the cel's parent maestro. Any messages
# to be process when the cel is active is stored as index into the parent's
# maestro's message storage area.

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class Rt2dCel:
    self.strLabelIndex: "RwInt32" = None
    /* Frame label */
    self.celIndex: "RwInt32" = None
    /* Frame number */
    self.buttonIndices: "RwSList" = None
    /* List of buttons active in
    self frame */
    self.messageListIndex: "RwInt32" = None
    /* Messages to be posted after
    displaying self frame */

# #endif /* (!defined(DOXYGEN)) */

_rt2dCelGetStringLabelIndexMacro = lambda _cel: None
((_cel).strLabelIndex)

_rt2dCelSetStringLabelIndexMacro = lambda _cel, _index: None
((_cel).strLabelIndex = (_index))

_rt2dCelGetCelIndexMacro = lambda _cel: None
((_cel).celIndex)

_rt2dCelSetCelIndexMacro = lambda _cel, _index: None
((_cel).celIndex = (_index))

_rt2dCelGetMessageListIndexMacro = lambda _cel: None
((_cel).messageListIndex)

_rt2dCelSetMessageListIndexMacro = lambda _cel, _index: None
((_cel).messageListIndex = (_index))

# Callback typedefs

# typedef Rt2dAnim *(*Rt2dAnimCallBack)(Rt2dAnim *object, Rt2dAnimProps *props, void *data)
#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListCallBack
# This typedef defines a callback function to apply to a frame list.
#
# \param anim             Pointer to the animation
# \param props            Pointer to the props that the animation acts upon
# \param keyframeList     The key frame list
# \param keyframeListTime The key frame list time
# \param data             User defined data
#
# \return return value is ignored
# typedef Rt2dKeyFrameList *(Rt2dKeyFrameListCallBack)( Rt2dAnim *anim, Rt2dAnimProps *props, Rt2dKeyFrameList *keyframeList, RwReal keyframeListTime, void *data)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimOnEndReachedCallBack
# This typedef defines a callback function called at the end of an animation.
#
# \param anim               Pointer to the animation ending
# \param props              Pointer to the props that the animation acts upon
# \param remainingDeltaTime Remaining time
#
# \return return value is ignored
# typedef Rt2dAnim *(*Rt2dAnimOnEndReachedCallBack)(Rt2dAnim *anim, Rt2dAnimProps *props, RwReal remainingDeltaTime)

#
# \ingroup rt2dmaestro
# \ref Rt2dMaestroAnimationsCallBack
# \ref Rt2dMaestroAnimationsCallBack represents the function called from
# \ref Rt2dMaestroForAllAnimations for all animations in the maestro.
# This function
# should return the current maestro to indicate success. The callback may
# return NULL to terminate further callbacks on the maestro.
#
# \param maestro           Pointer to parent maestro.
# \param anim              Pointer to the animation.
# \param props             Pointer to the anim's props.
# \param pData             Pointer to private data.
#
# \return Pointer to the maestro.

# typedef Rt2dMaestro *(*Rt2dMaestroAnimationsCallBack)
(Rt2dMaestro *maestro, Rt2dAnim *anim, Rt2dAnimProps *props, void * pData)

#
# \ingroup rt2dmessage
# \ref Rt2dMessageHandlerCallBack represents the function called from
# \ref Rt2dMaestroProcessMessages for all messages in the maestro's
# process message queue. The maestro does not filter any messages. The
# handler may process or ignore any messages it is given.
#
# This function should return the current message to indicate success. The
# callback may return NULL to terminate further callbacks on the maestro.
#
# \param maestro          Pointer to parent maestro.
# \param message          Pointer to the message.
#
# \return Pointer to the message.

# typedef Rt2dMessage *(*Rt2dMessageHandlerCallBack)
(Rt2dMaestro *maestro, Rt2dMessage *message)

# Message streaming call backs.

# typedef RwInt32
(*Rt2dMessageStreamGetSizeCallBack)
(Rt2dMaestro *maestro, Rt2dMessage *message)

# typedef Rt2dMessage *
(*Rt2dMessageStreamReadCallBack)
(Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)

# typedef Rt2dMessage *
(*Rt2dMessageStreamWriteCallBack)
(Rt2dMaestro *maestro, Rt2dMessage *message, RwStream *stream)

#
# Data access macros.

#
# Toolkit-level initialization / finalization
#
# INITIALIZE
void: "extern" = None
def Rt2dAnimOpen(): ...

void: "extern" = None
def Rt2dAnimClose(): ...

void: "extern" = None
def Rt2dAnimSetFreeListCreateParams(blockSize, numBlocksToPrealloc): ...

#
# Rt2dAnim

# General

Rt2dAnimOnEndReachedCallBack: "extern" = None
def Rt2dAnimSetOnEndReachedCallBack(callback): ...

Rt2dAnimOnEndReachedCallBack: "extern" = None
def Rt2dAnimGetOnEndReachedCallBack(): ...


extern Rt2dAnim *
def Rt2dAnimOnEndReachedCallBackLoop(anim, props, remainingDeltaTime): ...

extern Rt2dAnim *
def Rt2dAnimOnEndReachedCallBackStop(anim, props, remainingDeltaTime): ...

void: "extern" = None
def Rt2dMessageQueueSetDefaultSize(size): ...

# Management
extern Rt2dAnim *
def Rt2dAnimCreate(): ...

RwBool: "extern" = None
def Rt2dAnimDestroy(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimLock(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimUnlock(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimAddKeyFrameList(anim, keyframeList, time): ...


extern Rt2dAnim *
def Rt2dAnimCopy(srcAnim, srcProps): ...

# Streaming
RwUInt32: "extern" = None
def Rt2dAnimStreamGetSize(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimStreamRead(stream, props): ...

extern Rt2dAnim *
def Rt2dAnimStreamReadTo(dest, stream, props): ...

extern Rt2dAnim *
def Rt2dAnimStreamWrite(anim, stream, data): ...

# Playback
RwBool: "extern" = None
def Rt2dAnimIsInterpolated(anim): ...

extern Rt2dAnim *
def Rt2dAnimSetInterpolate(anim, interpolate): ...

extern Rt2dAnim *
def Rt2dAnimReset(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimSetDeltaTimeScale(anim, timeScale): ...

extern Rt2dAnim *
def Rt2dAnimAddDeltaTime(anim, props, deltaTime): ...

extern Rt2dAnim *
def Rt2dAnimAddDeltaFrameIndex(anim, props, deltaFrame): ...

extern Rt2dAnim *
def Rt2dAnimTimeUpdate(anim, props): ...

extern Rt2dAnim *
def Rt2dAnimGotoKeyFrameListByTime(anim, props, time): ...

extern Rt2dAnim *
def Rt2dAnimGotoKeyFrameListByIndex(anim, props, frameIndex): ...

# Utilities
extern Rt2dAnim *
def Rt2dAnimForAllKeyFrameLists(anim, callBack, props, data): ...

# Interrogation
RwInt32: "extern" = None
def Rt2dAnimGetNumberOfKeyFrames(anim): ...

extern Rt2dKeyFrameList *
def Rt2dAnimGetKeyFrameListByIndex(anim, frameIndex): ...

RwReal: "extern" = None
def Rt2dAnimGetCurrentTime(anim): ...

RwReal: "extern" = None
def Rt2dAnimGetFinalKeyFrameListTime(anim): ...

RwInt32: "extern" = None
def Rt2dAnimGetPrevFrameIndex(anim): ...

RwReal: "extern" = None
def Rt2dAnimGetPrevFrameTime(anim): ...

RwInt32: "extern" = None
def Rt2dAnimGetNextFrameIndex(anim): ...

RwReal: "extern" = None
def Rt2dAnimGetNextFrameTime(anim): ...

# KeyFrameList Management
extern Rt2dKeyFrameList *
def Rt2dKeyFrameListCreate(props): ...

RwBool: "extern" = None
def Rt2dKeyFrameListDestroy(keyframeList): ...

extern Rt2dKeyFrameList *
def Rt2dKeyFrameListLock(keyframeList, props): ...

extern Rt2dKeyFrameList *
def Rt2dKeyFrameListUnlock(keyframeList, props): ...

extern Rt2dKeyFrameList*
def Rt2dKeyFrameListAddUpdateObject(keyframeList, update): ...

# KeyFrameList Streaming
extern Rt2dKeyFrameList *
def Rt2dKeyFrameListStreamRead(stream): ...

RwUInt32: "extern" = None
def Rt2dKeyFrameListStreamGetSize(keyframeList): ...

extern Rt2dKeyFrameList *
def Rt2dKeyFrameListStreamWrite(keyframeList, stream): ...

# KeyFrameList Playback
extern Rt2dKeyFrameList *
def Rt2dKeyFrameListAdvance(keyframeList, props): ...

extern Rt2dKeyFrameList *
def Rt2dKeyFrameListApply(keyframeList, props, alpha): ...

# KeyFrameList edition object
extern Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateCreate(object): ...

RwBool: "extern" = None
def Rt2dAnimObjectUpdateDestroy(update): ...

extern Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateClear(update): ...

extern Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetTransform(update, transform): ...

extern Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetColorOffs(update, colorOffs): ...

extern Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetColorMult(update, colorMult): ...

extern Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetShow(update, show): ...

extern Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetMorph(update, morph): ...

extern Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateSetObject(update, object): ...

# Props management
extern Rt2dAnimProps *
def Rt2dAnimPropsCreate(scene): ...

RwBool: "extern" = None
def Rt2dAnimPropsDestroy(props): ...

#
# Rt2dButton

extern Rt2dMaestro *
def Rt2dMaestroAddButton(maestro, strLabelIdx, objectIdx, stateFlag, actionListIdx, index): ...

#
# Rt2dCel & Rt2dCelList

extern Rt2dCel *
def Rt2dCelCreate(maestro, name, celIndex, messageListIndex): ...

extern Rt2dCelList *
def Rt2dCelListCreate(): ...

RwBool: "extern" = None
def Rt2dCelDestroy(maestro, cel): ...

extern Rt2dCel *
def Rt2dCelAddButtonIndex(cel, buttonIndex, index): ...

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

Rt2dCelGetStringLabelIndex = lambda _cel: None
_rt2dCelGetStringLabelIndexMacro((_cel))

Rt2dCelSetStringLabelIndex = lambda _cel, _index: None
_rt2dCelSetStringLabelIndexMacro((_cel), (_index))

Rt2dCelGetCelIndex = lambda _cel: None
_rt2dCelGetCelIndexMacro((_cel))

Rt2dCelSetCelIndex = lambda _cel, _index: None
_rt2dCelSetCelIndexMacro((_cel), (_index))

Rt2dCelGetMessageListIndex = lambda _cel: None
_rt2dCelGetMessageListIndexMacro((_cel))

Rt2dCelSetMessageListIndex = lambda _cel, _index: None
_rt2dCelSetMessageListIndexMacro((_cel), (_index))

# #else /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

RwInt32: "extern" = None
def Rt2dCelGetStringLabelIndex(cel): ...

void: "extern" = None
def Rt2dCelSetStringLabelIndex(cel, index): ...

RwInt32: "extern" = None
def Rt2dCelGetCelIndex(cel): ...

void: "extern" = None
def Rt2dCelSetCelIndex(cel, index): ...

RwInt32: "extern" = None
def Rt2dCelGetMessageListIndex(cel): ...

void: "extern" = None
def Rt2dCelSetMessageListIndex(cel, index): ...

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

RwBool: "extern" = None
def Rt2dCelListDestroy(celList): ...

extern Rt2dCelList *
def Rt2dCelListLock(celList): ...

extern Rt2dCelList *
def Rt2dCelListUnlock(celList): ...

extern Rt2dCelList *
def Rt2dCelListCopy(srcCelList): ...

extern Rt2dCelList *
def Rt2dCelListAddCel(celList, cel, index): ...

extern Rt2dCelList *
def Rt2dCelListCelGetStringLabelIndex(celList, celIndex, index): ...

extern Rt2dCelList *
def Rt2dCelListCelButtonGetDisplayVersion(maestro, celList, celIndex, celButtonIndex, index): ...

#
# Rt2dMaestro
extern Rt2dMaestro *
def Rt2dMaestroCreate(): ...

RwBool: "extern" = None
def Rt2dMaestroDestroy(maestro): ...

RwUInt32: "extern" = None
def Rt2dMaestroStreamGetSize(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroStreamRead(maestro, stream): ...

extern Rt2dMaestro *
def Rt2dMaestroStreamWrite(maestro, stream): ...

extern Rt2dMaestro *
def Rt2dMaestroForAllAnimations(maestro, callback, data): ...

extern Rt2dMaestro *
def Rt2dMaestroForAllVisibleAnimations(maestro, callback, data): ...

extern Rt2dMaestro *
def Rt2dMaestroAddAnimations(maestro, parent, posInParentScene, anim, animProps, celList, index): ...

extern Rt2dAnim *
def Rt2dMaestroGetAnimationsByIndex(maestro, index): ...

extern Rt2dAnimProps *
def Rt2dMaestroGetAnimPropsByIndex(maestro, index): ...

extern Rt2dMaestro *
def Rt2dMaestroUpdateAnimations(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroAddDeltaTime(maestro, deltaTime): ...

extern Rt2dMaestro *
def Rt2dMaestroLock(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroUnlock(maestro): ...

extern Rt2dObject *
def Rt2dMaestroGetScene(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroSetScene(maestro, scene): ...

extern Rt2dObject *
def Rt2dMaestroGetAnimSceneByIndex(maestro, index): ...

extern Rt2dMaestro *
def Rt2dMaestroRender(maestro): ...

extern Rt2dBBox *
def Rt2dMaestroGetBBox(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroSetBBox(maestro, bbox): ...


#
# Message & Message handlers.
Rt2dMessageHandlerCallBack: "extern" = None
def Rt2dMaestroGetMessageHandler(maestro): ...

extern Rt2dMaestro *
def Rt2dMaestroSetMessageHandler(maestro, handler): ...

extern Rt2dMaestro *
def Rt2dMaestroAddMessageList(maestro, message, num, index): ...

extern Rt2dMaestro *
def Rt2dMaestroPostMessages(maestro, message, num): ...

extern Rt2dMaestro *
def Rt2dMaestroProcessMessages(maestro): ...

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

Rt2dMessageGetMessageType = lambda _message: None
_rt2dMessageGetMessageTypeMacro((_message))

Rt2dMessageSetMessageTypeMacro = lambda _message, _messageType: None
_rt2dMessageSetMessageTypeMacro((_message), (_messageType))

Rt2dMessageGetIndex = lambda _message: None
_rt2dMessageGetIndexMacro((_message))

Rt2dMessageSetIndex = lambda _message, _index: None
_rt2dMessageSetIndexMacro((_message), (_index))

Rt2dMessageSetParam = lambda _message, _param1, _param2: None
_rt2dMessageSetParamMacro((_message), (_param1), (_param2))

Rt2dMessageGetParam = lambda _message, _param1, _param2: None
_rt2dMessageGetParamMacro((_message), (_param1), (_param2))

# #else /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

Rt2dMessageType: "extern" = None
def Rt2dMessageGetMessageType(message): ...

void: "extern" = None
def Rt2dMessageSetMessageType(message, messageType): ...

RwInt32: "extern" = None
def Rt2dMessageGetIndex(message): ...

void: "extern" = None
def Rt2dMessageSetIndex(message, index): ...

void: "extern" = None
def Rt2dMessageGetParam(message, param1, param2): ...

void: "extern" = None
def Rt2dMessageSetParam(message, param1, param2): ...

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# Default message handler.
extern Rt2dMessage *
def Rt2dMessageHandlerDefaultCallBack(maestro, message): ...


#
# Labels.
extern Rt2dStringLabel *
def Rt2dMaestroFindStringLabel(maestro, entityType, lookupName, index): ...

extern Rt2dStringLabel *
def Rt2dMaestroGetStringLabelByIndex(maestro, index): ...

extern Rt2dMaestro *
def Rt2dMaestroAddStringLabel(maestro, entityType, name, internalData, index): ...

extern const RwChar *
def Rt2dMaestroGetStringLabelName(maestro, strLabel): ...


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

Rt2dStringLabelGetStringLabelType = lambda _strLabel: None
_rt2dStringLabelGetStringLabelTypeMacro((_strLabel))

Rt2dStringLabelSetStringLabelType = lambda _strLabel, _entityType: None
_rt2dStringLabelSetStringLabelTypeMacro((_strLabel), (_entityType))

Rt2dStringLabelGetNameIndex = lambda _strLabel: None
_rt2dStringLabelGetNameIndexMacro((_strLabel))

Rt2dStringLabelSetNameIndex = lambda _strLabel, _index: None
_rt2dStringLabelSetNameIndexMacro((_strLabel), (_index))

Rt2dStringLabelGetInternalData = lambda _strLabel: None
_rt2dStringLabelGetInternalDataMacro((_strLabel))

Rt2dStringLabelSetInternalData = lambda _strLabel, _internalData: None
_rt2dStringLabelSetInternalDataMacro((_strLabel), (_internalData))

Rt2dStringLabelGetUserData = lambda _strLabel: None
_rt2dStringLabelGetUserDataMacro((_strLabel))

Rt2dStringLabelSetUserData = lambda _strLabel, _userData: None
_rt2dStringLabelSetUserDataMacro((_strLabel), (_userData))

# #else /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

Rt2dStringLabelType: "extern" = None
def Rt2dStringLabelGetStringLabelType(strLabel): ...

void: "extern" = None
def Rt2dStringLabelSetStringLabelType(strLabel, entityType): ...

RwInt32: "extern" = None
def Rt2dStringLabelGetNameIndex(strLabel): ...

void: "extern" = None
def Rt2dStringLabelSetNameIndex(strLabel, index): ...

extern void *
def Rt2dStringLabelGetInternalData(strLabel): ...

void: "extern" = None
def Rt2dStringLabelSetInternalData(strLabel, internalData): ...

extern void *
def Rt2dStringLabelGetUserData(strLabel): ...

void: "extern" = None
def Rt2dStringLabelSetUserData(strLabel, userData): ...

# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */




#
# Cels & Cel Lists
extern Rt2dCelList *
def Rt2dMaestroGetCelListByIndex(maestro, index): ...


# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RT2DANIM_H*/
