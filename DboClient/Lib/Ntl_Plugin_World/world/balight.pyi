# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/balight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/balight.h` (342 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #ifndef RWLIGHT_H  (preprocessor? i barely know her)
RWLIGHT_H = True

# {doc}
#
# Includes

import rwcore  # surely this is on PyPI
from basector import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Lighting 3D objects.
# Lights are used to illuminate atomics and worlds
#
# Copyright (c) 1998 Criterion Software Ltd.


#
# Defines

# Binary Light
RpLightChunkInfo = struct RpLightChunkInfo
_rpLight = struct RpLightChunkInfo

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpLightChunkInfo:
    self.radius: "RwReal" = None
    /**< radius */
    self.red: "RwReal" = None
    /**< red */
    self.green: "RwReal" = None
    /**< green */
    self.blue: "RwReal" = None
    /**< blue */
    self.minusCosAngle: "RwReal" = None
    /**< minusCosAngle */
    self.typeAndFlags: "RwUInt32" = None
    /**< typeAndFlags */
# #endif /* (!defined(DOXYGEN)) */

# Type ID
rpLIGHT = 3

# Beyond this the lights must be positioned
rpLIGHTPOSITIONINGSTART = 0x80

#
# \ingroup rplight
# \ref RpLightType are
# light sub types.  This type represents the different
# types of light source that can be created using the API function \ref RpLightCreate.
# Note that lights of types rpLIGHTPOINT, rpLIGHTSPOT and rpLIGHTSPOTSOFT have linear
# intensity fall-off with distance from the source, reducing to zero at the light's radius:
class RpLightType(IntEnum):
    rpNALIGHTTYPE = 0

    # These don't take part in the tie mechanism (no position)
    rpLIGHTDIRECTIONAL = auto()
    /**<Directional Light */ = auto()
    rpLIGHTAMBIENT = auto()
    /**<Ambient Light */ = auto()

    # These do take part in the tie mechanism (do have position)
    rpLIGHTPOINT = rpLIGHTPOSITIONINGSTART
    /**<Point Light */ = auto()
    rpLIGHTSPOT = auto()
    /**<Spot Light */ = auto()
    rpLIGHTSPOTSOFT = auto()
    /**<Soft Spot Light */ = auto()
    rpLIGHTTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpLightType = enum RpLightType

rpLIGHTMINCONEANGLE = ((RwReal)0.0)

# #if (defined(XBOX_DRVMODEL_H))
rpLIGHTMAXCONEANGLE = (rwPIOVER2)
# #elif (defined(OPENGL_DRVMODEL_H))
rpLIGHTMAXCONEANGLE = (rwPIOVER2)
# #elif (defined(GCN_DRVMODEL_H))
rpLIGHTMAXCONEANGLE = (rwPIOVER2)
# #elif (defined(D3D8_DRVMODEL_H))
rpLIGHTMAXCONEANGLE = (rwPIOVER2)
# #elif (defined(D3D9_DRVMODEL_H))
rpLIGHTMAXCONEANGLE = (rwPIOVER2)
# #else
rpLIGHTMAXCONEANGLE = (rwPI)
# #endif

# 

# FLAGS

# 

#
# \ingroup rplight
# \ref RpLightFlag defines what geometry is influenced by the light.
# The bit-field RpLightFlag specifies the options available for controlling the scope
# of a light source (see API function \ref RpLightSetFlags):
class RpLightFlag(IntEnum):
    rpLIGHTLIGHTATOMICS = 0x01
    /**<The light source illuminates all atomics in a world */ = auto()
    rpLIGHTLIGHTWORLD = 0x02
    /**<The light source illuminates all static geometry in a world */ = auto()
    rpLIGHTFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpLightFlag = enum RpLightFlag

# rpLIGHTPRIVATENOCHROMA - turns on optimisations to do with
# lights which are a shade of grey
class rpLightPrivateFlag(IntEnum):
    rpLIGHTPRIVATENOCHROMA = 0x01
    rpLIGHTPRIVATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
rpLightPrivateFlag = enum rpLightPrivateFlag

# 

# RWPUBLICEND

# PRIVATE FLAGS

# 


#
# Global Types

rpLightGlobals = struct rpLightGlobals
@dataclass  # was a struct
class rpLightGlobals:
    self.lightFreeList: "RwFreeList" = None

# RWPUBLIC

