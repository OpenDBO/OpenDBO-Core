# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/debugmacros.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/debugmacros.h` (366 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DEBUGMACROS_H__  (preprocessor? i barely know her)
__DEBUGMACROS_H__ = True

from profile import *  # noqa: F403 (it is fine)
from callstack import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from debugostream import *  # noqa: F403 (it is fine)
from iocoercion import *  # noqa: F403 (it is fine)

class RWS:  # namespace (namespaces are just classes if you squint)
    def _IndentToCallDepth() -> None: ...
    def _IncCallDepth() -> None: ...
    def _DecCallDepth() -> None: ...
    def _GetCallDepth() -> "int": ...
# #ifdef _WIN32
# #ifdef _MSC_VER
# #ifdef NDEBUG
RWS_DEBUGBREAK = True
# #else
# the libraries are built without NDEBUG even in release, so only stop when a debugger
# can catch it; otherwise the assert is logged and the game keeps running
if True:  # extern "C" (python is written in C, so this is basically a no-op)

    # #if defined(_M_X64) || defined(_WIN64)
    RWS_DEBUGBREAK = { if (IsDebuggerPresent()) __debugbreak(); }
    # #else
    RWS_DEBUGBREAK = { if (IsDebuggerPresent()) { __asm { int 3 } } }
    # #endif
    # #endif
    # #elif
    # #error "Your platform specific break code here"
    # #endif
    # #endif

    # custom assert
    GET_OUTPUT_STREAM = lambda : RWS.cdbg()

    RWS_DEBUGSTREAM = lambda a: None
    { \
def GET_OUTPUT_STREAM(__LINE__):
    GET_OUTPUT_STREAM() << a; \
GET_OUTPUT_STREAM().flush(); \
#
# #define RWS_DEBUGSTREAM_WARN(a) \
# { \
# GET_OUTPUT_STREAM() << __FUNCTION__ << " (" << __LINE__ << ") : "; \
# GET_OUTPUT_STREAM() << "WARNING - " << a; \
# GET_OUTPUT_STREAM().flush(); \
# }
#
# #define RWS_DEBUGSTREAM_ERR(a) \
# { \
# GET_OUTPUT_STREAM() << __FUNCTION__ << " (" << __LINE__ << ") : "; \
# GET_OUTPUT_STREAM() << "ERROR - " << a; \
# GET_OUTPUT_STREAM().flush(); \
# }


RWS_ASSERTFAIL = lambda msg: None
{ \
RWS_DEBUGSTREAM( "[ASSERT] " << msg << std.endl ); \
RWS_DEBUGBREAK
\

RWS_ASSERT = lambda condition, msg: None

RWS_ASSERTE = lambda condition: None
def RWS_ASSERT(condition, Failed):



    RWS_TABLE_ASSERT_FAIL = lambda msg: None
    { \
RWS_DEBUGSTREAM( "[TABLE ASSERT] " << msg << std.endl ); \
RWS_DEBUGBREAK
\

RWS_TABLE_ASSERT = lambda condition, msg: None
{ \
if not condition:
    \
{ \
RWS_DEBUGSTREAM( "[TABLE ASSERT] " << msg << std.endl ); \
RWS_DEBUGBREAK
\
\

RWS_TABLE_ASSERTE = lambda condition: None
def RWS_TABLE_ASSERT(condition, Failed):



    DEBUG_ARRAY_ASSERT_FAIL = lambda msg: None
    DEBUG_ARRAY_MIN_ASSERT_FAIL(msg) \

DEBUG_ARRAY_ASSERT = lambda max, index, msg: None
def DEBUG_ARRAY_MIN_ASSERT(max, index, msg):

    DEBUG_ARRAY_ASSERTE = lambda max, index: None
    def DEBUG_ARRAY_MIN_ASSERTE(max, index):



        DEBUG_ARRAY_MIN_ASSERT_FAIL = lambda msg: None
        def NTL_ASSERTFAIL(msg): ...

DEBUG_ARRAY_MIN_ASSERT = lambda min, max, index, msg: None
def NTL_ASSERT(min=index) and (index < max), msg): ...

DEBUG_ARRAY_MIN_ASSERTE = lambda min, max, index: None
def NTL_ASSERTE(min=index) and (index < max)):



    GET_TRACE_STREAM = lambda : RWS.trace_dbg()



    DEBUG_TRACE_MESSAGE = lambda msg: None
    { \
def GET_TRACE_STREAM(__LINE__):
    GET_TRACE_STREAM() << msg; \
GET_TRACE_STREAM().flush(); \

DEBUG_TRACE = lambda condition, msg: None
{ \
if not (condition ):
    \
{ \
def GET_TRACE_STREAM(__LINE__):
    GET_TRACE_STREAM() << msg; \
GET_TRACE_STREAM().flush(); \
\

DEBUG_TRACEE = lambda condition: None
{ \
if not (condition):
    \
{ \
def GET_TRACE_STREAM(__LINE__):
    GET_TRACE_STREAM() << #condition; \
GET_TRACE_STREAM().flush(); \
\



RWS_RESISTER_DEBUG_CALLBACK = lambda callback: RWS.s_DebugBuf.AddOutputCallback(callback);
RWS_RESISTER_TRACE_CALLBACK = lambda callback: RWS.s_TraceBuf.AddOutputCallback(callback)

RWS_UNRESISTER_DEBUG_CALLBACK = lambda callback: RWS.s_DebugBuf.RemoveOutputCallback(callback)
RWS_UNRESISTER_TRACE_CALLBACK = lambda callback: RWS.s_TraceBuf.RemoveOutputCallback(callback)



RWS_PRE = lambda condition: None
def RWS_ASSERT(condition, condition):

    RWS_POST = lambda condition: None
    def RWS_ASSERT(condition, condition):



        RWS_WARNING_MESSAGE = lambda msg: None
        RWS_DEBUGSTREAM( "[WARNING] " << msg << std.endl ); \

RWS_WARNING = lambda condition, msg: None
{ \
if not (condition):
    \
{ \
RWS_DEBUGSTREAM( "[WARNING] " << msg << std.endl ); \
\

RWS_WARNINGE = lambda condition: None
{ \
if not (condition):
    \
{ \
RWS_DEBUGSTREAM( "[WARNING] " << #condition << std.endl ); \
\



RWS_TABLE_WARNING_MESSAGE = lambda msg: None
RWS_DEBUGSTREAM( "[TABLE WARNING] " << msg << std.endl ); \

RWS_TABLE_WARNING = lambda condition, msg: None
{ \
if not (condition):
    \
{ \
RWS_DEBUGSTREAM( "[TABLE WARNING] " << msg << std.endl ); \

RWS_TABLE_WARNINGE = lambda condition: None
{ \
if not (condition):
    \
{ \
RWS_DEBUGSTREAM( "[TABLE WARNING] " << #condition << std.endl ); \
\



# #ifdef RWS_FUNCTIONPROFILE
# #ifdef RWS_CALLSTACKENABLE
RWS_FUNCTION = lambda a: None
_rwsfunctionstr = a
\
_rwscalldepth = RWS._GetCallDepth(); \
CNtlCallStack.GetInstance().Push(_rwsfunctionstr); \
RWS._IncCallDepth(); \
def StartProfile(self, a, __FILE__, __LINE__): ...
# #else
RWS_FUNCTION = lambda a: None
_rwscalldepth = RWS._GetCallDepth(); \
RWS._IncCallDepth(); \
def StartProfile(self, a, __FILE__, __LINE__): ...
# #endif

# #else
# #ifdef RWS_CALLSTACKENABLE
RWS_FUNCTION = lambda a: None
_rwsfunctionstr = a
\
_rwscalldepth = RWS._GetCallDepth(); \
CNtlCallStack.GetInstance().Push(_rwsfunctionstr); \
def _IncCallDepth(self): ...
# #else
RWS_FUNCTION = lambda a: None
# #endif
# #endif


# #ifdef RWS_FUNCTIONPROFILE
# #ifdef RWS_CALLSTACKENABLE
RWS_RETURN = lambda _rwsreturnval: None
{ \
RWS.FunctionProfile.CProfileManager.StopProfile(); \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return (_rwsreturnval); \
# #else
RWS_RETURN = lambda _rwsreturnval: None
{ \
RWS.FunctionProfile.CProfileManager.StopProfile(); \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return (_rwsreturnval); \
# #endif

# #ifdef RWS_CALLSTACKENABLE
RWS_RETURNVOID = lambda : None
{ \
RWS.FunctionProfile.CProfileManager.StopProfile(); \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return
\
# #else
RWS_RETURNVOID = lambda : None
{ \
RWS.FunctionProfile.CProfileManager.StopProfile(); \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \n
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return
\
# #endif

# #else

# #ifdef RWS_CALLSTACKENABLE
RWS_RETURN = lambda _rwsreturnval: None
{ \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return (_rwsreturnval); \
# #else
RWS_RETURN = lambda _rwsreturnval: None
{ \
return (_rwsreturnval); \
# #endif

# #ifdef RWS_CALLSTACKENABLE
RWS_RETURNVOID = lambda : None
{ \
RWS._DecCallDepth(); \
if RWS._GetCallDepth() != _rwscalldepth:
    \
{ \
CNtlCallStack.GetInstance().LogFilePrint(); \
NtlLogFilePrint("Missing RWS_FUNCTION, RWS_RETURN or RWS_RETURNVOID \n"); \
RWS_DEBUGBREAK
\
\
return
\
# #else
RWS_RETURNVOID = lambda : None
{ \
return
\
# #endif
# #endif




STR = lambda str: #str
STR2 = lambda str: STR(str)
RWS_COMP_MSG = lambda uq_str: message (__FILE__ "(" STR2(__LINE__) ") : - MESSAGE - " #uq_str)
RWS_COMP_WARN = lambda uq_str: message (__FILE__ "(" STR2(__LINE__) ") : + WARNING + " #uq_str)
RWS_COMP_ERR = lambda uq_str: message (__FILE__ "(" STR2(__LINE__) ") : ## ERROR ## " #uq_str)

# #endif // __DEBUGMACROS_H__

# #ifdef RWS_FUNCTIONPROFILE
class RWS:  # namespace (namespaces are just classes if you squint)
    def _SendProfileDataBuffer(id, HasChild, fps, totaltime, pParent, pFunction, Calls, time, pFileName, LineNumber, childTime) -> None: ...


    def _SendProfileNewChildFlag() -> None: ...
# #endif
