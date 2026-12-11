# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/babintex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/babintex.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : babintex.h                                                    *
# *
# Purpose : Binary texture handling functions.                            *
# *

# #ifndef RWBINTEX_H  (preprocessor? i barely know her)
RWBINTEX_H = True

#
# Includes

from batextur import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global types
RwTextureChunkInfo = struct rpTextureChunkInfo

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpTextureChunkInfo:
    self.filtering: "RwTextureFilterMode" = None
    self.addressingU: "RwTextureAddressMode" = None
    self.addressingV: "RwTextureAddressMode" = None
# #endif /* (!defined(DOXYGEN)) */

# Bit flags defining properties of textures when stream
class RwTextureStreamFlags(IntEnum):
    rwNATEXTURESTREAMFLAG = 0x00
    rwTEXTURESTREAMFLAGSUSERMIPMAPS = 0x01
    rwTEXTURESTREAMFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureStreamFlags = enum RwTextureStreamFlags
# RWPUBLICEND

#
# Global Variables

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # RWPUBLICEND

    # RWPUBLIC
    # Texture binary format
    RwInt32: "extern" = None
    RwTextureRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwTextureSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwUInt32: "extern" = None
    RwTextureStreamGetSize(const RwTexture *texture)

    extern RwTexture *
    RwTextureStreamRead(RwStream *stream)

    extern const RwTexture *
    RwTextureStreamWrite(const RwTexture *texture, RwStream *stream)

    # Texture dictionary binary format
    RwInt32: "extern" = None
    RwTexDictionaryRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)

    RwInt32: "extern" = None
    RwTexDictionarySetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)

    RwUInt32: "extern" = None
    RwTexDictionaryStreamGetSize(const RwTexDictionary *texDict)

    RwTexDictionary: "extern" = None
    *RwTexDictionaryStreamRead(RwStream *stream)

    extern const RwTexDictionary *
    RwTexDictionaryStreamWrite(const RwTexDictionary *texDict, RwStream *stream)

    extern RwTextureChunkInfo *
    _rwTextureChunkInfoRead(RwStream *stream, RwTextureChunkInfo *textureChunkInfo, RwInt32 *bytesRead)

    # Compatibility macro

    RwTextureChunkInfoRead = lambda _stream, _textureChunkInfo, _bytesRead: None
    _rwTextureChunkInfoRead(_stream, _textureChunkInfo, _bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWBINTEX_H */
