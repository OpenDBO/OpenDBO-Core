# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rplogo/rplogo.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rplogo/rplogo.c` (1111 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Logo plugin

LOGOGENx = True
RVLOGOx = True

# #ifdef LOGOGEN  (preprocessor? i barely know her)
# #ifdef RVLOGO
LOGOFILE = "rvdata.h"
LOGOSRC = "rvlogo.png"
# #else
LOGOFILE = "rwdata.h"
LOGOSRC = "rwlogo.png"
# #endif
# #endif
#
#
# File :     logo.c
#
# Abstract : Add Criterion Logo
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
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# \ingroup rplogo
# \page rplogooverview RpLogo Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rplogo.h
# \li \b Libraries: rwcore, rplogo
# \li \b Plugin \b attachments: \ref RpLogoPluginAttach
#
# \subsection logooverview Overview
#
# This plugin renders a RenderWare logo on the screen. The logo will appear
# automatically when the plugin is attached. It is possible to turn the
# appearance of the logo on/off after the plugin is attached. It is not
# possible to change the logo's image.
#
# This plugin is intended for use in examples or demos. It should not be
# used in the final product.

# --- Include files ---

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from rplogo import *  # noqa: F403 (it is fine)
from rtfsyst import *  # noqa: F403 (it is fine)

# #ifdef LOGOGEN
from rtpng import *  # noqa: F403 (it is fine)
# #endif

# #ifdef LOGOGEN
LogoRasterHeight: "RwInt32" = None
# #ifdef RVLOGO
LOGOSRC = "rvlogo.png"
# #else  /* RVLOGO */
LOGOSRC = "rwlogo.png"
# #endif /* RVLOGO */
# #else  /* LOGOGEN */
# #ifdef RVLOGO
from rvdata import *  # noqa: F403 (it is fine)
# #else  /* RVLOGO */
from rwdata import *  # noqa: F403 (it is fine)
# #endif /* RVLOGO */
# #endif /* LOGOGEN */

# --- Local Structures ---

# Data structure that is used to extend the RenderWare global data for
# use by the Logo plugin

LogoGlobals = struct LogoGlobals
@dataclass  # was a struct
class LogoGlobals:
    self.raster: "RwRaster" = None
    self.pos: "RpLogoPosition" = None
    self.rect: "RwRect" = None

LogoCamera = struct LogoCamera
@dataclass  # was a struct
class LogoCamera:
    self.state: "RwBool" = None
    self.cameraEndUpdate: "RwCameraEndUpdateFunc" = None
    self.cameraBeginUpdate: "RwCameraBeginUpdateFunc" = None
    self.pad: "RwUInt32" = None

# --- Local Definitions ---

# --- Global Variables ---

# These offsets define the offsets for the Logo private data into
# the respective structures

GlobalOffset = -1
/* Offset into global data */
CameraOffset = -1
/* Offset into camera data */

# #if (defined(RWDEBUG))
rpLogoStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

# #ifdef LOGOGEN
LogoImageRatio: "RwReal" = None
# #endif

