# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmipkl/rpmipkl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmipkl/rpmipkl.c` (718 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rpmipkl.c
#
# Abstract : PS2 Mipmap K&L plugin for Renderware.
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

#
# \ingroup rpmipkl
# \page rpmipkloverview RpMipmapKL Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpmipkl.h
# \li \b Libraries: rwcore, rpworld, rpmipkl
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpMipmapKLPluginAttach
#
# \subsection mipkloverview Overview
# The RpMipmapKL plugin extends the \ref RwTexture to contain "K" and "L"
# values. The \ref rpmipkl plugin is provided on all platforms. This
# allows the generation of art assets for the PlayStation 2.
#
# The "K" and "L" values control the way mipmap levels are selected by the
# GS. Except in the unusual situation where all textures have been sized
# to get an even texture density across the scene, it is better to
# set each texture's "K" and "L" values directly using
# \ref RpMipmapKLTextureSetK and \ref RpMipmapKLTextureSetL.
#
# \li "K" specifies the distance a polygon needs to be from the camera
# such that the pixel to texel ratio, when rendered, is 1:1 assuming
# the polygon is flat on the screen.
#
# \li "L" specifies the angle of inclination between the polygon and the
# camera viewwindow, it's a 2-bit value where 0 says the angle is 0
# degrees and 3 says it's 90 degrees.
#
# Essentially they allow you to work out the pixel:texel ratio when
# rendering a single pixel, if you know it's distance from the camera.
# For example, the GS can get the mipmap level purely from the value
# in Z. Further information is available in the GS User's Manual.
#
# The toolkit \ref rtmipk is provided to help calculate suitable "K"
# values.
#
# The following functions are provided to access the default "K" and
# "L" values:
# \li \ref RpMipmapKLTextureSetDefaultK
# \li \ref RpMipmapKLTextureSetDefaultL
# \li \ref RpMipmapKLTextureGetDefaultK
# \li \ref RpMipmapKLTextureGetDefaultL
#
# The following functions are provided to directly alter the "K" and "L"
# values for an individual texture:
# \li \ref RpMipmapKLTextureSetK
# \li \ref RpMipmapKLTextureSetL
# \li \ref RpMipmapKLTextureGetK
# \li \ref RpMipmapKLTextureGetL
#
# \note The \ref rtmipk toolkit is required to calculate the "K" and "L"
# values. These calculations need to be performed as a pre-process.
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif

import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
from rpmipkl import *  # noqa: F403 (it is fine)

# Only build the actual lib on non Sky builds since for Sky builds we
# remap the functions to driver calls, however for doxygen builds allow the
# entire source to be processed
# #if (((!defined(SKY2_DRVMODEL_H)) && (!defined(NULLSKY_DRVMODEL_H))) || (defined(DOXYGEN)))  (preprocessor? i barely know her)

# --- Local Defines ---

TEXTUREGETMIPMAPKL = lambda tex: None
(((tex) + mipmapKLTextureOffset))

CONSTTEXTUREGETMIPMAPKL = lambda tex: None
(((tex) + mipmapKLTextureOffset))

# --- Global Variables ---

# #if (defined(RWDEBUG))
rpMipmapKLStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

mipmapKLModule: "RwModuleInfo" = None

mipmapKLTextureOffset = 0
mipmapKLDefault = 0xfc0

mipmapKLTextureStreamOffset = 0

# --- Plugin Engine Functions ---

static void *
def MipmapKLOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MipmapKLOpen"))
    RWASSERT(instance)

    mipmapKLModule.numInstances += 1

    RWRETURN(instance)

static void *
def MipmapKLClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MipmapKLClose"))
    RWASSERT(instance)

    mipmapKLModule.numInstances -= 1

    RWRETURN(instance)

# --- Plugin Texture Functions ---

static void *
def MipmapKLConstruct(object, __RWUNUSED__, __RWUNUSED__):
    tex: "RwTexture" = None
    mipmapKL: "RwUInt16" = None

    RWFUNCTION(RWSTRING("MipmapKLConstruct"))
    RWASSERT(object)

    tex = object
    mipmapKL = TEXTUREGETMIPMAPKL(tex)
    *mipmapKL = mipmapKLDefault

    RWRETURN(object)

static void *
def MipmapKLDestruct(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("MipmapKLDestruct"))
    RWASSERT(object)

    RWRETURN(object)

