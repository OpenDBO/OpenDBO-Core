# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/bacamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/bacamera.h` (449 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : bacamera.h                                                    *
# *
# Purpose : Camera functions                                              *
# *

# #ifndef RWCAMERA_H  (preprocessor? i barely know her)
RWCAMERA_H = True

#
# Includes

from bamemory import *  # noqa: F403 (it is fine)
from batypehf import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)
from babbox import *  # noqa: F403 (it is fine)
from baframe import *  # noqa: F403 (it is fine)
from bacolor import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

# Type ID
rwCAMERA = 4

# RWPUBLICEND

# Used by some drivers for overdraw frustums

# #if defined(__GNUC__) \
and ((__GNUC__ > 2 ) or (__GNUC__ == 2) and (__GNUC_MINOR__ == 96))

RWPLANESETCLOSEST = lambda p: None
(p).closestX = (((p).plane.normal.x)>=((RwReal)0)); \
(p).closestY = (((p).plane.normal.y)>=((RwReal)0)); \
(p).closestZ = (((p).plane.normal.z)>=((RwReal)0))

# #else
# This version is not -fstrict-alias safe
# 1 Bll 0 Fur

RWPLANESETCLOSEST = lambda p: None
(p).closestX = (((*(&(p).plane.normal.x))>>31) +1); \
(p).closestY = (((*(&(p).plane.normal.y))>>31) +1); \
(p).closestZ = (((*(&(p).plane.normal.z))>>31) +1)

# #endif

# RWPUBLIC


#
# <macro/inline functionality

RwCameraGetViewOffsetMacro = lambda _camera: None
(&((_camera).viewOffset))

RwCameraSetRasterMacro = lambda _camera, _raster: None
(((_camera).frameBuffer = (_raster)), (_camera))