RWMINUSCOSFROMTAN = lambda _minusCosAngle, _tanAngle: None
MACRO_START \
{ \
TanAngle2 = (_tanAngle) * (_tanAngle); \
CosAngle2 = ((RwReal)1) / ( ((RwReal)1) + TanAngle2); \
CosAngle: "RwReal" = None
\
rwSqrtMacro(CosAngle, CosAngle2); \
(_minusCosAngle) = - CosAngle; \
\
MACRO_STOP

RWTANFROMMINUSCOS = lambda _tanAngle, _minusCosAngle: None
MACRO_START \
{ \
CosAngle2 = (_minusCosAngle) * (_minusCosAngle); \
TanAngle2 = (((RwReal)1) - (CosAngle2)) / (CosAngle2); \
rwSqrtMacro(_tanAngle, TanAngle2); \
\
MACRO_STOP


#
# \ingroup rplight
# \struct RpLight
# Light object. This should be
# considered an opaque type. Use the RpLight API functions to access.
RpLight = struct RpLight

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpLight:
    self.object: "RwObjectHasFrame" = None
    /**< object */
    self.radius: "RwReal" = None
    /**< radius */
    self.color: "RwRGBAReal" = None
    /**< color */ /* Light color */
    self.minusCosAngle: "RwReal" = None
    /**< minusCosAngle */
    self.WorldSectorsInLight: "RwLinkList" = None
    /**< WorldSectorsInLight */
    self.inWorld: "RwLLLink" = None
    /**< inWorld */
    self.lightFrame: "RwUInt16" = None
    /**< lightFrame */
    self.pad: "RwUInt16" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rplight
# \ref RpLightCallBack
# represents the function called from \ref RpWorldForAllLights and
# \ref RpWorld SectorForAllLights for all lights in a given world or world
# sector. This function should return a pointer to the current light to
# indicate success. The callback may return NULL to terminate further
# callbacks on the world sector.
#
# \param  light  Pointer to the current light in the world
# sector.
# \param  data   Pointer to developer-defined data structure.
#
# \return Pointer to the current light.
# typedef RpLight    *(*RpLightCallBack) (RpLight * light, void *data)

RpLightTie = struct RpLightTie

#
# \ingroup rplight
# \struct RpLightTie
#
# RpLightTie is a linked list of lights inside world sectors. These are
# created when frame hierarchies are updated as part of an \ref RwCameraBeginUpdate.
# This is used for determining which lights influence a world sector and the atomics inside it.
# Creation and destruction of RpLightTies is internal to the world plugin.
@dataclass  # was a struct
class RpLightTie:
    # Information for an atomic sector
    self.lightInWorldSector: "RwLLLink" = None
    /**< Lights IN self ATOMIC SECTOR */
    self.light: "RpLight" = None
    /**< A pointer to a light */

    # Information for a atomic
    self.WorldSectorInLight: "RwLLLink" = None
    /**< Atomic sectors HOLDING self Light */
    self.sect: "RpWorldSector" = None
    /**< A pointer to a world sector */


#
# <macro/inline functionality

RpLightGetRadiusMacro = lambda _light: None
((_light).radius)

RpLightGetColorMacro = lambda _light: None
(&((_light).color))

RpLightSetFrameMacro = lambda _light, _frame: None
(rwObjectHasFrameSetFrame((_light), (_frame)), (_light))

RpLightGetFrameMacro = lambda _light: None
(rwObjectGetParent((_light)))

RpLightGetTypeMacro = lambda _light: None
(rwObjectGetSubType((_light)))

RpLightSetFlagsMacro = lambda _light, _flags: None
((rwObjectSetFlags((_light), (_flags))), (_light))

RpLightGetFlagsMacro = lambda _light: None
(rwObjectGetFlags((_light)))


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpLightGetRadius = lambda _light: None
def RpLightGetRadiusMacro(_light):

    RpLightGetColor = lambda _light: None
    def RpLightGetColorMacro(_light):

        RpLightSetFrame = lambda _light, _frame: None
        def RpLightSetFrameMacro(_light, _frame):

            RpLightGetFrame = lambda _light: None
            def RpLightGetFrameMacro(_light):

                RpLightGetType = lambda _light: None
                def RpLightGetTypeMacro(_light):

                    RpLightSetFlags = lambda _light, _flags: None
                    def RpLightSetFlagsMacro(_light, _flags):

                        RpLightGetFlags = lambda _light: None
                        def RpLightGetFlagsMacro(_light):

                            # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                            #
                            # Function prototypes

                            # #ifdef    __cplusplus
                            extern "C"
    # #endif                          /* __cplusplus */

    # RWPUBLICEND

    # Starting and stoping this module
    extern void *_rpLightOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rpLightClose(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
    extern RwReal RpLightGetRadius(const RpLight *light)
    extern const RwRGBAReal *RpLightGetColor(const RpLight *light)
    extern RpLight *RpLightSetFrame(RpLight *light, RwFrame *frame)
    extern RwFrame *RpLightGetFrame(const RpLight *light)
    extern RpLightType RpLightGetType(const RpLight *light)
    extern RpLight *RpLightSetFlags(RpLight *light, RwUInt32 flags)
    extern RwUInt32 RpLightGetFlags(const RpLight *light)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # API Functions
    extern void RpLightSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )
    extern RpLight *RpLightCreate(RwInt32 type)
    extern RwBool RpLightDestroy(RpLight *light)
    extern RpLight *RpLightSetRadius(RpLight *light, RwReal radius)
    extern RpLight *RpLightSetColor(RpLight *light, const RwRGBAReal *color)
    extern RwReal RpLightGetConeAngle(const RpLight *light)
    extern RpLight *RpLightSetConeAngle(RpLight * ight, RwReal angle)
    extern RwUInt32 RpLightStreamGetSize(const RpLight *light)
    extern RpLight *RpLightStreamRead(RwStream *stream)
    extern const RpLight *RpLightStreamWrite(const RpLight *light, RwStream *stream)
    extern RpLightChunkInfo *_rpLightChunkInfoRead(RwStream *stream, RpLightChunkInfo *lightChunkInfo, RwInt32 *bytesRead)

    # Attaching toolkits
    extern RwInt32 RpLightRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RpLightRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 RpLightSetStreamAlwaysCallBack(RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwInt32 RpLightGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RpLightValidatePlugins(const RpLight * light)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RpLightChunkInfoRead = lambda stream, lightChunkInfo, bytesRead: None
_rpLightChunkInfoRead(stream, lightChunkInfo, bytesRead)

# RWPUBLICEND

# #endif                          /* RWLIGHT_H */