#
#
# Function:       LogoCameraDestroy()
#
# Description:    Called from RenderWare whenever a camera is destroyed.
# This function is used to undo what was done in the
# corresponding constructor function
# LogoCameraCreate()
#
# Parameters:     The parameters are as specified in the callback
# function definition for RwCameraRegisterPlugin
#
# Return Value:   The return value is specified in the callback
# function definition for RwCameraRegisterPlugin
#
static void *
def LogoCameraDestroy(object, offset, size):
    camera = object

    RWFUNCTION(RWSTRING("LogoCameraDestroy"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    RWASSERT(object)
    RWASSERT(0 <= offset)

    # Restore the original EndCameraUpdate function

    RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).state = False

    RWRETURN(object)

_STRINGIFY = lambda X: #X
_STRINGIFY_EXP = lambda X: _STRINGIFY(X)

# #ifdef _XBOX
#
# These two optimizations used together seem to cause bad code to be generated for
# the function call prolog & epilog in LogoCameraBeginUpdate
# #pragma optimize( "gy", off )
# #pragma message ( __FILE__ "(" _STRINGIFY_EXP(__LINE__) "): MS optimization bug work around\n")
# #endif


#
#
# Function:       LogoBeginCameraUpdate()
#
# Description:    Called from within RwBeginCameraUpdate(). Note -
# default implementation is called afterwards.
#
static RwCamera *
def LogoCameraBeginUpdate(camera):
    defaultFunc: "RwCameraBeginUpdateFunc" = None
    result: "RwCamera" = None
    globals: "LogoGlobals" = None
    logoRaster: "RwRaster" = None
    pos: "RpLogoPosition" = None
    state: "RwBool" = None

    RWFUNCTION(RWSTRING("LogoCameraBeginUpdate"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    # NOTE: we calc the rectangle here so that:
    # (a) it is always valid in time for any rendering
    # funcs that query it (e.g the demoskel menu)
    # (b) it is w.r.t the currently-updating camera
    # (previously it was w.r.t the *previous* camera
    # in multi-camera apps!)

    globals = RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset)
    logoRaster = globals.raster
    pos = globals.pos

    defaultFunc =
    RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).cameraBeginUpdate

    # Render the Logo
    state = RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).state

    if logoRaster:
        cameraRaster = RwCameraGetRaster(camera)
        rect: "RwRect" = None
        vw: "RwV2d" = None
        ratio: "RwReal" = None
        RwInt32 rasterWidth, rasterHeight

        rect.w = rasterWidth = RwRasterGetWidth(cameraRaster)
        rect.h = rasterHeight = RwRasterGetHeight(cameraRaster)

        # use knowledge of pixel and aspect ratios to maintain logo aspect

        vw = RwCameraGetViewWindow(camera)
        ratio = (rect.h * vw.x) / (LogoImageRatio * rect.w * vw.y)

        rect.w = RwInt32FromRealMacro(rect.w * 0.1)
        rect.h = RwInt32FromRealMacro(rect.w * ratio)

        if rect.h > rasterHeight - 48:
            rect.h = rasterHeight - 48
            rect.w = RwInt32FromRealMacro(rect.h / ratio)

        # calculate X co-ordinate
        match pos:
            case rpLOGOLEFT:
                case rpLOGOTOPLEFT:
                    case rpLOGOBOTTOMLEFT:
                        rect.x = cameraRaster.nOffsetX + 16
            break

            case rpLOGORIGHT:
                case rpLOGOTOPRIGHT:
                    case rpLOGOBOTTOMRIGHT:
                        rect.x =
            cameraRaster.nOffsetX + rasterWidth - rect.w - 16
            break

            case rpLOGOTOP:
                case rpLOGOCENTER:
                    case rpLOGOBOTTOM:
                        rect.x =
            cameraRaster.nOffsetX +
            ((rasterWidth - rect.w) / 2)
            break

            case rpNALOGOPOSITION:
                RWASSERT(pos != rpNALOGOPOSITION)
            break

            case rpLOGOPOSITIONFORCEENUMSIZEINT:
                break

        # calculate Y co-ordinate
        match pos:
            case rpLOGOTOP:
                case rpLOGOTOPLEFT:
                    case rpLOGOTOPRIGHT:
                        rect.y = cameraRaster.nOffsetY + 24
            break

            case rpLOGOBOTTOM:
                case rpLOGOBOTTOMLEFT:
                    case rpLOGOBOTTOMRIGHT:
                        rect.y =
            cameraRaster.nOffsetY + rasterHeight - rect.h - 24
            break

            case rpLOGOLEFT:
                case rpLOGOCENTER:
                    case rpLOGORIGHT:
                        rect.y =
            cameraRaster.nOffsetY +
            ((rasterHeight - rect.h) / 2)
            break

            case rpNALOGOPOSITION:
                RWASSERT(pos != rpNALOGOPOSITION)
            break

            case rpLOGOPOSITIONFORCEENUMSIZEINT:
                break

        # Update the logo rendering rect...
        RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset).rect = rect
    # Then call the default function

    result = defaultFunc(camera)

    RWRETURN(result)


