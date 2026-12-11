# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/debugostream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/debugostream.h` (285 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     DebugOstream.h
#
# Abstract : An ostream implementation for debug output (e.g. under Win32
# output goes to OutputDebugString)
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

# #ifndef __DEBUGOSTREAM_H__  (preprocessor? i barely know her)
__DEBUGOSTREAM_H__ = True

import iostream  # surely this is on PyPI

class RWS:  # namespace (namespaces are just classes if you squint)
    #
    #
    # \ingroup DebugMacros
    #
    # Definition of a function used to output text from a debug_buf.
    #
    # \param szMessage The null terminated string to output.
    #
    # \see debug_buf
    # \see debug_buf::AddOutputCallback
    # \see debug_buf::RemoveOutputCallback
    #
    # typedef void (*OutputMessageCB)( const char * szMessage )

    #
    #
    # \ingroup DebugMacros
    #
    # Custom implementation of the stl std::streambuf used by RenderWare Studio
    # for outputting debug messages. Has two main features:
    # \li Uses a static buffer to store the characters. If the end of the
    # buffer is reached, it is flushed and data is put into the buffer
    # from the start.
    # \li Can echo the output to the RenderWare Studio Workspace, but this
    # depends on the RWS::NetStream module being intialised. Hence it can
    # enabled / disabled as needed (default is disabled). Use the macros
    # DEBUGSTREAM_NETWORK_ENABLE / DEBUGSTREAM_NETWORK_DISABLE to control
    # this feature.
    #
    class debug_buf(std.streambuf):
        # public:  (we are all consenting adults here)

        def __init__(self): ...
        def __del__(self): ...

        def AddOutputCallback(self, OutputCB) -> None: ...
        def RemoveOutputCallback(self, OutputCB) -> None: ...

        def Clear(self) -> None: ...
        def GetBuffer(self) -> "char": ...

        # protected:  (we are all consenting adults here)

        def OutputDebugMessage(self, szMessage) -> None: ...

        def sync(self) -> "int": ...
        def overflow(self, c=EOF) -> "int": ...
        def underflow(self) -> "int": ...

        # protected:  (we are all consenting adults here)

        self.m_buffer = [None] * 4096  # was char[4096]

        MAXOUTPUTCALLBACKS = 8
        self.m_OutputCallbacks = [None] * MAXOUTPUTCALLBACKS  # was OutputMessageCB[MAXOUTPUTCALLBACKS]
        self.m_OutputCBCount: "RwUInt32" = None


    #
    #
    # \ingroup DebugMacros
    #
    # Implementation of a std::ostream that uses the custom character buffer RWS::debug_buf.
    # Used for the output of RenderWare Studio debug messages.
    #
    # \see RWS_DEBUGSTREAM RWS_DEBUGSTREAM_NETWORK_ENABLE
    # RWS_DEBUGSTREAM_NETWORK_DISABLE RWS_TRACE
    #
    class debug_ostream(std.ostream):
        # private:  (we are all consenting adults here)

        self.m_pBuf: "debug_buf" = None

        # public:  (we are all consenting adults here)

        def __init__(self, _buf): ...

        def __del__(self): ...

        def rdbuf(self) -> "debug_buf": ...


    s_DebugBuf: "debug_buf" = None  # debug log 파일용 stream buffer
    s_TraceBuf: "debug_buf" = None  # tracd log 파일용 stream buffer


    #
    # Object acessors - it'd be nicer if these could be externed as globals, cout-style, but
    # this leads to problems with initialization order on startup
    # debug log function
    def cdbg() -> "debug_ostream": ...

    # Trace log function
    def trace_dbg() -> "debug_ostream": ...
# namespace RWS



#
# Replacement iostream formatting manipulators not defined in the PS2 C++ header files.
# (Assuming that the iostream implementation in C:\usr\local\sce\ee\gcc\include\g++-2
# or ...\g++-3 is being used).
# #if defined(SN_TARGET_PS2) && !defined(_STLPORT_VERSION)

# by agebreak : 기존 stl 과 충돌(TOOL 에서)
#
# namespace std
# {
#
# inline ios& fixed(ios& i)
# { i.setf(ios::fixed, ios::floatfield); return i; }
#
# inline ios& scientific(ios& i)
# { i.setf(ios::scientific, ios::floatfield); return i; }
#
# // Note: boolalpha flag doesn't seem to have been implemented on this platform.
# inline ios& boolalpha(ios& i)
# { return i; }
#
# inline ios& noboolalpha(ios& i)
# { return i; }
#
# }
# #endif // SN_TARGET_PS2 && !_STLPORT_VERSION


#
# operator << functions for some core RenderWare types

# Vector / Matrix types
def __operator__3c_3c__(s, v) -> "std.ostream":
    return s << '

def __operator__3c_3c__(s, v) -> "std.ostream":
    return s << '

def __operator__3c_3c__(s, v) -> "std.ostream":
    return s << '

def __operator__3c_3c__(s, m) -> "std.ostream":
    s << "R: " << m.right << ", "
    s << "U: " << m.up << ", "
    s << "A: " << m.at << ", "
    s << "P: " << m.pos

    return s

# Color types
def __operator__3c_3c__(s, c) -> "std.ostream":
    return s << '

def __operator__3c_3c__(s, c) -> "std.ostream":
    return s << '

# Geometrical types
def __operator__3c_3c__(s, l) -> "std.ostream":
    s << "

    return s

def __operator__3c_3c__(s, r) -> "std.ostream":
    s << "

    return s

def __operator__3c_3c__(s, sp) -> "std.ostream":
    s << "

    return s

def __operator__3c_3c__(s, bb) -> "std.ostream":
    s << "

    return s

# Misc types
def __operator__3c_3c__(s, sp) -> "std.ostream":
    s << "

    return s

def __operator__3c_3c__(s, tc) -> "std.ostream":
    s << "

    return s

def __operator__3c_3c__(s, pstr) -> "std.ostream":
    if pstr:
        s.write( pstr, (std.streamsize)strlen( pstr ) )
    else:
        s.write( "NULL", (std.streamsize)strlen( "NULL" ) )

    return s

def __operator__3c_3c__(s, pstr) -> "std.ostream":
    if pstr:
        s.write( pstr, (std.streamsize)strlen( pstr ) )
    else:
        s.write( "NULL", (std.streamsize)strlen( "NULL" ) )

    return s


# #endif   // __DEBUGOSTREAM_H__
