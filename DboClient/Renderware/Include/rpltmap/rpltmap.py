# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/rpltmap.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/rpltmap.c` (2198 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rpltmap.c                                                  -*
# -                                                                         -*
# -  Purpose :   RpLtMap plugin                                             -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from generic import *  # noqa: F403 (it is fine)
from rpltmap import *  # noqa: F403 (it is fine)


#
# \ingroup rpltmap
# \page rpltmapoverview RpLtMap Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpltmap.h
# \li \b Libraries: rwcore, rpworld, rpltmap
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpLtMapPluginAttach
#
# \subsection ltmappluginoverview Overview
# The lightmap plugin provides a means to render geometry using
# detailed, full color, static lighting information from lightmap
# textures.
#
# Before any of the lightmap functionality can be used the plugin
# must be registered with RenderWare with:
# \li \ref RpLtMapPluginAttach
#
# Lightmap generation functionality is provided by the \ref rtltmap
# toolkit. At run-time, each light-mapped \ref RpWorldSector or
# \ref RpAtomic may reference one lightmap (several such objects
# may share a single lightmap for efficiency). These lightmaps are
# loaded (from individual texture files or the current texture
# dictionary) automatically when the objects are read from disk.
# At this point, platform-specific lightmap rendering pipelines
# will also be attached to the objects. Note that these pipelines
# are object pipelines, not material pipelines (i.e it is not
# possible, currently, to vary rendering effects within lightmapped
# objects on a mesh-by-mesh basis).
#
# The supplied lightmap rendering pipelines will take into account
# dynamic vertex lighting correctly on all platforms (this will be
# added to the light in the lightmaps). There are also several
# rendering modes available for inspection of lightmaps (see
# \ref RpLtMapSetRenderStyle).

# #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))  (preprocessor? i barely know her)

#
# \defgroup rpltmapps2 PlayStation 2
# \ingroup rpltmap
#
# Lightmap Plugin for RenderWare Graphics.
#
# PlayStation 2 Specific.

#
# \ingroup rpltmapps2
# \page rpltmapps2overview RpLtMap PlayStation 2 Overview
#
# On PlayStation 2, the lightmap rendering pipeline is implemented using a
# unique two-pass 'darkmaps' approach. This requires that base textures be
# pre-processed (see \ref rtltmapps2overview) and has some limitations:
# \li base textures may not contain transparency information
# (though the material may)
# \li only tri-stripped geometry is supported (this is much faster
# to render on PlayStation 2 than tri-lists and it is trivial to
# convert tri-lists to tri-strips should the need arise)

# #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# #if (defined(RWDEBUG))
_rpLtMapStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

# ===========================================================================
# --- Global Variables ------------------------------------------------------*
# ===========================================================================

_rpLtMapGlobals: "LtMapGlobals" = None

rpLtMapDefaultPrefixString = RWSTRING("ltmp")
rpLtMapImageExtension = RWSTRING(".png")

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================
# #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
FORMAT_MSG = "8bit non mipmaped Palettized texture"
# #elif (defined(D3D8_DRVMODEL_H))
FORMAT_MSG = "32bit non mipmaped"
# #elif (defined(D3D9_DRVMODEL_H))
FORMAT_MSG = "32bit non mipmaped"
# #elif (defined(OPENGL_DRVMODEL_H))
FORMAT_MSG = "32bit auto mipmaped"
# #elif (defined(GCN_DRVMODEL_H) || defined(NULLGCN_DRVMODEL_H))
FORMAT_MSG = "16bit auto mipmaped"
# #elif (defined(XBOX_DRVMODEL_H) || defined(NULLXBOX_DRVMODEL_H))
FORMAT_MSG = "32bit auto mipmaped"
# #elif (defined(SOFTRAS_DRVMODEL_H))
FORMAT_MSG = "32bit non mipmaped"
# #elif (defined(NULL_DRVMODEL_H))
FORMAT_MSG = "32bit auto mipmaped"
# #endif

rpLTMAPDEFAULTLIGHTMAPDENSITY = 0

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
static RwTexture *
def LtMapInitializeWhiteTex():
    opaqueWhite = [255, 255, 255, 255]
    texture: "RwTexture" = None
    raster: "RwRaster" = None
    RwUInt32 stride, x, y
    pixelColor: "RwUInt32" = None
    RwUInt8 *pixels, *pixel

    RWFUNCTION(RWSTRING("LtMapInitializeWhiteTex"))

    # Set up the white texture used on PS2 to allow the "renderstyles"
    raster = RwRasterCreate(32, 32, 32, rwRASTERTYPETEXTURE|rwRASTERFORMAT8888)
    if None == raster:
        RWRETURN(None)

    texture = RwTextureCreate(raster)
    if None == texture:
        RwRasterDestroy(raster)
        RWRETURN(None)

    pixels = RwRasterLock(raster, 0, rwRASTERLOCKWRITE)
    if None != pixels:
        stride = RwRasterGetStride(raster)
        pixelColor = RwRGBAToPixel(opaqueWhite, rwRASTERFORMAT8888)
        for y in range(0, 32):
            pixel = &(pixels[y*stride])
            for x in range(0, 32):
                *pixel = pixelColor
                pixel += 4
        RWRETURN(texture)

    RwTextureDestroy(texture)

    RWRETURN(None)

# #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

RwTexture *
_rpLtMapClearLightMap(RwTexture *lightMap, RwRGBA *color)
    colors = [[255, 255, 255, 255], [ 0, 0, 0, 255]]
    raster: "RwRaster" = None
    image: "RwImage" = None
    RwUInt32 width, height, stride
    pixels: "RwUInt8" = None
    RwUInt32 x, y

    RWFUNCTION(RWSTRING("_rpLtMapClearLightMap"))

    RWASSERT(None != lightMap)
    raster = RwTextureGetRaster(lightMap)
    RWASSERT(None != raster)

    width = RwRasterGetWidth( raster)
    height = RwRasterGetHeight(raster)
    image = RwImageCreate(width, height, 32)
    RWASSERT(None != image)
    RwImageAllocatePixels(image)

    # Clear all texels to an "unused" value
    # TODO[6]: FILL WITH A CHECKERBOARD FOR DEBUG PURPOSES
    # - WE SHOULD CREATE AXIS-DEPENDENT CHECKERBOARDS, ALTERNATING BETWEEN "AXIS-COLOUR" AND BLACK.
    # - THIS WOULD REQUIRE FILLING IN TRIANGLES NOT ENTIRE RASTERS :O/
    # - IT'S OK, THERE'S CODE FOR IT IN RenderEngine (DEBUG-PREDICATED)
    # - REMEMBER THAT THE 'AXIS' VALUES ARE NOW ENCODED IN THE BOTTOM 3 BITS OF THE UVs

    # Users can override the colour (not alpha though)
    if None != color:
        colors[0] = *color
        colors[0].alpha = 255
        colors[1] = *color
        colors[1].alpha = 255

    stride = RwImageGetStride(image)
    pixels = RwImageGetPixels(image)
    RWASSERT(None != pixels)
    for y in range(0, height):
        pixel = (RwRGBA *)&(pixels[y*stride])
        for x in range((y&1), (width + (y&1))):
            *pixel = colors[x&1]
            pixel += 1

    RwRasterSetFromImage(raster, image)
    RwImageDestroy(image)

    RWRETURN(lightMap)

rpLtMapSampleMap *
_rpLtMapSampleMapCreate( RwUInt32 w, RwUInt32 h )
    sampleMap: "rpLtMapSampleMap" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpLtMapSampleMapCreate"))

    RWASSERT(w > 0)
    RWASSERT(h > 0)

    size = len(rpLtMapSampleMap)
    size += RPLTMAPSAMPLEMAPSIZE(w, h)

    sampleMap = RwMalloc(size, rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT)
    if None != sampleMap:
        sampleMap.samplePixels = (RwUInt8 *)
        ((sampleMap) + len(rpLtMapSampleMap))

        sampleMap.refCount = 1

        memset(sampleMap.samplePixels, 0, (size - len(rpLtMapSampleMap)))

    RWRETURN(sampleMap)

RwBool: "extern" = None
_rpLtMapSampleMapDestroy( rpLtMapSampleMap *sampleMap )
    RWFUNCTION(RWSTRING("_rpLtMapSampleMapDestroy"))

    RWASSERT(sampleMap)
    RWASSERT(sampleMap.refCount > 0)

    sampleMap -= 1.refCount
    if sampleMap.refCount == 0:
        RwFree(sampleMap)

    RWRETURN(True)

