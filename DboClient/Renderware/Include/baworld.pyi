# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/baworld.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/baworld.h` (478 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baworld.h                                                     *
# *
# Purpose : World handling functions.                                     *
# *

# #ifndef RWWORLD_H  (preprocessor? i barely know her)
RWWORLD_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from baclump import *  # noqa: F403 (it is fine)
from balight import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)
from basector import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rpworld.rpe  # surely this is on PyPI

# RWPUBLIC

#
# World handling.
# World give objects scope, and provide a mechanism for
# efficiency static object rendering.
#
# Copyright (c) 1998 Criterion Software Ltd.
#

#
# Defines

# Type ID
rpWORLD = 7

# RpWorld private flags (in RwObject)
class RpWorldPrivateFlag(IntEnum):
    rpWORLDSINGLEMALLOC = 0x01
    rpWORLDPRIVATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpWorldPrivateFlag = enum RpWorldPrivateFlag

#
# \ingroup rpworldsub
# The bit-field type \ref RpWorldFlag specifies the options available
# for creating the static geometry component of a world (see API function \ref RpWorldSetFlags):
class RpWorldFlag(IntEnum):
    rpWORLDTRISTRIP = 0x01
    /**<This world's meshes can be rendered = auto()
    as tri strips */ = auto()
    rpWORLDPOSITIONS = 0x02
    /**<This world has positions */ = auto()
    rpWORLDTEXTURED = 0x04
    /**<This world has only one set of texture coordinates */ = auto()
    rpWORLDPRELIT = 0x08
    /**<This world has luminance values */ = auto()
    rpWORLDNORMALS = 0x10
    /**<This world has normals */ = auto()
    rpWORLDLIGHT = 0x20
    /**<This world will be lit */ = auto()
    rpWORLDMODULATEMATERIALCOLOR = 0x40
    # <Modulate material color with vertex colors
    # (pre-lit + lit)
    rpWORLDTEXTURED2 = 0x80
    /**<This world has 2 or more sets of texture coordinates */ = auto()

    #
    # These above flags were stored in the flags field in an RwObject, they
    # are now stored in the flags file of the RpWorld.

    rpWORLDNATIVE = 0x01000000
    rpWORLDNATIVEINSTANCE = 0x02000000

    rpWORLDFLAGSMASK = 0x000000FF
    rpWORLDNATIVEFLAGSMASK = 0x0F000000

    rpWORLDSECTORSOVERLAP = 0x40000000

    rpWORLDFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpWorldFlag = enum RpWorldFlag

# Multi texture coordinate format specifier
rpWORLDTEXCOORDSETS = lambda _num: ((_num & 0xff) << 16)

# Maximum depth of BSP tree
rpWORLDMAXBSPDEPTH = 64


# macro/inline functionality
RpWorldGetBBoxMacro = lambda _world: None
(&((_world).boundingBox))

_rpWorldGetOriginMacro = lambda _world: None
(&((_world).worldOrigin))

RpWorldGetNumMaterialsMacro = lambda _world: None
((_world).matList.numMaterials)

RpWorldGetMaterialMacro = lambda _world, _num: None
(((_world).matList.materials)[(_num)])

RpWorldGetNumClumpsMacro = lambda _world: None
((_world).numClumpsInWorld)

RpWorldSetRenderOrderMacro = lambda _world, _renderOrder: None
(((_world).renderOrder = _renderOrder), (_world))

RpWorldGetRenderOrderMacro = lambda _world: None
((_world).renderOrder)

RpWorldSetFlagsMacro = lambda _world, _flags: None
(((_world).flags = (_flags)), (_world))

RpWorldGetFlagsMacro = lambda _world: None
((_world).flags)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpWorldGetBBox = lambda _world: None
def RpWorldGetBBoxMacro(_world):

    _rpWorldGetOrigin = lambda _world: None
    _rpWorldGetOriginMacro(_world)

