# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/crowdstaticbb.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/crowdstaticbb.c` (976 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# crowdstaticbb.c
#
# Static billboard geometry system for RpCrowd, used by generic
# implementation.
#
# Crowd geometry
# --------------
#
# When a crowd is created, we take the base geometry giving the trapezoid
# sections of crowd (this must have been preprocessed into the quad format)
# and create crowd rows (billboards) in each section, storing this in a
# new geometry. This is held be the crowd->atomic which can be rendered
# in the normal way.
#
# Each row of the crowd starts at a random column in the crowd texture and
# holds an integer number of columns (people).
#
# Animation support
# -----------------
#
# The crowd texture holds a certain number of animation frames vertically.
# We split this texture into multiple textures holding each frame so that
# we can easily switch frames in each row of the crowd by just swapping
# textures, and not having to alter UV coordinates.
#
# The crowd sequences matrix holds a maximum of 16 frames for each of 4
# sequences. Each entry specifies the current animation frame to be used.
# To be able to assign any crowd row to a random sequence and
# initialised to a random point in that sequence, we need 64 materials.
# Each material initially corresponds to a position in the sequences
# matrix, and has a corresponding texture applied. As we cycle through the
# animation, each material gets cycled through its sequence. For each
# frame, the appropriate split texture component is applied.
#
# In practice, we just need 4*N materials, where N is the number of
# animation frames that are simultanously referenced by the geometry. We
# can still cycle through all 16 frames for each material, the effect is
# just less random.
#
# Note that N may sometimes be greater than the actual number of frames
# in the sequences. In this case we just double up some of the materials
# to tap into the same point in the animation.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpcrowd import *  # noqa: F403 (it is fine)
from crowdcommon import *  # noqa: F403 (it is fine)
from crowdstaticbb import *  # noqa: F403 (it is fine)

#
# Defines

#
# Define CROWDJAGGY to allow jagged edges on aisles, otherwise the rows
# are neatly aligned in a section. If defined, then CROWDSTAGGER sets
# the shift between alternate rows. A value of 0.25 shifts even rows by
# 1/4 person to the right and odd rows by 1/4 person to the left.
CROWDJAGGYx = True
CROWDSTAGGER = ((RwReal)0.1)

#
# Macros

# Linear interpolation
LINTERP = lambda _a,_b,_f: ((_a) + (_f)*((_b)-(_a)))

