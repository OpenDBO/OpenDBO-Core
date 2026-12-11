# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/baim3doc.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/baim3doc.c` (1563 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# 3D immediate mode support
# Immediate mode is for supplementing the retained mode rendering support
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

#
#
# This is for documentation purposes only, so must be '#if 0'ed out
#

# #if (defined(DOXYGEN))  (preprocessor? i barely know her)

#
# Includes

import stdlib  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)


from drvmodel import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

from baim3doc import *  # noqa: F403 (it is fine)

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex
RwIm2DVertex = RwIm2DVertex

#
# \ingroup rwim2dvertex
# \ref RxVertexIndex
#
# Typedef for a RenderWare Graphics PowerPipe Immediate
# Mode Vertex
RxVertexIndex = RxVertexIndex

#
# \ingroup rwim2dvertex
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex.
RwImVertexIndex = RwImVertexIndex

# ---==* RwIm3DVertex *==---


#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexGetNext
# is used to retrieve the next vertex following
# the specified one in an array of 3D immediate mode vertices.
#
# \param vertex  A pointer to the 3D immediate mode vertex.
#
# \return Returns a pointer to next vertex in the array.
#
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetRGBA
# \see RwIm3DVertexSetU
# \see RwIm3DVertexSetV
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
RwIm3DVertex *
def RwIm3DVertexGetNext(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexGetNext"))

    RWRETURN(False)

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexSetPos is used to define the world space position
# of the specified 3D immediate mode vertex.
#
# \param vertex  A pointer to the 3D immediate mode vertex
# \param worldX  An \ref RwReal value equal to the world space x-coordinate
# \param worldY  An \ref RwReal value equal to the world space y-coordinate
# \param worldZ  An \ref RwReal value equal to the world space z-coordinate.
#
# \return None.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetRGBA
# \see RwIm3DVertexSetU
# \see RwIm3DVertexSetV
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
void
def RwIm3DVertexSetPos(vertex, worldX, worldY, worldZ):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexSetPos"))

    RWRETURNVOID()
#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexGetPos
# is used to get the position of the specified
# 3D immediate mode vertex.
#
# \param vertex  A pointer to the 3D immediate mode vertex.
#
# \return Returns a pointer to an \ref RwV3d value describing the vertex's position.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetRGBA
# \see RwIm3DVertexSetV
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
RwV3d *
def RwIm3DVertexGetPos(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexGetPos"))

    RWRETURN(None)

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexSetU
# is used to define the texture u-coordinate of
# the specified 3D immediate mode vertex.
#
# \param vertex  A pointer to the 3D immediate mode vertex
# \param u  An \ref RwReal value equal to the texture u-coordinate.
#
# \return None.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetRGBA
# \see RwIm3DVertexSetV
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
void
def RwIm3DVertexSetU(vertex, u):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexSetU"))

    RWRETURNVOID()

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexSetV
# is used to define the texture v-coordinate of
# the specified 3D immediate mode vertex.
#
# \param vertex  A pointer to the 3D immediate mode vertex
# \param v  An \ref RwReal value equal to the texture v-coordinate.
#
# \return None.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetRGBA
# \see RwIm3DVertexSetU
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
void
def RwIm3DVertexSetV(vertex, v):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexSetV"))

    RWRETURNVOID()

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexSetNormal
# is used to define the normal of
# the specified 3D immediate mode vertex.
#
# \param vertex  A pointer to the 3D immediate mode vertex
# \param x  An \ref RwReal value equal to the x-coordinate of the normal
# \param y  An \ref RwReal value equal to the y-coordinate of the normal
# \param z  An \ref RwReal value equal to the z-coordinate of the normal.
#
# \return None.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetRGBA
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
void
def RwIm3DVertexSetNormal(vertex, x, y, z):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexSetNormal"))

    RWRETURNVOID()

#
# \ingroup rwim3dvertex
# \ref RwIm3DVertexSetRGBA
# is used to define the RGBA color of
# the specified 3D immediate mode vertex. Each color component is specified
# as an integer in the range 0 to 255.
#
# \param vertex  A pointer to the 3D immediate mode vertex
# \param red    An \ref RwUInt8 value equal to the color's red component
# \param green  An \ref RwUInt8 value equal to the color's green component
# \param blue   An \ref RwUInt8 value equal to the color's blue component
# \param alpha  An \ref RwUInt8 value equal to the color's alpha component.
#
# \return None.
#
# \see RwIm3DVertexGetNext
# \see RwIm3DVertexSetPos
# \see RwIm3DVertexSetU
# \see RwIm3DVertexSetV
# \see RwIm3DGetRenderPipeline
# \see RwIm3DTransform
# \see RwIm3DRenderLine
# \see RwIm3DRenderTriangle
# \see RwIm3DRenderIndexedPrimitive
# \see RwRenderStateGet
#
void
def RwIm3DVertexSetRGBA(vertex, red, green, blue, alpha):
    RWAPIFUNCTION(RWSTRING("RwIm3DVertexSetRGBA"))

    RWRETURNVOID()



# ---==* RWCAMERAVERTEX *==---


#
# \ingroup rwcameravertex
# \page rwcameravertexoverview RwCameraVertex Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection cameravertexoverview Overview
#
# An array of Camera Vertices is generated by the rendering pipeline's transformation
# and lighting stages. They represent the final, transformed vertices that are sent
# to the 3D graphics hardware. On platforms with software transform and lighting pipelines,
# the RwCameraVertex API provides a mechanism for accessing these vertices.
#
# \subsection clipflags ClipFlags
#
# Although the 'ClipFlags' datatype itself is not exposed, the RwCameraVertexGetClipFlags()
# function can be used as a simple boolean test to check if a vertex has been clipped.
# If the value returned is zero, the vertex is not clipped.
#
# \warning
#
# The RwCameraVertex API should NOT be used on platforms that support hardware transform
# and lighting.

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetQuantity
# is used to determine the number of
# camera vertices produced as a result of executing the rendering pipeline.
#
# \return Returns an \ref RwInt32 value equal to the number of camera vertices.
#
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwInt32
def RwCameraVertexGetQuantity():
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetQuantity"))

    RWRETURN(0)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGet
# is used to retrieve the camera vertex
# corresponding to the given array index.
#
# \param index  An \ref RwInt32 value equal to the index of the camera vertex.
#
# \return Returns a pointer to the camera vertex.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwCameraVertex *
def RwCameraVertexGet(index):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGet"))

    RWRETURN(None)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetNext
# is used to retrieve the next vertex following
# the specified one in the array of camera vertices.
#
# \param vertex  A pointer to the camera vertex.
#
# \return Returns a pointer to the next camera vertex.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwCameraVertex *
def RwCameraVertexGetNext(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetNext"))

    RWRETURN(None)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetClipFlags
# is used to retrieve the view frustum
# clip flags for the specified camera vertex. Note the clip flags are only
# valid after passing through the transform stage of the rendering pipeline.
# The clip flags are returned packed into an RwUInt8 value.
#
# \param vertex  A pointer to the camera vertex.
#
# \return Returns an \ref RwUInt8 value equal to the view
# frustum clip flags of the camera vertex.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwUInt8
def RwCameraVertexGetClipFlags(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetClipFlags"))

    RWRETURN(0)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexSetCameraPos
# is used to define the camera space
# position of the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex
# \param pos  A pointer to an \ref RwV3d value equal to the vertex camera position.
#
# \return None.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
void
def RwCameraVertexSetCameraPos(vertex, pos):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexSetCameraPos"))

    RWRETURNVOID()

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetCameraPos
# is used to retrieve the camera space
# position of the specified camera vertex.
#
# \param vertex  A pointer to a camera vertex.
#
# \return Returns a pointer to an \ref RwV3d value equal to the camera space
# position of the vertex.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwV3d *
def RwCameraVertexGetCameraPos(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetCameraPos"))

    RWRETURN(None)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexSetU
# is used to define the texture
# u-coordinate of the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex
# \param u  An \ref RwReal value equal to the texture u-coordinate.
#
# \return None.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
void
def RwCameraVertexSetU(vertex, u):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexSetU"))

    RWRETURNVOID()

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetU
# is used to retrieve the texture u-coordinate
# of the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex.
#
# \return Returns an \ref RwReal value equal to the texture u-coordinate.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwReal
def RwCameraVertexGetU(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetU"))

    RWRETURN(((0.0)))

#
# \ingroup rwcameravertex
# \ref RwCameraVertexSetV
# is used to define the texture
# v-coordinate of the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex
# \param v  An \ref RwReal value equal to the texture v-coordinate.
#
# \return None.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
void
def RwCameraVertexSetV(vertex, v):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexSetV"))

    RWRETURNVOID()

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetV
# is used to retrieve the texture v-coordinate
# of the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex.
#
# \return Returns an \ref RwReal value equal to the texture v-coordinate.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#
RwReal
def RwCameraVertexGetV(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetV"))

    RWRETURN((RwReal) 0)

#
# \ingroup rwcameravertex
# \ref RwCameraVertexSetRGBA
# is used to define the RGBA color of
# the specified camera vertex.
#
# \param vertex  A pointer to the camera vertex
# \param red  An \ref RwReal value equal to the color's red component
# \param green  An \ref RwReal value equal to the color's green component
# \param blue  An \ref RwReal value equal to the color's blue component
# \param alpha  An \ref RwReal value equal to the color's alpha component.
#
# \return None.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexAddRGBA
# \see RwCameraVertexGetRGBA
#

void
def RwCameraVertexSetRGBA(vertex, red, green, blue, alpha):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexSetRGBA"))

    RWRETURNVOID()

#
# \ingroup rwcameravertex
# \ref RwCameraVertexAddRGBA
# is used to increment the RGBA color of
# the specified camera vertex by the given components.
#
# \param vertex  A pointer to the camera vertex
# \param red  An \ref RwReal value equal to the red component
# \param green  An \ref RwReal value equal to the green component
# \param blue  An \ref RwReal value equal to the blue component
# \param alpha  An \ref RwReal value equal to the alpha component.
#
# \return None.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexGetRGBA

void
def RwCameraVertexAddRGBA(vertex, red, green, blue, alpha):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexAddRGBA"))

    RWRETURNVOID()

#
# \ingroup rwcameravertex
# \ref RwCameraVertexGetRGBA
# is used to retrieve the color of the
# specified camera vertex.
#
# \param vertex  A pointer to the camera vertex.
#
# \return Returns a pointer to an \ref RwRGBAReal value equal to the color of the
# vertex.
#
# \see RwCameraVertexGetQuantity
# \see RwCameraVertexGet
# \see RwCameraVertexGetNext
# \see RwCameraVertexGetClipFlags
# \see RwCameraVertexSetCameraPos
# \see RwCameraVertexGetCameraPos
# \see RwCameraVertexSetU
# \see RwCameraVertexGetU
# \see RwCameraVertexSetV
# \see RwCameraVertexGetV
# \see RwCameraVertexSetRGBA
# \see RwCameraVertexAddRGBA
#
RwRGBAReal *
def RwCameraVertexGetRGBA(vertex):
    RWAPIFUNCTION(RWSTRING("RwCameraVertexGetRGBA"))

    RWRETURN(None)



# ---==* RwIm2DCameraVertex *==---





#
# \ingroup rwim2dcameravertex
# \ref RwIm2DCameraVertexSetU
# is used to define the texture u-coordinate
# of the specified device and corresponding camera vertices.
#
# \param devvert  A pointer to the device vertex
# \param camvert  A pointer to the camera vertex
# \param u  An \ref RwReal value equal to the texture u-coordinate
# \param reciprocalZ  An \ref RwReal value equal to the
# reciprocal z-coordinate (for perspective correction purposes).
#
# \return None.
#
# \see RwIm2DCameraVertexSetV
# \see RwIm2DVertexSetU
# \see RwIm2DVertexSetV
# \see RwCameraVertexSetU
# \see RwCameraVertexSetV
void
def RwIm2DCameraVertexSetU(devvert, camvert, u, reciprocalZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DCameraVertexSetU"))

    RWRETURNVOID()

#
# \ingroup rwim2dcameravertex
# \ref RwIm2DCameraVertexSetV
# is used to define the texture v-coordinate
# of the specified device and corresponding camera vertices.
#
# \param devvert  A pointer to the device vertex
# \param camvert  A pointer to the camera vertex
# \param v  An \ref RwReal value equal to the texture v-coordinate
# \param reciprocalZ  An \ref RwReal value equal to the reciprocal z-coordinate (for perspective
# correction purposes).
#
# \return None.
#
# \see RwIm2DCameraVertexSetU
# \see RwIm2DVertexSetU
# \see RwIm2DVertexSetV
# \see RwCameraVertexSetV
# \see RwCameraVertexSetU
void
def RwIm2DCameraVertexSetV(devvert, camvert, v, reciprocalZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DCameraVertexSetV"))

    RWRETURNVOID()



# ---==* RwIm2DVertex *==---


#
# \ingroup rwim2dvertex
# \page rwim2dvertexoverview RwIm2DVertex Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection im2dvertexoverview Overview
#
# While rendering 2D Immediate Mode geometry, a set of
# RwIm2DVertex objects is produced.
# The functions documented here are exposed to allow access to
# these vertices.
# The vertices have been transformed to device space.
#


RwInt32
def RwIm2DVertexGetQuantity():
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetQuantity"))

    RWRETURN(0)

RwIm2DVertex *
def RwIm2DVertexGet(index):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGet"))

    RWRETURN(None)

RwIm2DVertex *
def RwIm2DVertexGetNext(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetNext"))

    RWRETURN(None)

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetCameraX
# is used to define the camera x-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param cameraX  An \ref RwReal value equal to the camera x-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
#
void
def RwIm2DVertexSetCameraX(vertex, cameraX):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetCameraX"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetCameraY
# is used to define the camera y-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param cameraY  An \ref RwReal value equal to the camera y-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
#
void
def RwIm2DVertexSetCameraY(vertex, cameraY):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetCameraY"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetCameraZ
# is used to define the camera z-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param cameraZ  An \ref RwReal value equal to the camera z-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
#
void
def RwIm2DVertexSetCameraZ(vertex, cameraZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetCameraZ"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetRecipCameraZ
# is used to define the reciprocal of
# the camera z-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param reciprocalZ  An \ref RwReal value equal to the reciprocal camera z-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
#
void
def RwIm2DVertexSetRecipCameraZ(vertex, reciprocalZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetRecipCameraZ"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetCameraX
# is used to retrieve the camera x-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the immediate mode 2D vertex.
#
# \return Returns an \ref RwReal value equal to the camera x-coordinate.
#
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
#
RwReal
def RwIm2DVertexGetCameraX(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetCameraX"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetCameraY
# is used to retrieve the camera y-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the camera y-coordinate.
#
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexGetRecipCameraZ
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
#
RwReal
def RwIm2DVertexGetCameraY(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetCameraY"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetCameraZ
# is used to retrieve the camera
# z-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the camera z-coordinate.
#
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetRecipCameraZ
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
#
RwReal
def RwIm2DVertexGetCameraZ(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetCameraZ"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetRecipCameraZ
# is used to retrieve the reciprocal
# camera z-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the reciprocal camera z-coordinate.
#
# \see RwIm2DVertexGetCameraX
# \see RwIm2DVertexGetCameraY
# \see RwIm2DVertexGetCameraZ
# \see RwIm2DVertexSetCameraX
# \see RwIm2DVertexSetCameraY
# \see RwIm2DVertexSetCameraZ
# \see RwIm2DVertexSetRecipCameraZ
#
RwReal
def RwIm2DVertexGetRecipCameraZ(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetRecipCameraZ"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetScreenX
# is used to define the screen x-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param screenX  An \ref RwReal value equal to the screen x-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetScreenY
# \see RwIm2DVertexSetScreenZ
# \see RwIm2DVertexGetScreenX
# \see RwIm2DVertexGetScreenY
# \see RwIm2DVertexGetScreenZ
#
void
def RwIm2DVertexSetScreenX(vertex, screenX):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetScreenX"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetScreenY
# is used to define the screen y-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param screenY  An \ref RwReal value equal to the screen y-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetScreenX
# \see RwIm2DVertexSetScreenZ
# \see RwIm2DVertexGetScreenX
# \see RwIm2DVertexGetScreenY
# \see RwIm2DVertexGetScreenZ
#
void
def RwIm2DVertexSetScreenY(vertex, screenY):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetScreenY"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetScreenZ
# is used to define the screen z-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param screenZ  An \ref RwReal value equal to the screen z-coordinate.
#
# \return None.
#
# \see RwIm2DVertexSetScreenX
# \see RwIm2DVertexSetScreenY
# \see RwIm2DVertexGetScreenX
# \see RwIm2DVertexGetScreenY
# \see RwIm2DVertexGetScreenZ
#
void
def RwIm2DVertexSetScreenZ(vertex, screenZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetScreenZ"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetScreenX
# is used to retrieve the screen
# x-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the screen x-coordinate.
#
# \see RwIm2DVertexGetScreenY
# \see RwIm2DVertexGetScreenZ
# \see RwIm2DVertexSetScreenX
# \see RwIm2DVertexSetScreenY
# \see RwIm2DVertexSetScreenZ
#
RwReal
def RwIm2DVertexGetScreenX(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetScreenX"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetScreenY
# is used to retrieve the screen
# y-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the screen y-coordinate.
#
# \see RwIm2DVertexGetScreenX
# \see RwIm2DVertexGetScreenZ
# \see RwIm2DVertexSetScreenX
# \see RwIm2DVertexSetScreenY
# \see RwIm2DVertexSetScreenZ
#
RwReal
def RwIm2DVertexGetScreenY(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetScreenY"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetScreenZ
# is used to retrieve the screen
# z-coordinate of the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the screen z-coordinate.
#
# \see RwIm2DVertexGetScreenX
# \see RwIm2DVertexGetScreenY
# \see RwIm2DVertexSetScreenX
# \see RwIm2DVertexSetScreenY
# \see RwIm2DVertexSetScreenZ
#
RwReal
def RwIm2DVertexGetScreenZ(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetScreenZ"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetU
# is used to define the texture u-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param u  An \ref RwReal value equal to the texture u-coordinate
# \param reciprocalZ  An \ref RwReal value equal to the reciprocal z-coordinate (for perspective
# correction purposes).
#
# \return None.
#
# \see RwIm2DVertexSetV
# \see RwIm2DVertexGetU
# \see RwIm2DVertexGetV
#
void
def RwIm2DVertexSetU(vertex, u, reciprocalZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetU"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetV
# is used to define the texture v-coordinate
# of the specified device vertex.
#
# \param vertex  A pointer to the device vertex
# \param v  An \ref RwReal value equal to the texture v-coordinate
# \param reciprocalZ  An \ref RwReal value equal to the reciprocal z-coordinate (for perspective
# correction purposes).
#
# \return None.
#
# \see RwIm2DVertexSetU
# \see RwIm2DVertexGetU
# \see RwIm2DVertexGetV
#
void
def RwIm2DVertexSetV(vertex, v, reciprocalZ):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetV"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetU
# is used to retrieve the texture u-coordinate of
# the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the texture u-coordinate.
#
# \see RwIm2DVertexGetV
# \see RwIm2DVertexSetU
# \see RwIm2DVertexSetV
#
RwReal
def RwIm2DVertexGetU(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetU"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetV
# is used to retrieve the texture v-coordinate of
# the specified device vertex.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwReal value equal to the texture v-coordinate.
#
# \see RwIm2DVertexGetU
# \see RwIm2DVertexSetU
# \see RwIm2DVertexSetV
#
RwReal
def RwIm2DVertexGetV(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetV"))

    RWRETURN(((0.0)))

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetRealRGBA
# is used to define the RGBA color of
# the specified device vertex. Each color component is specified
# as a real value in the range (RwReal)((0.0)) to (RwReal)((255.0)).
#
# \param vertex  A pointer to the device vertex
# \param red  An \ref RwReal value equal to the color's red component
# \param green  An \ref RwReal value equal to the color's green component
# \param blue  An \ref RwReal value equal to the color's blue component
# \param alpha  An \ref RwReal value equal to the color's alpha component.
#
# \return None.
#
# \see RwIm2DVertexGetRed
# \see RwIm2DVertexGetGreen
# \see RwIm2DVertexGetBlue
# \see RwIm2DVertexGetAlpha
# \see RwIm2DVertexSetIntRGBA
#
void
def RwIm2DVertexSetRealRGBA(vertex, red, green, blue, alpha):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetRealRGBA"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexSetIntRGBA
# is used to define the RGBA color of the
# specified device vertex.  Each color component is specified as an integer
# value in the range 0 to 255.
#
# \ref RwIm2DVertexSetIntRGBA should be used in preference to the related macro,
# \ref RwIm2DVertexSetRealRGBA, if the native hardware stores colors in integer
# format, as it leads to faster execution.
#
# \param vertex  A pointer to the device vertex
# \param red    An \ref RwUInt8 value equal to the color's red component
# \param green  An \ref RwUInt8 value equal to the color's green component
# \param blue   An \ref RwUInt8 value equal to the color's blue component
# \param alpha  An \ref RwUInt8 value equal to the color's alpha component.
#
# \return None.
#
# \see RwIm2DVertexGetRed
# \see RwIm2DVertexGetGreen
# \see RwIm2DVertexGetBlue
# \see RwIm2DVertexGetAlpha
# \see RwIm2DVertexSetRealRGBA
#
void
def RwIm2DVertexSetIntRGBA(vertex, red, green, blue, alpha):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexSetIntRGBA"))

    RWRETURNVOID()

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetRed
# is used to retrieve the red component of the
# color from the specified device vertex. Component colors are
# specified as a value in the range 0 to 255.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwUInt32 value equal to the red component.
#
# \see RwIm2DVertexGetGreen
# \see RwIm2DVertexGetBlue
# \see RwIm2DVertexGetAlpha
# \see RwIm2DVertexSetRealRGBA
# \see RwIm2DVertexSetIntRGBA
#
RwUInt32
def RwIm2DVertexGetRed(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetRed"))

    RWRETURN(0)

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetGreen
# is used to retrieve the green component of the
# color from the specified device vertex. Component colors are
# specified as a value in the range 0 to 255.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwUInt32 value equal to the green component.
#
# \see RwIm2DVertexGetRed
# \see RwIm2DVertexGetBlue
# \see RwIm2DVertexGetAlpha
# \see RwIm2DVertexSetRealRGBA
# \see RwIm2DVertexSetIntRGBA
#
RwUInt32
def RwIm2DVertexGetGreen(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetGreen"))

    RWRETURN(0)

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetBlue
# is used to retrieve the blue component of the
# color from the specified device vertex. Component colors are
# specified as a value in the range 0 to 255.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwUInt32 value equal to the blue component.
#
# \see RwIm2DVertexGetRed
# \see RwIm2DVertexGetGreen
# \see RwIm2DVertexGetAlpha
# \see RwIm2DVertexSetRealRGBA
# \see RwIm2DVertexSetIntRGBA
#
RwUInt32
def RwIm2DVertexGetBlue(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetBlue"))

    RWRETURN(0)

#
# \ingroup rwim2dvertex
# \ref RwIm2DVertexGetAlpha
# is used to retrieve the alpha component of the
# color from the specified device vertex. Component colors are
# specified as a value in the range 0 to 255.
#
# \param vertex  A pointer to the device vertex.
#
# \return Returns an \ref RwUInt32 value equal to the alpha component.
#
# \see RwIm2DVertexGetRed
# \see RwIm2DVertexGetGreen
# \see RwIm2DVertexGetBlue
# \see RwIm2DVertexSetRealRGBA
# \see RwIm2DVertexSetIntRGBA
#
RwUInt32
def RwIm2DVertexGetAlpha(vertex):
    RWAPIFUNCTION(RWSTRING("RwIm2DVertexGetAlpha"))

    RWRETURN(0)

# Overviews

#
# \ingroup rwim3dvertex
# \page rwim3dvertexoverview RwIm3DVertex Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection im3dvertexoverview Overview
#
# While rendering 3D Immediate Mode geometry, a set of RwIm3DVertex objects is produced.
# The functions documented here are exposed to allow access to these vertices. The vertices have
# been transformed and clipped to device space.
#

#
# \ingroup rwim2dcameravertex
# \page rwim2dcameravertexoverview RwIm2DCameraVertex Overview
#
# \par Requirements
# \li \b Headers: rwcore.h
# \li \b Libraries: rwcore.lib
#
# \subsection im2dcameravertexoverview Overview
#
# These two macros are used to set the \ref RwCameraVertex
# texture coordinates together with those of an \ref RwIm2DVertex.
#
# As both vertex types are frequently worked on together, using these macros can
# save some typing. They are defined as follows:
#
# \warning
#
# Do \e not use these macros on platforms with hardware-accelerated transform and lighting stages.
#
# \verbatim
# #define RwIm2DCameraVertexSetU(devvert, camvert, camu, recipz)  \
# MACRO_START                                                 \
# {                                                           \
# RwCameraVertexSetU(camvert, camu);                      \
# RwIm2DVertexSetU(devvert, camu, recipz);                \
# }                                                           \
# MACRO_STOP
# #define RwIm2DCameraVertexSetV(devvert, camvert, camu, recipz)  \
# MACRO_START                                                 \
# {                                                           \
# RwCameraVertexSetV(camvert, camu);                      \
# RwIm2DVertexSetV(devvert, camu, recipz);                \
# }                                                           \
# MACRO_STOP
# \endverbatim
#

# #endif /* (defined(DOXYGEN)) */
