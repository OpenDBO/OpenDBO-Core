# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/generic/genericedgerender.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/generic/genericedgerender.c` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from genericedgerender import *  # noqa: F403 (it is fine)

# Generic 3D immediate mode wrapper for edge rendering
_rpToonGenericVertexBuffer = None


void
_rpToonScreenSpaceProjectionInit(ScreenSpaceProjection *projection, const RwMatrix *transform)
    invCamLTM: "RwMatrix" = None
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None

    RWFUNCTION(RWSTRING("_rpToonScreenSpaceProjectionInit"))

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    RwMatrixInvert( invCamLTM, RwFrameGetLTM(cameraFrame))

    RwMatrixMultiply( projection.matrix, transform, invCamLTM )

    RWRETURNVOID()

void
_rpToonGenericEdgeRenderInit(void)
    RWFUNCTION(RWSTRING("_rpToonGenericEdgeRenderInit"))

    _rpToonGenericVertexBuffer = (RwIm3DVertex *)
    RwMalloc(len(RwIm3DVertex) * RPTOON_MAX_VERTICES, rwID_TOONPLUGIN | rwMEMHINTDUR_GLOBAL)
    RWASSERT((_rpToonGenericVertexBuffer!=0) and "RwMalloc failed")
    RWRETURNVOID()

void
_rpToonGenericEdgeRenderClean(void)
    RWFUNCTION(RWSTRING("_rpToonGenericEdgeRenderClean"))
    RwFree(_rpToonGenericVertexBuffer)
    RWRETURNVOID()

# #if (0)  (preprocessor? i barely know her)
oldShadeMode: "RwUInt32" = None
oldSrcBlend: "RwUInt32" = None
oldDstBlend: "RwUInt32" = None
# #endif/*  (0) */

void
_rpToonGenericEdgeRenderPushState(void)

    RWFUNCTION(RWSTRING("_rpToonGenericEdgeRenderPushState"))

    RwRenderStateSet(rwRENDERSTATESHADEMODE, rwSHADEMODEGOURAUD)

    # #ifdef TRANSPARENTEDGES
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE,True)
    # #endif

    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RWRETURNVOID()


void
_rpToonGenericEdgeRenderPopState(void)

    RWFUNCTION(RWSTRING("_rpToonGenericEdgeRenderPopState"))
    RWRETURNVOID()

void
_rpToonGenericEdgeRenderSubmit( RwInt32 numVerts, RwPrimitiveType primType )
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None

    RWFUNCTION(RWSTRING("_rpToonGenericEdgeRenderSubmit"))

    if numVerts == 0:
        # early out to avoid crashing driver
        RWRETURNVOID()

    RWASSERT(numVerts < RPTOON_MAX_VERTICES)

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    #
    # We're submitting vertices in camera space, but im3d will try and transform them again, so cancel it out
    if RwIm3DTransform( _rpToonGenericVertexBuffer, numVerts, RwFrameGetLTM(cameraFrame), rwIM3D_ALLOPAQUE):
        RwIm3DRenderPrimitive(primType)

        RwIm3DEnd()

    RWRETURNVOID()

void
ScreenSpaceProjectionProjectPoint(RwV2d *v0p, /* projected x & y */ RwV3d *v0, /* camera space x,y & z */ const ScreenSpaceProjection *projection, const RwV3d *point) /* source point in object space */
    oov0z: "RwReal" = None


    RWFUNCTION( RWSTRING( "ScreenSpaceProjectionProjectPoint" ) )

    RwV3dTransformPoint(v0, point, projection.matrix)

    oov0z = 1.0 / v0.z
    v0p.x = v0.x * oov0z
    v0p.y = v0.y * oov0z

    RWRETURNVOID()

# Computes perspective scale factor per vertex given camera space z value & precomputed coefficients
RwReal
_rpToonComputePerspectiveScale(const RpToonInk *ink, RwReal camSpaceZ)
    RWFUNCTION(RWSTRING("_rpToonComputePerspectiveScale"))
    RWASSERT(ink)
    RWRETURN(ink.perspectiveScale_a + ink.perspectiveScale_b * (camSpaceZ - ink.perspectiveScale_zMin) )

# project a 2D vertex back to 3D
void
def BackProject(vertex):
    RWFUNCTION( RWSTRING( "BackProject" ) )

    vertex.x *= vertex.z
    vertex.y *= vertex.z

    RWRETURNVOID()

RwIm3DVertex *
_rpToonGenericEdgeRenderAppendIm3dQuad(RwIm3DVertex *ptr, const RwV3d *v0p, const RwV3d *v1p, const RwV3d *v2p, const RwV3d *v3p, RwRGBA color)
    RWFUNCTION( RWSTRING( "_rpToonGenericEdgeRenderAppendIm3dQuad" ) )

    RwIm3DVertexSetPos(ptr, v0p.x, v0p.y, v0p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1
    RwIm3DVertexSetPos(ptr, v1p.x, v1p.y, v1p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1
    RwIm3DVertexSetPos(ptr, v2p.x, v2p.y, v2p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1
    RwIm3DVertexSetPos(ptr, v1p.x, v1p.y, v1p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1
    RwIm3DVertexSetPos(ptr, v3p.x, v3p.y, v3p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1
    RwIm3DVertexSetPos(ptr, v2p.x, v2p.y, v2p.z )
    RwIm3DVertexSetRGBA(ptr, color.red, color.green, color.blue, color.alpha)
    ptr += 1

    RWRETURN( ptr )