RpWorldGetNumMaterials = lambda _world: None
def RpWorldGetNumMaterialsMacro(_world):

    RpWorldGetMaterial = lambda _world, _num: None
    def RpWorldGetMaterialMacro(_world, _num):

        RpWorldGetNumClumps = lambda _world: None
        def RpWorldGetNumClumpsMacro(_world):

            RpWorldSetRenderOrder = lambda _world, _renderOrder: None
            def RpWorldSetRenderOrderMacro(_world, _renderOrder):

                RpWorldGetRenderOrder = lambda _world: None
                def RpWorldGetRenderOrderMacro(_world):

                    RpWorldSetFlags = lambda _world, _flags: None
                    def RpWorldSetFlagsMacro(_world, _flags):

                        RpWorldGetFlags = lambda _world: None
                        def RpWorldGetFlagsMacro(_world):

                            # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                            #
                            # Global types

                            #
                            # \ingroup rpworldsub
                            #
                            # A pluginID is a unique identifiers for a plugin. This is a list of the IDs for
                            # RpWorld plugin, which is not just one plugin, but a collection of plugins
                            # that extend RenderWare Graphics Core. See \ref RwEngineRegisterPlugin
                            #
                            class RwCriterionWorldID(IntEnum):
                                # Guard value that should not be used.
                                rwID_NAWORLDID = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x00) = auto()

                                # The valid plugin IDs
                                # < RpMaterial pluginID
                                rwID_MATERIALMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x01) = auto()
                                # < RpMesh pluginID
                                rwID_MESHMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x02) = auto()
                                # < RpGeometry pluginID
                                rwID_GEOMETRYMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x03) = auto()
                                # < RpClump pluginID
                                rwID_CLUMPMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x04) = auto()
                                # < RpLight pluginID
                                rwID_LIGHTMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x05) = auto()
                                # Not used
                                rwID_COLLISIONMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x06) = auto()
                                # < RpWorld pluginID
                                rwID_WORLDMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x07) = auto()
                                # Not used
                                rwID_RANDOMMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x08) = auto()
                                # < PluginID for RpWorld's objects
                                rwID_WORLDOBJMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x09) = auto()
                                # < RpWorldSector pluginID
                                rwID_SECTORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x0A) = auto()
                                # < Binary RpWorld pluginID
                                rwID_BINWORLDMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x0B) = auto()
                                # < RpWorld pipeline pluginID
                                rwID_WORLDPIPEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x0D) = auto()
                                # < Binary RpMesh pluginID
                                rwID_BINMESHPLUGIN = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x0E) = auto()
                                # < RpWorld device pluginID
                                rwID_RXWORLDDEVICEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x0F) = auto()
                                # < PluginID for platform specific serialization data
                                rwID_NATIVEDATAPLUGIN = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x10) = auto()
                                # < \if xbox Vertex format pluginID \endif
                                # < \if gcn  Vertex format pluginID \endif
                                rwID_VERTEXFMTPLUGIN = MAKECHUNKID(rwVENDORID_CRITERIONWORLD
                                0x11) = auto()
                                rwCRITERIONWORLDIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCriterionWorldID = enum RwCriterionWorldID

#
# \ingroup rpworldsub
# \ref RpWorldRenderOrder
# represents the options available for
# the rendering order of world sectors in the camera's view frustum (see
# API function \ref RpWorldSetRenderOrder).
class RpWorldRenderOrder(IntEnum):
    rpWORLDRENDERNARENDERORDER = 0
    rpWORLDRENDERFRONT2BACK = auto()
    /**<Renders nearest sectors first */ = auto()
    rpWORLDRENDERBACK2FRONT = auto()
    /**<Renders furthest sectors first */ = auto()
    rpWORLDRENDERORDERFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpWorldRenderOrder = enum RpWorldRenderOrder

#
# \ingroup rpworldsector
# \ref RpWorldSectorCallBackRender represents the function called from
# \ref RpWorldSectorRender when the specified world sector lies inside the
# current camera's view frustum. The default callback initiates execution of
# the world sector rendering pipeline. This function should return a pointer
# to the world sector to indicate success
#
# \param  worldSector   Pointer to the world sector to be
# rendered
#
# \return Pointer to the world sector.
#
# typedef RpWorldSector *(*RpWorldSectorCallBackRender) (RpWorldSector * worldSector)

