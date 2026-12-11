# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/memoryprofile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/memoryprofile.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     memoryprofile.h
#
# Abstract : Interface definition of memory profiling system.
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
# Copyright (c) 2003 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef __MEMORYPROFILE_H_  (preprocessor? i barely know her)
__MEMORYPROFILE_H_ = True

#
#
# \ingroup MemProfiler
#
# \page MemProfilerOverview Overview
#
# The Memory Profile module hooks into the memory handler and feeds back data relating to dynamic memory
# allocations to the workspace. This data can be visualized using the RWSMemoryProfiler control in the
# workspace. Line and file number information is passed back to the workspace if available, \see RWS_NEW.
#
# \note The profiler needs to send a continuous stream of data to the workspace from startup, disconnecting
# will interrupt this stream. Any subsequent data cannot be interpreted by the workspace. Therefore on a
# disconnect the memory profiler stops sending data.

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # \ingroup MemProfiler
    #
    # Memory Profiling.
    class MemoryProfile:  # namespace (namespaces are just classes if you squint)
        # typedef RwUInt32 (*TimeCallBackFunc)(void)

        # #ifdef RWS_MEMORY_PROFILING

        def GetMallocCount() -> "RwUInt32": ...
        def GetCallocCount() -> "RwUInt32": ...
        def GetReAllocCount() -> "RwUInt32": ...
        def GetFreeCount() -> "RwUInt32": ...

        def Open(_TimeCallBackFunc, StartEnabled) -> None: ...

        def Close() -> None: ...

        def Enable(flag) -> "RwBool": ...

        def ConnectionLost() -> None: ...

        def Poll() -> None: ...

        def Malloc(Address, Size, Filename, LineNumber, UserTypeNum) -> None: ...

        def Calloc(Address, Size, Filename, LineNumber, UserTypeNum) -> None: ...

        def Realloc(OrgAddress, Address, Size, Filename, LineNumber, UserTypeNum) -> None: ...

        def Free(Address) -> None: ...

        def Comment(CommentText) -> None: ...

        def ReportCodeMetrics() -> None: ...
        # #else
        # This section contains dummy functions which are will optimize out when
        # RWS_MEMORY_PROFILING is not defined.
        #
        def Open(_TimeCallBackFunc, StartEnabled) -> None:
            pass

        def Close() -> None:
            pass

        def Enable(flag) -> "RwBool":
            return False

        def Poll() -> None:
            pass

        def ConnectionLost() -> None:
            pass

        def Malloc(Address, Size, Filename, LineNumber, UserTypeNum) -> None:
            pass

        def Calloc(Address, Size, Filename, LineNumber, UserTypeNum) -> None:
            pass

        def Realloc(OrgAddress, Address, Size, Filename, LineNumber, UserTypeNum) -> None:
            pass

        def Free(Address) -> None:
            pass

        def Comment(CommentText) -> None:
            pass

        def ReportCodeMetrics() -> None:
            pass
        # #endif   // #ifdef RWS_MEMORY_PROFILING

# #endif   // #ifndef __MEMORYPROFILE_H_
