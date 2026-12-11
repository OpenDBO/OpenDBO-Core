# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/badebug.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/badebug.h` (417 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : badebug.h                                                     *
# *
# Purpose : Debug handling                                                *
# *

# #ifndef RWDEBUG_H  (preprocessor? i barely know her)
RWDEBUG_H = True

#
# Includes

# #if (defined(RWDEBUG) && defined(RWVERBOSE))
# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)
# Pick up _ASSERTE macro
# #ifdef _XBOX
import xtl  # surely this is on PyPI
# #endif /* _XBOX */
# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI
# #undef  RWASSERTE
RWASSERTE = lambda _condition: _ASSERTE(_condition)
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */
# #endif /* (defined(RWDEBUG) && defined(RWVERBOSE)) */

from baerr import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)

# #if (!defined(RWASSERTE))
RWASSERTE = lambda _condition: /* No-Op */
# #endif /* (!defined(RWASSERTE)) */

# #if (!defined(RWPENTER))
RWPENTER = lambda _func: /* No-Op */
# #endif /* (!defined(RWPENTER)) */

# #if (!defined(RWPEXIT))
RWPEXIT = lambda _func: /* No-Op */
# #endif /* (!defined(RWPEXIT)) */

#
# Defines

# #ifdef RWDEBUG

# #if (!(defined(RWDEBUGSTACKDEPTH)))
RWDEBUGSTACKDEPTH = (RWSRCGLOBAL(debugStackDepth))
# #endif /* (!(defined(RWDEBUGSTACKDEPTH))) */

# Message macros

# #ifdef RWTRACE

# Note RWTRACE should only be defined for internal builds. It should
# also only be used rarely. It will cause the generation of Trace
# messages for all functions. Not just those directly called from
# the application