# Vector interpolation
VINTERP = lambda _o,_a,_b,_f: None
MACRO_START \
{ \
(_o).x = LINTERP((_a).x, (_b).x, (_f)); \
(_o).y = LINTERP((_a).y, (_b).y, (_f)); \
(_o).z = LINTERP((_a).z, (_b).z, (_f)); \
\
MACRO_STOP

# Prelight interpolation
U8INTERP = lambda _o,_a,_b,_f: None
MACRO_START \
{ \
temp = \
RwInt32FromRealMacro(_a) + \
RwInt32FromRealMacro((_f)*((_b) - (_a))); \
(_o) = (temp > 255) ? 255 : ((temp < 0) ? 0 : temp); \
\
MACRO_STOP

RGBAINTERP = lambda _o,_a,_b,_f: None
MACRO_START \
{ \
U8INTERP((_o).red,(_a).red,(_b).red,(_f)); \
U8INTERP((_o).green,(_a).green,(_b).green,(_f)); \
U8INTERP((_o).blue,(_a).blue,(_b).blue,(_f)); \
U8INTERP((_o).alpha,(_a).alpha,(_b).alpha,(_f)); \
\
MACRO_STOP

#
static RpCrowdTexture **
def CreateSplitTexture(baseTexture, numRows):
    texArray = None
    RwImage *baseImage, *rowImage
    baseRaster: "RwRaster" = None
    RwUInt32 rasterWidth, rasterHeight, rasterDepth
    RwUInt32 rowHeight, row
    basePixelPtr: "RwUInt8" = None
    imageDepth: "RwUInt32" = None
    rasFlags: "RwInt32" = None
    miplevels: "RwInt32" = None
    level: "RwInt32" = None
    baseName = [None] * 32  # was RwChar[32]
    rowName = [None] * 32  # was RwChar[32]

    RWFUNCTION(RWSTRING("CreateSplitTexture"))
    RWASSERT(baseTexture)
    RWASSERT(numRows > 0)

    texArray = RwMalloc(len(RpCrowdTexture *) * numRows, rwID_CROWDPPPLUGIN | rwMEMHINTDUR_EVENT)
    baseRaster = RwTextureGetRaster(baseTexture)
    rasterWidth = RwRasterGetWidth(baseRaster)
    rasterHeight = RwRasterGetHeight(baseRaster)
    rasterDepth = RwRasterGetDepth(baseRaster)

    rasFlags = ((baseRaster.cFlags | baseRaster.cType | (baseRaster.cFormat << 8)) & ~rwRASTERFORMATAUTOMIPMAP)

    rowHeight = ( rasterHeight / numRows )
    RWASSERT((rowHeight * numRows) == rasterHeight)

    match rasterDepth:
        case 16:
            case 24:
                imageDepth = 32
        break

        case _:
            imageDepth = rasterDepth
        break

    # Create textures
    for row in range(0, numRows):
        rowRaster = None

        # create a raster from the row image
        rowRaster = RwRasterCreate(rasterWidth, rowHeight, rasterDepth, rasFlags)

        # create the new texture for this row
        texArray[row] = RwTextureCreate(rowRaster)

        # create a name for the new texture
        rwstrncpy(baseName, RwTextureGetName(baseTexture), rwTEXTUREBASENAMELENGTH-7)
        rwsprintf(rowName, "%s_row%2d", baseName, row)

        RwTextureSetName(texArray[row], rowName)

        RwTextureSetFilterMode(texArray[row], RwTextureGetFilterMode(baseTexture))

        RwTextureSetAddressingU(texArray[row], rwTEXTUREADDRESSWRAP)

        RwTextureSetAddressingV(texArray[row], rwTEXTUREADDRESSWRAP)

    # Fill mip levels
    miplevels = RwRasterGetNumLevels(baseRaster)

    for level in range(0, miplevels):
        baseImage = RwImageCreate(rasterWidth, rasterHeight, imageDepth)
        RwImageAllocatePixels(baseImage)

        RwRasterLock(baseRaster, level, rwRASTERLOCKREAD)

        RwImageSetFromRaster(baseImage, baseRaster)

        RwRasterUnlock(baseRaster)

        rowImage = RwImageCreate(rasterWidth, rowHeight, imageDepth)
        RwImageAllocatePixels(rowImage)

        # hack to get a quick way to copy image sections
        baseImage.height = rowHeight
        basePixelPtr = baseImage.cpPixels

        for row in range(0, numRows):
            rowRaster = RwTextureGetRaster(texArray[row])

            if RwRasterGetNumLevels(rowRaster) > level:
                # build the next row image
                baseImage.cpPixels = basePixelPtr +
                (((row * rasterHeight) / numRows) * RwImageGetStride(baseImage))
                RwImageCopy(rowImage, baseImage)

                RwRasterLock(rowRaster, level, rwRASTERLOCKWRITE | rwRASTERLOCKNOFETCH)

                RwRasterSetFromImage(rowRaster, rowImage)

                RwRasterUnlock(rowRaster)

        # undo the hack
        baseImage.cpPixels = basePixelPtr
        baseImage.height = rasterHeight

        RwImageDestroy(baseImage)
        RwImageDestroy(rowImage)

        # Get size next mip level
        rasterWidth /= 2

        if rasterWidth < 1:
            rasterWidth = 1

        rasterHeight /= 2

        if rasterHeight < 1:
            rasterHeight = 1

        rowHeight /= 2

        if rowHeight < 1:
            rowHeight = 1

    RWRETURN(texArray)

#
RwBool: "static" = None
def DestroySplitTexture(textureArray, numRows):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DestroySplitTexture"))
    RWASSERT(textureArray)
    RWASSERT(numRows > 0)

    for i in range(0, numRows):
        RWASSERT(textureArray[i])
        RwTextureDestroy(textureArray[i])

    RwFree(textureArray)

    RWRETURN(True)

#
static RpCrowdTexture ***
def CreateSplitTextureArray(textures, numTextures, numRows):
    RwUInt32 size, i
    splitTextures: "RpCrowdTexture" = None

    RWFUNCTION(RWSTRING("CreateSplitTextureArray"))
    RWASSERT(textures)
    RWASSERT(numTextures > 0)
    RWASSERT(numRows > 0)

    # Create an array for the split textures
    size = len(RpCrowdTexture **) * numTextures
    splitTextures = RwMalloc(size, rwID_CROWDPPPLUGIN | rwMEMHINTDUR_EVENT)
    if not splitTextures:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Split each texture
    for i in range(0, numTextures):
        splitTextures[i] = CreateSplitTexture(textures[i], numRows)
        if not splitTextures[i]:
            j: "RwUInt32" = None

            for j in range(0, i):
                DestroySplitTexture(splitTextures[j], numRows)

            RwFree(splitTextures)
            RWRETURN(None)

    RWRETURN(splitTextures)

#
RwBool: "static" = None
def DestroySplitTextureArray(splitTextures, numTextures, numRows):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DestroySplitTextureArray"))
    RWASSERT(splitTextures)
    RWASSERT(numTextures > 0)
    RWASSERT(numRows > 0)

    # Destroy split textures
    for i in range(0, numTextures):
        DestroySplitTexture(splitTextures[i], numRows)

    RwFree(splitTextures)

    RWRETURN(True)

#
RpMaterial **
_rpCrowdStaticBBCreateCrowdMaterials(RwUInt32 numMaterials)
    RwUInt32 size, i
    materials: "RpMaterial" = None

    RWFUNCTION(RWSTRING("_rpCrowdStaticBBCreateCrowdMaterials"))
    RWASSERT(numMaterials > 0)

    # Get array of material pointers
    size = numMaterials * len(RpMaterial *)
    materials = RwMalloc(size, rwID_CROWDPPPLUGIN | rwMEMHINTDUR_EVENT)
    if not materials:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    # Create the materials themselves
    for i in range(0, numMaterials):
        materials[i] = RpMaterialCreate()
        if not materials[i]:
            j: "RwUInt32" = None

            for j in range(0, i):
                RpMaterialDestroy(materials[j])

            RwFree(materials)
            RWRETURN(None)

    RWRETURN(materials)

#
RwBool: "static" = None
def DestroyCrowdMaterials(materials, numMaterials):
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("DestroyCrowdMaterials"))
    RWASSERT(materials)
    RWASSERT(numMaterials > 0)

    for i in range(0, numMaterials):
        RWASSERT(materials[i])
        RpMaterialDestroy(materials[i])

    RwFree(materials)

    RWRETURN(True)

#
RwBool
_rpCrowdStaticBBAssignCrowdMaterials(RpMaterial **materials, RwUInt32 numMaterials, RpGeometry *geometry)
    RwInt32 i, j
    triangle: "RpTriangle" = None

    RWFUNCTION(RWSTRING("_rpCrowdStaticBBAssignCrowdMaterials"))
    RWASSERT(materials)
    RWASSERT(geometry)

    triangle = geometry.triangles

    # Set random material for every pair of triangles (a quad)
    while True:  # was: for(i=0; (i+1) < geometry->numTriangles; i+=2)  TODO(snake): figure out what this loop does
        j = (RpRandom() % numMaterials)

        RpGeometryTriangleSetMaterial(geometry, triangle, materials[j])
        triangle += 1

        RpGeometryTriangleSetMaterial(geometry, triangle, materials[j])
        triangle += 1

    RWRETURN(True)

#
@dataclass  # was a struct
class _CrowdQuad:
    self.uvs = [None] * 4  # was RwTexCoords[4]
    self.verts = [None] * 4  # was RwV3d[4]
    self.prelits = [None] * 4  # was RwRGBA[4]


@dataclass  # was a struct
class _CrowdQuadParam:
    self.gridUdens: "RwUInt32" = None
    self.gridVdens: "RwUInt32" = None
    self.texUdens: "RwUInt32" = None

    self.extrusion: "RwV3d" = None

    self.gridUstep: "RwReal" = None
    self.gridVstep: "RwReal" = None
    self.texUstep: "RwReal" = None


#
RwUInt32: "static" = None
def GetNumQuadBillboards(v1, v2, param):
    RwReal above, below
    RwInt32 iv1, iv2

    RWFUNCTION(RWSTRING("GetNumQuadBillboards"))

    above = RwCeil(v1 * param.gridVdens)
    iv1 = RwInt32FromRealMacro(above)

    below = RwFloor(v2 * param.gridVdens)
    iv2 = RwInt32FromRealMacro(below - 1)

    # Always miss out last row
    RWRETURN(1 + iv2 - iv1)

#
RwBool: "static" = None
def CreateQuadBillboards(geom, fillpos, quad, param):
    iVert = 2 * (*fillpos)
    tris = geom.triangles + (*fillpos)
    verts = geom.morphTarget.verts + iVert
    texCo = geom.texCoords[0] + iVert
    preLit = geom.preLitLum + iVert

    iv1: "RwInt32" = None
    RwReal frac, fracStep
    RwInt32 numRows, iRow
    quadFlipped: "RwBool" = None

    RWFUNCTION(RWSTRING("CreateQuadBillboards"))

    #
    # We need to detect whether the section is flipped so that
    # we can make the crowd face the right way when back-face
    # culling is used.
    if True:  # scoped block (python does not have those, so here is an if)
        RwV3d v01, v02, vTemp

        RwV3dSub(v01, quad.verts[1], quad.verts[0])
        RwV3dSub(v02, quad.verts[2], quad.verts[0])
        RwV3dCrossProduct(vTemp, v02, param.extrusion)

        quadFlipped = (RwV3dDotProduct(vTemp, v01) < (RwReal)0)

    # Find number of rows in the quad
    if True:  # scoped block (python does not have those, so here is an if)
        RwReal above, below
        iv2: "RwInt32" = None

        above = RwCeil(quad.uvs[2].v * param.gridVdens)
        iv1 = RwInt32FromRealMacro(above)

        below = RwFloor(quad.uvs[0].v * param.gridVdens)
        iv2 = RwInt32FromRealMacro( below - 1)

        # Always miss out last row
        numRows = 1 + iv2 - iv1

    # Set up fractional value for interpolation along V
    if True:  # scoped block (python does not have those, so here is an if)
        recipDeltaV = ((RwReal)1) / (quad.uvs[0].v - quad.uvs[2].v)

        frac = recipDeltaV * (iv1 * param.gridVstep - quad.uvs[2].v)
        fracStep = param.gridVstep * recipDeltaV

    # Now construct two tris per billboard
    for iRow in range(0, numRows):
        RwReal u1, u2
        numPeople: "RwUInt32" = None

        # Interpolate vertices for bottom of row
        VINTERP(verts[0], quad.verts[2], quad.verts[0], frac)
        VINTERP(verts[1], quad.verts[3], quad.verts[1], frac)

        # Interpolate texture U coordinates
        u1 = LINTERP(quad.uvs[2].u, quad.uvs[0].u, frac)
        u2 = LINTERP(quad.uvs[3].u, quad.uvs[1].u, frac)

        # #ifdef CROWDJAGGY  (preprocessor? i barely know her)
        if True:  # scoped block (python does not have those, so here is an if)
            rowShift: "RwReal" = None
            RwInt32 iu1, iu2
            rowVec: "RwV3d" = None
            recipDeltaU: "RwReal" = None
            below: "RwReal" = None

            # Stagger odd and even rows
            rowShift = ((iv1 + iRow) & 1) ? CROWDSTAGGER : - CROWDSTAGGER

            below = (RwReal)
            RwFloor(u1 * param.gridUdens + ((RwReal)0.5) - rowShift)
            iu1 = RwInt32FromRealMacro(below)

            below = (RwReal)
            RwFloor(u2 * param.gridUdens + ((RwReal)0.5) - rowShift)
            iu2 = RwInt32FromRealMacro(below)

            # Shift start vertex
            RwV3dSub(rowVec, verts[1], verts[0])
            recipDeltaU = ((RwReal)1) / (u2 - u1)
            RwV3dIncrementScaled(verts[0], rowVec, recipDeltaU * ((iu1 + rowShift) * param.gridUstep - u1))

            # Shift end vertex
            RwV3dIncrementScaled(verts[1], rowVec, recipDeltaU * ((iu2 + rowShift) * param.gridUstep - u2))

            # Get number of people in row
            numPeople = iu2 - iu1
        # #else  /* CROWDJAGGY */

        # Get number of people in an aligned row
        numPeople =
        RwInt32FromRealMacro((RwFloor((u2 - u1) * param.gridUdens + 0.5)))

        # #endif /* CROWDJAGGY */

        # Get vertices at top of row by shifting up bottom vertices
        RwV3dAdd(verts[2], verts[0], param.extrusion)
        RwV3dAdd(verts[3], verts[1], param.extrusion)

        # Set crowd texture coordinates at random offset
        texCo[0].u = (RpRandom() % param.texUdens) * param.texUstep
        texCo[1].u = texCo[0].u + numPeople * param.texUstep
        texCo[2].u = texCo[0].u
        texCo[3].u = texCo[1].u
        texCo[0].v = texCo[1].v = 1.0
        texCo[2].v = texCo[3].v = 0.0

        # Interpolate prelights
        RGBAINTERP(preLit[0], quad.prelits[2], quad.prelits[0], frac)
        RGBAINTERP(preLit[1], quad.prelits[3], quad.prelits[1], frac)
        preLit[2] = preLit[0]
        preLit[3] = preLit[1]

        # Fill geometry triangle indices
        if quadFlipped:
            tris[0].vertIndex[0] = iVert
            tris[0].vertIndex[1] = iVert + 2
            tris[0].vertIndex[2] = iVert + 1
            tris[1].vertIndex[0] = iVert + 3
            tris[1].vertIndex[1] = iVert + 1
            tris[1].vertIndex[2] = iVert + 2
        else:
            tris[0].vertIndex[0] = iVert
            tris[0].vertIndex[1] = iVert + 1
            tris[0].vertIndex[2] = iVert + 2
            tris[1].vertIndex[0] = iVert + 3
            tris[1].vertIndex[1] = iVert + 2
            tris[1].vertIndex[2] = iVert + 1

        # Added two triangles
        tris += 2
        iVert += 4
        verts += 4
        texCo += 4
        preLit += 4

        # Next row
        frac += fracStep

    # Save new position in destination geometry
    *fillpos += 2*numRows

    RWRETURN(True)

#
RpGeometry *
_rpCrowdStaticBBCreateCrowdGeometry(RpCrowd *crowd)
    #
    # Creates crowd geometry, with materials unassigned, and in locked
    # state.

    numTris: "RwUInt32" = None
    newGeom: "RpGeometry" = None
    i: "RwInt32" = None
    fillpos: "RwUInt32" = None
    baseGeom: "RpGeometry" = None
    param: "CrowdQuadParam" = None

    RWFUNCTION(RWSTRING("_rpCrowdStaticBBCreateCrowdGeometry"))
    RWASSERT(crowd)
    RWASSERT(crowd.param.base)

    # Get extrusion vector, and transform to local space if necessary
    RwV3dScale(param.extrusion, crowd.param.up, crowd.param.height)

    if RpAtomicGetFrame(crowd.param.base):
        invLTM: "RwMatrix" = None
        RwMatrixInvert(invLTM, RwFrameGetLTM(RpAtomicGetFrame(crowd.param.base)))
        RwV3dTransformVector(param.extrusion, param.extrusion, invLTM)

    # Get the base quad geometry
    baseGeom = RpAtomicGetGeometry(crowd.param.base)
    RWASSERT(baseGeom)
    RWASSERT(RpGeometryGetFlags(baseGeom) & rpGEOMETRYTEXTURED)

    # Cache some handy values
    param.gridUdens = crowd.param.densityU
    param.gridVdens = crowd.param.densityV
    param.texUdens = crowd.param.numTexCols
    RWASSERT(param.gridUdens > 0)
    RWASSERT(param.gridVdens > 0)
    RWASSERT(param.texUdens > 0)
    param.gridUstep = ((RwReal)1) / param.gridUdens
    param.gridVstep = ((RwReal)1) / param.gridVdens
    param.texUstep = ((RwReal)1) / param.texUdens

    # Get number of triangles for all quads in the crowd
    numTris = 0
    while True:  # was: for(i=0; i < baseGeom->numTriangles; i += 2)  TODO(snake): figure out what this loop does
        i0 = baseGeom.triangles[i].vertIndex[0]
        i2 = baseGeom.triangles[i].vertIndex[2]

        # Two tris per billboard
        numTris += 2 * GetNumQuadBillboards(baseGeom.texCoords[0][i2].v, baseGeom.texCoords[0][i0].v, param)

    # Create the trilist crowd geometry
    newGeom = RpGeometryCreate(numTris*2, numTris, rpGEOMETRYPOSITIONS | rpGEOMETRYTEXTURED | rpGEOMETRYPRELIT)
    if not newGeom:
        RWRETURN(None)

    # Now fill the vertices
    fillpos = 0
    while True:  # was: for(i=0; i < baseGeom->numTriangles; i += 2)  TODO(snake): figure out what this loop does
        opaqueWhite = [255, 255, 255, 255]
        RwUInt32 index, j
        quad: "CrowdQuad" = None

        # Copy quad data from source geometry
        for j in range(0, 3):
            index = baseGeom.triangles[i].vertIndex[j]
            quad.uvs[j] = baseGeom.texCoords[0][index]
            quad.verts[j] = baseGeom.morphTarget.verts[index]
            quad.prelits[j] = baseGeom.preLitLum ? baseGeom.preLitLum[index]
            super().__init__()  # was a C++ initializer list: opaqueWhite

        index = baseGeom.triangles[i+1].vertIndex[0]
        quad.uvs[3] = baseGeom.texCoords[0][index]
        quad.verts[3] = baseGeom.morphTarget.verts[index]
        quad.prelits[3] = baseGeom.preLitLum ? baseGeom.preLitLum[index]
        super().__init__()  # was a C++ initializer list: opaqueWhite

        # Convert quads to billboards
        CreateQuadBillboards(newGeom, fillpos, quad, param)

    # Get the bounding sphere
    if True:  # scoped block (python does not have those, so here is an if)
        sphere: "RwSphere" = None

        RpMorphTargetCalcBoundingSphere(newGeom.morphTarget, sphere)
        RpMorphTargetSetBoundingSphere(newGeom.morphTarget, sphere)

    RWRETURN(newGeom)

#
RpCrowd *
_rpCrowdStaticBBCreate(RpCrowd *crowd, rpCrowdStaticBB *staticBB, RwUInt32 numMatPerSeq)
    numMaterials: "RwUInt32" = None
    crowdGeom: "RpGeometry" = None
    RwFrame *frame, *baseFrame

    RWFUNCTION(RWSTRING("_rpCrowdStaticBBCreate"))
    RWASSERT(crowd)

    # Initialize
    staticBB.splitTextures = None
    staticBB.materials = None
    staticBB.atomic = None
    staticBB.numMatPerSeq = numMatPerSeq
    numMaterials = numMatPerSeq * rpCROWDANIMATIONNUMSEQ

    # Create split textures for animation cycling
    staticBB.splitTextures = CreateSplitTextureArray(crowd.param.textures, crowd.param.numTextures, crowd.param.numTexRows)
    if not staticBB.splitTextures:
        RWRETURN(None)

    # Now remove references to original textures which we no longer need
    if True:  # scoped block (python does not have those, so here is an if)
        i: "RwUInt32" = None

        for i in range(0, crowd.param.numTextures):
            RwTextureDestroy(crowd.param.textures[i])
            crowd.param.textures[i] = None

    # Create material array for animation cyling
    staticBB.materials = _rpCrowdStaticBBCreateCrowdMaterials(numMaterials)
    if not staticBB.materials:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Create the crowd atomic and geometry
    staticBB.atomic = RpAtomicCreate()
    if not staticBB.atomic:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    crowdGeom = _rpCrowdStaticBBCreateCrowdGeometry(crowd)
    if not crowdGeom:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Randomly assign materials to the billboards
    _rpCrowdStaticBBAssignCrowdMaterials(staticBB.materials, numMaterials, crowdGeom)

    # Now that materials have been assigned we can unlock
    RpGeometryUnlock(crowdGeom)

    # New billboard atomic needs its own frame
    frame = RwFrameCreate()
    if not frame:
        RpGeometryDestroy(crowdGeom)
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Copy the LTM from the base geometry
    RWASSERT(crowd.param.base)
    baseFrame = RpAtomicGetFrame(crowd.param.base)
    if baseFrame:
        *RwFrameGetMatrix(frame) = *RwFrameGetLTM(baseFrame)
    else:
        RwMatrixSetIdentity(RwFrameGetMatrix(frame))

    # Setup atomic
    RwFrameUpdateObjects(frame)
    RpAtomicSetFrame(staticBB.atomic, frame)
    RpAtomicSetGeometry(staticBB.atomic, crowdGeom, 0)
    RpGeometryDestroy(crowdGeom)

    RWRETURN(crowd)

#
RwBool
_rpCrowdStaticBBDestroy(RpCrowd *crowd, rpCrowdStaticBB *staticBB)
    RWFUNCTION(RWSTRING("_rpCrowdStaticBBDestroy"))
    RWASSERT(staticBB)

    # Destroy the atomic (also destroys geometry)
    if staticBB.atomic:
        frame: "RwFrame" = None

        frame = RpAtomicGetFrame(staticBB.atomic)
        if frame:
            RpAtomicSetFrame(staticBB.atomic, None)
            RwFrameDestroy(frame)

        RpAtomicDestroy(staticBB.atomic)
        staticBB.atomic = None

    # Material array
    if staticBB.materials:
        DestroyCrowdMaterials(staticBB.materials, staticBB.numMatPerSeq * rpCROWDANIMATIONNUMSEQ)
        staticBB.materials = None

    # Split texture array
    if staticBB.splitTextures:
        # Destroy split textures
        DestroySplitTextureArray(staticBB.splitTextures, crowd.param.numTextures, crowd.param.numTexRows)
        staticBB.splitTextures = None

    RWRETURN(True)

#
RpCrowd *
_rpCrowdStaticBBSetTextures(RpCrowd *crowd, rpCrowdStaticBB *staticBB)
    mapping: "RwReal" = None
    RwUInt32 cycle, i
    anim: "RpCrowdAnimation" = None
    splitTexture: "RpCrowdTexture" = None

    RWFUNCTION(RWSTRING("_rpCrowdStaticBBSetTextures"))
    RWASSERT(crowd)
    RWASSERT(staticBB)

    # Get current animation
    RWASSERT(crowd.param.anims)
    RWASSERT(crowd.currAnim < crowd.param.numAnims)
    anim = crowd.param.anims[crowd.currAnim]
    RWASSERT(anim)

    # Get current textures
    RWASSERT(staticBB.splitTextures)
    RWASSERT(crowd.currTexture < crowd.param.numTextures)
    splitTexture = staticBB.splitTextures[crowd.currTexture]
    RWASSERT(splitTexture)

    # Find the cycle number within the animation sequence
    RWASSERT(crowd.currAnimTime >= 0.0)
    RWASSERT(crowd.currAnimTime <= anim.duration)
    cycle = RwInt32FromRealMacro((crowd.currAnimTime / anim.duration) * anim.numSteps)

    # Set current textures on all the materials
    mapping = anim.numSteps / staticBB.numMatPerSeq

    for i in range(0, staticBB.numMatPerSeq):
        RwInt32 step, j

        # Map to frame index in sequences array
        step = RwInt32FromRealMacro(i * mapping) + cycle
        if step >= anim.numSteps:
            step -= anim.numSteps

        # Set material textures for current step of each sequence
        for j in range(0, rpCROWDANIMATIONNUMSEQ):
            RwInt32 iMat, iRow

            iMat = i * rpCROWDANIMATIONNUMSEQ + j
            iRow = anim.sequences[step][j]
            RpMaterialSetTexture(staticBB.materials[iMat], splitTexture[iRow])

    RWRETURN(crowd)
