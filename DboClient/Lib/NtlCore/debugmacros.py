# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/debugmacros.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/debugmacros.cpp` (329 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     DebugMacros.cpp
#
# Abstract : Support for RWS debug macros.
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
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#
from precomp_ntlcore import *  # noqa: F403 (it is fine)
from debugmacros import *  # noqa: F403 (it is fine)

# #ifndef NDEBUG

class RWS:  # namespace (namespaces are just classes if you squint)
    class Anonymous:  # namespace (namespaces are just classes if you squint)
        CallDepth = 0

    def _IncCallDepth() -> None:
        CallDepth += 1
    def _DecCallDepth() -> None:
        CallDepth -= 1
    def _GetCallDepth() -> "int":
        return CallDepth

    def _IndentToCallDepth() -> None:
        for i in range(0, CallDepth):
            RWS_DEBUGSTREAM(".")

# #endif // #ifndef NDEBUG

# #ifdef RWS_TRACE_METRICS  (preprocessor? i barely know her)
class RWS:  # namespace (namespaces are just classes if you squint)
    class Anonymous:  # namespace (namespaces are just classes if you squint)
        OUTPUT_BUFFER_SIZE = (64 * 1024)

        outputbuffer = [None] * OUTPUT_BUFFER_SIZE + 1  # was RwChar[OUTPUT_BUFFER_SIZE + 1]  # 1 extra element for termination

        uiIndex = 0

    #
    #
    # Function used by RWS_SEND_TRACE_METRICS macro, sends metrics data buffer back to workspace.
    #
    def _SendMetricsDataBuffer() -> None:
        RWS_FUNCTION("RWS::_SendMetricsDataBuffer")

        if uiIndex > 0:
            MetricsData = RWSTRING ("RWS::MetricsData")
            nMessageSize = (rwstrlen (MetricsData) + 1) * len(RwChar)

            outputbuffer[uiIndex] = 0  # Terminate packet with 0,0
            uiIndex += 1

            # #ifdef RWS_MEMORY_PROFILING
            # Open for write can cause a memory allocation, if it does it is released when
            # RwStreamClose is called, so it is ok to leave this out of the memory profile.
            #
            flag = MemoryProfile.Enable(False)
            # #endif

            if RwStream *pStream = NetStream.OpenForWrite ( nMessageSize + uiIndex + ChunkHeaderSize):
                RwStreamWriteChunkHeader (pStream, strfuncsend_NamedData, nMessageSize + uiIndex)
                RwStreamWrite (pStream, MetricsData, nMessageSize)
                RwStreamWrite (pStream, outputbuffer, uiIndex)
                RwStreamClose (pStream, 0)

            # #ifdef RWS_MEMORY_PROFILING
            MemoryProfile.Enable(flag)
            # #endif

            uiIndex = 0

        RWS_RETURNVOID()

    #
    #
    # Function used by RWS_TRACE_METRIC macro, collects metrics data buffer.
    #
    # \param pName A pointer to a string containing the name of the metric, this name is used to
    # identify the metric in the workspace.
    #
    # \param uiTime Time stamp of metrics data, X axis of Metrics view in Workspace.
    #
    # \param rVar Value of metric, Y axis of Metrics view in Workspace.
    #
    def _TransmitMetricsData(pName, uiTime, rVar) -> None:
        RWS_FUNCTION("RWS::_TransmitMetricsData")

        TEMP_BUFFER_SIZE = 255

        buffer = [None] * TEMP_BUFFER_SIZE  # was RwChar[TEMP_BUFFER_SIZE]

        ptr = pName

        while *ptr != 0:
            if *ptr == ' ' or *ptr == '\t':
                RWS_ASSERTFAIL("RWS_TRACE_METRIC, name cannot contain tabs or spaces.")

            ptr += 1

        sprintf(buffer, "%s %d %f", pName, uiTime, rVar)

        RWS_ASSERT((rwstrlen(buffer) < TEMP_BUFFER_SIZE), "RWS_TRACE_METRIC, TEMP_BUFFER_SIZE overrun, increase the size of TEMP_BUFFER_SIZE")

        if (uiIndex + (rwstrlen(buffer) + 1)) >= OUTPUT_BUFFER_SIZE:
            _SendMetricsDataBuffer()

        rwstrcpy(outputbuffer[uiIndex], buffer)

        uiIndex += rwstrlen(buffer) + 1

        RWS_RETURNVOID()
# #endif