RWAPIFUNCTION = lambda function: None
__dbFunctionName = function
\
startstackdepth = RWDEBUGSTACKDEPTH += 1
\
RWPENTER(__dbFunctionName); \
if RWSRCGLOBAL(debugTrace):
    \
{ \
RwDebugSendMessage(rwDEBUGTRACE, \ __dbFunctionName, \ _rwdbsprintf("Enter %s [Depth %d]", \ (startstackdepth)?"SPI":"API", \ startstackdepth)); \

RWFUNCTION = lambda function: RWAPIFUNCTION(function)

RWRETURN = lambda result: None
MACRO_START \
{ \
_validateStackDepth = RWDEBUGSTACKDEPTH -= 1
\
if _validateStackDepth != startstackdepth:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ _rwdberrcommon(E_RW_DEBUGSTACK)); \
RWDEBUGSTACKDEPTH = startstackdepth
\
\
if RWSRCGLOBAL(debugTrace):
    \
{ \
RwDebugSendMessage(rwDEBUGTRACE, \ __dbFunctionName, RWSTRING("Exit")); \
\
RWASSERTE(_validateStackDepth == startstackdepth); \
RWPEXIT(__dbFunctionName); \
return (result); \
\
MACRO_STOP

RWRETURNVOID = lambda : None
MACRO_START \
{ \
_validateStackDepth = RWDEBUGSTACKDEPTH -= 1
\
if _validateStackDepth != startstackdepth:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ _rwdberrcommon (E_RW_DEBUGSTACK)); \
RWDEBUGSTACKDEPTH = startstackdepth
\
\
if RWSRCGLOBAL(debugTrace):
    \
{ \
RwDebugSendMessage(rwDEBUGTRACE, \ __dbFunctionName, RWSTRING("Exit")); \
\
RWASSERTE(_validateStackDepth == startstackdepth); \
RWPEXIT(__dbFunctionName); \
return
\
\
MACRO_STOP

# #else /* RWTRACE */

# Defining RWSTACKDEPTHCHECKING in a non-RWTRACE build will enable stack
# depth checking on entry and exit of API and non API functions. It also
# allows a trace of the entry and exit from the RenderWare Graphics
# library.
# This functionality is disabled by default because it is not thread-safe
# #ifdef RWSTACKDEPTHCHECKING

RWSTACKDEPTHCHECKONENTRY = lambda : None
startstackdepth = RWDEBUGSTACKDEPTH += 1
\
if RWSRCGLOBAL(debugTrace) and not startstackdepth:
    \
{ \
RwDebugSendMessage(rwDEBUGTRACE, \ __dbFunctionName, RWSTRING("Enter")); \

RWSTACKDEPTHCHECKONRETURN = lambda : None
MACRO_START \
{ \
_validateStackDepth = RWDEBUGSTACKDEPTH -= 1
\
if _validateStackDepth != startstackdepth:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ _rwdberrcommon(E_RW_DEBUGSTACK)); \
RWDEBUGSTACKDEPTH = startstackdepth
\
\
if RWSRCGLOBAL(debugTrace) and (not startstackdepth):
    \
{ \
RwDebugSendMessage(rwDEBUGTRACE, \ __dbFunctionName, RWSTRING("Exit")); \
\
RWASSERTE(_validateStackDepth == startstackdepth); \
\
MACRO_STOP

# #else /* RWSTACKDEPTHCHECKING */

RWSTACKDEPTHCHECKONENTRY = lambda : None
RWSTACKDEPTHCHECKONRETURN = lambda : None

# #endif /* RWSTACKDEPTHCHECKING */


RWAPIFUNCTION = lambda function: None
__dbFunctionName = function
\
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    pass
RWSTACKDEPTHCHECKONENTRY(); \
def RWPENTER(__dbFunctionName): ...

RWFUNCTION = lambda function: RWAPIFUNCTION(function)

RWRETURN = lambda result: None
MACRO_START \
{ \
RWSTACKDEPTHCHECKONRETURN(); \
RWPEXIT(__dbFunctionName); \
return (result); \
\
MACRO_STOP

RWRETURNVOID = lambda : None
MACRO_START \
{ \
RWSTACKDEPTHCHECKONRETURN(); \
RWPEXIT(__dbFunctionName); \
return
\
\
MACRO_STOP

# #endif /* RWTRACE */

RWERROR = lambda ecode: None
MACRO_START \
{ \
_rwErrorCode: "RwError" = None
\
\
_rwErrorCode.pluginID = rwID_COREPLUGIN
\
_rwErrorCode.errorCode = _rwerror ecode
\
\
RwErrorSet(_rwErrorCode); \
\
if _rwErrorCode.errorCode & 0x80000000:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ _rwdberrcommon ecode); \
\
else:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ _rwdb_errcore ecode); \
\
\
MACRO_STOP

#{@ 20050511 DDonSS : 메세지 출력 지정할수 있도록 변경
RWMESSAGE = lambda args: None
MACRO_START \
{ \
if RWSRCGLOBAL( debugMessage ):
    \
{ \
RwDebugSendMessage(rwDEBUGMESSAGE, \ __dbFunctionName, _rwdbsprintf args); \
\
\
MACRO_STOP
#}@ DDonSS

RWASSERT = lambda condition: None
MACRO_START \
{ \
if not (condition):
    \
{ \
RwDebugSendMessage(rwDEBUGASSERT, \ __dbFunctionName, \ RWSTRING(#condition)); \
\
RWASSERTE(condition); \
\
MACRO_STOP

RWASSERTM = lambda condition, messageArgs: None
MACRO_START \
{ \
if not (condition):
    \
{ \
RwDebugSendMessage(rwDEBUGASSERT, \ __dbFunctionName, \ RWSTRING(#condition)); \
RwDebugSendMessage(rwDEBUGMESSAGE, \ __dbFunctionName, \ _rwdbsprintf messageArgs); \
\
RWASSERTE(condition); \
\
MACRO_STOP

# #else /* RWDEBUG */

RWRETURN = lambda value: return(value)
RWRETURNVOID = lambda : return
RWERROR = lambda errorcode: None
MACRO_START \
{ \
_rwErrorCode: "RwError" = None
\
\
_rwErrorCode.pluginID = rwID_COREPLUGIN
\
_rwErrorCode.errorCode = _rwerror errorcode
\
\
RwErrorSet(_rwErrorCode); \
\
MACRO_STOP

RWFUNCTION = lambda name: /* No op */
RWAPIFUNCTION = lambda name: /* No op */
RWASSERT = lambda condition: /* No op */
RWASSERTM = lambda condition, messageArgs: /* No op */
RWMESSAGE = lambda args: /* No op */

# #endif /* RWDEBUG */

# #ifdef RWSTACKDEPTHCHECKING
RWVALIDATEDEBUGSTACKDEPTH = lambda : None
def RWASSERT():
    # #else /* RWSTACKDEPTHCHECKING */
    RWVALIDATEDEBUGSTACKDEPTH = lambda : None
    # #endif /* RWSTACKDEPTHCHECKING */

    # RWPUBLIC

    #
    # Global Types

    #
    # \ingroup rwdebug
    # RwDebugType
    # This type represents the different types of debug and
    # trace messages that can be sent to the currently installed debug handler
    # (see API function \ref RwDebugSendMessage)
    class RwDebugType(IntEnum):
        rwNADEBUGTYPE = 0
        /**<Invalid */ = auto()
        rwDEBUGASSERT = auto()
        /**<Send an assert message */ = auto()
        rwDEBUGERROR = auto()
        /**<Send an error message */ = auto()
        rwDEBUGMESSAGE = auto()
        /**<Send an informational message */ = auto()
        rwDEBUGTRACE = auto()
        /**<Send a trace message */ = auto()
        rwDEBUGTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwDebugType = enum RwDebugType

#
# \ingroup rwdebug
# \ref RwDebugHandler
# This type represents the
# function called from \ref RwDebugSendMessage for sending a message to the
# RenderWare debug stream.
#
# \param  type   Type of debug message (assert, error, etc.).
#
# \param  string   Pointer to a string containing the error
# message.
#
# \see RwDebugSetHandler
# typedef void        (*RwDebugHandler) (RwDebugType type,  const RwChar * string)

# #ifdef RWDEBUG

RwDebugSendMessage = lambda type, funcName, message: None
_rwDebugSendMessage(type, \ RWSTRING(__FILE__), \ __LINE__, \ funcName, \ message)

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Setting the debug message handler
    extern RwDebugHandler RwDebugSetHandler(RwDebugHandler handler)
    extern void RwDebugSetTraceState(RwBool state)

    extern void _rwDebugSendMessage(RwDebugType type, const RwChar * file, const RwInt32 line, const RwChar * funcName, const RwChar * message)

    # Sending a message
    extern RwChar *_rwdberrcommon(RwInt32 code, ...)

    # #if (!defined(DOXYGEN))
    # Doxy doesn't appear to like the __RWFORMAT__ attribute
    extern RwChar *_rwdbsprintf(const RwChar * format, ...) __RWFORMAT__(printf, 1, 2)
    # #endif /* (!defined(DOXYGEN)) */
    # RWPUBLICEND

    # Opening and closing
    extern RwBool _rwDebugOpen(void)
    extern RwBool _rwDebugClose(void)

    # Setting Stream handlers at start
    extern RwBool _rwDebugStart(void)

    # RWPUBLIC

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #else /* RWDEBUG */

RwDebugSetHandler = lambda handler: None
RwDebugSetTraceState = lambda state: None
RwDebugSendMessage = lambda type, funcName, message: None

# #if (!defined(RWREGSETDEBUGTRACE))
RWREGSETDEBUGTRACE = lambda _name: /* No op */
# #endif /* (!defined(RWREGSETDEBUGTRACE)) */

# #endif /* RWDEBUG */

# RWPUBLICEND

# #if (defined(RWDEBUG) && defined(RWVERBOSE))
RWNOTIFY = lambda _func, _message: None
_rwDebugSendMessage(rwDEBUGTRACE, RWSTRING(__FILE__), __LINE__, \ RWSTRING(_func), RWSTRING(_message))
# #endif /* (defined(RWDEBUG) && defined(RWVERBOSE)) */

# #if (!defined(RWNOTIFY))
RWNOTIFY = lambda _func, _message: /* No op */
# #endif /* (!defined(RWNOTIFY)) */

# #endif /* _RWDEBUG_H */
