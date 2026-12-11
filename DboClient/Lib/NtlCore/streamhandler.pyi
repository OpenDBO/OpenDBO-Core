# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/streamhandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/streamhandler.h` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     StreamHandler.h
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
# Copyright (c) 2000 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef _STREAMHANDLER_H_  (preprocessor? i barely know her)
_STREAMHANDLER_H_ = True

# #ifdef _MSC_VER
# #pragma warning (disable: 4786)
# #endif

import rwcore  # surely this is on PyPI
import map  # surely this is on PyPI

class RWS:  # namespace (namespaces are just classes if you squint)
    # typedef void (*StreamChunkHandler)(RwChunkHeaderInfo &rChunkHeader, RwStream *pStream)

    #
    #
    # \ingroup Stream
    #
    # \page StreamOverview Overview
    #
    # The RenderWare Studio Workspace sends commands and data to the Framework
    # via a RwStream. A stream handler reads the chunk id of the next chunk from the stream and
    # acts on them accordingly by calling a registered chunk handler for that chunk id. If no
    # chunk handler has been registered then the chunk is skipped.
    #


    #
    #
    # \ingroup Stream
    #
    # This class is used to process RenderWare streams, by maintaining a list of chunk handlers each
    # of which is used to process a particular chunk type.
    #
    class CStreamHandler:
        # public:  (we are all consenting adults here)

        def ProcessStream(self, pStream) -> None: ...

        def RegisterChunkHandler(self, ChunkType, ChunkHandler) -> None: ...

        def UnRegisterChunkHandler(self, ChunkType) -> None: ...

        def Instance(self) -> "CStreamHandler": ...

        def RegisterStreamChunkHandlers(self) -> None: ...

        def UnRegisterStreamChunkHandlers(self) -> None: ...

        # protected:  (we are all consenting adults here)

        def RwStreamEOF(self, pStream) -> "bool": ...

        # private:  (we are all consenting adults here)

        StreamChunkHandlerMap = dict

        self.m_StreamChunkHandlerMap: "StreamChunkHandlerMap" = None

        self.m_RwChunkHeaderInfo: "RwChunkHeaderInfo" = None
        /**< Chunk header of currently processed chunk */

# #endif
