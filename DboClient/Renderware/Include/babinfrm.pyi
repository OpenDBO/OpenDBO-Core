# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/babinfrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/babinfrm.h` (119 lines of C++)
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
# Module  : babinfrm.h                                                    *
# *
# Purpose : Binary frame handling functions.                              *
# *

# #ifndef RWBINFRM_H  (preprocessor? i barely know her)
RWBINFRM_H = True

#
# Includes

from baframe import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global types

rwFrameList = struct rwFrameList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwFrameList:
    self.frames: "RwFrame" = None
    self.numFrames: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Global Variables

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Frame binary format

    void: "extern" = None
    RwFrameListSetAutoUpdate(RwBool flag)


    RwInt32: "extern" = None
    RwFrameRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwFrameSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)


    extern rwFrameList *
    _rwFrameListInitialize(rwFrameList *frameList, RwFrame *frame)

    RwBool: "extern" = None
    _rwFrameListFindFrame(const rwFrameList *frameList, const RwFrame *frame, RwInt32 *npIndex)

    extern rwFrameList *
    _rwFrameListDeinitialize(rwFrameList *frameList)

    RwUInt32: "extern" = None
    _rwFrameListStreamGetSize(const rwFrameList *frameList)

    extern rwFrameList *
    _rwFrameListStreamRead(RwStream *stream, rwFrameList *fl)

    extern const rwFrameList *
    _rwFrameListStreamWrite(const rwFrameList *frameList, RwStream *stream)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Comparibility macros

rwFrameListInitialize = lambda frameList,frame: None
_rwFrameListInitialize(frameList,frame)

rwFrameListFindFrame = lambda frameList, frame, index: None
_rwFrameListFindFrame(frameList, frame, index)

rwFrameListDeinitialize = lambda frameList: None
_rwFrameListDeinitialize(frameList)

rwFrameListStreamGetSize = lambda frameList: None
_rwFrameListStreamGetSize(frameList)

rwFrameListStreamRead = lambda stream, fl: None
_rwFrameListStreamRead(stream, fl)

rwFrameListStreamWrite = lambda frameList, stream: None
_rwFrameListStreamWrite(frameList, stream)

# RWPUBLICEND

# #endif /* RWBINFRM_H */