RwCameraSetRasterVoidMacro = lambda _camera, _raster: None
MACRO_START \
{ \
(_camera).frameBuffer = (_raster); \
\
MACRO_STOP

RwCameraGetRasterMacro = lambda _camera: None
((_camera).frameBuffer)

RwCameraSetZRasterMacro = lambda _camera, _raster: None
(((_camera).zBuffer = (_raster)), (_camera))

RwCameraSetZRasterVoidMacro = lambda _camera, _raster: None
MACRO_START \
{ \
(_camera).zBuffer = (_raster); \
\
MACRO_STOP

RwCameraGetZRasterMacro = lambda _camera: None
((_camera).zBuffer)

RwCameraGetNearClipPlaneMacro = lambda _camera: None
((_camera).nearPlane)

RwCameraGetFarClipPlaneMacro = lambda _camera: None
((_camera).farPlane)

RwCameraSetFogDistanceMacro = lambda _camera, _distance: None
(((_camera).fogPlane = (_distance)), (_camera))

RwCameraGetFogDistanceMacro = lambda _camera: None
((_camera).fogPlane)

RwCameraGetCurrentCameraMacro = lambda : None
(RWSRCGLOBAL(curCamera))

RwCameraGetProjectionMacro = lambda _camera: None
((_camera).projectionType)

RwCameraGetViewWindowMacro = lambda _camera: None
(&((_camera).viewWindow))

RwCameraGetViewMatrixMacro = lambda _camera: None
(&((_camera).viewMatrix))

RwCameraSetFrameMacro = lambda _camera, _frame: None
(_rwObjectHasFrameSetFrame((_camera), (_frame)), (_camera))

RwCameraSetFrameVoidMacro = lambda _camera, _frame: None
MACRO_START \
{ \
_rwObjectHasFrameSetFrame((_camera), (_frame)); \
\
MACRO_STOP


RwCameraGetFrameMacro = lambda _camera: None
(rwObjectGetParent((_camera)))

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RwCameraGetViewOffset = lambda _camera: None
def RwCameraGetViewOffsetMacro(_camera):

    RwCameraSetRaster = lambda _camera, _raster: None
    def RwCameraSetRasterMacro(_camera, _raster):

        RwCameraGetRaster = lambda _camera: None
        def RwCameraGetRasterMacro(_camera):

            RwCameraSetZRaster = lambda _camera, _raster: None
            def RwCameraSetZRasterMacro(_camera, _raster):

                RwCameraGetZRaster = lambda _camera: None
                def RwCameraGetZRasterMacro(_camera):

                    RwCameraGetNearClipPlane = lambda _camera: None
                    def RwCameraGetNearClipPlaneMacro(_camera):

                        RwCameraGetFarClipPlane = lambda _camera: None
                        def RwCameraGetFarClipPlaneMacro(_camera):

                            RwCameraSetFogDistance = lambda _camera, _distance: None
                            def RwCameraSetFogDistanceMacro(_camera, _distance):

                                RwCameraGetFogDistance = lambda _camera: None
                                def RwCameraGetFogDistanceMacro(_camera):

                                    RwCameraGetCurrentCamera = lambda : None
                                    def RwCameraGetCurrentCameraMacro():

                                        RwCameraGetProjection = lambda _camera: None
                                        def RwCameraGetProjectionMacro(_camera):

                                            RwCameraGetViewWindow = lambda _camera: None
                                            def RwCameraGetViewWindowMacro(_camera):

                                                RwCameraGetViewMatrix = lambda _camera: None
                                                def RwCameraGetViewMatrixMacro(_camera):

                                                    RwCameraSetFrame = lambda _camera, _frame: None
                                                    def RwCameraSetFrameMacro(_camera, _frame):

                                                        RwCameraGetFrame = lambda _camera: None
                                                        def RwCameraGetFrameMacro(_camera):

                                                            # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                                                            #
                                                            # Global Types

                                                            #
                                                            # \ingroup rwcamera
                                                            # RwCameraClearMode
                                                            # Camera clear flags
                                                            class RwCameraClearMode(IntEnum):
                                                                rwCAMERACLEARIMAGE = 0x1
                                                                /**<Clear the frame buffer */ = auto()
                                                                rwCAMERACLEARZ = 0x2
                                                                /**<Clear the Z buffer */ = auto()
                                                                rwCAMERACLEARSTENCIL = 0x4
                                                                /**<\if xbox   Clear the stencil buffer \endif = auto()
                                                                * \if d3d8   Clear the stencil buffer \endif = auto()
                                                                * \if d3d9   Clear the stencil buffer \endif = auto()
                                                                * \if opengl Clear the stencil buffer \endif = auto()
                                                                */ = auto()
                                                                rwCAMERACLEARMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCameraClearMode = enum RwCameraClearMode

#
# \ingroup rwcamera
# RwCameraProjection
# This type represents the options available for
# setting the camera projection model, either perspective projection or
# parallel projection (see API function \ref RwCameraSetProjection)
class RwCameraProjection(IntEnum):
    rwNACAMERAPROJECTION = 0
    /**<Invalid projection */ = auto()
    rwPERSPECTIVE = 1
    /**<Perspective projection */ = auto()
    rwPARALLEL = 2
    /**<Parallel projection */ = auto()
    rwCAMERAPROJECTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCameraProjection = enum RwCameraProjection

#
# \ingroup rwcamera
# RwFrustumTestResult
# This type represents the results from a
# camera frustum test on a given sphere (see API function
# \ref RwCameraFrustumTestSphere)
class RwFrustumTestResult(IntEnum):
    rwSPHEREOUTSIDE = 0
    /**<Outside the frustum */ = auto()
    rwSPHEREBOUNDARY = 1
    /**<On the boundary of the frustum */ = auto()
    rwSPHEREINSIDE = 2
    /**<Inside the frustum */ = auto()
    rwFRUSTUMTESTRESULTFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwFrustumTestResult = enum RwFrustumTestResult

# RWPUBLICEND

rwCameraGlobals = struct rwCameraGlobals
@dataclass  # was a struct
class rwCameraGlobals:
    self.cameraFreeList: "RwFreeList" = None

# RWPUBLIC

#
# \ingroup rwcamera
# \struct RwCamera
# Camera object for rendering a view.
# This should be considered an opaque type.
# Use the RwCamera API functions to access.
# typedef struct RwCamera RWALIGN(RwCamera, rwMATRIXALIGNMENT)

# This allows a world to overload functionality
# typedef RwCamera   *(*RwCameraBeginUpdateFunc) (RwCamera * camera)
# typedef RwCamera   *(*RwCameraEndUpdateFunc) (RwCamera * camera)

RwFrustumPlane = struct RwFrustumPlane

# #if (!defined(DOXYGEN))
#
# Structure describing a frustrum plane.
@dataclass  # was a struct
class RwFrustumPlane:
    self.plane: "RwPlane" = None
    self.closestX: "RwUInt8" = None
    self.closestY: "RwUInt8" = None
    self.closestZ: "RwUInt8" = None
    self.pad: "RwUInt8" = None


@dataclass  # was a struct
class RwCamera:
    self.object: "RwObjectHasFrame" = None

    # Parallel or perspective projection
    self.projectionType: "RwCameraProjection" = None

    # Start/end update functions
    self.beginUpdate: "RwCameraBeginUpdateFunc" = None
    self.endUpdate: "RwCameraEndUpdateFunc" = None

    # The view matrix
    self.viewMatrix: "RwMatrix" = None

    # The cameras image buffer
    self.frameBuffer: "RwRaster" = None

    # The Z buffer
    self.zBuffer: "RwRaster" = None

    # Cameras mathmatical characteristics
    self.viewWindow: "RwV2d" = None
    self.recipViewWindow: "RwV2d" = None
    self.viewOffset: "RwV2d" = None
    self.nearPlane: "RwReal" = None
    self.farPlane: "RwReal" = None
    self.fogPlane: "RwReal" = None

    # Transformation to turn camera z or 1/z into a Z buffer z
    RwReal zScale, zShift

    # The clip-planes making up the viewing frustum
    self.frustumPlanes = [None] * 6  # was RwFrustumPlane[6]
    self.frustumBoundBox: "RwBBox" = None

    # Points on the tips of the view frustum
    self.frustumCorners = [None] * 8  # was RwV3d[8]
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rwcamera
# \ref RwCameraCallBack type represents a function called from any camera
# iterator that may be implemented in plugins. This function should return a
# pointer to the current camera to indicate success. The callback may return
# NULL to terminate further callbacks on other cameras.
#
# \param  camera   Pointer to the current camera, supplied by iterator.
# \param  data  Pointer to developer-defined data structure.
#
# \return Pointer to the current camera, or NULL If not found.
# typedef RwCamera *(*RwCameraCallBack)(RwCamera *camera, void *data)

# RWPUBLICEND

#
# Globals across the program

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    cameraTKList: "RwPluginRegistry" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Rendering
    extern RwCamera *RwCameraBeginUpdate(RwCamera * camera)
    extern RwCamera *RwCameraEndUpdate(RwCamera * camera)

    extern RwCamera *RwCameraClear(RwCamera * camera, RwRGBA * colour, RwInt32 clearMode)

    # Displaying results
    extern RwCamera *RwCameraShowRaster(RwCamera * camera, void *pDev, RwUInt32 flags)

    # Creation and destruction
    extern void RwCameraSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )
    extern RwBool RwCameraDestroy(RwCamera * camera)
    extern RwCamera *RwCameraCreate(void)
    extern RwCamera *RwCameraClone(RwCamera * camera)

    # Offset
    extern RwCamera *RwCameraSetViewOffset(RwCamera *camera, const RwV2d *offset)

    # View window
    extern RwCamera *RwCameraSetViewWindow(RwCamera *camera, const RwV2d *viewWindow)

    # Projection
    extern RwCamera *RwCameraSetProjection(RwCamera *camera, RwCameraProjection projection)

    # Clip planes
    extern RwCamera *RwCameraSetNearClipPlane(RwCamera *camera, RwReal nearClip)
    extern RwCamera *RwCameraSetFarClipPlane(RwCamera *camera, RwReal farClip)

    # Attaching toolkits
    extern RwInt32 RwCameraRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    extern RwInt32 RwCameraGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwCameraValidatePlugins(const RwCamera * camera)

    # Frustum testing
    extern RwFrustumTestResult RwCameraFrustumTestSphere(const RwCamera * camera, const RwSphere * sphere)

    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

    # Offset
    extern const RwV2d *RwCameraGetViewOffset(const RwCamera *camera)

    # Rasters
    extern RwCamera *RwCameraSetRaster(RwCamera *camera, RwRaster *raster)
    extern RwRaster *RwCameraGetRaster(const RwCamera *camera)
    extern RwCamera *RwCameraSetZRaster(RwCamera *camera, RwRaster *zRaster)
    extern RwRaster *RwCameraGetZRaster(const RwCamera *camera)

    # Clip planes
    extern RwReal RwCameraGetNearClipPlane(const RwCamera *camera)
    extern RwReal RwCameraGetFarClipPlane(const RwCamera *camera)
    extern RwCamera *RwCameraSetFogDistance(RwCamera *camera, RwReal fogDistance)
    extern RwReal RwCameraGetFogDistance(const RwCamera *camera)

    extern RwCamera *RwCameraGetCurrentCamera(void)

    # Projection
    extern RwCameraProjection RwCameraGetProjection(const RwCamera *camera)

    # View window
    extern const RwV2d *RwCameraGetViewWindow(const RwCamera *camera)

    extern RwMatrix *RwCameraGetViewMatrix(RwCamera *camera)

    # Frames
    extern RwCamera *RwCameraSetFrame(RwCamera *camera, RwFrame *frame)
    extern RwFrame *RwCameraGetFrame(const RwCamera *camera)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

    # RWPUBLICEND

    # Open closing
    extern void *_rwCameraClose(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwCameraOpen(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */
# RWPUBLICEND

# #endif                          /* RWCAMERA_H */