#
#
# Function:       LogoEndCameraUpdate()
#
# Description:    Called from within RwEndCameraUpdate(). Note -
# default implementation is called afterwards.
#
static RwCamera *
def LogoCameraEndUpdate(camera):
    result: "RwCamera" = None
    defaultFunc: "RwCameraEndUpdateFunc" = None
    globals: "LogoGlobals" = None
    logoRaster: "RwRaster" = None
    pos: "RpLogoPosition" = None
    state: "RwBool" = None

    RWFUNCTION(RWSTRING("LogoCameraEndUpdate"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    globals = RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset)
    logoRaster = globals.raster
    pos = globals.pos

    defaultFunc =
    RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).cameraEndUpdate

    # Render the Logo
    state = RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).state

    if logoRaster:
        rect: "RwRect" = None

        # Get the current logo rendering rect...
        rect =
        &(RWPLUGINOFFSET (LogoGlobals, RwEngineInstance, GlobalOffset).rect)

        # only draw if it makes sense
        if state and (rect.x > 0) and (rect.y > 0) and (rect.w > 0) and (rect.h > 0):
            RwBool zTestEnable, zWriteEnable
            vAplhaEnable: "RwBool" = None
            RwInt32 srcBlend, dstBlend
            txtRaster: "RwRaster" = None
            txtFilter: "RwInt32" = None
            cullMode: "RwCullMode" = None
            addrModeU: "RwTextureAddressMode" = None
            addrModeV: "RwTextureAddressMode" = None

            logoVerts = [None] * 4  # was RwIm2DVertex[4]
            i: "RwUInt32" = None

            recipZ: "RwReal" = None
            nearScreenZ: "RwReal" = None

            recipZ = 1.0 / RwCameraGetNearClipPlane(camera)
            nearScreenZ = RwIm2DGetNearScreenZ()

            RwRenderStateGet(rwRENDERSTATEZTESTENABLE, (void *) zTestEnable)
            RwRenderStateGet(rwRENDERSTATEZWRITEENABLE, (void *) zWriteEnable)

            RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, (void *) vAplhaEnable)
            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *) srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *) dstBlend)

            RwRenderStateGet(rwRENDERSTATETEXTURERASTER, (void *) txtRaster)
            RwRenderStateGet(rwRENDERSTATETEXTUREFILTER, (void *) txtFilter)

            RwRenderStateGet(rwRENDERSTATECULLMODE, (void *) cullMode)

            RwRenderStateGet(rwRENDERSTATETEXTUREADDRESSU, (void *) addrModeU)
            RwRenderStateGet(rwRENDERSTATETEXTUREADDRESSV, (void *) addrModeV)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

            RwRenderStateSet(rwRENDERSTATETEXTURERASTER, logoRaster)
            RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rwFILTERLINEAR)

            RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESS, rwTEXTUREADDRESSWRAP)

            for i in range(0, 4):
                RwIm2DVertexSetScreenZ(logoVerts[i], nearScreenZ)
                RwIm2DVertexSetIntRGBA(logoVerts[i], 255, 255, 255, 255)

            RwIm2DVertexSetU(logoVerts[0], (0.0), (1.0))
            RwIm2DVertexSetV(logoVerts[0], (0.0), (1.0))

            RwIm2DVertexSetU(logoVerts[1], (0.0), (1.0))
            RwIm2DVertexSetV(logoVerts[1], (1.0), (1.0))

            RwIm2DVertexSetU(logoVerts[2], (1.0), (1.0))
            RwIm2DVertexSetV(logoVerts[2], (1.0), (1.0))

            RwIm2DVertexSetU(logoVerts[3], (1.0), (1.0))
            RwIm2DVertexSetV(logoVerts[3], (0.0), (1.0))

            RwIm2DVertexSetScreenX(logoVerts[0], (rect.x))
            RwIm2DVertexSetScreenY(logoVerts[0], (rect.y))
            RwIm2DVertexSetRecipCameraZ(logoVerts[0], recipZ)

            RwIm2DVertexSetScreenX(logoVerts[1], (rect.x))
            RwIm2DVertexSetScreenY(logoVerts[1], (rect.y + rect.h))
            RwIm2DVertexSetRecipCameraZ(logoVerts[1], recipZ)

            RwIm2DVertexSetScreenX(logoVerts[2], (rect.x + rect.w))
            RwIm2DVertexSetScreenY(logoVerts[2], (rect.y + rect.h))
            RwIm2DVertexSetRecipCameraZ(logoVerts[2], recipZ)

            RwIm2DVertexSetScreenX(logoVerts[3], (rect.x + rect.w))
            RwIm2DVertexSetScreenY(logoVerts[3], (rect.y))
            RwIm2DVertexSetRecipCameraZ(logoVerts[3], recipZ)

            # Render it
            RwIm2DRenderPrimitive(rwPRIMTYPETRIFAN, logoVerts, 4)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, zTestEnable)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, zWriteEnable)

            RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, vAplhaEnable)
            RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, dstBlend)

            RwRenderStateSet(rwRENDERSTATETEXTURERASTER, txtRaster)
            RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, txtFilter)

            RwRenderStateSet(rwRENDERSTATECULLMODE, cullMode)

            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESSU, addrModeU)
            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESSV, addrModeV)
    # Then call the default function

    result = defaultFunc(camera)

    RWRETURN(result)


