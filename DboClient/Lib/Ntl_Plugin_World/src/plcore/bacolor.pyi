# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/bacolor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/bacolor.h` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bacolor.h                                                     *
# *
# Purpose : Colour space structures and functionality                     *
# *

# #ifndef RWCOLOR_H  (preprocessor? i barely know her)
RWCOLOR_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Global Types

# #ifndef RWADOXYGENEXTERNAL
RwRGBAReal = struct RwRGBAReal
#
# \ingroup rwrgba
# \struct RwRGBAReal
# This structure represents an RGBA color which has
# components specified as real values.
#
# A color component of an RwRGBA with the value 255 generally corresponds
# to the associated component in an RwRGBAReal with the value 1.0f.
# However, any values can be substituted to denormalize/normalize
# RwRGBAReal and create different effects. For example, while light colors
# are expressed as normalized RGBA, interesting effects can be gained using
# larger values.
#
# It should also be noted that a color component of an RwRGBA with the
# value 0 generally corresponds to the associcated component in an
# RwRGBAReal with the value 0.0.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRGBAReal:
    self.red: "RwReal" = None
    /**< red component */
    self.green: "RwReal" = None
    /**< green component */
    self.blue: "RwReal" = None
    /**< blue component */
    self.alpha: "RwReal" = None
    /**< alpha component */

# #if (!defined(RwRGBARealAssign))
RwRGBARealAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwRGBARealAssign)) */

RwRGBA = struct RwRGBA
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrgba
# \struct RwRGBA
# This structure represents an RGBA color
# which has integer components specified in the range 0 to 255.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRGBA:
    self.red: "RwUInt8" = None
    /**< red component */
    self.green: "RwUInt8" = None
    /**< green component */
    self.blue: "RwUInt8" = None
    /**< blue component */
    self.alpha: "RwUInt8" = None
    /**< alpha component */

# #if (!defined(RwRGBAAssign))
RwRGBAAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwRGBAAssign)) */

RwRGBARealAddMacro = lambda o,a,b: None
MACRO_START \
{ \
(o).red = (((a).red) + ( (b).red)); \
(o).green = (((a).green) + ( (b).green)); \
(o).blue = (((a).blue) + ( (b).blue)); \
(o).alpha = (((a).alpha) + ( (b).alpha)); \
\
MACRO_STOP

RwRGBARealSubMacro = lambda o,a,b: None
MACRO_START \
{ \
(o).red = (((a).red) - ( (b).red)); \
(o).green = (((a).green) - ( (b).green)); \
(o).blue = (((a).blue) - ( (b).blue)); \
(o).alpha = (((a).alpha) - ( (b).alpha)); \
\
MACRO_STOP

RwRGBARealScaleMacro = lambda o,a,scale: None
MACRO_START \
{ \
(o).red = (((a).red) * ( scale)); \
(o).green = (((a).green) * ( scale)); \
(o).blue = (((a).blue) * ( scale)); \
(o).alpha = (((a).alpha) * ( scale)); \
\
MACRO_STOP

# Conversion macros
RwRGBAFromRwRGBARealMacro = lambda o, i: None
MACRO_START \
{ \
quantize: "RwInt32" = None
\
\
quantize = RwInt32FromRealMacro( ((i).red * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).red = quantize; \
quantize = RwInt32FromRealMacro( ((i).green * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).green = quantize; \
quantize = RwInt32FromRealMacro( ((i).blue * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).blue = quantize; \
quantize = RwInt32FromRealMacro( ((i).alpha * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).alpha = quantize; \
\
\
MACRO_STOP

RwRGBARealFromRwRGBAMacro = lambda o, i: None
MACRO_START \
{ \
(o).red = \
(((((i).red))) * ( ((1.0/255.0)))); \
(o).green = \
(((((i).green))) * ( ((1.0/255.0)))); \
(o).blue = \
(((((i).blue))) * ( ((1.0/255.0)))); \
(o).alpha = \
(((((i).alpha))) * ( ((1.0/255.0)))); \
\
MACRO_STOP

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

    RwRGBARealAdd = lambda o,a,b: None
    def RwRGBARealAddMacro(o, a, b):

        RwRGBARealSub = lambda o,a,b: None
        def RwRGBARealSubMacro(o, a, b):

            RwRGBARealScale = lambda o,a,scale: None
            def RwRGBARealScaleMacro(o, a, scale):

                RwRGBAFromRwRGBAReal = lambda o, i: None
                def RwRGBAFromRwRGBARealMacro(o, i):

                    RwRGBARealFromRwRGBA = lambda o, i: None
                    def RwRGBARealFromRwRGBAMacro(o, i):

                        # #else /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                        # Function versions for debug
                        extern void RwRGBARealAdd(RwRGBAReal *result, const RwRGBAReal *source1, const RwRGBAReal *source2)

    extern void RwRGBARealSub(RwRGBAReal *result, const RwRGBAReal *source1, const RwRGBAReal *source2)

    extern void RwRGBARealScale(RwRGBAReal *result, const RwRGBAReal *source, RwReal scalar)

    extern void RwRGBAFromRwRGBAReal(RwRGBA *result, const RwRGBAReal *source)

    extern void RwRGBARealFromRwRGBA(RwRGBAReal *result, RwRGBA *source)

    # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

    # RWPUBLICEND

    # Init/Term
    extern void *_rwColorOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwColorClose(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWCOLOR_H */