# #ifdef RWS_FUNCTIONPROFILE
class RWS:  # namespace (namespaces are just classes if you squint)

    PROFILE_BUFFER_SIZE = (2024)
    profiledatabuffer = [None] * PROFILE_BUFFER_SIZE + 1  # was char[PROFILE_BUFFER_SIZE + 1]  # 1 extra element for termination
    ProfileData = "RWS::ProfilerData"
    uiProfileIndex = 0

    #
    #
    # Function used to send profiler data back to the workspace.
    #
    def _SendProfileDataBuffer(id, HasChild, fps, totaltime, pParent, pFunction, Calls, time, pFileName, LineNumber, childTime) -> None:
        RWS_FUNCTION("RWS::_SendProfileDataBuffer")

        nMessageSize = (rwstrlen (ProfileData) + 1) * len(char)

        # #ifdef SKY
        PlatformId = "PS2"
        # #endif

        # #ifdef _XBOX
        PlatformId = "Xbox"
        # #endif

        # #ifdef _WINDOWS
        # #if defined(D3D8_DRVMODEL_H) || defined(D3D9_DRVMODEL_H)
        PlatformId = "DirectX"
        # #endif

        # #ifdef OPENGL_DRVMODEL_H
        PlatformId = "OpenGL"
        # #endif
        # #endif

        # #ifdef DOLPHIN
        PlatformId = "GameCube"
        # #endif

        i = 0
        pTempFileName = [None] * 1000  # was char[1000]
        rwstrcpy (pTempFileName, pFileName)

        # Because a file name can contain spaces  we need to replace those spaces with another character
        # or the string will get passed incorrectly by the profiler control.
        for i in range(0, rwstrlen(pTempFileName)):
            if pTempFileName[i] == ' ':
                pTempFileName[i] = '#'

        pTempFunctionName = [None] * 1000  # was char[1000]
        rwstrcpy (pTempFunctionName, pFunction)

        # The function name string passed into RWS_FUNCTION could contain spaces, so before sending the
        # data to the workspace, go through the string and put a '#' in their place.
        for i in range(0, rwstrlen(pTempFunctionName)):
            if pTempFunctionName[i] == ' ':
                pTempFunctionName[i] = '#'

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        sprintf_s (profiledatabuffer, PROFILE_BUFFER_SIZE + 1, "RwsChildData %d %d %f %s %s %d %f %s %d %d %f", id, fps, totaltime, pParent, pFunction, Calls, time, pTempFileName, LineNumber, HasChild, childTime)
        # #else
        sprintf (profiledatabuffer, "RwsChildData %d %d %f %s %s %d %f %s %d %d %f", id, fps, totaltime, pParent, pFunction, Calls, time, pTempFileName, LineNumber, HasChild, childTime)
        # #endif

        uiProfileIndex = rwstrlen(profiledatabuffer) + 1

        # #ifdef RWS_MEMORY_PROFILING
        # Open for write can cause a memory allocation, if it does it is released when
        # RwStreamClose is called, so it is ok to leave this out of the memory profile.
        #
        flag = MemoryProfile.Enable(False)
        # #endif

        #      if (RwStream *pStream = NetStream::OpenForWrite (nMessageSize + uiProfileIndex + ChunkHeaderSize))
        #      {
        #         RwStreamWriteChunkHeader (pStream, strfuncsend_NamedData,nMessageSize + uiProfileIndex);
        #         RwStreamWrite (pStream, ProfileData, nMessageSize);
        #         RwStreamWrite (pStream, profiledatabuffer, uiProfileIndex);
        #         RwStreamClose (pStream, 0);
        #     }

        # #ifdef RWS_MEMORY_PROFILING
        MemoryProfile.Enable(flag)
        # #endif

        RWS_RETURNVOID()


    #
    #
    # Function used to send a flag to the workspace informing that a new child is on its way, and to reset the
    # profile node list.  This is needed because data sent to the workspace is buffered up to save on sending
    # excess network traffic.  If the buffer is partially full when a new child is sent,  some data from a previous
    # child will get sent and give incorrect readings in the workspace.
    #
    def _SendProfileNewChildFlag() -> None:
        RWS_FUNCTION("RWS::_SendProfileDataBuffer")

        nMessageSize = (rwstrlen (ProfileData) + 1) * len(char)

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        sprintf_s (profiledatabuffer, PROFILE_BUFFER_SIZE + 1, "RwsNewChild")
        # #else
        sprintf (profiledatabuffer, "RwsNewChild")
        # #endif

        uiProfileIndex = rwstrlen(profiledatabuffer) + 1

        # #ifdef RWS_MEMORY_PROFILING
        # Open for write can cause a memory allocation, if it does it is released when
        # RwStreamClose is called, so it is ok to leave this out of the memory profile.
        #
        flag = MemoryProfile.Enable(False)
        # #endif

        #      if (RwStream *pStream = NetStream::OpenForWrite (nMessageSize + uiProfileIndex + ChunkHeaderSize))
        #      {
        #         RwStreamWriteChunkHeader (pStream, strfuncsend_NamedData,nMessageSize + uiProfileIndex);
        #         RwStreamWrite (pStream, ProfileData, nMessageSize);
        #         RwStreamWrite (pStream, profiledatabuffer, uiProfileIndex);
        #         RwStreamClose (pStream, 0);
        #      }

        # #ifdef RWS_MEMORY_PROFILING
        MemoryProfile.Enable(flag)
        # #endif

        RWS_RETURNVOID()

# #endif