#
# \ingroup rplogo
# \ref RpLogoGetRenderingRect gets the rectangle on the camera raster
# the logo is rendered into.
#
# \return pointer to the rect
# \see RpLogoGetPosition
# \see RpLogoPluginAttach
# \see RpLogoSetPosition
RwRect *
def RpLogoGetRenderingRect():
    rect = None

    RWAPIFUNCTION(RWSTRING("RpLogoGetRenderingRect"))

    if (0 <= GlobalOffset) and (0 <= CameraOffset):
        rect = &(RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset).rect)

    RWRETURN(rect)

#
#
# Function:       LogoCameraCreate()
#
# Description:    Called from RenderWare whenever a camera is created.
# This function is used to initialise the data block
# attached to every RwCamera
#
# Parameters:     The parameters are as specified in the callback
# function definition for RwCameraRegisterPlugin
#
# Return Value:   The return value is specified in the callback
# function definition for RwCameraRegisterPlugin
#
static void *
def LogoCameraCreate(object, offset, size):
    camera = object

    RWFUNCTION(RWSTRING("LogoCameraCreate"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    RWASSERT(object)
    RWASSERT(0 <= offset)

    # Save the current Begin/EndCameraUpdate funcs

    RWPLUGINOFFSET(LogoCamera, camera, offset).cameraBeginUpdate =
    camera.beginUpdate

    RWPLUGINOFFSET(LogoCamera, camera, offset).cameraEndUpdate =
    camera.endUpdate

    # Now overload them
    camera.beginUpdate = LogoCameraBeginUpdate
    camera.endUpdate = LogoCameraEndUpdate

    #
    # Logo is off by default - turn the logo on yourself if you really want it,
    # Otherwise it interferes with PVS generation, camera subrasters, etc,
    # and becomes truly annoying.
    RWPLUGINOFFSET(LogoCamera, camera, offset).state = False

    RWRETURN(object)

#
#
# Function:       LogoCameraCopy()
#
# Description:    Called from RenderWare whenever a camera is copied.
# Currently RenderWare does not support cloning of
# cameras so this function is implemented as a dummy.
#
# Parameters:     The parameters are as specified in the callback
# function definition for RwCameraRegisterPlugin
#
# Return Value:   The return value is specified in the callback
# function definition for RwCameraRegisterPlugin
#
static void *
def LogoCameraCopy(__RWUNUSED__, __RWUNUSED__, __RWUNUSEDRELEASE__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LogoCameraCopy"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    RWASSERT(0 <= offset)

    # A failure status is returned. Since the functionality does not exist
    # we must do the 'right' thing if RenderWare is ever extended to support
    # camera cloning.

    RWRETURN(None)

#
# \ingroup rplogo
# \ref RpLogoGetPosition returns the current screen placement of
# the logo
#
# \return Position on success, Null otherwise
#
# \see RpLogoGetState
# \see RpLogoPluginAttach
# \see RpLogoSetPosition
# \see RpLogoSetState
RpLogoPosition
def RpLogoGetPosition():
    result = rpNALOGOPOSITION
    globals: "LogoGlobals" = None

    RWAPIFUNCTION(RWSTRING("RpLogoGetPosition"))

    if (0 <= GlobalOffset) and (0 <= CameraOffset):

        globals = RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset)
        result = globals.pos

    RWRETURN(result)

#
# \ingroup rplogo
# \ref RpLogoSetPosition determines where on the screen the logo
# should be placed
#
# \param pos  screen location
#
# \return True on success, false otherwise
#
# \see RpLogoGetPosition
# \see RpLogoGetState
# \see RpLogoPluginAttach
# \see RpLogoSetState
RwBool
def RpLogoSetPosition(pos):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpLogoSetPosition"))

    result = ((0 <= GlobalOffset) and (0 <= CameraOffset))

    if result:
        match pos:
            case rpLOGOTOP:
                case rpLOGOBOTTOM:
                    case rpLOGOLEFT:
                        case rpLOGORIGHT:
                            case rpLOGOCENTER:
                                case rpLOGOTOPLEFT:
                                    case rpLOGOTOPRIGHT:
                                        case rpLOGOBOTTOMLEFT:
                                            case rpLOGOBOTTOMRIGHT:
                                                LogoGlobals *const globals =
                                                RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset)

                                                globals.pos = pos

            break

            case _:
                # Bad parameter type
                RWERROR((E_RW_BADPARAM, RWSTRING("Invalid logo position specified")))
            result = False
            break


    RWRETURN(result)

#
# WST/Working Set Tuner build of ppforest on PC suggests ordering
# RpLogoGetState
# RpLogoSetState

#
# \ingroup rplogo
# \ref RpLogoGetState gets the current visibility state of the logo
#
# \return the old state
# \see RpLogoGetPosition
# \see RpLogoPluginAttach
# \see RpLogoSetPosition
# \see RpLogoSetState
RwBool
def RpLogoGetState(camera):
    state: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpLogoGetState"))
    RWASSERTISTYPE(camera, rwCAMERA)

    state = ((0 <= GlobalOffset) and (0 <= CameraOffset))
    if state:
        state = RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).state

    RWRETURN(state)

