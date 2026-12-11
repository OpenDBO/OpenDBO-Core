# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/opengl/ptankopengl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpptank/opengl/ptankopengl.c` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  ptankopengl.c
#
# Purpose: RpPTank for OpenGL
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from ptank import *  # noqa: F403 (it is fine)
from ptankprv import *  # noqa: F403 (it is fine)
from ptankg import *  # noqa: F403 (it is fine)

from ptankopengl import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================
OPENGLRGBATOCOLOR = lambda rgba: (*rgba)


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================
openglPTankVertexData = None

#
# \ingroup rpptankopengl
#
# \page rpptankopengloverview OpenGL RpPTank Overview
#
# To improve performance, the \c GL_QUAD primitive type is used to render
# particles. Note that this primitive type is not supported generally by
# RenderWare Graphics and is purely used for performance reasons internally
# to \ref rpptank for OpenGL.


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================

RwBool: "static" = None
openglPTankCreateCB( RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 maxPCount, RwUInt32 dataFlags, RwUInt32 platFlags )

RwBool: "static" = None
openglPTankRenderCB( RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount )

RpPTankCallBacks defaultCB =
    None,
    openglPTankCreateCB,
    _rpPTankGENInstance,
    openglPTankRenderCB

void: "static" = None
openglPTankInsSetup( RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags )

void: "__inline" = None
def SinCos(angle, sine, cosine): ...


# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: PTankOpen
#
# Purpose : Open the OpenGL specific RpPTank plugin.
#
# On entry: object - Void pointer to the object initialized with RpPTank.
#
# offset - Unused RwInt32.
#
# size - Unused RwInt32.
#
# On exit : Void pointer, or NULL if failed.
# ---------------------------------------------------------------------
void *
def PTankOpen(object, offset, size):
    RWFUNCTION( RWSTRING( "PTankOpen" ) )

    RWASSERT( None != object )

    RWRETURN( object )


# ---------------------------------------------------------------------
# Function: PTankClose
#
# Purpose : Close the OpenGL specific RpPTank plugin.
#
# On entry: object - Void pointer to the object de-initialized from RpPTank.
#
# offset - Unused RwInt32.
#
# size - Unused RwInt32.
#
# On exit : Void pointer, or NULL if failed.
# ---------------------------------------------------------------------
void *
def PTankClose(object, offset, size):
    RWFUNCTION( RWSTRING( "PTankClose" ) )

    RWASSERT( None != object )

    # only need to free up a system memory vertex array
    if not _rwOpenGLVertexHeapAvailable():
        if None != openglPTankVertexData:
            RwFree( openglPTankVertexData )
            openglPTankVertexData = None

    RWRETURN( object )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglPTankCreateCB
#
# Purpose : OpenGL specific PTank creation. Sets up a dummy geometry
# and moves the setup callback to an OpenGL specific function
# in order to create vertex arrays.
#
# On entry: atomic - Pointer to an RpAtomic.
#
# ptankGlobal - Pointer to RpPTankData.
#
# maxPCount - RwInt32 containing the maximum particle count.
# (not used.)
#
# dataFlags - RwUInt32 containing particle data flags.
#
# platFlags - RwUInt32 containing platform specific particle flags.
# (not used.)
#
# On exit : RwBool, TRUE if successfully created the PTank data, or FALSE
# if failed.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglPTankCreateCB( RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 __RWUNUSED__ maxPCount, RwUInt32 dataFlags, RwUInt32 __RWUNUSED__ platFlags )
    geomFlag: "RpGeometryFlag" = None

    geometry: "RpGeometry" = None

    material: "RpMaterial" = None

    surfaceProps: "RwSurfaceProperties" = None

    dummyTri: "RpTriangle" = None

    ptankPrv: "RpPTankAtomicExtPrv" = None


    RWFUNCTION( RWSTRING( "openglPTankCreateCB" ) )

    RWASSERT( None != atomic )
    RWASSERT( None != ptankGlobal )
    RWASSERT( False != RpAtomicIsPTank(atomic) )

    # construct the geometry flags
    geomFlag = rpGEOMETRYPOSITIONS |
    rpGEOMETRYTEXTURED

    if 0 != (dataFlags & rpPTANKDFLAGNORMAL):
        geomFlag |= rpGEOMETRYLIGHT |
        rpGEOMETRYNORMALS |
        rpGEOMETRYMODULATEMATERIALCOLOR

    if 0 != (dataFlags & (rpPTANKDFLAGCOLOR | rpPTANKDFLAGVTXCOLOR | rpPTANKDFLAGCNSVTXCOLOR)):
        geomFlag |= rpGEOMETRYPRELIT

    # create an empty geometry of radius 1.0f
    geometry = RpGeometryCreateSpace( 1.0 )
    if None == geometry:
        RWRETURN( False )

    # set the geometry flags
    RpGeometrySetFlags( geometry, geomFlag )

    # create the material
    material = RpMaterialCreate()
    if None == material:
        RpGeometryDestroy( geometry )
        RWRETURN( False )

    # set the surface reflection coefficients
    surfaceProps.ambient = 0.3
    surfaceProps.diffuse = 1.0
    surfaceProps.specular = 1.0
    RpMaterialSetSurfaceProperties( material, surfaceProps )

    # add the material to a dummy triangle
    RpGeometryTriangleSetMaterial( geometry, dummyTri, material )

    # associate the geometry with the atomic
    # this will increment the geometry's reference count by 1
    RpAtomicSetGeometry( atomic, geometry, 0 )

    # remove this ownership of the geometry and materials
    RpGeometryDestroy( geometry )
    geometry = None

    RpMaterialDestroy( material )
    material = None

    # initialize constant color to opaque black
    ptankGlobal.cColor.red = 0
    ptankGlobal.cColor.green = 0
    ptankGlobal.cColor.blue = 0
    ptankGlobal.cColor.alpha = 0xFF

    _rpPTankGENInstanceSelectCB( atomic )

    # instancing callback paths
    ptankPrv = RPATOMICPTANKPLUGINDATA( atomic )
    ptankPrv.insSetupCB = openglPTankInsSetup
    ptankPrv.insEndingCB = None

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglPTankRenderCB
#
# Purpose : OpenGL custom render callback for particles. Uses GL_QUADS
# primitive.
#
# On entry: atomic - Pointer to RpAtomic.
#
# ptankGlobal - Pointer to RpPTankData.
#
# actPCount - RwInt32 containing the actual particle count.
#
# On exit : RwBool, TRUE if successful, FALSE otherwise.
# ---------------------------------------------------------------------
RwBool: "static" = None
openglPTankRenderCB( RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount )
    geometry: "RpGeometry" = None

    geomFlags: "RpGeometryFlag" = None

    stride: "RwUInt32" = None

    material: "RpMaterial" = None

    matColor: "RwRGBA" = None

    srcBlend: "RwBlendFunction" = None

    dstBlend: "RwBlendFunction" = None


    RWFUNCTION( RWSTRING( "openglPTankRenderCB" ) )

    RWASSERT( None != atomic )
    RWASSERT( None != ptankGlobal )

    geometry = RpAtomicGetGeometry( atomic )
    RWASSERT( None != geometry)

    geomFlags = RpGeometryGetFlags( geometry )

    # calculate the vertex stride
    stride = len(RwV3d)
    if 0 != (geomFlags & rxGEOMETRY_NORMALS):
        stride += len(RwV3d)
    if 0 != (geomFlags & rxGEOMETRY_PRELIT):
        stride += len(RwRGBA)
    if 0 != (geomFlags & rxGEOMETRY_TEXTURED):
        stride += len(RwTexCoords)

    material = RpGeometryGetMaterial( geometry, 0 )
    RWASSERT( None != material )

    matColor = RpMaterialGetColor( material )
    RWASSERT( None != matColor )

    _rxOpenGLDefaultAllInOneAtomicLightingCB( atomic )

    if False != RwOpenGLIsEnabled( rwGL_LIGHTING ):
        # set up the material properties
        RpOpenGLWorldSetMaterialProperties( material, geomFlags )
    else:
        RwOpenGLDisable( rwGL_COLOR_MATERIAL )
        if 0 == (geomFlags & rxGEOMETRY_PRELIT):
            color: "RwUInt32" = None


            # unlit but prelit geometry
            color = OPENGLRGBATOCOLOR( &(ptankGlobal.cColor) )
            glColor4ubv( (const GLubyte *)&color )

    if 0 != (geomFlags & rxGEOMETRY_TEXTURED):
        RwOpenGLSetTexture( RpMaterialGetTexture( material ) )
    else:
        RwOpenGLSetTexture( None )

    if False != ptankGlobal.vertexAlphaBlend:
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, True )

        _rwOpenGLGetRenderState( rwRENDERSTATESRCBLEND, (void *)&srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, (ptankGlobal.srcBlend) )

        _rwOpenGLGetRenderState( rwRENDERSTATEDESTBLEND, (void *)&dstBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, (ptankGlobal.dstBlend) )
    else:
        _rwOpenGLSetRenderState( rwRENDERSTATEVERTEXALPHAENABLE, False )

    # render
    if True:  # scoped block (python does not have those, so here is an if)
        MaxVerticesPacket = (0xffff & (~4))

        numVertices: "RwInt32" = None

        firstVertex: "RwUInt32" = None

        vertexMem: "RwUInt8" = None


        numVertices = actPCount * 4
        firstVertex = 0
        vertexMem = openglPTankVertexData

        # set up client state pointers
        RwOpenGLVASetPosition( 3, GL_FLOAT, stride, vertexMem )
        vertexMem += len(RwV3d)

        if 0 != (geomFlags & rxGEOMETRY_NORMALS):
            RwOpenGLVASetNormal( True, GL_FLOAT, stride, vertexMem )
            vertexMem += len(RwV3d)
        else:
            RwOpenGLVADisableNormal()

        if 0 != (geomFlags & rxGEOMETRY_PRELIT):
            RwOpenGLVASetColor( True, ((False == ptankGlobal.vertexAlphaBlend) ? 3 : 4), GL_UNSIGNED_BYTE, stride, vertexMem )
            vertexMem += len(RwRGBA)
        else:
            RwOpenGLVADisableColor()

        if 0 != (geomFlags & rxGEOMETRY_TEXTURED):
            RwOpenGLVASetTexCoord( True, 2, GL_FLOAT, stride, vertexMem )
            vertexMem += len(RwTexCoords)
        else:
            RwOpenGLVADisableTexCoord( 0 )

        while 1:
            # draw the quads
            if numVertices <= MaxVerticesPacket:
                glDrawArrays( GL_QUADS, firstVertex, numVertices )

                # #if defined(RWMETRICS)  (preprocessor? i barely know her)
                RWSRCGLOBAL(metrics).numProcTriangles += numVertices / 2
                # #endif /* defined(RWMETRICS) */

                break
            else:
                glDrawArrays( GL_QUADS, firstVertex, MaxVerticesPacket )

                numVertices -= MaxVerticesPacket
                firstVertex += MaxVerticesPacket

                # #if defined(RWMETRICS)
                RWSRCGLOBAL(metrics).numProcTriangles += MaxVerticesPacket / 2
                # #endif /* defined(RWMETRICS) */

    if False != ptankGlobal.vertexAlphaBlend:
        _rwOpenGLSetRenderState( rwRENDERSTATESRCBLEND, srcBlend )
        _rwOpenGLSetRenderState( rwRENDERSTATEDESTBLEND, dstBlend )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: openglPTankInsSetup