static void *
def MipmapKLCopy(destinationObject, sourceObject, __RWUNUSED__, __RWUNUSED__):
    destinationTexture: "RwTexture" = None
    sourceTexture: "RwTexture" = None
    destinationMipmapKL: "RwUInt16" = None
    sourceMipmapKL: "RwUInt16" = None

    RWFUNCTION(RWSTRING("MipmapKLCopy"))
    RWASSERT(destinationObject)
    RWASSERT(sourceObject)

    destinationTexture = destinationObject
    sourceTexture = sourceObject
    destinationMipmapKL = TEXTUREGETMIPMAPKL(destinationTexture)
    sourceMipmapKL = CONSTTEXTUREGETMIPMAPKL(sourceTexture)

    *destinationMipmapKL = *sourceMipmapKL

    RWRETURN(destinationObject)

# --- Plugin Texture Stream Functions ---

static RwStream *
def MipmapKLRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    tex = object
    val: "RwInt32" = None

    RWFUNCTION(RWSTRING("MipmapKLRead"))

    if (binaryLength == 4) and (tex):
        if RwStreamReadInt(stream, val, len(RwInt32)):
            *TEXTUREGETMIPMAPKL(tex) = val
            RWRETURN(stream)
        RWRETURN(None)
    RWRETURN(None)

static RwStream *
def MipmapKLWrite(stream, __RWUNUSED__, object, __RWUNUSED__, size):
    tex = object
    val: "RwInt32" = None

    RWFUNCTION(RWSTRING("MipmapKLWrite"))

    if (tex) and (tex.raster) and (size != 0):
        val = (*CONSTTEXTUREGETMIPMAPKL(tex))
        if RwStreamWriteInt(stream, val, len(RwInt32)):
            RWRETURN(stream)
        RWRETURN(None)
    RWRETURN(None)

RwInt32: "static" = None
def MipmapKLGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    tex = object
    val: "RwInt32" = None

    RWFUNCTION(RWSTRING("MipmapKLGetSize"))

    val = ((tex) and (tex.raster) and ((*CONSTTEXTUREGETMIPMAPKL(tex)) != mipmapKLDefault))
    ? 4 : 0

    RWRETURN(val)


# --- Plugin API Functions ---

#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureSetDefaultK
# is used to set the default "K" value that will be used when textures
# are created. It will almost always be better to set this, per texture,
# using \ref RpMipmapKLTextureSetK.
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \param val floating point "K" value.
#
# \return "K" value actually asigned (Limited precision is available)
#
# \see RpMipmapKLTextureSetDefaultL
# \see RpMipmapKLTextureGetDefaultK
# \see RpMipmapKLTextureGetDefaultL
# \see RpMipmapKLTextureSetK
RwReal
def RpMipmapKLTextureSetDefaultK(val):
    i: "RwInt32" = None
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureSetDefaultK"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    i = RwInt32FromRealMacro(val*16.0)
    if i < -2048:
        i = -2048
    elif i > 2047:
        i = 2047
    mipmapKLDefault |= i & 0xfff
    RWRETURN(i * 0.0625)


#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureSetDefaultL
# is used to set the default "L" value that will be used when textures
# are created. It will almost always be better to set this, per texture,
# using \ref RpMipmapKLTextureSetL.
#
# \param val "L" value.
#
# \return "L" value actually asigned (Limited range is available)
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetDefaultK
# \see RpMipmapKLTextureGetDefaultK
# \see RpMipmapKLTextureGetDefaultL
# \see RpMipmapKLTextureSetL
RwUInt32
def RpMipmapKLTextureSetDefaultL(val):
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureSetDefaultL"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    if val > 3:
        val = 3
    mipmapKLDefault |= (val<<12)
    RWRETURN(val)


#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureGetDefaultK
# is used to get the current default "K" value used at texture creation.
#
# \return "K" value currently used by default
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetDefaultK
# \see RpMipmapKLTextureSetDefaultL
# \see RpMipmapKLTextureGetDefaultL
RwReal
def RpMipmapKLTextureGetDefaultK():
    i: "RwInt32" = None
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureGetDefaultK"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    i = mipmapKLDefault & 0xfff
    if i & 0x800:
        i |= ~0xfff
    RWRETURN(i * 0.0625)


#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureGetDefaultL
# is used to get the current default "K" value used at texture creation.
#
# \return "K" value currently used by default
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetDefaultK
# \see RpMipmapKLTextureSetDefaultL
# \see RpMipmapKLTextureGetDefaultK
RwUInt32
def RpMipmapKLTextureGetDefaultL():
    i: "RwUInt32" = None
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureGetDefaultL"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    i = (mipmapKLDefault & 0x3000) >> 12
    RWRETURN(i)