#
# \ingroup rpworldsub
# \struct RpWorld
# World object. This should be considered an opaque type.
# Use the RpWorld API functions to access.
RpWorld = struct RpWorld

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpWorld:
    self.object: "RwObject" = None

    self.flags: "RwUInt32" = None

    self.renderOrder: "RpWorldRenderOrder" = None

    # Materials
    self.matList: "RpMaterialList" = None

    # The world stored as a BSP tree
    self.rootSector: "RpSector" = None

    # The number of texture coordinate sets in each sector
    self.numTexCoordSets: "RwInt32" = None

    # Render frame used when last rendered
    self.numClumpsInWorld: "RwInt32" = None
    self.currentClumpLink: "RwLLLink" = None

    # All the clumps in the world
    self.clumpList: "RwLinkList" = None

    # All of the lights in the world
    self.lightList: "RwLinkList" = None

    # Directional lights in the world
    self.directionalLightList: "RwLinkList" = None

    # The worlds origin offset
    self.worldOrigin: "RwV3d" = None

    # Bounding box around the whole world
    self.boundingBox: "RwBBox" = None

    # The callbacks functions
    self.renderCallBack: "RpWorldSectorCallBackRender" = None

    self.pipeline: "RxPipeline" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Global Variables

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    worldTKList: "RwPluginRegistry" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RwBool _rpWorldFindBBox(RpWorld * world, RwBBox * boundingBox)

    # Generate sector bounding boxes from BSP planes (not tight boxes)
    extern RpWorld *_rpWorldSetupSectorBoundingBoxes(RpWorld *world)

    extern void _rpWorldSectorDeinstanceAll(RpSector * sector)

    extern void _rpWorldSectorDestroyRecurse(RpSector * sector)


    # RWPUBLICEND

    # NON API

    # Find the world size
    extern RpWorldSector *rpWorldFindWorldSector(RpWorld * world, RwV3d * point)
    # RWPUBLIC

    # These stealth-API
    extern RwBool _rpWorldForAllGlobalLights(RpLightCallBack callBack, void *pData)
    extern RpWorldSector *_rpWorldSectorForAllLocalLights(RpWorldSector * sector, RpLightCallBack callBack, void *pData)

    extern RpWorldSector *_rpSectorDefaultRenderCallBack(RpWorldSector * sector)

    # Accessing worlds geometry
    extern RpWorld *RpWorldLock(RpWorld * world)
    extern RpWorld *RpWorldUnlock(RpWorld * world)

    # Managing a list of the worlds
    extern void _rpWorldRegisterWorld(RpWorld * world, RwUInt32 memorySize)
    extern void _rpWorldUnregisterWorld(RpWorld * world)

    # Hook into world management
    extern RwBool RpWorldPluginAttach(void)

    # Enumerating objects in the world
    extern RpWorld *RpWorldForAllClumps(RpWorld * world, RpClumpCallBack fpCallBack, void *pData)
    extern RpWorld *RpWorldForAllMaterials(RpWorld * world, RpMaterialCallBack fpCallBack, void *pData)
    extern RpWorld *RpWorldForAllLights(RpWorld * world, RpLightCallBack fpCallBack, void *pData)
    extern RpWorld *RpWorldForAllWorldSectors(RpWorld * world, RpWorldSectorCallBack fpCallBack, void *pData)

    # Rendering
    extern RpWorld *RpWorldRender(RpWorld * world)

    # Creation/destruction
    extern RwBool RpWorldDestroy(RpWorld * world)
    extern RpWorld *RpWorldCreate(RwBBox * boundingBox)
    extern RwBool RpWorldInstance(RpWorld *world)

    # Sector callbacks
    extern RpWorld *RpWorldSetSectorRenderCallBack(RpWorld * world, RpWorldSectorCallBackRender fpCallBack)
    extern RpWorldSectorCallBackRender RpWorldGetSectorRenderCallBack(const RpWorld * world)

    # Getting world from sector
    extern RpWorld *RpWorldSectorGetWorld(const RpWorldSector * sector)

    extern RwInt32 RpWorldRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RpWorldRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 RpWorldSetStreamAlwaysCallBack( RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwInt32 RpWorldSetStreamRightsCallBack(RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
    extern RwInt32 RpWorldGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RpWorldValidatePlugins(RpWorld * world)

    #@{ Jaewon 20040923
    # in order to support archlord local lights.
    #@{ Jaewon 20050418
    # Max number of local lights : 2 -> 8
    # typedef RwUInt32 (*RpWorldGetAtomicLocalLightsCallBack) (RpAtomic *pAtomic, RpLight *pLights[])
    extern void RpWorldSetGetAtomicLocalLightsCallBack(RpWorldGetAtomicLocalLightsCallBack getCB)
    #@} Jaewon
    #@} Jaewon

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    # Getting/setting
    extern const RwBBox *RpWorldGetBBox(const RpWorld *world)
    extern const RwV3d *_rpWorldGetOrigin(const RpWorld *world)

    # Accessing a worlds materials
    extern RwInt32 RpWorldGetNumMaterials(const RpWorld *world)
    extern RpMaterial *RpWorldGetMaterial(const RpWorld *world, RwInt32 matNum)

    # Clumps
    extern RwInt32 RpWorldGetNumClumps(RpWorld *world)

    # Render order
    extern RpWorld *RpWorldSetRenderOrder(RpWorld *world, RpWorldRenderOrder renderOrder)
    extern RpWorldRenderOrder RpWorldGetRenderOrder(const RpWorld *world)

    # Flags
    extern RpWorld *RpWorldSetFlags(RpWorld *world, RwUInt32 flags)
    extern RwUInt32 RpWorldGetFlags(const RpWorld *world)

    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

rpWorldFindBBox = lambda _world, _boundingBox: None
_rpWorldFindBBox(_world, _boundingBox)

rpWorldForAllGlobalLights = lambda _callBack, _pData: None
_rpWorldForAllGlobalLights(_callBack, _pData)

rpWorldSectorForAllLocalLights = lambda _sector, _callBack, _pData: None
_rpWorldSectorForAllLocalLights(_sector, _callBack, _pData)

_rpWorldLock = lambda _world: None
def RpWorldLock(_world):

    _rpWorldUnlock = lambda _world: None
    def RpWorldUnlock(_world):

        rpWorldLock = lambda _world: None
        def RpWorldLock(_world):

            rpWorldUnlock = lambda _world: None
            def RpWorldUnlock(_world):
                pass  # TODO(snake): port the rest of this

                # RWPUBLICEND

                # #endif                          /* RWWORLD_H */