#
# Purpose : OpenGL custom instance setup function. Used to create/prepare
# vertex arrays ready for general instancing.
#
# On entry: data - Pointer to RpPTANKInstanceSetupData.
#
# atomic - Pointer to RpAtomic.
#
# ptankGlobal - Pointer to RpPTankData.
#
# actPCount - RwInt32 containing the actual particle count.
#
# instFlags - RwUInt32 containing instance flags.
# (not used.)
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglPTankInsSetup( RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 __RWUNUSED__ instFlags )
    numVertices: "RwInt32" = None

    geometry: "RpGeometry" = None

    geomFlags: "RpGeometryFlag" = None

    material: "RpMaterial" = None

    camera: "RwCamera" = None

    cameraFrame: "RwFrame" = None

    cameraLTM: "RwMatrix" = None

    stride: "RwUInt32" = None

    right: "RwV3d" = None

    up: "RwV3d" = None

    vertexArraySize: "RwUInt32" = None

    lastVertexArraySize = 0xFFFFFFFF

    offset: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "openglPTankInsSetup" ) )

    RWASSERT( None != data )
    RWASSERT( None != atomic )
    RWASSERT( None != ptankGlobal )
    RWASSERT( False != RpAtomicIsPTank(atomic) )

    numVertices = actPCount * 4

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT( None != geometry )

    geomFlags = RpGeometryGetFlags(geometry)

    material = RpGeometryGetMaterial( geometry, 0 )
    RWASSERT( None != material )

    if None != material.texture:
        if 0 == (geomFlags & rpGEOMETRYTEXTURED):
            geomFlags |= rpGEOMETRYTEXTURED
            RpGeometrySetFlags( geometry, geomFlags )
    else:
        if 0 != (geomFlags & rpGEOMETRYTEXTURED):
            geomFlags &= ~rpGEOMETRYTEXTURED
            RpGeometrySetFlags( geometry, geomFlags )

    # current camera LTM
    camera = RWSRCGLOBAL( curCamera )
    RWASSERT( None != camera )

    cameraFrame = RwCameraGetFrame( camera )
    RWASSERT( None != cameraFrame )

    cameraLTM = RwFrameGetLTM( cameraFrame )
    RWASSERT( None != cameraLTM )

    # calculate the vertex stride

    # positions
    stride = len(RwV3d)
    data.instancePositions = True

    # normals
    if 0 != (geomFlags & rpGEOMETRYNORMALS):
        stride += len(RwV3d)
        data.instanceNormals = True

    # prelight
    if 0 != (geomFlags & rpGEOMETRYPRELIT):
        stride += len(RwRGBA)
        data.instanceColors = True

    # texture coordinates
    if 0 != (geomFlags & rpGEOMETRYTEXTURED):
        stride += len(RwTexCoords)
        data.instanceUVs = True

    # set up the right and up vectors
    right = data.right
    up = data.up

    if 0 != (ptankGlobal.format.dataFlags & rpPTANKDFLAGCNSMATRIX):
        RwV3dAssign( right, RwMatrixGetRight( ptankGlobal.cMatrix ) )
        RwV3dAssign( up, RwMatrixGetUp( ptankGlobal.cMatrix ) )
    elif 0 != (ptankGlobal.format.dataFlags & rpPTANKDFLAGCNS2DROTATE):
        rightCamera: "RwV3d" = None
        upCamera: "RwV3d" = None

        sinA: "RwReal" = None
        cosA: "RwReal" = None

        rightCamera.x = -cameraLTM.right.x
        rightCamera.y = -cameraLTM.right.y
        rightCamera.z = -cameraLTM.right.z

        upCamera.x = cameraLTM.up.x
        upCamera.y = cameraLTM.up.y
        upCamera.z = cameraLTM.up.z

        SinCos( ptankGlobal.cRotate, sinA, cosA )

        # calculate world space size vectors
        right.x = (+ cosA) * rightCamera.x + (- sinA) * upCamera.x
        right.y = (+ cosA) * rightCamera.y + (- sinA) * upCamera.y
        right.z = (+ cosA) * rightCamera.z + (- sinA) * upCamera.z

        up.x = (+ sinA) * rightCamera.x + (+ cosA) * upCamera.x
        up.y = (+ sinA) * rightCamera.y + (+ cosA) * upCamera.y
        up.z = (+ sinA) * rightCamera.z + (+ cosA) * upCamera.z
    else:
        right.x = -cameraLTM.right.x
        right.y = -cameraLTM.right.y
        right.z = -cameraLTM.right.z

        up.x = cameraLTM.up.x
        up.y = cameraLTM.up.y
        up.z = cameraLTM.up.z

    vertexArraySize = stride * numVertices

    # allocate a vertex array
    if _rwOpenGLVertexHeapAvailable():
        if None != openglPTankVertexData:
            _rwOpenGLVertexHeapDynamicDiscard( openglPTankVertexData )

        # don't generate a fence on this block
        openglPTankVertexData = _rwOpenGLVertexHeapDynamicMalloc( vertexArraySize, False )
    # TODO: ATI support
    else:
        if lastVertexArraySize != vertexArraySize:
            if None != openglPTankVertexData:
                RwFree( openglPTankVertexData )
            openglPTankVertexData = RwMalloc( vertexArraySize, rwID_PTANKPLUGIN | rwMEMHINTDUR_EVENT )
            lastVertexArraySize = vertexArraySize

    # set up the vertex output pointers
    if False != data.instancePositions:
        data.positionOut.data = openglPTankVertexData
        data.positionOut.stride = stride
    offset = len(RwV3d)

    if False != data.instanceNormals:
        data.normalsOut.data = ((openglPTankVertexData) + offset)
        data.normalsOut.stride = stride
    if 0 != (geomFlags & rpGEOMETRYNORMALS):
        offset += len(RwV3d)

    if False != data.instanceColors:
        data.colorsOut.data = ((openglPTankVertexData) + offset)
        data.colorsOut.stride = stride
    if 0 != (geomFlags & rpGEOMETRYPRELIT):
        offset += len(RwRGBA)

    if False != data.instanceUVs:
        data.UVOut.data = ((openglPTankVertexData) + offset)
        data.UVOut.stride = stride

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: SinCos
#
# Purpose : (Fast) sin/cos calculations. Uses assembler if that is available.
#
# On entry: angle - Float containing the angle to take the sin/cos of.
#
# sine - Pointer to float to return sin(angle).
#
# cosine - Pointer to float to return cos(angle).
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "__inline" = None
def SinCos(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("SinCos"))

    # #if defined(NOASM)

    *sine = RwSin(angle)
    *cosine = RwCos(angle)

    # #else /* defined(NOASM) */

    # #if !defined(__GNUC__)
    __asm
        fld dword ptr angle
        fsincos
        mov eax, sine
        mov edx, cosine
        fstp dword ptr [edx]
        fstp dword ptr [eax]
    # #else
    # #error "Cannot handle inline assembly with a GCC compiler"
    # #endif /* !defined(__GNUC__) */

    # #endif /* defined(NOASM) */

    RWRETURNVOID()
