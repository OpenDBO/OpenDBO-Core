# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/debugostream.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/debugostream.cpp` (366 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     DebugOstream.cpp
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

from precomp_ntlcore import *  # noqa: F403 (it is fine)
from debugmacros import *  # noqa: F403 (it is fine)
from debugostream import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlLog import *  # noqa: F403 (it is fine)

class RWS:  # namespace (namespaces are just classes if you squint)
    class Anonymous:  # namespace (namespaces are just classes if you squint)
        #
        #
        # Default message output handler for debug_buf. Outputs a string
        # via the standard debug output method for a platform.
        #
        # - PC, XBox use OutputDebugStringA().
        # - PlayStation2 uses printf().
        # - GameCube uses OSReport().
        #
        # \param message Null terminated character string to output.
        #
        def OutputPlatformDebugMessage(message) -> None:
            # #if defined(_MSC_VER)  (preprocessor? i barely know her)

            OutputDebugStringA(message)

            # #elif defined (SKY)

            print("%s", message)

            # #elif defined (DOLPHIN)

            OSReport("%s", message)

            # #else
            # #error "You need to put your platforms debug output function here."
            # #endif

        # agebreak
        def OutputLogFileMessage(message) -> None:
            NtlLogFilePrint(RwChar(message))
            #		  static CNtlLog log;
            #		  static RwBool bFirst = TRUE;
            #		  if (bFirst)
            #		  {
            #			  log.Create("defaultLog.txt");
            #			  bFirst = FALSE;
            #		  }
            #		  log.fpdaylog(const_cast<RwChar*>(message));

        # avooo
        def OutputTraceFileMessage(message) -> None:
            NtlTraceFilePrint(RwChar(message))


    #
    #
    # Constructor for debug_buf. Sets the buffer area to be used and adds the
    # default message output handler.
    #
    # \see OutputPlatformDebugMessage
    #
    def __init__(self, m_OutputCBCount):
        # Setup the buffer area
        # (note end is one less, to allow for the null terminating char)
        setp(m_buffer[0], (m_buffer[0] + (len(m_buffer) - 1)))

    #
    #
    # Destructor for debug_buf.
    #
    def __del__(self):
        sync()

    #
    #
    # Adds a message output callback to the list of callbacks
    # held by this object. A callback can only be added once.
    # If it already exists it will be ignored.
    #
    # \param OutputCB Function to add to the callback list.
    #
    def AddOutputCallback(self, OutputCB) -> None:
        RWS_WARNING(m_OutputCBCount < MAXOUTPUTCALLBACKS, "debug_buf can only keep track of " << MAXOUTPUTCALLBACKS \ << " output callbacks; extra ones will be ignored.")

        if m_OutputCBCount >= MAXOUTPUTCALLBACKS:
            return

        if OutputCB:
            m_OutputCallbacks[m_OutputCBCount] = OutputCB
            m_OutputCBCount += 1

    #
    #
    # Removes a message output callback from the list of callbacks
    # held by this object.
    #
    # \param OutputCB Function to remove from the callback list.
    #
    def RemoveOutputCallback(self, OutputCB) -> None:
        for uCount in range(0, m_OutputCBCount):
            if m_OutputCallbacks[uCount] == OutputCB:
                # Just swap the last callback with this one, then set it to 0
                m_OutputCBCount -= 1
                m_OutputCallbacks[uCount] = m_OutputCallbacks[m_OutputCBCount]
                m_OutputCallbacks[m_OutputCBCount] = 0
                break

    def Clear(self) -> None:
        memset(m_buffer, 0, 4096)

    def GetBuffer(self) -> "char":
        return m_buffer

    #
    #
    # Function called internally by debug_buf when outputting the
    # contents of its buffer. Iterates through all of the registered
    # output callbacks and calls them with the given message.
    #
    # \param message Null terminated character string to output.
    #
    def OutputDebugMessage(self, szMessage) -> None:
        recursionguard = False

        if not szMessage:
            return

        if strlen(szMessage) == 0:
            return

        if not recursionguard:
            recursionguard = True

            for uCount in range(0, m_OutputCBCount):
                if m_OutputCallbacks[uCount]:
                    m_OutputCallbacks[uCount](szMessage)

            recursionguard = False

    #
    #
    # Custom implementation of std::streambuf::sync for debug_buf.
    #
    def sync(self) -> "int":
        # Can't use an RWS_ASSERT here, or it will recursively call this trace class
        if pptr() > epptr():
            OutputDebugMessage("Warning: pptr() > epptr(), debug_buf buffer has been overrun.\n")
            RWS_DEBUGBREAK

        # #if defined(DOLPHIN) & !defined(RWS_BROADBAND)
        # Buffer the text on GameCube, the buffering is a speed optimization due to the slow
        # USB connection to the development kit.
        #
        # Only flush the buffer if it is full - to keep the number of network packets down
        if pptr() == epptr():
            # #endif
            # null-terminate the string
            *pptr() = '\0'

            OutputDebugMessage(pbase())

            # reset the buffer pointers (note end is one less, to allow for the null terminating char)
            setp(m_buffer[0], (m_buffer[0] + (len(m_buffer) - 1)))

            # #if defined(DOLPHIN) & !defined(RWS_BROADBAND)
        # #endif

        return 0  # return -1 for failure, anything else for success

    #
    #
    # Custom Implementation of std::streambuf::overflow for debug_buf.
    #
    def overflow(self, c) -> "int":
        # flush the current contents of the buffer
        if sync() != -1:
            # flush went ok - add the given character to the buffer
            return sputc(c)
        else:
            # flush failed - return error
            return EOF

    #
    #
    # Custom implementation of std::streambuf::underflow for platforms on which
    # it is a pure virtual function. This function always returns EOF since it
    # is not used by debug_buf (it is only for input stream buffers).
    #
    def underflow(self) -> "int":
        return EOF


    #
    #
    # Constructor for a debug_ostream. Requires a debug_buf that has already been fully constructed.
    # Note: the PS2 version of debug_ostream uses old-style iostreams, other platforms use the newer,
    # standards-compliant versions hence the slightly different base constructor calls.
    #
    def __init__(self, pBuf):
        # #if defined(SKY)
        super().__init__()  # was a C++ initializer list: std::ostream ( pBuf ),
        # #else
        super().__init__()  # was a C++ initializer list: std::basic_ostream<char, std::char_traits<char> > ( pBuf ),
        # #endif
        m_pBuf(pBuf)

    #
    #
    # Destructor for debug_ostream.
    #
    def __del__(self):
        pass  # TODO(snake): port the rest of this

    #
    #
    # Custom implementation of std::ostream::rdbuf() that
    # returns a pointer to a debuf_buf rather than a
    # std::streambuf.
    #
    # \return Pointer to the debug_buf within a debug_ostream.
    def rdbuf(self) -> "debug_buf":
        return m_pBuf


    s_DebugBuf: "debug_buf" = None  # debug log 파일용 stream buffer
    s_TraceBuf: "debug_buf" = None  # tracd log 파일용 stream buffer

    #
    #
    # Global accessor function for getting at the global debug_ostream.
    #
    def cdbg() -> "debug_ostream":
        bSetCallback = False
        if not bSetCallback:
            bSetCallback = not bSetCallback

            # Setup the default output callback
            s_DebugBuf.AddOutputCallback(OutputPlatformDebugMessage)
            s_DebugBuf.AddOutputCallback(OutputLogFileMessage)

        static debug_ostream str(s_DebugBuf)

        return str

    #
    #
    # Global accessor function for getting at the global trace_ostream.
    #
    def trace_dbg() -> "debug_ostream":
        bSetCallback = False
        if not bSetCallback:
            bSetCallback = not bSetCallback

            # Setup the default output callback
            s_TraceBuf.AddOutputCallback(OutputTraceFileMessage)

        static debug_ostream str(s_TraceBuf)

        return str
