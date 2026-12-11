# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/rptoon.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/rptoon.c` (736 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rptoon
# \page rptoonoverview RpToon Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rptoon.h
# \li \b Libraries: rwcore, rpworld, rptoon
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \ref RpToonPluginAttach
#
# \subsection toonpluginoverview Overview
#
# RpToon provides rendering of outlines and "cel shaded" texture based
# lighting for RenderWare objects to achieve cartoon-like 3D graphics.
#
# Toon rendering can be applied to static, morphed, dmorphed and skinned
# atomics, and world sectors. An art path is provided to specify line
# and shading styles for toon objects.  Some functionality for this is
# provided in the RtToon API for the benefit of our exporters, which you
# can safely ignore unless you need to customize the tool chain. RtToon
# is supported on PC platforms only.
#
# \subsection toonplugincaveats Caveats
#
# Good quality toon rendering, especially silhouette edge rendering, is
# expensive.  Expect to use much lower polygon counts than you would in a
# realistically rendered game to achieve satisfactory performance,
# and/or enable toon rendering on only a subset of game objects.  Note
# that existing toon games often take various shortcuts to reduce the
# rendering cost, such as painting edges into textures of "less
# important" objects rather than rendering them as geometry.
#
# RpToon is implemented differently on each platform, and some
# features are not supported on all platforms because of hardware
# limitations.  Be sure to check the relevant platform specific
# documentation for details. Furthermore, toon rendering can NOT be
# applied to an object that has \ref rpmatfx effects applied to ANY of
# its materials.  In addition, note that prelit colors, native data,
# parallel cameras, and alpha blending are not supported on RpToon
# objects in this release.
#
# Only 1 directional light is supported for shading.
#
# Before any of the plugin functions are used, the plugin should be
# attached using \ref RpToonPluginAttach.
#
# \subsection toonobjects Objects
#
# RpToon adds a number of objects to RenderWare, and also extends
# several RenderWare objects as follows:
#
# \ref RpToonInk defines the style (thickness, color and scaling
# properties) used to render silhouette and crease edges as 2D outlines
# of objects.  \ref RpToonInk's are named and have reference counts.
#
# \ref RpToonInkDictionary organizes a collection of RpToonInk's
# analogously to how an \ref RwTexDictionary organizes a collection
# of \ref RwTexture's.  You can look up by name, add and remove
# \ref RpToonInk's in an \ref RpToonInkDictionary.  It also provides the most
# convenient way of applying streamed ink styles to a scene of toon
# objects.
#
# \ref RpToonPaint defines the style (texture and type) of shading used on
# a toon object's materials. \ref RpToonPaint's are also named and have
# reference counts.
#
# \ref RpToonPaintDictionary organizes a collection of \ref RpToonPaint's and
# that is the only difference between it and \ref RpToonInkDictionary.
#
# RpToon extends \ref RpGeometry and \ref RpWorldSector with an
# \ref RpToonGeo object which holds additional information on geometry
# connectivity and other properties necessary for silhouette and crease
# edge rendering. Once you have an RpToonGeo object, it doesn't matter
# whether it came from an \ref RpGeometry or an \ref RpWorldSector - you
# can treat it the same way. In addition, "default" ink and paint styles
# for an object are stored on an \ref RpToonGeo so it is not necessary
# to define explicit settings for every material or edge if you don't
# need to, which is often the case.
#
# RpToon extends \ref RpMaterial to hold an \ref RpToonMaterial.  \ref
# RpToonMaterial in turn has a pointer to an \ref RpToonPaint which if
# defined, takes precedence over the default paint in an \ref RpToonGeo
# object.  The shading from the \ref RpToonPaint is blended with the
# \ref RpMaterial's color and texture.
#
# On some platforms, additional information in \ref RpToonMaterial is used
# for identifying the \ref RpToonInk used for silhouette rendering on a
# particular mesh referencing that material.  To support this, the art path
# must re-partition an object's meshes and sometimes introduce additional
# materials if you define multiple silhouette ink styles on an object.

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)
from pipes import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
#Hodong
from NtlMaterialExt import *  # noqa: F403 (it is fine)

rpToonStackDepth = 0

_rpToonGlobals: "ToonGlobals" = None

_rpToonzBias = 1.0

#
# \ingroup rptoon
# \ref RpToonSetCreaseZBias sets the zbias used to offset crease edge
# polygons z coordinates in camera space.
#
# Tweaking this value can help avoid the crease edges being obscured by z
# fighting.
#
# \param zBias  The new value.
#
# \return none.
#
# \see RpToonGetCreaseZBias
void
def RpToonSetCreaseZBias(zBias):
    RWAPIFUNCTION(RWSTRING("RpToonSetCreaseZBias"))

    _rpToonzBias = zBias

    RWRETURNVOID()