#
# \ingroup rplogo
# \ref RpLogoSetState turns the logo on and off
#
# \param camera  determines whether logo in on or off
# \param state flag TRUE logo on
#
# \return the old state
#
# \see RpLogoGetPosition
# \see RpLogoGetState
# \see RpLogoPluginAttach
# \see RpLogoSetPosition
RwBool
def RpLogoSetState(camera, state):
    oldState: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpLogoSetState"))
    RWASSERTISTYPE(camera, rwCAMERA)

    oldState = ((0 <= GlobalOffset) and (0 <= CameraOffset))

    if oldState:
        oldState = RpLogoGetState(camera)
        RWPLUGINOFFSET(LogoCamera, camera, CameraOffset).state = state

    RWRETURN(oldState)

#
#
# Function:       LogoClose()
#
# Description:    Called from RenderWare when global data is terminated
#
# Parameters:     The parameters are as specified in the callback
# function definition for RwEngineRegisterPlugin
#
# Return Value:   The return value is specified in the callback
# function definition for RwEngineRegisterPlugin
#
static void *
def LogoClose(instance, offset, size):

    globals: "LogoGlobals" = None
    logoRaster: "RwRaster" = None

    RWFUNCTION(RWSTRING("LogoClose"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    RWASSERT(instance)
    RWASSERT(0 <= offset)

    globals = RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, offset)
    logoRaster = globals.raster

    if logoRaster:
        RwRasterDestroy(logoRaster)
        logoRaster = None
        globals.raster = logoRaster

    RWRETURN(instance)

#
#
# Function:       LogoOpen()
#
# Description:    Called from RenderWare when global data is intialised
#
# Parameters:     The parameters are as specified in the callback
# function definition for RwEngineRegisterPlugin
#
# Return Value:   The return value is specified in the callback
# function definition for RwEngineRegisterPlugin
#
static void *
def LogoOpen(instance, __RWUNUSEDRELEASE__, __RWUNUSED__):
    # #ifdef LOGOGEN
    imagePresampled: "RwImage" = None
    # #endif
    image: "RwImage" = None
    logoRaster: "RwRaster" = None
    RwInt32 rasterWidth, rasterHeight, rasterDepth,
    rasterFlags
    globals: "LogoGlobals" = None

    RWFUNCTION(RWSTRING("LogoOpen"))
    RWASSERT(0 <= GlobalOffset)
    RWASSERT(0 <= CameraOffset)

    RWASSERT(instance)
    RWASSERT(0 <= offset)

    globals = RWPLUGINOFFSET(LogoGlobals, RwEngineInstance, GlobalOffset)

    # #ifdef LOGOGEN

    RwImageRegisterImageFormat("png", RtPNGImageRead, None)

    # use this code to create the header file
    # Note: it will be created in the application directory - not
    # the plugin one. You will need to copy it.

    imagePresampled = RwImageRead(LOGOSRC)
    RwImageFindRasterFormat(imagePresampled, rwRASTERTYPETEXTURE, rasterWidth, rasterHeight, rasterDepth, rasterFlags)

    LogoImageRatio = RwImageGetWidth(imagePresampled) /
    RwImageGetHeight(imagePresampled)

    image =
    RwImageCreateResample(imagePresampled, rasterWidth, rasterHeight)
    RwImageDestroy(imagePresampled)

        int i, j
        iptr = RwImageGetPixels(image)
        fp = fopen(LOGOFILE, "w")
        charcount = 0
        buffer = [None] * 256  # was RwChar[256]

        fp = RwFopen(LOGOFILE, "w")

        rwsprintf( buffer, "static const RwInt32 LogoRasterWidth = %d;\n", rasterWidth)
        RwFputs(buffer, fp)

        rwsprintf( buffer, "static const RwInt32 LogoRasterHeight = %d;\n", rasterHeight)
        RwFputs(buffer, fp)

        LogoRasterHeight = rasterHeight

        rwsprintf( buffer, "static const RwReal  LogoImageRatio = %f;\n", LogoImageRatio)
        RwFputs(buffer, fp)

        rwsprintf( buffer, "static RwUInt8 LogoData[] = [\n")
        RwFputs(buffer, fp)

        for j in range(0, RwImageGetHeight(image)):
            while True:  # was: for(i = 0; i < RwImageGetWidth(image) * 4; i += 4)  TODO(snake): figure out what this loop does
                rwsprintf(buffer, "0x%x, ", iptr[i + 0])
                RwFputs(buffer, fp)

                rwsprintf(buffer, "0x%x, ", iptr[i + 1])
                RwFputs(buffer, fp)

                rwsprintf(buffer, "0x%x, ", iptr[i + 2])
                RwFputs(buffer, fp)

                rwsprintf(buffer, "0x%x, ", iptr[i + 3])
                RwFputs(buffer, fp)

                charcount += 24
                if charcount > 70:
                    rwsprintf(buffer, "\n")
                    RwFputs(buffer, fp)

                    charcount = 0
            iptr += RwImageGetStride(image)

        rwsprintf(buffer, "\n};")
        RwFputs(buffer, fp)

        RwFclose(fp)
    # #else

    image = RwImageCreate(LogoRasterWidth, LogoRasterHeight, 32)
    RwImageSetStride(image, LogoRasterWidth * 4)
    RwImageSetPixels(image, LogoData)

    # #endif

    RwImageFindRasterFormat(image, rwRASTERTYPETEXTURE, rasterWidth, rasterHeight, rasterDepth, rasterFlags)

    if (RwImageGetWidth(image) != rasterWidth) or (RwImageGetHeight(image) != rasterHeight):
        resampledImage: "RwImage" = None

        # The image must be 32 bit
        if RwImageGetDepth(image) == 8:
            newImage: "RwImage" = None

            newImage = RwImageCreate(RwImageGetWidth(image), RwImageGetHeight(image), 32)
            if newImage:
                if RwImageAllocatePixels(newImage):
                    RwImageCopy(newImage, image)
                    RwImageDestroy(image)

                    # Use the 32 bit image
                    image = newImage
                else:
                    RwImageDestroy(newImage)
                    newImage = None
                    RwImageDestroy(image)
                    image = None
                    instance = None
            else:
                RwImageDestroy(image)
                image = None
                instance = None

        if instance:
            # The image must be resampled
            resampledImage =
            RwImageCreate(rasterWidth, rasterHeight, 32)
            if resampledImage:
                if RwImageAllocatePixels(resampledImage):

                    RwImageResample(resampledImage, image)
                    RwImageDestroy(image)
                    image = resampledImage
                else:
                    RwImageDestroy(image)
                    image = None
                    instance = None

            else:
                RwImageDestroy(image)
                image = None
                instance = None

    if instance:
        # Gamma correct the image
        RwImageGammaCorrect(image)

        # Create a raster
        logoRaster =
        RwRasterCreate(rasterWidth, rasterHeight, rasterDepth, rasterFlags)
        if logoRaster:
            # Convert the image into the raster
            RwRasterSetFromImage(logoRaster, image)
            RwImageDestroy(image)

            globals.raster = logoRaster
            globals.pos = rpLOGOBOTTOMLEFT
        else:
            RwImageDestroy(image)
            image = None
            instance = None

    RWRETURN(instance)

#
# \ingroup rplogo
# \ref RpLogoPluginAttach is called by the application to indicate
# that the Logo plugin should be used. The call
# to this function should be placed after \ref RwEngineInit
# and \ref RpWorldPluginAttach
#
# \return True on success, false otherwise
#
# \see RpLogoGetPosition
# \see RpLogoGetState
# \see RpLogoSetPosition
# \see RpLogoSetState
RwBool
def RpLogoPluginAttach():
    result = False

    RWAPIFUNCTION(RWSTRING("RpLogoPluginAttach"))

    # Extend the global data block to include Logo plugin globals

    GlobalOffset =
    RwEngineRegisterPlugin(len(LogoGlobals), rwID_LOGOPLUGIN, LogoOpen, LogoClose)

    result = (0 <= GlobalOffset)

    if result:

        # Hook the RwCamera object
        # - we will be replacing the default EndUpdate
        # functionality.

        CameraOffset =
        RwCameraRegisterPlugin(len(LogoCamera), rwID_LOGOPLUGIN, LogoCameraCreate, LogoCameraDestroy, LogoCameraCopy)

        result = (0 <= CameraOffset)


    RWRETURN(result)
