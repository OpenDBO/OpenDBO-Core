# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rphanim/rpdbgerr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rphanim/rpdbgerr.h` (317 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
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
# Includes

import rwcore  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)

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
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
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
while 0:

    RWRETURNVOID = lambda : None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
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
while 0:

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
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
_rwErrorCode: "RwError" = None
\
\
_rwErrorCode.pluginID = rwPLUGIN_ID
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
RwDebugSendMessage(rwDEBUGERROR, \ __dbFunctionName, \ rwPLUGIN_ERRFUNC ecode); \
\
\
while 0:

    #{@ 20050511 DDonSS : 메세지 출력 지정할수 있도록 변경
    RWMESSAGE = lambda args: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
if RWSRCGLOBAL( debugMessage ):
    \
{ \
RwDebugSendMessage(rwDEBUGMESSAGE, \ __dbFunctionName, \ _rwdbsprintf args); \
\
\
while 0:
    #}@ DDonSS

    RWASSERT = lambda condition: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
if not (condition):
    \
{ \
RwDebugSendMessage(rwDEBUGASSERT, \ __dbFunctionName, \ RWSTRING(#condition)); \
\
RWASSERTE(condition); \
\
while 0:

    RWASSERTM = lambda condition, messageArgs: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
if not (condition):
    \
{ \
RwDebugSendMessage(rwDEBUGASSERT, \ __dbFunctionName, \ RWSTRING(#condition)); \
RwDebugSendMessage(rwDEBUGMESSAGE, \ __dbFunctionName, \ _rwdbsprintf messageArgs); \
\
RWASSERTE(condition); \
\
while 0:

    # #else /* RWDEBUG */

    RWRETURN = lambda value: return(value)
    RWRETURNVOID = lambda : return
    RWERROR = lambda errorcode: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
_rwErrorCode: "RwError" = None
\
\
_rwErrorCode.pluginID = rwPLUGIN_ID
\
_rwErrorCode.errorCode = _rwerror errorcode
\
\
RwErrorSet(_rwErrorCode); \
\
while 0:
    RWFUNCTION = lambda name: None
    RWAPIFUNCTION = lambda name: None
    RWASSERT = lambda condition: None
    RWASSERTM = lambda condition, messageArgs: None
    RWMESSAGE = lambda args: None

    # #endif

    # #ifdef RWSTACKDEPTHCHECKING
    RWVALIDATEDEBUGSTACKDEPTH = lambda : None
    def RWASSERT():
        # #else /* RWSTACKDEPTHCHECKING */
        RWVALIDATEDEBUGSTACKDEPTH = lambda : None
        # #endif /* RWSTACKDEPTHCHECKING */

        #
        # Functions

        # #ifdef    __cplusplus
        extern "C"
    # #endif                          /* __cplusplus */

    RwChar *rwPLUGIN_ERRFUNC(RwInt32 code, ...)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RWDEBUG_H */