#
# \ingroup rptoon
# \ref RpToonGetCreaseZBias gets the zbias used to
# offset crease edge polygons z coordinates in camera space.
# Tweaking this value can help avoid
# the crease edges being obscured by z fighting.
#
# \return The zBias value.
#
# \see RpToonSetCreaseZBias
RwReal
def RpToonGetCreaseZBias():
    RWAPIFUNCTION(RWSTRING("RpToonGetCreaseZBias"))

    RWRETURN(_rpToonzBias)

RwInt32: "static" = None
def ToonGeometrySize(object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    toonGeo: "RpToonGeo" = None
    size = 0

    RWFUNCTION(RWSTRING("ToonGeometrySize"))
    RWASSERT(None != object)

    # Get the geometry and the toon geometry.
    geometry = object
    RWASSERT(None != geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)

    toonGeo = *RPTOONGEOMETRYGETCONSTDATA(geometry)

    if None != toonGeo:
        # #if defined(PLATFORM_NATIVE)  (preprocessor? i barely know her)
        if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            size = _rpToonGeoSize(toonGeo)
        else:
            size = _rpToonGeoNativeSize(toonGeo)
        # #else /* defined(PLATFORM_NATIVE) */
        size = _rpToonGeoSize(toonGeo)
        # #endif /* defined(PLATFORM_NATIVE) */

    RWRETURN(size)

RwInt32: "static" = None
def ToonSectorSize(object, __RWUNUSED__, __RWUNUSED__):
    sector: "RpWorldSector" = None
    toonGeo: "RpToonGeo" = None
    size = 0

    RWFUNCTION(RWSTRING("ToonSectorSize"))
    RWASSERT(None != object)

    # Get the sector and the toon geometry.
    sector = object
    RWASSERT(None != sector)
    RWASSERTISTYPE(sector, rpWorldSector)

    toonGeo = *RPTOONSECTORGETCONSTDATA(sector)

    if None != toonGeo:
        # #if defined(PLATFORM_NATIVE)
        if not (rpWORLDNATIVE & RpWorldGetFlags(RpWorldSectorGetWorld(sector))):
            size = _rpToonGeoSize(toonGeo)
        else:
            size = _rpToonGeoNativeSize(toonGeo)
        # #else /* defined(PLATFORM_NATIVE) */
        size = _rpToonGeoSize(toonGeo)
        # #endif /* defined(PLATFORM_NATIVE) */

    RWRETURN(size)

static RwStream *
def ToonGeometryWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonGeometryWrite"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    # Get the geometry and toon geometry.
    geometry = object
    RWASSERT(None != geometry)
    toonGeo = *RPTOONGEOMETRYGETCONSTDATA(geometry)

    if None != toonGeo:
        # #if defined(PLATFORM_NATIVE)
        if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            stream = _rpToonGeoWrite(stream, toonGeo)
        else:
            stream = _rpToonGeoNativeWrite(stream, toonGeo)
        # #else /* defined(PLATFORM_NATIVE) */
        stream = _rpToonGeoWrite(stream, toonGeo)
        # #endif /* defined(PLATFORM_NATIVE) */

    RWRETURN(stream)

static RwStream *
def ToonSectorWrite(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    sector: "RpWorldSector" = None
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonSectorWrite"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    # Get the sector and toon geometry.
    sector = object
    RWASSERT(None != sector)
    toonGeo = *RPTOONSECTORGETCONSTDATA(sector)

    if None != toonGeo:
        # #if defined(PLATFORM_NATIVE)
        if not (rpWORLDNATIVE & RpWorldGetFlags(RpWorldSectorGetWorld(sector))):
            stream = _rpToonGeoWrite(stream, toonGeo)
        else:
            stream = _rpToonGeoNativeWrite(stream, toonGeo)
        # #else /* defined(PLATFORM_NATIVE) */
        stream = _rpToonGeoWrite(stream, toonGeo)
        # #endif /* defined(PLATFORM_NATIVE) */

    RWRETURN(stream)


static RwStream *
def ToonGeometryRead(stream, __RWUNUSED__, object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    toonGeo: "RpToonGeo" = None
    success: "RwStream" = None

    RWFUNCTION(RWSTRING("ToonGeometryRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    # Get the geometry.
    geometry = object
    RWASSERT(None != geometry)

    # #if defined(PLATFORM_NATIVE)
    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        success = _rpToonGeoRead(stream, toonGeo)
    else:
        success = _rpToonGeoNativeRead(stream, toonGeo)
    # #else /* defined(PLATFORM_NATIVE) */
    success = _rpToonGeoRead(stream, toonGeo)
    # #endif /* defined(PLATFORM_NATIVE) */

    if not success:
        RWRETURN(0)

    #
    # Can't RpToonAtomicEnable - the world render callback is still NULL at this point!
    # :-(
    toonGeo.parentGeometry = geometry; toonGeo.parentWorldSector = None; *RPTOONGEOMETRYGETDATA(geometry) = toonGeo; RWRETURN(stream); } static RwStream * ToonSectorRead(RwStream *stream, RwInt32 binaryLength __RWUNUSED__, void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__)

    RWRETURN(object)

static void *
def ToonGeometryDestructor(object, __RWUNUSED__, __RWUNUSED__):
    geometry: "RpGeometry" = None
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonGeometryDestructor"))
    RWASSERT(None != object)

    # Get the toon data from the geometry extension .
    geometry = object
    toonGeo = *RPTOONGEOMETRYGETDATA(geometry)

    if None != toonGeo:
        # Destroy the toon data, and remove the extension.
        *RPTOONGEOMETRYGETDATA(geometry) = 0
        _rpToonGeoDestroy(toonGeo)

    RWASSERT(None == *RPTOONGEOMETRYGETDATA(object))
    RWRETURN(object)

static void *
def ToonGeometryCopy(dstObject, __RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonGeometryCopy"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)

    #
    # Should never be able to get here as there is no
    # RpGeometryCopy/Clone function
    RWASSERT(0 and "implement me")

    RWRETURN(dstObject)

static void *
def ToonSectorConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonSectorConstructor"))
    RWASSERT(None != object)

    *RPTOONSECTORGETDATA(object) = None

    RWRETURN(object)

static void *
def ToonSectorDestructor(object, __RWUNUSED__, __RWUNUSED__):
    sector: "RpWorldSector" = None
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonSectorDestructor"))
    RWASSERT(None != object)

    # Get the toon data from the sector extension .
    sector = object
    toonGeo = *RPTOONSECTORGETDATA(sector)

    if None != toonGeo:
        # Destroy the toon data, and remove the extension.
        *RPTOONSECTORGETDATA(sector) = _rpToonGeoDestroy(toonGeo)

    RWASSERT(None == *RPTOONSECTORGETDATA(object))
    RWRETURN(object)

static void *
def ToonSectorCopy(dstObject, __RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonSectorCopy"))
    RWASSERT(None != srcObject)
    RWASSERT(None != dstObject)

    #
    # Should never be able to get here as there is no
    # RpGeometryCopy/Clone function
    RWASSERT(0 and "implement me")

    RWRETURN(dstObject)

static void *
def ToonOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonOpen"))
    RWASSERT(None != instance)

    # Create the toon pipelines, only once.
    if _rpToonGlobals.module.numInstances == 0:
        success: "RwBool" = None

        # Set up the pipeline.
        success = _rpToonPipelinesCreate()
        RWASSERT(False != success)

    # Another instance.
    _rpToonGlobals.module.numInstances += 1

    RWRETURN(instance)

static void *
def ToonClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("ToonClose"))
    RWASSERT(None != instance)
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    # One less module instance.
    _rpToonGlobals.module.numInstances -= 1

    if 0 == _rpToonGlobals.module.numInstances:
        success: "RwBool" = None

        # Destroy the toon pipelines.
        success = _rpToonPipelinesDestroy()
        RWASSERT(False != success)

    RWRETURN(instance)

#
# \ingroup rptoon
# \ref RpToonPluginAttach is used to attach the toon plugin.The toon
# plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen
# and the world plugin must already be attached.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
#
RwBool
def RpToonPluginAttach():
    success = True

    RWAPIFUNCTION(RWSTRING("RpToonPluginAttach"))

    # Register the plugIn
    _rpToonGlobals.engineOffset =
    RwEngineRegisterPlugin(0, rwID_TOONPLUGIN, ToonOpen, ToonClose)
    RWASSERT(0 < _rpToonGlobals.engineOffset)

    # Extend geometry to hold skin geometry data.
    _rpToonGlobals.geometryOffset =
    RpGeometryRegisterPlugin(len(RpToonGeo *), rwID_TOONPLUGIN, ToonGeometryConstructor, ToonGeometryDestructor, ToonGeometryCopy)
    RWASSERT(0 < _rpToonGlobals.geometryOffset)

    # Attach the stream handling functions
    success = RpGeometryRegisterPluginStream(rwID_TOONPLUGIN, ToonGeometryRead, ToonGeometryWrite, ToonGeometrySize)
    RWASSERT(0 < success)

    # Register worldSector plugIn
    _rpToonGlobals.sectorOffset =
    RpWorldSectorRegisterPlugin(len(RpToonGeo *), rwID_TOONPLUGIN, ToonSectorConstructor, ToonSectorDestructor, ToonSectorCopy)

    # Attach the stream handling functions
    success = RpWorldSectorRegisterPluginStream(rwID_TOONPLUGIN, ToonSectorRead, ToonSectorWrite, ToonSectorSize)
    RWASSERT(0 < _rpToonGlobals.sectorOffset)

    success = _rpToonMaterialPluginAttach()
    RWASSERT(0 < success)

    RWRETURN(success)