#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureSetK
# is used to set the "K" value that will be used when a particular
# texture is drawn.
#
# \param tex  texture to update.
# \param val  floating point "K" value.
#
# \return The texture, otherwise NULL on failure
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetDefaultK
# \see RpMipmapKLTextureGetDefaultK
# \see RpMipmapKLTextureSetL
# \see RpMipmapKLTextureGetK
RwTexture *
def RpMipmapKLTextureSetK(tex, val):
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureSetK"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    if tex:
        i = RwInt32FromRealMacro(val * 16.0)
        if i < -2048:
            i = -2048
        elif i > 2047:
            i = 2047
        *TEXTUREGETMIPMAPKL(tex) &= ~0xfff
        *TEXTUREGETMIPMAPKL(tex) |= i & 0xfff
        RWRETURN(tex)
    RWRETURN(None)

#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureSetL is used to set the "L" value that will
# be used when a particular texture is drawn.
#
# \param tex  texture to update.
# \param val  "L" value.
#
# \return The texture, otherwise NULL on failure
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetDefaultL
# \see RpMipmapKLTextureGetDefaultL
# \see RpMipmapKLTextureSetK
# \see RpMipmapKLTextureGetL
RwTexture *
def RpMipmapKLTextureSetL(tex, val):
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureSetL"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    if tex:
        if val > 3:
            val = 3
        *TEXTUREGETMIPMAPKL(tex) &= ~0x3000
        *TEXTUREGETMIPMAPKL(tex) |= val << 12
        RWRETURN(tex)
    RWRETURN(None)

#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureGetK is used to get the "K" value that will
# be used when a particular texture is drawn.
#
# \param tex  texture being queried
#
# \return The texture's "K" value
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetK
# \see RpMipmapKLTextureGetL
RwReal
def RpMipmapKLTextureGetK(tex):
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureGetK"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    if tex:
        i: "RwInt32" = None

        i = *TEXTUREGETMIPMAPKL(tex) & 0xfff
        if i & 0x800:
            i |= ~0xfff
        RWRETURN(i * 0.0625)
    RWRETURN((RwReal)0.0)

#
# \ingroup rpmipkl
# \ref RpMipmapKLTextureGetL is used to get the "L" value that will
# be used when a particular texture is drawn.
#
# \param tex  texture being queried
#
# \return The texture's "L" value
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
# \see RpMipmapKLTextureSetL
# \see RpMipmapKLTextureGetK
RwUInt32
def RpMipmapKLTextureGetL(tex):
    RWAPIFUNCTION(RWSTRING("RpMipmapKLTextureGetL"))
    RWASSERT(0 < mipmapKLModule.numInstances)

    if tex:
        i: "RwUInt32" = None

        i = (*TEXTUREGETMIPMAPKL(tex) & 0x3000) >> 12
        RWRETURN(i)
    RWRETURN(0)

#
# \ingroup rpmipkl
# \ref RpMipmapKLPluginAttach is used to attach the MipmapKL plugin to
# the RenderWare system to enable PlayStation 2 Mipmap "K" & "L" to be stored
# with textures. The plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# \note The include file rpmipkl.h is required and must be included by
# an application wishing to use this facility.  The MipmapKL library is
# contained in the file rpmipkl.lib.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \if sky2
# \note
# When developing on the PlayStation 2, the driver functions
# should be used instead to directly access the "K" and "L" values.
# This plugin should not be attached or used with SKY or
# NULLSKY libs.
# \par
# In order to alter the "K" and "L" values on the SKY and NULLSKY libs, call:
# \li \ref RpSkyTextureSetDefaultMipmapK
# \li \ref RpSkyTextureSetDefaultMipmapL
# \li \ref RpSkyTextureSetMipmapK
# \li \ref RpSkyTextureSetMipmapL
# \endif
#
RwBool
def RpMipmapKLPluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMipmapKLPluginAttach"))

    offset =
    RwEngineRegisterPlugin(0, rwID_SKYMIPMAPVAL, MipmapKLOpen, MipmapKLClose)
    if offset < 0:
        RWRETURN(False)

    #
    # Do not attach if building sky or nullsky as the driver will attache it
    # automatically

    mipmapKLTextureOffset =
    RwTextureRegisterPlugin(len(RwUInt16), rwID_SKYMIPMAPVAL, MipmapKLConstruct, MipmapKLDestruct, MipmapKLCopy)
    if mipmapKLTextureOffset < 0:
        RWRETURN(False)

    mipmapKLTextureStreamOffset =
    RwTextureRegisterPluginStream(rwID_SKYMIPMAPVAL, MipmapKLRead, MipmapKLWrite, MipmapKLGetSize)

    if mipmapKLTextureStreamOffset < 0:
        RWRETURN(False)

    RWRETURN(True)

# #endif /* (((!defined(SKY2_DRVMODEL_H)) && (!defined(NULLSKY_DRVMODEL_H))) || (defined(DOXYGEN))) */
