# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/streamhandler.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/streamhandler.cpp` (326 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     StreamHandler.cpp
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
##define RWS_CALLSTACKENABLE
##define RWS_TRACEENABLE
from precomp_ntlcore import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from memoryhandler import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////
#
# RenderWare Includes
#
import rtfsyst  # surely this is on PyPI

#////////////////////////////////////////////////////////////////
#
# RenderWare Studio Includes
#
from streamhandler import *  # noqa: F403 (it is fine)
from strfunc import *  # noqa: F403 (it is fine)
from debugmacros import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
class Anonymous:  # namespace (namespaces are just classes if you squint)
    @dataclass  # was a struct
    class IdToTextTable_tag:
        self.Id: "RwInt32" = None
        self.pName: "RwChar" = None

    IdToTextTable strfunc_func_IdToTextTable[]=

    #
    # Helper function for converting a chunk Id into a meaningful name.
    def IdToText(Id) -> "RwChar":
        RWS_FUNCTION("NULL::IdToText")

        for i in range(0, len(strfunc_func_IdToTextTable) / len(IdToTextTable)):
            if Id == strfunc_func_IdToTextTable[i].Id:
                RWS_RETURN(strfunc_func_IdToTextTable[i].pName)
        RWS_RETURN("Unknown Id")
# #endif

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # Used to return the single instance of CStreamHandler.
    #
    def Instance(self) -> "CStreamHandler":
        RWS_FUNCTION("RWS::CStreamHandler::Instance")

        _CStreamHandler: "CStreamHandler" = None

        RWS_RETURN(_CStreamHandler)

    #
    #
    # Register a function responsible for handling a specific chunk id. Chunk Id's are used to identify
    # regions of a RenderWare stream.
    #
    # \param ChunkType The identity of the chunk.
    # \param ChunkHandler The chunk handler function.
    #
    def RegisterChunkHandler(self, ChunkType, ChunkHandler) -> None:
        RWS_FUNCTION("RWS::CStreamHandler::RegisterChunkHandler")

        pCStreamHandler = Instance()

        # Check if we already have a chunk handler for this chunk type registered
        #
        it = pCStreamHandler.m_StreamChunkHandlerMap.find(ChunkType)

        if it != pCStreamHandler.m_StreamChunkHandlerMap.end():
            RWS_ASSERTFAIL("Unable to register chunk handler, a chunk handler for the specified chunk id has already" " been registered. Chunk type = " << ChunkType)
        else:
            pCStreamHandler.m_StreamChunkHandlerMap.insert(StreamChunkHandlerMap.value_type(ChunkType, ChunkHandler))

        RWS_RETURNVOID()

    #
    #
    # Unregister a chunk handler function \see RegisterChunkHandler
    #
    def UnRegisterChunkHandler(self, ChunkType) -> None:
        RWS_FUNCTION("RWS::CStreamHandler::UnRegisterChunkHandler")

        pCStreamHandler = Instance()

        pCStreamHandler.m_StreamChunkHandlerMap.erase(ChunkType)

        RWS_RETURNVOID()

    #
    #
    # \ref CStreamHandler::RwStreamEOF, extends RenderWare Streams to provide an EOF test.
    #
    # \param _pStream Pointer to a RwStream object.
    #
    # \return Returns true if stream is at the end, otherwise false.
    #
    def RwStreamEOF(self, _pStream) -> "bool":
        RWS_FUNCTION("RWS::CStreamHandler::RwStreamEOF")

        RWS_PRE(_pStream)

        match _pStream.type:
            case rwSTREAMFILENAME:
                case rwSTREAMFILE:
                    fp = _pStream.Type.file.fpFile
                    if RwFeof(fp):
                        RWS_RETURN(True)
            break
            case rwSTREAMMEMORY:
                smpMem = &_pStream.Type.memory

                if smpMem.nSize == smpMem.position:
                    RWS_RETURN(True)
            break
            case rwSTREAMCUSTOM:
                # The custom _pStream is the network _pStream, because there is no overload for eof
                # we have modified the network _pStream so that reading into a buffer of 0 or a size of
                # 0 bytes returns the length of the _pStream remaining.
                #
                if _pStream.Type.custom.sfnread(_pStream.Type.custom.data, 0, 0) == 0:
                    RWS_RETURN(True)
            break
            case _:
                RWS_ASSERTFAIL("Unknown Stream Type.")

        RWS_RETURN(False)

    #
    #
    # ref CStreamHandler::ProcessStream, Entry point for receiving command packets,
    # determine type of command and calls respective function.
    #
    # \param pStream A pointer to a RenderWare stream.
    #
    def ProcessStream(self, pStream) -> None:
        RWS_FUNCTION("RWS::CStreamHandler::ProcessStream")

        RWS_PRE(pStream)

        # For each chunk
        #
        while not RwStreamEOF(pStream):
            RwStreamReadChunkHeaderInfo(pStream, Instance().m_RwChunkHeaderInfo)

            # Check if we have a chunk handler registered
            #
            const StreamChunkHandlerMap.iterator it =
            Instance().m_StreamChunkHandlerMap.find(Instance().m_RwChunkHeaderInfo.type)

            # Yes then call the handler
            #
            if it != Instance().m_StreamChunkHandlerMap.end():
                pFunc = it.second

                # Process the chunk
                #
                pFunc(Instance().m_RwChunkHeaderInfo, pStream)
            else:
                # No then don't process this chunk, skip it.
                #
                RwStreamSkip(pStream, Instance().m_RwChunkHeaderInfo.length)
        RWS_RETURNVOID()

    class Anonymous:  # namespace (namespaces are just classes if you squint)
        #
        #
        # Validate RenderWare Studio Stream version number.
        #
        def VersionNumber(rChunkHeader, pStream) -> None:
            RWS_FUNCTION("RWS::CDefaultStreamHandler::VersionNumber")

            # 형석
            buffer = char(NTL_NEW char[rChunkHeader.length])

            RwStreamRead(pStream, buffer, rChunkHeader.length)

            RWS_ASSERT((*RwUInt32(buffer)) == 0x0100, "Incompatible RenderWare Studio Stream, version number ( " << (*RwUInt32(buffer)) << " )")

            # 형석
            RWS_ARRAY_DELETE(buffer)

            RWS_RETURNVOID()

    #
    #
    # Register the chunk handlers implemented by CStreamHandler:, \see strfunc_func \see CStreamHandler.
    #
    # CStreamHandler: implements the following chunk handlers, \ref strfunc_VersionNumber.
    #
    def RegisterStreamChunkHandlers(self) -> None:
        CStreamHandler.RegisterChunkHandler(MAKECHUNKID (rwVENDORID_CRITERIONRM, strfunc_VersionNumber), VersionNumber)

    #
    #
    # Unregister the chunk handlers implemented by CResourceManager, \see strfunc_func \see CStreamHandler.
    #
    def UnRegisterStreamChunkHandlers(self) -> None:
        CStreamHandler.UnRegisterChunkHandler(MAKECHUNKID (rwVENDORID_CRITERIONRM, strfunc_VersionNumber))

# rwVENDORID_CRITERIONRM
