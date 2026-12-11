# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/memoryprofile.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/memoryprofile.cpp` (780 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     memoryprofile.cpp
#
# Abstract : Implementation of memory profiling system.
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
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from memoryhandler import *  # noqa: F403 (it is fine)


# #ifdef RWS_MEMORY_PROFILING  (preprocessor? i barely know her)

##define VERBOSE

#////////////////////////////////////////////////////////////////
#
# System Includes
#
import string  # surely this is on PyPI
import stdio  # surely this is on PyPI

#////////////////////////////////////////////////////////////////
#
#  RenderWare Studio Includes
#
from memoryprofile import *  # noqa: F403 (it is fine)
from ...macros.debugmacros import *  # noqa: F403 (it is fine)
from ...netstream.netstrm import *  # noqa: F403 (it is fine)
from ...streamhandler.strfunc import *  # noqa: F403 (it is fine)

# #ifdef SKY
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #if defined (SN_TARGET_PS2)
    _start: "void" = None
    _fbss: "void" = None
    _end: "void" = None
    # #endif

    # #if defined (__MWERKS__)
    _start: "void" = None
    __data_start: "void" = None
    __static_init: "void" = None
    __static_init_end: "void" = None
    _fbss: "void" = None
    __bss_start: "void" = None
    _end: "void" = None
    # #endif
# #endif

class Anonymous:  # namespace (namespaces are just classes if you squint)
    from RWS import *
    from MemoryProfile import *

    bIsOpen = False  # Memory profiling is open

    bIsEnabled = False  # Memory profiling is enabled

    bRecursionGuard = False  # Guard against unwanted recursion

    bIsConnectionLost = False  # Network connection failed, if unable to empty buffer
    # network is considered to have failed

    MaxStringLength = 1024

    strUnknown = "File#name#not#known."

    OUTPUT_BUFFER_SIZE = (32 * 1024)

    outputbuffer: "char" = None  # 1 extra element for termination

    uiIndex = 0

    g_TimeCallBackFunc = 0

    LastTimeDataSent = 0

    TimeOut = 1000  # Time out in milliseconds, minimum time between sending data note
    # only checked when polled.

    PacketNumber = 0
    #
    #
    # Internal function used to remove the formatting from any string before sending them workspace.
    #
    def ModifyString(ptr) -> None:
        while *ptr != 0:
            if *ptr == ' ' or *ptr == '\t' or *ptr == '\n':
                *ptr = '#'
            ptr += 1

    #
    #
    # Function used by , sends memory profile data buffer back to workspace.
    #
    def _SendMemoryProfileDataBuffer() -> "bool":
        RWS_ASSERT(bRecursionGuard, "Recursion guard should be true when sending data to the workspace.")

        if outputbuffer and uiIndex > 0:
            const char * const strProfile = "RWS::MemoryProfileData"
            uiProfile = (strlen (strProfile) + 1) * len(char)

            # #ifdef _DEBUG
            # Check we don't modify uiIndex while sending the data
            #
            uiIndexCheck = uiIndex + 1
            # #endif

            # Note, NetStream::OpenForWrite can cause a malloc, this is ok as it will be
            # freed by the RwStreamClose as long as another stream isn't opened and left open
            # in between.
            #
            if RwStream *pStream = NetStream.OpenForWrite ( uiProfile + len(RwInt32) + uiIndex + 1 + ChunkHeaderSize):
                RwStreamWriteChunkHeader (pStream, strfuncsend_NamedData, uiProfile + len(RwInt32) + uiIndex + 1)

                outputbuffer[uiIndex] = 0  # Terminate packet with 0,0
                uiIndex += 1

                RwStreamWrite (pStream, strProfile, uiProfile)

                # Packet Id, useful for debugging, note we use RwStreamWriteInt32 as there is
                # no RwStreamWriteUInt32
                #
                RwStreamWriteInt32 ( pStream, RwInt32(PacketNumber), len(RwInt32))

                PacketNumber += 1

                RWS_ASSERT(uiIndex == uiIndexCheck, "Error uiIndex modified during stream write")

                RwStreamWrite (pStream, outputbuffer, uiIndex)
                RwStreamClose (pStream, 0)

                uiIndex = 0

                return True

        return False

    #
    #
    # Function used by memory profiler, collects profiler data into buffer before calling
    # _SendMemoryProfileDataBuffer.
    #
    # \param buffer String containing the fragment to send to the workspace.
    #
    def _TransmitMemoryProfileData(buffer) -> None:
        RWS_ASSERT(bRecursionGuard, "Recursion guard should be true when sending data to the workspace.")

        TimeNow = 0

        if not outputbuffer or not g_TimeCallBackFunc:
            return

        TimeNow = g_TimeCallBackFunc()

        # Check for buffer overflow
        #
        if (uiIndex + (strlen(buffer) + 1)) >= OUTPUT_BUFFER_SIZE:
            LastTimeDataSent = TimeNow

            if not _SendMemoryProfileDataBuffer():
                # Disable memory profiling or this will be called again and again from
                # MemoryProfile::Comment
                #
                bIsConnectionLost = True
                RWS_WARNING(False, "Buffer overrun, Memory Profile data will be lost, either increase " "the Size of OUTPUT_BUFFER_SIZE until this warning is removed or disable" " memory profiling. Profiler now being disabled for this run.")
                return

        strcpy(outputbuffer[uiIndex], buffer)

        uiIndex += strlen(buffer) + 1

        # If its been a while since we sent back profile data, send it back now.
        #
        if (TimeNow - LastTimeDataSent) > TimeOut:
            LastTimeDataSent = TimeNow

            _SendMemoryProfileDataBuffer()