# ===========================================================================
# --- Plugin Functions ------------------------------------------------------*
# ===========================================================================

static void *
def LtMapMaterialConstructor(object, __RWUNUSED__, __RWUNUSED__):
    opaqueWhite = [255, 255, 255, 255]

    RWFUNCTION(RWSTRING("LtMapMaterialConstructor"))

    # By default materials are lightmapped, don't emit light, do
    # cast shadows, aren't flat-shaded [and aren't translucent]
    RPLTMAPMATERIALGETDATA(object).flags = 0
    # This multiplies the world's lightmap density
    RPLTMAPMATERIALGETDATA(object).lightMapDensity = 1.0
    # Multiplies the default area light sample density
    # (twice the world's lightmap sample density or the
    # value passed to RpLtMapWorldAreaLightsCreate)
    RPLTMAPMATERIALGETDATA(object).areaLightDensity = 1.0
    # Makes light go further, multiplied by the value set by
    # RtLtMapSetAreaLightRadiusModifier.
    RPLTMAPMATERIALGETDATA(object).areaLightRadius = 1.0
    # The colour can, effectively, be scaled by areaLightRadius
    RPLTMAPMATERIALGETDATA(object).areaLightColour = opaqueWhite

    RWRETURN(object)

static void *
def LtMapMaterialCopy(dstObject, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapMaterialCopy"))

    *RPLTMAPMATERIALGETDATA(dstObject) = *RPLTMAPMATERIALGETCONSTDATA(srcObject)

    RWRETURN(dstObject)

#
# LtMapMaterialDestroy() is not needed.


static void *
def LtMapAtomicConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapAtomicConstructor"))

    # By default it may be lightmapped, will not be
    # vertex-lit and will cast shadows
    RPLTMAPATOMICGETDATA(object).flags = 0
    RPLTMAPATOMICGETDATA(object).numSamples = 0
    # This means it'll use the global default when a lightmap gets created for it
    RPLTMAPATOMICGETDATA(object).lightMapSize = 0
    RPLTMAPATOMICGETDATA(object).lightMap = None
    RPLTMAPATOMICGETDATA(object).sampleMap = None
    RPLTMAPATOMICGETDATA(object).clearCol = False

    RWRETURN(object)

static void *
def LtMapAtomicDestructor(object, __RWUNUSED__, __RWUNUSED__):
    ltMapObject: "LtMapObjectData" = None

    RWFUNCTION(RWSTRING("LtMapAtomicDestructor"))

    ltMapObject =
    RPLTMAPATOMICGETDATA(object)

    if None != ltMapObject.lightMap:
        RwTextureDestroy(ltMapObject.lightMap)

    if None != ltMapObject.sampleMap:
        _rpLtMapSampleMapDestroy(ltMapObject.sampleMap)

    ltMapObject.lightMap = None
    ltMapObject.sampleMap = None

    RWRETURN(object)

static void *
def LtMapAtomicCopy(dstObject, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapAtomicCopy"))

    *RPLTMAPATOMICGETDATA(dstObject) = *RPLTMAPATOMICGETCONSTDATA(srcObject)

    RWRETURN(dstObject)

#
# GEOMETRY EXTENSION: Constructor, Destructor and Copy functions

static void *
def LtMapGeometryConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapGeometryConstructor"))

    # By default it has not yet been light mapped
    RPLTMAPGEOMETRYGETDATA(object).PolySetArray = None

    RWRETURN(object)

static void *
def LtMapGeometryDestructor(object, __RWUNUSED__, __RWUNUSED__):
    geometryData = RPLTMAPGEOMETRYGETDATA(object)

    RWFUNCTION(RWSTRING("LtMapGeometryDestructor"))

    if geometryData.PolySetArray != None:
        RwFree (geometryData.PolySetArray)

    RWRETURN(object)

static void *
def LtMapGeometryCopy(dstObject, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapGeometryCopy"))

    *RPLTMAPGEOMETRYGETDATA(dstObject) = *RPLTMAPGEOMETRYGETCONSTDATA(srcObject)

    RWRETURN(dstObject)

static void *
def LtMapWorldSectorConstructor(object, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapWorldSectorConstructor"))

    # By default it may be lightmapped, will not be
    # vertex-lit and will cast shadows
    RPLTMAPWORLDSECTORGETDATA(object).flags = 0
    RPLTMAPWORLDSECTORGETDATA(object).numSamples = 0
    # This means it'll use the global default when a lightmap gets created for it
    RPLTMAPWORLDSECTORGETDATA(object).lightMapSize = 0
    RPLTMAPWORLDSECTORGETDATA(object).lightMap = None
    RPLTMAPWORLDSECTORGETDATA(object).sampleMap = None
    RPLTMAPWORLDSECTORGETDATA(object).clearCol = False

    RWRETURN(object)

static void *
def LtMapWorldSectorDestructor(object, __RWUNUSED__, __RWUNUSED__):
    ltMapObject: "LtMapObjectData" = None

    RWFUNCTION(RWSTRING("LtMapWorldSectorDestructor"))

    ltMapObject =
    RPLTMAPWORLDSECTORGETDATA(object)

    if None != ltMapObject.lightMap:
        RwTextureDestroy(ltMapObject.lightMap)

    if None != ltMapObject.sampleMap:
        _rpLtMapSampleMapDestroy(ltMapObject.sampleMap)

    ltMapObject.lightMap = None
    ltMapObject.sampleMap = None

    RWRETURN(object)

static void *
def LtMapWorldSectorCopy(dstObject, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapWorldSectorCopy"))

    *RPLTMAPWORLDSECTORGETDATA(dstObject) =
    *RPLTMAPWORLDSECTORGETCONSTDATA(srcObject)

    RWRETURN(dstObject)

static void *
def LtMapWorldConstructor(object, __RWUNUSED__, __RWUNUSED__):
    data: "LtMapWorldData" = None

    RWFUNCTION(RWSTRING("LtMapWorldConstructor"))

    data = RPLTMAPWORLDGETDATA(object)

    # This results in a value being automatically calculated,
    # from the world's bounding box, at lightmap-creation-time
    data.lightMapDensity = rpLTMAPDEFAULTLIGHTMAPDENSITY
    data.flag = 0

    RWRETURN(object)

# No need for a world destructor

static void *
def LtMapWorldCopy(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapWorldCopy"))
    # Nahh, not gonna support this
    RWRETURN(None)

# ===========================================================================
# --- Plugin Stream Functions -----------------------------------------------*
# ===========================================================================

static LtMapObjectData *
def LtMapObjectLightMapRead(objectData, name):
    RWFUNCTION(RWSTRING("LtMapObjectLightMapRead"))

    RWASSERT(None != objectData)

    if rwstrcmp(name, ""):
        format = RpLtMapGetRasterFormat()
        oldRaster: "RwRaster" = None
        current: "RwTexDictionary" = None
        texture = None

        current = RwTexDictionaryGetCurrent()

        if None != current:
            texture = RwTexDictionaryFindNamedTexture(current, name)

        if None == texture:
            texture = RwTextureRead(name, None)
            if None == texture:
                RWASSERT(0 < objectData.lightMapSize)
                if 0 >= objectData.lightMapSize:
                    objectData.lightMapSize = _rpLtMapGlobals.lightMapSize

                # Create a blank lightmap (it'll be created with a reference
                # count of one, which is perfect as only this sector owns it)
                texture = RwTextureCreate(RwRasterCreate( objectData.lightMapSize, objectData.lightMapSize, 0, format))
                RWASSERT(None != texture)
                RwTextureSetName(texture, name)
                if RwTexDictionaryGetCurrent():
                    RwTexDictionaryAddTexture(RwTexDictionaryGetCurrent(), texture)
                # Clear it to the checkerboard uninitialized' form
                _rpLtMapClearLightMap(texture, None)

        # The sector "owns" the lightmap (along with any other objects
        # sharing it), so add an extra reference count (the initial
        # one can be for the texDictionary containing the lightmap)
        RwTextureAddRef(texture)

        # We convert the textures raster to the appropriate format.
        # If it came from a texture dictionary then it should be in
        # the right format already. If it came from an RwImage then
        # the format will be wrong, so we convert.
        oldRaster = RwTextureGetRaster(texture)

        # #ifdef RWDEBUG
        if (RwRasterGetFormat(oldRaster)|rwRASTERTYPETEXTURE) != format:
            RwDebugSendMessage(rwDEBUGMESSAGE, "LtMapObjectLightMapRead", "Warning: lightmap format is not " FORMAT_MSG ". Using non default texture format might cause visual" " glitches and/or performance problems")

            #
            # convertion removed
            #
            # RwUInt32  height = RwRasterGetHeight(oldRaster);
            # RwUInt32  width = RwRasterGetWidth(oldRaster);
            # RwRaster *newRaster;
            # RwImage *image;
            #
            # newRaster = RwRasterCreate(width, height, 0, format);
            # RWASSERT(NULL != newRaster);
            #
            # image = RwImageCreate(width, height, 32);
            # RWASSERT(NULL != image);
            # image = RwImageAllocatePixels(image);
            # RWASSERT(NULL != image);
            #
            # RwImageSetFromRaster(image, oldRaster);
            # RwRasterSetFromImage(newRaster, image);
            #
            # RwImageDestroy(image);
            #
            # RwTextureSetRaster(texture, newRaster);
            # RwRasterDestroy(oldRaster);
        # #endif
        objectData.lightMap = texture
    else:
        RWASSERT(0 == objectData.lightMapSize)
        objectData.lightMap = None

    RWRETURN(objectData)


static RwStream *
def LtMapMaterialRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapMaterialStreamData" = None
    materialData: "LtMapMaterialData" = None
    material: "RpMaterial" = None
    RwUInt32 subChunkSize, version

    RWFUNCTION(RWSTRING("LtMapMaterialRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    material = object
    RWASSERT(None != material)

    materialData = RPLTMAPMATERIALGETDATA(material)

    # First read our internal header to get version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamFindChunk(stream, rwID_LTMAPPLUGIN, subChunkSize, version):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapMaterialRead", "Could not read stream data header")
        RWRETURN(None)

    # Once there are multiple plugin data file versions, test 'version' here
    if True:  # scoped block (python does not have those, so here is an if)
        RWASSERT(binaryLength == (rwCHUNKHEADERSIZE + len(RwUInt32) + /* flags */ len(RwReal) + /* lightMapDensity */ len(RwRGBA) + /* areaLightColour */ len(RwReal) + /* areaLightDensity */ len(RwReal) /* areaLightRadius */ ))
        RWASSERT(subChunkSize == (binaryLength - rwCHUNKHEADERSIZE))

        # Read the material plugin data
        if RwStreamRead(stream, streamData, len(streamData)) != len(streamData):
            RwDebugSendMessage(rwDEBUGERROR, "LtMapMaterialRead", "Could not read stream data")
            RWRETURN(None)

        # Convert it
        RwMemNative32(streamData.flags, len(RwUInt32))
        RwMemNative32(streamData.lightMapDensity, len(RwReal))
        RwMemFloat32ToReal(streamData.lightMapDensity, len(RwReal))
        # NOTE: the colour isn't endianness converted (it's byte data)
        RwMemNative32(streamData.areaLightDensity, len(RwReal))
        RwMemFloat32ToReal(streamData.areaLightDensity, len(RwReal))
        RwMemNative32(streamData.areaLightRadius, len(RwReal))
        RwMemFloat32ToReal(streamData.areaLightRadius, len(RwReal))
        # So we catch when this needs updating:
        RWASSERT(20 == len(LtMapMaterialStreamData))

        materialData.flags = streamData.flags
        materialData.lightMapDensity = streamData.lightMapDensity
        materialData.areaLightColour = streamData.areaLightColour
        materialData.areaLightDensity = streamData.areaLightDensity
        materialData.areaLightRadius = streamData.areaLightRadius
    # else
    # {
    # RwDebugSendMessage(rwDEBUGERROR, "LtMapMaterialRead", "Invalid stream data version");
    # RWRETURN((RwStream *)NULL);
    # }

    RWRETURN(stream)

static RwStream *
def LtMapMaterialWrite(stream, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapMaterialStreamData" = None
    materialData: "LtMapMaterialData" = None
    material: "RpMaterial" = None

    RWFUNCTION(RWSTRING("LtMapMaterialWrite"))

    material = object
    RWASSERT(None != material)
    materialData = RPLTMAPMATERIALGETCONSTDATA(material)

    # First write our internal header to store version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamWriteChunkHeader(stream, rwID_LTMAPPLUGIN, LTMAPMATERIALSTREAMDATASIZE - rwCHUNKHEADERSIZE):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapMaterialWrite", "Could not write stream data header")
        RWRETURN(None)

    # Fill and write out the stream structure
    streamData.flags = materialData.flags
    streamData.lightMapDensity = materialData.lightMapDensity
    streamData.areaLightColour = materialData.areaLightColour
    streamData.areaLightDensity = materialData.areaLightDensity
    streamData.areaLightRadius = materialData.areaLightRadius

    RwMemLittleEndian32(streamData.flags, len(RwUInt32))
    RwMemRealToFloat32(streamData.lightMapDensity, len(RwReal))
    RwMemLittleEndian32(streamData.lightMapDensity, len(RwReal))
    # NOTE: the colour isn't endianness converted (it's byte data)
    RwMemRealToFloat32(streamData.areaLightDensity, len(RwReal))
    RwMemLittleEndian32(streamData.areaLightDensity, len(RwReal))
    RwMemRealToFloat32(streamData.areaLightRadius, len(RwReal))
    RwMemLittleEndian32(streamData.areaLightRadius, len(RwReal))
    # So we catch when this needs updating
    RWASSERT(20 == len(LtMapMaterialStreamData))

    if not RwStreamWrite(stream, streamData, len(streamData)):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapMaterialWrite", "Could not write stream plugin data")
        RWRETURN(None)

    RWRETURN(stream)

RwInt32: "static" = None
def LtMapMaterialGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapMaterialGetSize"))

    if RPLTMAPMATERIALGETCONSTDATA(object).flags:
        RWRETURN(LTMAPMATERIALSTREAMDATASIZE)

    # Don't bother streaming data if the object is in the default state
    RWRETURN(0)


static RwStream *
def LtMapAtomicRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapObjectStreamData" = None
    atomicData: "LtMapObjectData" = None
    atomic: "RpAtomic" = None
    RwUInt32 subChunkSize, version

    RWFUNCTION(RWSTRING("LtMapAtomicRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    atomic = object
    RWASSERT(None != atomic)

    atomicData = RPLTMAPATOMICGETDATA(atomic)

    # First read our internal header to get version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamFindChunk(stream, rwID_LTMAPPLUGIN, subChunkSize, version):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapAtomicRead", "Could not read stream data header")
        RWRETURN(None)

    # Once there are multiple plugin data file versions, test 'version' here
    if True:  # scoped block (python does not have those, so here is an if)
        RWASSERT(binaryLength == (rwCHUNKHEADERSIZE + len(RwUInt32) + /* flags */ len(RwUInt32) + /* numSamples */ len(RwUInt32) + /* lightMapSize */ (len(RwChar)*rwTEXTUREBASENAMELENGTH) /*lightMapName */))
        RWASSERT(subChunkSize == (binaryLength - rwCHUNKHEADERSIZE))

        # Read the atomic plugin data
        if RwStreamRead(stream, streamData, len(streamData)) != len(streamData):
            RwDebugSendMessage(rwDEBUGERROR, "LtMapAtomicRead", "Could not read stream data")
            RWRETURN(None)

        # Convert the stream structure
        RwMemNative32(streamData.flags, len(RwUInt32))
        RwMemNative32(streamData.numSamples, len(RwUInt32))
        # NOTE: the lightmap name string isn't endianness converted (it's byte data)
        RwMemNative32(streamData.lightMapSize, len(RwUInt32))
        # So we catch when this needs updating:
        RWASSERT(12 + rwTEXTUREBASENAMELENGTH*len(RwChar) == len(LtMapObjectStreamData))

        # Store the streamed values in plugin data
        atomicData.flags = streamData.flags
        atomicData.numSamples = streamData.numSamples
        atomicData.lightMapSize = streamData.lightMapSize
        # If the atomic has a lightmap, load it in
        LtMapObjectLightMapRead(atomicData, streamData.lightMapName)
        if None != atomicData.lightMap:
            # Set the appropriate rendering pipeline
            RpAtomicSetPipeline(atomic, RpLtMapGetPlatformAtomicPipeline())
    # else
    # {
    # RwDebugSendMessage(rwDEBUGERROR, "LtMapAtomicRead", "Invalid stream data version");
    # RWRETURN((RwStream *)NULL);
    # }

    # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
    # TODO[6][ACL]: ADD A CHECK IN HERE TO VERIFY THE BASE TEXTURE, ASSERT IF INVALID
    # CHECK IT HAS AN ALPHA CHANNEL AND CHECK RANDOM PIXELS FOR CORRECT
    # LUMINANCE THEREIN (GIVEN THEY'RE RASTERS DONT FORGET TO USE RwRGBAFromPixel() )
    # #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

    RWRETURN(stream)

static RwStream *
def LtMapAtomicWrite(stream, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapObjectStreamData" = None
    atomicData: "LtMapObjectData" = None
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("LtMapAtomicWrite"))

    atomic = object
    RWASSERT(None != atomic)

    atomicData = RPLTMAPATOMICGETCONSTDATA(atomic)

    # First write our internal header to store version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamWriteChunkHeader(stream, rwID_LTMAPPLUGIN, LTMAPOBJECTSTREAMDATASIZE - rwCHUNKHEADERSIZE):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapAtomicWrite", "Could not write stream data header")
        RWRETURN(None)

    # Fill the stream structure
    streamData.flags = atomicData.flags
    # NOTE: numSamples could be non-zero even if the atomic has
    # no lightmap, given that we can do vertex lighting.
    streamData.numSamples = atomicData.numSamples
    if None != atomicData.lightMap:
        lightMap = atomicData.lightMap

        rwsprintf(streamData.lightMapName, RwTextureGetName(lightMap))
        streamData.lightMapSize = atomicData.lightMapSize
        RWASSERT((atomicData.lightMapSize == RwRasterGetWidth( RwTextureGetRaster(lightMap))) and (atomicData.lightMapSize == RwRasterGetHeight(RwTextureGetRaster(lightMap))) )
    else:
        rwsprintf(streamData.lightMapName, "")
        streamData.lightMapSize = 0

    # Convert and write out the stream structure
    RwMemLittleEndian32(streamData.flags, len(RwUInt32))
    RwMemLittleEndian32(streamData.numSamples, len(RwUInt32))
    # NOTE: the lightmap name string isn't endianness converted (it's byte data)
    RwMemLittleEndian32(streamData.lightMapSize, len(RwUInt32))
    # So we catch when this needs updating:
    RWASSERT(12 + rwTEXTUREBASENAMELENGTH*len(RwChar) == len(LtMapObjectStreamData))
    if not RwStreamWrite(stream, streamData, len(streamData)):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapAtomicWrite", "Could not write stream plugin data")
        RWRETURN(None)

    RWRETURN(stream)

RwInt32: "static" = None
def LtMapAtomicGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapAtomicGetSize"))

    if RPLTMAPATOMICGETCONSTDATA(object).flags:
        RWRETURN(LTMAPOBJECTSTREAMDATASIZE)

    # Don't bother streaming data if the object is in the default state
    RWRETURN(0)


static RwStream *
def LtMapWorldSectorRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapObjectStreamData" = None
    sectorData: "LtMapObjectData" = None
    sector: "RpWorldSector" = None
    RwUInt32 subChunkSize, version

    RWFUNCTION(RWSTRING("LtMapWorldSectorRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    sector = object
    RWASSERT(None != sector)

    sectorData = RPLTMAPWORLDSECTORGETDATA(sector)

    # First read our internal header to get version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamFindChunk(stream, rwID_LTMAPPLUGIN, subChunkSize, version):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldSectorRead", "Could not read stream data header")
        RWRETURN(None)

    # Once there are multiple plugin data file versions, test 'version' here
    if True:  # scoped block (python does not have those, so here is an if)
        RWASSERT(binaryLength == (rwCHUNKHEADERSIZE + len(RwUInt32) + /* flags */ len(RwUInt32) + /* numSamples */ len(RwUInt32) + /* lightMapSize */ (len(RwChar)*rwTEXTUREBASENAMELENGTH) /*lightMapName */))
        RWASSERT(subChunkSize == (binaryLength - rwCHUNKHEADERSIZE))

        # Read the sector plugin data
        if RwStreamRead(stream, streamData, len(streamData)) != len(streamData):
            RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldSectorRead", "Could not read stream data")
            RWRETURN(None)

        # Convert the stream structure
        RwMemNative32(streamData.flags, len(RwUInt32))
        RwMemNative32(streamData.numSamples, len(RwUInt32))
        # NOTE: the lightmap name string isn't endianness converted (it's byte data)
        RwMemNative32(streamData.lightMapSize, len(RwUInt32))
        # So we catch when this needs updating:
        RWASSERT(12 + rwTEXTUREBASENAMELENGTH*len(RwChar) == len(LtMapObjectStreamData))

        # Store the streamed values in plugin data
        sectorData.flags = streamData.flags
        sectorData.numSamples = streamData.numSamples
        sectorData.lightMapSize = streamData.lightMapSize
        # If the sector has a lightmap, load it in
        LtMapObjectLightMapRead(sectorData, streamData.lightMapName)
        if None != sectorData.lightMap:
            # Set the appropriate rendering pipeline
            RpWorldSectorSetPipeline(sector, RpLtMapGetPlatformWorldSectorPipeline())
    # else
    # {
    # RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldSectorRead", "Invalid stream data version");
    # RWRETURN((RwStream *)NULL);
    # }

    # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
    # TODO[6][ACL]: ADD A CHECK IN HERE TO VERIFY THE BASE TEXTURE, ASSERT IF INVALID
    # CHECK IT HAS AN ALPHA CHANNEL AND CHECK RANDOM PIXELS FOR CORRECT
    # LUMINANCE THEREIN (GIVEN THEY'RE RASTERS DONT FORGET TO USE RwRGBAFromPixel() )
    # #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

    RWRETURN(stream)

static RwStream *
def LtMapWorldSectorWrite(stream, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapObjectStreamData" = None
    sectorData: "LtMapObjectData" = None
    sector: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("LtMapWorldSectorWrite"))

    sector = object

    sectorData = RPLTMAPWORLDSECTORGETCONSTDATA(sector)

    # First write our internal header to store version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamWriteChunkHeader(stream, rwID_LTMAPPLUGIN, LTMAPOBJECTSTREAMDATASIZE - rwCHUNKHEADERSIZE):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldSectorWrite", "Could not write stream data header")
        RWRETURN(None)

    # Fill the stream structure
    streamData.flags = sectorData.flags
    # NOTE: numSamples could be non-zero even if the sector has
    # no lightmap, given that we can do vertex lighting.
    streamData.numSamples = sectorData.numSamples
    if None != sectorData.lightMap:
        lightMap = sectorData.lightMap

        rwsprintf(streamData.lightMapName, RwTextureGetName(lightMap))
        streamData.lightMapSize = sectorData.lightMapSize
        RWASSERT((sectorData.lightMapSize == RwRasterGetWidth( RwTextureGetRaster(lightMap))) and (sectorData.lightMapSize == RwRasterGetHeight(RwTextureGetRaster(lightMap))) )
    else:
        rwsprintf(streamData.lightMapName, "")
        streamData.lightMapSize = 0

    # Convert and write out the stream structure
    RwMemLittleEndian32(streamData.flags, len(RwUInt32))
    RwMemLittleEndian32(streamData.numSamples, len(RwUInt32))
    # NOTE: the lightmap name string isn't endianness converted (it's byte data)
    RwMemLittleEndian32(streamData.lightMapSize, len(RwUInt32))
    # So we catch when this needs updating:
    RWASSERT(12 + rwTEXTUREBASENAMELENGTH*len(RwChar) == len(LtMapObjectStreamData))
    if not RwStreamWrite(stream, streamData, len(streamData)):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldSectorWrite", "Could not write stream plugin data")
        RWRETURN(None)

    RWRETURN(stream)

RwInt32: "static" = None
def LtMapWorldSectorGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapWorldSectorGetSize"))

    if RPLTMAPWORLDSECTORGETCONSTDATA(object).flags:
        RWRETURN(LTMAPOBJECTSTREAMDATASIZE)

    # Don't bother streaming data if the object is in the default state
    RWRETURN(0)


static RwStream *
def LtMapWorldRead(stream, __RWUNUSEDRELEASE__, object, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapWorldStreamData" = None
    worldData: "LtMapWorldData" = None
    world: "RpWorld" = None
    RwUInt32 subChunkSize, version

    RWFUNCTION(RWSTRING("LtMapWorldRead"))
    RWASSERT(None != stream)
    RWASSERT(None != object)

    world = object
    RWASSERT(None != world)

    worldData = RPLTMAPWORLDGETDATA(world)

    # First read our internal header to get version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamFindChunk(stream, rwID_LTMAPPLUGIN, subChunkSize, version):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldRead", "Could not read stream data header")
        RWRETURN(None)

    # Once there are multiple plugin data file versions, test 'version' here
    if True:  # scoped block (python does not have those, so here is an if)
        RWASSERT(binaryLength == (rwCHUNKHEADERSIZE + len(streamData)))
        RWASSERT(subChunkSize == (binaryLength - rwCHUNKHEADERSIZE))

        # Read the world plugin data
        if RwStreamRead(stream, streamData, len(streamData)) != len(streamData):
            RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldRead", "Could not read stream data")
            RWRETURN(None)

        # Convert it
        RwMemNative32(streamData.lightMapDensity, len(RwReal))
        RwMemFloat32ToReal(streamData.lightMapDensity, len(RwReal))

        # Fill in the plugin data
        worldData.lightMapDensity = streamData.lightMapDensity

    # else
    # {
    # RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldRead", "Invalid stream data version");
    # RWRETURN((RwStream *)NULL);
    # }

    # Flag the world as lightmapped
    worldData.flag |= rpLTMAPWORLDFLAGLIGHTMAP

    RWRETURN(stream)

static RwStream *
def LtMapWorldWrite(stream, __RWUNUSEDRELEASE__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    streamData: "LtMapWorldStreamData" = None
    worldData: "LtMapWorldData" = None
    world: "RpWorld" = None

    RWFUNCTION(RWSTRING("LtMapWorldWrite"))

    RWASSERT(LTMAPWORLDSTREAMDATASIZE == binaryLength)
    RWASSERT(None != stream)
    RWASSERT(None != object)

    world = object
    RWASSERT(None != world)

    worldData = RPLTMAPWORLDGETCONSTDATA(world)

    # First write our internal header to store version number (a current
    # oversight in the stream API is that we don't get the version
    # number passed into this readCB for its own chunk header!)
    if not RwStreamWriteChunkHeader(stream, rwID_LTMAPPLUGIN, LTMAPWORLDSTREAMDATASIZE - rwCHUNKHEADERSIZE):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldWrite", "Could not write stream data header")
        RWRETURN(None)

    # Now write out the world plugin data
    streamData.lightMapDensity = worldData.lightMapDensity

    RwMemRealToFloat32(streamData.lightMapDensity, len(RwReal))
    RwMemLittleEndian32(streamData.lightMapDensity, len(RwReal))

    if not RwStreamWrite(stream, streamData, len(streamData)):
        RwDebugSendMessage(rwDEBUGERROR, "LtMapWorldWrite", "Could not write stream plugin data")
        RWRETURN(None)

    RWRETURN(stream)

RwInt32: "static" = None
def LtMapWorldGetSize(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    worldData: "LtMapWorldData" = None

    RWFUNCTION(RWSTRING("LtMapWorldGetSize"))

    worldData = RPLTMAPWORLDGETCONSTDATA(object)

    if worldData.flag & rpLTMAPWORLDFLAGLIGHTMAP:
        RWRETURN(LTMAPWORLDSTREAMDATASIZE)

    # Don't bother streaming data if the object is in the default state
    RWRETURN(0)

# ===========================================================================
# --- Plugin Internal Functions ---------------------------------------------*
# ===========================================================================

#
# AtomicLightMapListCB
static RpAtomic *
def AtomicLightMapListCB(atomic, data):
    lightMapList = data
    lightMap: "RwTexture" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("AtomicLightMapListCB"))

    lightMap = RpLtMapAtomicGetLightMap(atomic)
    if None != lightMap:
        for i in range(0, rwSListGetNumEntries(lightMapList)):
            if lightMap == *rwSListGetEntry(lightMapList, i):
                lightMap = None
                break
        if lightMap != None:
            *rwSListGetNewEntry(lightMapList,
            rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT) = lightMap

    RWRETURN(atomic)

#
# SectorLightMapListCB
static RpWorldSector *
def SectorLightMapListCB(sector, data):
    lightMapList = data
    lightMap: "RwTexture" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("SectorLightMapListCB"))

    lightMap = RpLtMapWorldSectorGetLightMap(sector)
    if None != lightMap:
        for i in range(0, rwSListGetNumEntries(lightMapList)):
            if lightMap == *rwSListGetEntry(lightMapList, i):
                lightMap = None
                break
        if lightMap != None:
            *rwSListGetNewEntry(lightMapList,
            rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT) = lightMap

    RpWorldSectorForAllAtomics(sector, AtomicLightMapListCB, data)

    RWRETURN(sector)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

static void *
def LtMapClose(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapClose"))
    RWASSERT(None != instance)
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    # One less module instance
    _rpLtMapGlobals.module.numInstances -= 1

    if 0 == _rpLtMapGlobals.module.numInstances:
        # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
        # Destroy the PS2-specific white texture
        RwTextureDestroy(_rpLtMapGlobals.whiteTex)
        _rpLtMapGlobals.whiteTex = None
        # #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

        # Destroy the lightmap pipelines
        _rpLtMapPlatformPipelinesDestroy()
        _rpLtMapGenericPipelinesDestroy()

    RWRETURN(instance)

static void *
def LtMapOpen(instance, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("LtMapOpen"))
    RWASSERT(None != instance)

    # Create the lightmap pipelines, only once
    if _rpLtMapGlobals.module.numInstances == 0:
        success: "RwBool" = None

        # Set up the lightmap pipelines
        success = _rpLtMapGenericPipelinesCreate()
        if False == success:
            RwDebugSendMessage(rwDEBUGERROR, "LtMapOpen", "Could not initialize generic pipelines")
            RWRETURN(None)

        success = _rpLtMapPlatformPipelinesCreate()
        RWASSERT(False != success)
        if False == success:
            RwDebugSendMessage(rwDEBUGERROR, "LtMapOpen", "Could not initialize platform-specific pipelines")
            _rpLtMapGenericPipelinesDestroy()
            RWRETURN(None)

    # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
    # Set up the white texture used on PS2 to allow the "renderstyles"
    _rpLtMapGlobals.whiteTex = LtMapInitializeWhiteTex()
    if None == _rpLtMapGlobals.whiteTex:
        RwDebugSendMessage(rwDEBUGERROR, "LtMapOpen", "Could not initialize PS2-specific white texture")
        _rpLtMapGenericPipelinesDestroy()
        RWRETURN(None)
    # #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

    # Set up default state
    _rpLtMapGlobals.lightMapSize = rpLTMAPDEFAULTLIGHTMAPSIZE
    _rpLtMapGlobals.renderStyle = rpLTMAPSTYLERENDERBASE |
    rpLTMAPSTYLERENDERLIGHTMAP
    rwsprintf(_rpLtMapGlobals.prefix, rpLtMapDefaultPrefixString)
    RWASSERT(rwstrlen(RWSTRING("")) <= rpLTMAPMAXPREFIXSTRINGLENGTH)
    _rpLtMapGlobals.lightMapCount = 0
    _rpLtMapGlobals.areaLightSampleLimit = rpLTMAPDEFAULTMAXAREALIGHTSAMPLESPERMESH
    _rpLtMapGlobals.areaLightDensity = 1.0
    _rpLtMapGlobals.areaLightRadius = 1.0
    _rpLtMapGlobals.recipAreaLightROICutoff = rpLTMAPDEFAULTAREALIGHTROICUTOFF
    _rpLtMapGlobals.sliverAreaThreshold = rpLTMAPDEFAULTSLIVERAREATHRESHOLD
    _rpLtMapGlobals.vertexWeldThreshold = rpLTMAPDEFAULTVERTEXWELDTHRESHOLD

    # Another instance
    _rpLtMapGlobals.module.numInstances += 1

    RWRETURN(instance)

# ===========================================================================
# --- Stealth API Functions -------------------------------------------------*
# ===========================================================================

#
# LtMapWorldLightMapListCreate
static RwSList *
def LtMapWorldLightMapListCreate(world):
    lightMapList: "RwSList" = None

    RWFUNCTION(RWSTRING("LtMapWorldLightMapListCreate"))
    RWASSERT(None != world)

    lightMapList = rwSListCreate(len(RwTexture *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(None != lightMapList)

    RpWorldForAllWorldSectors(world, SectorLightMapListCB, lightMapList)

    RWRETURN(lightMapList)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

#
# \ingroup rpltmap
# \ref RpLtMapGetRasterFormat returns the raster format used for creating
# new lightmap.
#
# The raster format used for creating lightmap textures varies between
# different platforms for performance reasons. A default format is preset
# during initialization that is most suitable to the host plaform.
#
# The lightmap plugin must be attached before using this function.
#
# \return The raster format.
#
# \see RtLtMapLightMapsCreate
# \see RpLtMapSetRasterFormat
# \see RwRasterGetFormat
# \see RwRasterSetFormat

RwUInt32
def RpLtMapGetRasterFormat():
    RWAPIFUNCTION(RWSTRING("RpLtMapGetRasterFormat"))

    RWRETURN(_rpLtMapGlobals.rasFormat)

#
# \ingroup rpltmap
# \ref RpLtMapSetRasterFormat set the raster format to be used for creating
# new lightmap.
#
# The raster format used for creating lightmap textures varies between
# different platforms for performance reasons. A default format is preset
# during initialization that is most suitable to the host plaform.
#
# If the lightmap textures is intended for a different target platform, then
# the texture format should be in the target's recommended format.
#
# The recommended formats are
#
# \li PlayStation 2, rwRASTERTYPETEXTURE |
# rwRASTERFORMAT8888 |
# rwRASTERFORMATPAL8.
#
# \li Direct X, rwRASTERTYPETEXTURE |
# rwRASTERFORMAT888 |
# rwRASTERFORMATMIPMAP |
# rwRASTERFORMATAUTOMIPMAP.
#
# \li OpenGL, rwRASTERTYPETEXTURE |
# rwRASTERFORMAT888 |
# rwRASTERFORMATMIPMAP |
# rwRASTERFORMATAUTOMIPMAP.
#
# \li GameCube, rwRASTERTYPETEXTURE |
# rwRASTERFORMAT565 |
# rwRASTERFORMATMIPMAP |
# rwRASTERFORMATAUTOMIPMAP.
#
# \li XBoX,  rwRASTERTYPETEXTURE |
# rwRASTERFORMAT888 |
# rwRASTERFORMATMIPMAP |
# rwRASTERFORMATAUTOMIPMAP.
#
#
# The lightmap plugin must be attached before using this function.
#
# \return TRUE.
#
# \see RtLtMapLightMapsCreate
# \see RpLtMapGetRasterFormat
# \see RwRasterGetFormat
# \see RwRasterSetFormat
RwBool
def RpLtMapSetRasterFormat(format):
    RWAPIFUNCTION(RWSTRING("RpLtMapSetRasterFormat"))

    # Check the new format is a texture.
    RWASSERT(format & rwRASTERTYPETEXTURE)

    _rpLtMapGlobals.rasFormat = format

    RWRETURN(True)

#
# \ingroup rpltmap
# \ref RpLtMapAtomicGetLightMap returns the lightmap
# in use by a given \ref RpAtomic, if any.
#
# The lightmaps used by \ref RpAtomic's are exposed so that they may be
# analysed, processed or replaced by the user. If an \ref RpAtomic has
# no lightmap (calls to \ref RtLtMapLightMapsCreate have not yet created
# one, or the \ref RpAtomic is not flagged with \ref rtLTMAPOBJECTLIGHTMAP)
# then NULL will be returned.
#
# The lightmap plugin must be attached before using this function.
#
# \param atomic  A pointer to an \ref RpAtomic for which the lightmap should be returned
#
# \return A pointer to the \ref RpAtomic's lightmap on success, NULL if the \ref RpAtomic
# has no lightmap or on error.
#
# \see RpLtMapAtomicSetLightMap
# \see RpLtMapWorldSectorGetLightMap
# \see RpLtMapWorldSectorSetLightMap
RwTexture *
def RpLtMapAtomicGetLightMap(atomic):
    result: "RwTexture" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapAtomicGetLightMap"))
    RWASSERT(None != atomic)

    result = RPLTMAPATOMICGETDATA(atomic).lightMap

    RWRETURN(result)

#
# \ingroup rpltmap
# \ref RpLtMapAtomicSetLightMap is used to set
# the lightmap used by an \ref RpAtomic.
#
# Note that lightmaps must be square and of power-of-two side length.
# A NULL lightmap cannot be passed (instead, clear the
# \ref rtLTMAPOBJECTLIGHTMAP flag for this \ref RpAtomic, prior to
# creating lightmaps). If the \ref RpAtomic contains an existing
# lightmap, it will be destroyed.
#
# Simply resampling a lightmap to a different resolution will
# most likely result in visual artifacts.
#
# The lightmap plugin must be attached before using this function.
#
# \param  atomic    A pointer to an \ref RpAtomic
# \param  lightMap  A pointer to an \ref RwTexture
#
# \return A pointer to the \ref RpAtomic on success, NULL otherwise
#
# \see RpLtMapAtomicGetLightMap
# \see RpLtMapWorldSectorGetLightMap
# \see RpLtMapWorldSectorSetLightMap
RpAtomic *
def RpLtMapAtomicSetLightMap(atomic, lightMap):
    oldLightMap: "RwTexture" = None
    raster: "RwRaster" = None
    width: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapAtomicSetLightMap"))
    RWASSERT(None != atomic)
    RWASSERT(None != lightMap)

    raster = RwTextureGetRaster(lightMap)
    width = RwRasterGetWidth(raster)
    if width != RwRasterGetHeight(raster):
        RwDebugSendMessage(rwDEBUGERROR, "RpLtMapAtomicSetLightMap", "Lightmaps must be square")
        RWRETURN(None)
    if width & (width - 1):
        RwDebugSendMessage(rwDEBUGERROR, "RpLtMapAtomicSetLightMap", "Lightmaps must have power-of-two side length")
        RWRETURN(None)
    # Update to the new size
    RPLTMAPATOMICGETDATA(atomic).lightMapSize = width

    oldLightMap = RPLTMAPATOMICGETDATA(atomic).lightMap
    RPLTMAPATOMICGETDATA(atomic).lightMap = lightMap
    if None != oldLightMap:
        # Decrement the refCount of the old lightmap
        RwTextureDestroy(oldLightMap)

    RWRETURN(atomic)


#
# \ingroup rpltmap
# \ref RpLtMapWorldSectorGetLightMap returns the lightmap
# in use by a given \ref RpWorldSector, if any.
#
# The lightmaps used by \ref RpWorldSector's are exposed so that they may
# be analysed, processed or replaced by the user. If an \ref RpWorldSector
# has no lightmap (calls to \ref RtLtMapLightMapsCreate have not yet
# created one, or the \ref RpWorldSector is not flagged with
# \ref rtLTMAPOBJECTLIGHTMAP) then NULL will be returned.
#
# The lightmap plugin must be attached before using this function.
#
# \param sector  A pointer to an \ref RpWorldSector for which the lightmap should be returned
#
# \return A pointer to the \ref RpWorldSector's lightmap on success,
# NULL if the \ref RpWorldSector has no lightmap or on error.
#
# \see RpLtMapWorldSectorSetLightMap
# \see RpLtMapAtomicGetLightMap
# \see RpLtMapAtomicSetLightMap
RwTexture *
def RpLtMapWorldSectorGetLightMap(sector):
    result: "RwTexture" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapWorldSectorGetLightMap"))
    RWASSERT(None != sector)

    result = RPLTMAPWORLDSECTORGETDATA(sector).lightMap

    RWRETURN(result)

#
# \ingroup rpltmap
# \ref RpLtMapWorldSectorSetLightMap is used to set
# the lightmap used by an \ref RpWorldSector.
#
# Note that lightmaps must be square and of power-of-two side length.
# A NULL lightmap cannot be passed (instead, clear the
# \ref rtLTMAPOBJECTLIGHTMAP flag for this \ref RpWorldSector, prior
# to creating lightmaps). If the \ref RpWorldSector contains an existing
# lightmap, it will be destroyed.
#
# Simply resampling a lightmap to a different resolution will
# most likely result in visual artifacts.
#
# The lightmap plugin must be attached before using this function.
#
# \param  sector    A pointer to an \ref RpWorldSector
# \param  lightMap  A pointer to an \ref RwTexture
#
# \return A pointer to the \ref RpWorldSector on success, NULL otherwise
#
# \see RpLtMapWorldSectorGetLightMap
# \see RpLtMapAtomicGetLightMap
# \see RpLtMapAtomicSetLightMap
RpWorldSector *
def RpLtMapWorldSectorSetLightMap(sector, lightMap):
    oldLightMap: "RwTexture" = None
    raster: "RwRaster" = None
    width: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapWorldSectorSetLightMap"))
    RWASSERT(None != sector)
    RWASSERT(None != lightMap)

    raster = RwTextureGetRaster(lightMap)
    width = RwRasterGetWidth(raster)
    if width != RwRasterGetHeight(raster):
        RwDebugSendMessage(rwDEBUGERROR, "RpLtMapWorldSectorSetLightMap", "Lightmaps must be square")
        RWRETURN(None)
    if width & (width - 1):
        RwDebugSendMessage(rwDEBUGERROR, "RpLtMapWorldSectorSetLightMap", "Lightmaps must have power-of-two side length")
        RWRETURN(None)
    # Update to the new size
    RPLTMAPWORLDSECTORGETDATA(sector).lightMapSize = width

    oldLightMap = RPLTMAPWORLDSECTORGETDATA(sector).lightMap
    RPLTMAPWORLDSECTORGETDATA(sector).lightMap = lightMap
    if None != oldLightMap:
        # Decrement the refCount of the old lightmap
        RwTextureDestroy(oldLightMap)

    RWRETURN(sector)


#
# \ingroup rpltmap
# \ref RpLtMapSetRenderStyle sets the rendering style to be
# used by the the rendering pipelines of the lightmap plugin.
#
# Rendering style is specified using flags of type \ref RpLtMapStyle:
# \li rpLTMAPSTYLERENDERBASE      The base texture should be rendered
# \li rpLTMAPSTYLERENDERLIGHTMAP  The lightmap should be rendered
# \li rpLTMAPSTYLEPOINTSAMPLE     The lightmap should be point-sampled
#
# rpLTMAPSTYLEPOINTSAMPLE is useful for "debugging" lightmaps as it
# makes lightmap texels more clearly visible. The world parameter
# is used to find lightmaps whose filter mode should be changed if
# this flag is changed. The lightmaps modified will be those used by
# the \ref RpAtomic's and \ref RpWorldSector's inside the world.
#
# The lightmap plugin must be attached before using this function.
#
# \param style  The \ref RpLtMapStyle rendering style to use
# \param world  An optional pointer to an \ref RpWorld
#
# \return TRUE on success, otherwise FALSE
#
# \see RpLtMapGetRenderStyle
RwBool
def RpLtMapSetRenderStyle(style, world):
    RWAPIFUNCTION(RWSTRING("RpLtMapSetRenderStyle"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    if None != world:
        filtering = rwFILTERNEAREST
        format = RpLtMapGetRasterFormat()
        lightMapList: "RwSList" = None
        result: "RwTexture" = None
        i: "RwUInt32" = None

        if not (style & 4):
            filtering = rwFILTERLINEAR
            if format & rwRASTERFORMATMIPMAP:
                filtering = rwFILTERLINEARMIPLINEAR

        lightMapList = LtMapWorldLightMapListCreate(world)
        RWASSERT(None != lightMapList)

        # LM filtering
        for i in range(0, rwSListGetNumEntries(lightMapList)):
            result = RwTextureSetFilterMode(*rwSListGetEntry(lightMapList, i), filtering)

        rwSListDestroy(lightMapList)

    # Render modes are {base,LM,base+LM}
    # TODO[5][ACM]: all pipelines should #predicate renderStyle on
    # RWDEBUG {esp. PS2!}
    _rpLtMapGlobals.renderStyle = style

    RWRETURN(True)

#
# \ingroup rpltmap
# \ref RpLtMapGetRenderStyle gets the rendering style being
# used by the rendering pipelines of the lightmap plugin.
#
# Rendering style is specified using flags of type \ref RpLtMapStyle:
# \li rpLTMAPSTYLERENDERBASE      The base texture should be rendered
# \li rpLTMAPSTYLERENDERLIGHTMAP  The lightmap should be rendered
# \li rpLTMAPSTYLEPOINTSAMPLE     The lightmap should be point-sampled
#
# rpLTMAPSTYLEPOINTSAMPLE is useful for "debugging" lightmaps as it
# makes lightmap texels more clearly visible.
#
# The lightmap plugin must be attached before using this function.
#
# \return The current rendering style of the lightmap plugin
#
# \see RpLtMapSetRenderStyle
RpLtMapStyle
def RpLtMapGetRenderStyle():
    result = _rpLtMapGlobals.renderStyle
    RWAPIFUNCTION(RWSTRING("RpLtMapGetRenderStyle"))

    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    RWRETURN(result)

# TODO[6][ACU]: GENERIC PIPELINES NOT WRITTEN YET
# #if (0 && !defined(DOXYGEN))
#
# \ingroup rpltmap
# \ref RpLtMapGetGenericAtomicPipeline is used to
# retrieve the platform-independent pipeline which is
# used to render lightmapped \ref RpAtomic's.
#
#
# TODOCS:
# ##################
#
# The lightmap plugin must be attached before using this function.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpLtMapGetGenericWorldSectorPipeline
# \see RpLtMapGetPlatformAtomicPipeline
# \see RpLtMapGetPlatformWorldSectorPipeline
RxPipeline *
def RpLtMapGetGenericAtomicPipeline():
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapGetGenericAtomicPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapGetGenericAtomicPipeline()

    RWRETURN(pipeline)

#
# \ingroup rpltmap
# \ref RpLtMapGetGenericWorldSectorPipeline is used to
# retrieve the platform-independent pipeline which is
# used to render lightmapped \ref RpWorldSector's.
#
#
# TODOCS:
# ##################
#
# The lightmap plugin must be attached before using this function.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
#
# \see RpLtMapGetGenericAtomicPipeline
# \see RpLtMapGetPlatformAtomicPipeline
# \see RpLtMapGetPlatformWorldSectorPipeline
RxPipeline *
def RpLtMapGetGenericWorldSectorPipeline():
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapGetGenericWorldSectorPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapGetGenericWorldSectorPipeline()

    RWRETURN(pipeline)
# #endif /* (0 && !defined(DOXYGEN)) */

#
# \ingroup rpltmap
# \ref RpLtMapGetPlatformAtomicPipeline is used to
# retrieve the platform-specific pipeline which is
# used to render lightmapped \ref RpAtomic's.
#
# The operation of the lightmap rendering pipelines may
# be altered using \ref RpLtMapSetRenderStyle.
#
# The lightmap plugin must be attached before using this function.
#
# \return The platform-specific \ref RxPipeline for rendering
# \ref RpAtomic's on success, otherwise NULL
#
# \see RpLtMapGetPlatformWorldSectorPipeline
# \see RpLtMapSetRenderStyle.
# \see RpLtMapGetRenderStyle.
RxPipeline *
def RpLtMapGetPlatformAtomicPipeline():
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapGetPlatformAtomicPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapGetPlatformAtomicPipeline()

    RWRETURN(pipeline)

#
# \ingroup rpltmap
# \ref RpLtMapGetPlatformWorldSectorPipeline is used to
# retrieve the platform-specific pipeline which is used
# to render lightmapped \ref RpWorldSector's.
#
# The operation of the lightmap rendering pipelines may
# be altered using \ref RpLtMapSetRenderStyle.
#
# The lightmap plugin must be attached before using this function.
#
# \return The platform-specific \ref RxPipeline for rendering
# \ref RpWorldSector's on success, otherwise NULL
#
# \see RpLtMapGetPlatformAtomicPipeline
# \see RpLtMapSetRenderStyle.
# \see RpLtMapGetRenderStyle.
RxPipeline *
def RpLtMapGetPlatformWorldSectorPipeline():
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapGetPlatformWorldSectorPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapGetPlatformWorldSectorPipeline()

    RWRETURN(pipeline)

#
# \ingroup rpltmap
# \ref RpLtMapWorldLightMapsQuery returns the number of lightmaps used
# by the \ref RpWorldSector's and \ref RpAtomic's in an \ref RpWorld.
#
# Note that several \ref RpWorldSector's and/or \ref RpAtomic's may share a
# single lightmap.
#
# The lightmap plugin must be attached before using this function.
#
# \param world  An \ref RpWorld to query for lightmaps
#
# \return The number of lightmaps used by this \ref RpWorld
#
# \see RpLtMapWorldSectorGetLightMap
# \see RpLtMapAtomicGetLightMap
# \see RtLtMapLightMapsCreate
RwUInt32
def RpLtMapWorldLightMapsQuery(world):
    lightMapList: "RwSList" = None
    numLightMaps: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapWorldLightMapsQuery"))
    RWASSERT(None != world)

    lightMapList = LtMapWorldLightMapListCreate(world)
    RWASSERT(None != lightMapList)
    numLightMaps = rwSListGetNumEntries(lightMapList)
    rwSListDestroy(lightMapList)

    RWRETURN(numLightMaps)

#
# \ingroup rpltmap
# \ref RpLtMapPluginAttach is used to attach the lightmap plugin
# to the RenderWare system to enable the rendering of lightmapped
# \ref RpWorldSector's and \ref RpAtomic's.
#
# The plugin must be attached between initializing the system with
# \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# \note The lightmap plugin requires the world plugin to be attached.
# The include file rpltmap.h is also required and must be included by
# an application wishing to use this plugin.
#
# \return TRUE if successful, FALSE if an error occurs.
#
# \see RpLtMapGetPlatformAtomicPipeline
# \see RpLtMapGetPlatformWorldSectorPipeline
# \see RpLtMapGetRenderStyle
# \see RpLtMapSetRenderStyle
# \see RpLtMapWorldSectorGetLightMap
# \see RpLtMapWorldSectorSetLightMap
# \see RpLtMapAtomicGetLightMap
# \see RpLtMapAtomicSetLightMap
RwBool
def RpLtMapPluginAttach():
    success: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLtMapPluginAttach"))

    # Register the plugIn
    _rpLtMapGlobals.engineOffset =
    RwEngineRegisterPlugin(0, rwID_LTMAPPLUGIN, LtMapOpen, LtMapClose)
    RWASSERT(0 < _rpLtMapGlobals.engineOffset)

    # Extend atomic to hold lightmap pointer.
    _rpLtMapGlobals.atomicOffset =
    RpAtomicRegisterPlugin(len(LtMapObjectData), rwID_LTMAPPLUGIN, LtMapAtomicConstructor, LtMapAtomicDestructor, LtMapAtomicCopy)
    RWASSERT(0 < _rpLtMapGlobals.atomicOffset)


    # Extend geometry to hold 'lightmapped' flag
    _rpLtMapGlobals.geometryOffset =
    RpGeometryRegisterPlugin(len(LtMapGeometryData), rwID_LTMAPPLUGIN, LtMapGeometryConstructor, LtMapGeometryDestructor, LtMapGeometryCopy)
    RWASSERT(0 < _rpLtMapGlobals.geometryOffset)

    # Attach the stream handling functions.
    success = RpAtomicRegisterPluginStream(rwID_LTMAPPLUGIN, LtMapAtomicRead, LtMapAtomicWrite, LtMapAtomicGetSize)
    RWASSERT(0 < success)


    # Extend sector to hold lightmap pointer.
    _rpLtMapGlobals.sectorOffset =
    RpWorldSectorRegisterPlugin(len(LtMapObjectData), rwID_LTMAPPLUGIN, LtMapWorldSectorConstructor, LtMapWorldSectorDestructor, LtMapWorldSectorCopy)
    RWASSERT(0 < _rpLtMapGlobals.sectorOffset)

    # Attach the stream handling functions.
    success = RpWorldSectorRegisterPluginStream(rwID_LTMAPPLUGIN, LtMapWorldSectorRead, LtMapWorldSectorWrite, LtMapWorldSectorGetSize)
    RWASSERT(0 < success)


    # Extend world to hold lightmap list.
    _rpLtMapGlobals.worldOffset =
    RpWorldRegisterPlugin(len(LtMapWorldData), rwID_LTMAPPLUGIN, LtMapWorldConstructor, None, LtMapWorldCopy)

    RWASSERT(0 < _rpLtMapGlobals.worldOffset)

    # Attach the stream handling functions.
    success = RpWorldRegisterPluginStream(rwID_LTMAPPLUGIN, LtMapWorldRead, LtMapWorldWrite, LtMapWorldGetSize)
    RWASSERT(0 < success)

    # Extend material to hold area-lighting info.
    _rpLtMapGlobals.materialOffset =
    RpMaterialRegisterPlugin(len(LtMapMaterialData), rwID_LTMAPPLUGIN, LtMapMaterialConstructor, None, LtMapMaterialCopy)
    RWASSERT(0 < _rpLtMapGlobals.materialOffset)

    # Attach the stream handling functions.
    success = RpMaterialRegisterPluginStream(rwID_LTMAPPLUGIN, LtMapMaterialRead, LtMapMaterialWrite, LtMapMaterialGetSize)
    RWASSERT(0 < success)

    # TODO[6][ABX]: DAVIDG SAYS DXT1 IS REASONABLE COMPRESSION
    # -- 565 IS BETTER QUALITY
    # IT'S AVAILABLE ON PC [OGL?] AS WELL AS GCN.
    # IF DAVID GIVES ME THE CODE TO CONVERT TO DXT1, WE CAN DO
    # THE CONVERSION IN HERE SOMEWHERE [HOW TO MAKE A SIMPLE API?]
    # ALSO COMPRESSED TEXTURES ON GCN MIGHT BE WORTHWHILE

    # !*!* N.B *!*!* Remember that we need at least 1 bit alpha!

    # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
    # TODO[5]: TRY 5551/565 SOMETIME, SEE IF THERE'S A VISIBLE DIFFERENCE AND SEE IF ANY EFFECT ON FPS
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT8888|rwRASTERFORMATPAL8
    # #elif (defined(D3D8_DRVMODEL_H))
    # From DavidG:
    # o Palettized textures are evil, they are slow when combined with
    # bilinear filtering and cant be used properly in mulitexturing.
    # o Non mipmapped textures used to be slower than mipmapped ones.
    # o Textures should be created in the same format than the backbuffer,
    # this helps to reduce errors with a lot of video cards, and sometimes
    # this format is also the faster one.
    # Given the textures are in a texDict and people can vary framebuffer
    # format at run-time, perhaps its best to default to 565
    # TODO[5]: TRY 5551 SOMETIME, SEE IF THERE'S A VISIBLE DIFFERENCE AND SEE IF ANY EFFECT ON FPS
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT888
    /*|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    */
    # #elif (defined(D3D9_DRVMODEL_H))
    # From DavidG:
    # o Palettized textures are evil, they are slow when combined with
    # bilinear filtering and cant be used properly in mulitexturing.
    # o Non mipmapped textures used to be slower than mipmapped ones.
    # o Textures should be created in the same format than the backbuffer,
    # this helps to reduce errors with a lot of video cards, and sometimes
    # this format is also the faster one.
    # Given the textures are in a texDict and people can vary framebuffer
    # format at run-time, perhaps its best to default to 565
    # TODO[5]: TRY 5551 SOMETIME, SEE IF THERE'S A VISIBLE DIFFERENCE AND SEE IF ANY EFFECT ON FPS
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT888|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    # #elif (defined(OPENGL_DRVMODEL_H))
    # TODO[5]: TRY 565 SOMETIME, SEE IF THERE'S A VISIBLE DIFFERENCE AND SEE IF ANY EFFECT ON FPS
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT888|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    # #elif (defined(GCN_DRVMODEL_H) || defined(NULLGCN_DRVMODEL_H))
    # GCN doesn't support 888[8] palettised and 888[8] trilinear is somewhat
    # slow/inconvenient. 565 palettised might look a bit crap, so skip that too.
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT565|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    # #elif (defined(XBOX_DRVMODEL_H) || defined(NULLXBOX_DRVMODEL_H))
    # Palettised are slow w/ bilinear on XBox
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT888|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    # #elif (defined(SOFTRAS_DRVMODEL_H))
    # Palettes and mipmaps are slow here and it uses only 8888 rasters
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT8888
    # #elif (defined(NULL_DRVMODEL_H))
    # Go for the lowest common denominator in this case, we'll be
    # generating platform-independent texDicts or images in this build
    _rpLtMapGlobals.rasFormat = rwRASTERTYPETEXTURE|rwRASTERFORMAT888|
    rwRASTERFORMATMIPMAP|rwRASTERFORMATAUTOMIPMAP
    # #else
    # #error "Unsupported platform!"
    # #endif

    RWRETURN(True)