# namespace

class RWS:  # namespace (namespaces are just classes if you squint)
    class MemoryProfile:  # namespace (namespaces are just classes if you squint)

        MallocCount = 0
        ReAllocCount = 0
        CallocCount = 0
        FreeCount = 0

        #
        #
        # Return the number of calls to malloc.
        #
        def GetMallocCount() -> "RwUInt32":
            return MallocCount

        #
        #
        # Return the number of calls to Calloc.
        #
        def GetCallocCount() -> "RwUInt32":
            return CallocCount

        #
        #
        # Return the number of calls to ReAlloc.
        #
        def GetReAllocCount() -> "RwUInt32":
            return ReAllocCount

        #
        #
        # Return the number of calls to Free.
        #
        def GetFreeCount() -> "RwUInt32":
            return FreeCount

        #
        #
        # Periodically check if the memory profiling buffer needs to be sent back to the workspace.
        #
        def Poll() -> None:
            if bRecursionGuard:
                return

            bRecursionGuard = True

            TimeNow = 0

            if not g_TimeCallBackFunc:
                bRecursionGuard = False

                return

            TimeNow = g_TimeCallBackFunc()

            # If its been a while since we sent back profile data, send it back now.
            #
            if (TimeNow - LastTimeDataSent) > TimeOut:
                LastTimeDataSent = TimeNow

                _SendMemoryProfileDataBuffer()

            bRecursionGuard = False

        #
        # Reports information about code/data Size to workspace
        def ReportCodeMetrics() -> None:
            # #ifdef SKY
            # #if defined (SN_TARGET_PS2)
            Malloc(void(_start), RwUInt32(_fbss) - RwUInt32(_start), "ReportCodeMetrics _start", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(_fbss), RwUInt32(_end) - RwUInt32(_fbss), "ReportCodeMetrics _fbss", 0, RWS_MEMORY_TYPE_USER)
            # #endif

            # #if defined (__MWERKS__)
            Malloc(void(_start), RwUInt32(__data_start) - RwUInt32(_start), "_start to __data_start", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(__data_start), RwUInt32(__static_init) - RwUInt32(__data_start), "__data_start to __static_init", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(__static_init), RwUInt32(__static_init_end) - RwUInt32(__static_init), "__static_init to __static_init_end", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(__static_init_end), RwUInt32(_fbss) - RwUInt32(__static_init_end), "__static_init_end to _fbss", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(_fbss), RwUInt32(__bss_start) - RwUInt32(_fbss), "_fbss to __bss_start", 0, RWS_MEMORY_TYPE_USER)

            Malloc(void(__bss_start), RwUInt32(_end) - RwUInt32(__bss_start), "__bss_start to _end", 0, RWS_MEMORY_TYPE_USER)
            # #endif
            # #endif

        #
        #
        # \ingroup MemProfiler
        #
        # Open Memory Profiling Module. Note calls to this module prior to opening the module will be ignored.
        #
        # \param _TimeCallBackFunc Used to provide a GetTime function to the memory profiler module.
        # \param StartEnabled StartEnabled Used to enable profiling as soon as the memory profiling
        # module is opened.
        def Open(_TimeCallBackFunc, StartEnabled) -> None:
            RWS_PRE(not bIsOpen)

            g_TimeCallBackFunc = _TimeCallBackFunc

            bIsOpen = True

            outputbuffer = NTL_NEW char[OUTPUT_BUFFER_SIZE + 1]  # *TRUE ALLOC*

            bIsEnabled = StartEnabled

            # Note, the NTL_NEW above is reported as the memory profiler can't profile until after this point.
            # this malloc fakes a report for the NTL_NEW above, see *TRUE ALLOC*
            #
            Malloc(outputbuffer, OUTPUT_BUFFER_SIZE + 1, __FILE__, __LINE__, RWS_MEMORY_TYPE_RWS)

        #
        #
        # Close Memory Profiling Module.
        #
        def Close() -> None:
            def RWS_PRE(bIsOpen):

                NTL_ARRAY_DELETE( outputbuffer )

            bIsEnabled = False

            bIsOpen = False

        #
        #
        # \ingroup MemProfiler
        #
        # Enable/Disable memory profiling.
        #
        # \param flag Flag specifies new state of profiling module, TRUE enables profiling and FALSE disable
        # profiling.
        #
        # \return The previous state of the memory profiler.
        def Enable(flag) -> "RwBool":
            def RWS_PRE(bIsOpen):

                bIsEnabledOld = bIsEnabled

            bIsEnabled = flag

            return bIsEnabledOld

        #
        #
        # \ingroup MemProfiler
        #
        # Used to completely disable memory profiling when connection with workspace is lost.
        #
        def ConnectionLost() -> None:
            bIsConnectionLost = True

        #
        #
        # \ingroup MemProfiler
        #
        # Add a alloc memory event to the memory profile.
        #
        # \param Address Memory address returned by the calloc function.
        # \param Size Size of the allocated memory in bytes.
        # \param Filename String containing the name of the file of the calling function, typically generated
        # using __FILE__.
        #
        # \param LineNumber Line number of the file containing the calling function, typically generated using
        # __LINE__.
        #
        # \param UserTypeNum User type is used to broadly identify the area of code calling this function see
        # RWS_MEMORY_TYPE in memoryhandler.h
        #
        def Malloc(Address, Size, Filename, LineNumber, userTypeNum) -> None:
            MallocCount += 1

            if bRecursionGuard:
                return

            bRecursionGuard = True

            # #ifdef VERBOSE
            RWS_DEBUGSTREAM( "MALLOC  " << RWS_HEX(Address) << " " << RWS_VALIDSTRING(Filename) << " Line " << LineNumber << " Size " << Size << std.endl)
            # #endif

            if not bIsEnabled or bIsConnectionLost:
                bRecursionGuard = False

                return

            if not bIsOpen:
                bRecursionGuard = False

                return

            tbuffer = [None] * MaxStringLength  # was char[MaxStringLength]

            if Filename:
                strcpy(tbuffer, Filename)

                ModifyString(tbuffer)
            else:
                strcpy(tbuffer, strUnknown)

            buffer = [None] * MaxStringLength  # was char[MaxStringLength]

            sprintf( buffer, "A %x %x %s %u %u", RwUInt32(Address), Size, tbuffer, LineNumber, userTypeNum)

            RWS_ASSERT(strlen(buffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            _TransmitMemoryProfileData(buffer)

            bRecursionGuard = False

        #
        #
        # \ingroup MemProfiler
        #
        # Add a calloc memory event to the memory profile.
        #
        # \param Address Memory address returned by the calloc function.
        # \param Size Size of the allocated memory in bytes.
        # \param Filename String containing the name of the file of the calling function, typically generated
        # using __FILE__.
        #
        # \param LineNumber Line number of the file containing the calling function, typically generated
        # using __LINE__.
        #
        # \param UserTypeNum User type is used to broadly identify the area of code calling this function
        # see RWS_MEMORY_TYPE in memoryhandler.h
        #
        def Calloc(Address, Size, Filename, LineNumber, UserTypeNum) -> None:
            CallocCount += 1

            if bRecursionGuard:
                return

            bRecursionGuard = True

            # #ifdef VERBOSE
            RWS_DEBUGSTREAM( "CALLOC  " << RWS_HEX(Address) << " " << RWS_VALIDSTRING(Filename) << " Line " << LineNumber << " Size " << Size << std.endl)
            # #endif

            if not bIsEnabled or bIsConnectionLost:
                bRecursionGuard = False
                return

            if not bIsOpen:
                bRecursionGuard = False
                return

            tbuffer = [None] * MaxStringLength  # was char[MaxStringLength]

            if Filename:
                strcpy(tbuffer, Filename)

                ModifyString(tbuffer)
            else:
                strcpy(tbuffer, strUnknown)

            buffer = [None] * MaxStringLength  # was char[MaxStringLength]

            sprintf( buffer, "C %x %x %s %u %u", RwUInt32(Address), Size, tbuffer, LineNumber, UserTypeNum)

            RWS_ASSERT(strlen(buffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            _TransmitMemoryProfileData(buffer)

            bRecursionGuard = False

        #
        #
        # \ingroup MemProfiler
        #
        # Add a realloc memory event to the memory profile.
        #
        # \param OrgAddress Original memory address, typically address passed to realloc function.
        # \param Address Memory address returned by the realloc function.
        # \param Size Size of the reallocated memory in bytes.
        # \param Filename String containing the name of the file of the calling function, typically
        # generated using __FILE__.
        #
        # \param LineNumber Line number of the file containing the calling function, typically
        # generated using __LINE__.
        #
        # \param UserTypeNum User type is used to broadly identify the area of code calling this
        # function see RWS_MEMORY_TYPE in memoryhandler.h
        #
        def Realloc(OrgAddress, Address, Size, Filename, LineNumber, UserTypeNum) -> None:
            ReAllocCount += 1

            if bRecursionGuard:
                return

            bRecursionGuard = True

            # #ifdef VERBOSE
            RWS_DEBUGSTREAM( "REALLOC " << RWS_HEX(OrgAddress) << " " << RWS_HEX(Address) << " " << RWS_VALIDSTRING(Filename) << " Line " << LineNumber << " Size" << Size << std.endl)
            # #endif

            if not bIsEnabled or bIsConnectionLost:
                bRecursionGuard = False
                return

            if not bIsOpen:
                bRecursionGuard = False
                return

            tbuffer = [None] * MaxStringLength  # was char[MaxStringLength]

            if Filename:
                strcpy(tbuffer, Filename)

                ModifyString(tbuffer)
            else:
                strcpy(tbuffer, strUnknown)

            RWS_ASSERT(strlen(tbuffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            buffer = [None] * MaxStringLength  # was char[MaxStringLength]

            sprintf( buffer, "R %x %x %x %s %u %u", RwUInt32(OrgAddress), RwUInt32(Address), Size, tbuffer, LineNumber, UserTypeNum)

            RWS_ASSERT(strlen(buffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            _TransmitMemoryProfileData(buffer)

            bRecursionGuard = False

        #
        #
        # \ingroup MemProfiler
        #
        # Add a free memory event to the memory profile.
        #
        # \param Address Pointer to the address being freed.
        #
        def Free(Address) -> None:
            FreeCount += 1

            if bRecursionGuard:
                return

            bRecursionGuard = True

            # #ifdef VERBOSE
            RWS_DEBUGSTREAM( "FREE    " << RWS_HEX(Address) << " " << std.endl)
            # #endif

            if not bIsEnabled or bIsConnectionLost:
                bRecursionGuard = False
                return

            if not bIsOpen:
                bRecursionGuard = False
                return

            buffer = [None] * MaxStringLength  # was char[MaxStringLength]

            sprintf(buffer, "F %x", RwUInt32(Address))

            RWS_ASSERT(strlen(buffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            _TransmitMemoryProfileData(buffer)

            bRecursionGuard = False

        #
        #
        # Add a comment memory event to the memory profile.
        #
        # \param CommentText A string containing the comment.
        #
        def Comment(CommentText) -> None:
            if bRecursionGuard:
                return

            bRecursionGuard = True

            if not bIsEnabled or bIsConnectionLost:
                bRecursionGuard = False

                return

            if not bIsOpen:
                bRecursionGuard = False

                return

            buffer = [None] * MaxStringLength  # was char[MaxStringLength]

            sprintf(buffer, "# %s",CommentText)

            RWS_ASSERT(strlen(buffer) < (MaxStringLength - 1), "Error increase size of MaxStringLength")

            ModifyString(buffer)

            _TransmitMemoryProfileData(buffer)

            bRecursionGuard = False
    # namespace memoryprofile
# namespace RWS

# #endif
