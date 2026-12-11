# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d8/effectPipesD3D8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d8/effectPipesD3D8.c` (2888 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ----------------------------------------------------------------------
# *
# Module  :                                                            *
# *
# Purpose :                                                            *
# *
# FX      :                                                            *
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# -   Includes                                                         -*
# ----------------------------------------------------------------------

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

# ==== D3D8 includes ====
import d3d8  # surely this is on PyPI

# ==== RW libs includes ====
from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI

from matfx import *  # noqa: F403 (it is fine)
from matfxplatform import *  # noqa: F403 (it is fine)
from effectpipes import *  # noqa: F403 (it is fine)

from BumpMapPShader import *  # noqa: F403 (it is fine)
from EnvMapPShader import *  # noqa: F403 (it is fine)
from EnvMapNoBaseTexturePShader import *  # noqa: F403 (it is fine)
from BumpEnvMapPShader import *  # noqa: F403 (it is fine)
from BumpModulatedEnvMapPShader import *  # noqa: F403 (it is fine)
from BumpModulatedEnvMapNoAlphaPShader import *  # noqa: F403 (it is fine)

#
# \ingroup rpmatfxd3d8
# \page rpmatfxd3d8overview D3D8 RpMatFX Overview
#
# The \ref rpmatfx plugin functions correctly under RWD3D8. In addition, RWD3D8 now takes
# care of the type and position of lights when rendering bump maps.
#
# \ref rpmatfx will also detect if the video hardware supports pixel and vertex shaders.
# If found, pixel shaders are used to increase efficiency of the rendering.
#
# When using the environment map effect with a non-opaque base texture, RpMatFX on D3D8 is forced
# to use dual pass to achieve the desired result. To enable multitexturing but getting different
# results, you need to enable the use of the frame buffer alpha through the functions
# \ref RpMatFXMaterialSetEnvMapFrameBufferAlpha and \ref RpMatFXMaterialSetupEnvMap.
#
# RWD3D8 always tries to use multitexturing when possible but, due to a limitation
# of the D3D8 API, only one palette is active when rendering. That
# means we need to render the effect in two passes when two or more palettized textures
# are used in that effect.
# We highly recommend you do not use palettized textures at all,
# use \ref compressedtextures instead.
#
# If you want to use \ref compressedtextures with the bump mapping effect, you
# need to encode the bumpmap into the alpha channel of the base texture, and to
# pass NULL as the bump texture parameter to the functions
# \ref RpMatFXMaterialSetupBumpMap or \ref RpMatFXMaterialSetBumpMapTexture.
#

BUMPMAP_FVF = True
(D3DFVF_XYZ | \ D3DFVF_NORMAL | \ D3DFVF_DIFFUSE | \ D3DFVF_TEX2 | \ D3DFVF_TEXCOORDSIZE2(0) | \ D3DFVF_TEXCOORDSIZE2(1))

# ===========================================================================
# --- Public Global Variables -----------------------------------------------*
# ===========================================================================

# I'm including that here to not add the "d3d8.h" header to the effectPipesD3D8.h
_RwD3DDevice: "LPDIRECT3DDEVICE8" = None

# ----------------------------------------------------------------------
# -   Local Types                                                      -*
# ----------------------------------------------------------------------

RxD3D8BumpMapVertex = struct _rxD3D8BumpMapVertex
@dataclass  # was a struct
class _rxD3D8BumpMapVertex:
    self.position: "RwV3d" = None
    self.normal: "RwV3d" = None
    self.color: "RwUInt32" = None
    self.texcoords1: "RwTexCoords" = None
    self.texcoords2: "RwTexCoords" = None

# ----------------------------------------------------------------------
# -   Local/static Globals                                             -*
# ----------------------------------------------------------------------

MatFXAtomicPipe = None,
*MatFXWorldSectorPipe = None

BumpMapPixelShader = 0

EnvMapPixelShader = 0
EnvMapNoBaseTexturePixelShader = 0

BumpEnvMapPixelShader = 0

BumpModulatedEnvMapPixelShader = 0
BumpModulatedEnvMapNoAlphaPixelShader = 0

VideoCardSupportsMultitexture = False
VideoCardSupportsMultiplyAdd = False
VideoCardSupportsModulate2X = False
VideoCardSupportsDiffuseInStage0 = False
VideoCardMaxTextureBlendStages = 0

NeedToValidateModulate2X = True
NeedToValidateDiffuseInStage0 = True

# ----------------------------------------------------------------------
# -   Functions                                                        -*
# ----------------------------------------------------------------------
# 

#
# FrameGetFirstLight
#
# Purpose: Find and return the first light that owns the frame
#
static const RpLight *
def FrameGetFirstLight(frame):
    light = None
    const RwLLLink *current, *next, *end
    objcount = 0

    RWFUNCTION(RWSTRING("FrameGetFirstLight"))

    current = rwLinkListGetFirstLLLink(frame.objectList)
    end = rwLinkListGetTerminator(frame.objectList)

    while current != end:
        object: "RwObject" = None

        next = rwLLLinkGetNext(current)
        object = (const RwObject *)
        rwLLLinkGetConstData(current,RwObjectHasFrame, lFrame)

        if RwObjectGetType(object) == rpLIGHT:
            light = object

            break

        objcount += 1
        current = next

    RWRETURN((light))

#
# CalculatePerturbedUVs
#
RwBool: "static" = None
def CalculatePerturbedUVs(instancedData, bumpVertex):
    bumpMapData = MATFXD3D8BUMPMAPGETDATA(instancedData.material)
    factor = bumpMapData.coef * bumpMapData.invBumpWidth
    bumpFrame = bumpMapData.frame
    i: "RwInt32" = None
    objToWorld: "RwMatrix" = None
    worldToObj: "RwMatrix" = None
    light: "RpLight" = None
    lightPosObj: "RwV3d" = None
    lockedVB: "RwReal" = None
    texCoordsOffset: "RwInt32" = None

    RWFUNCTION(RWSTRING("CalculatePerturbedUVs"))

    if bumpFrame == None:
        bumpFrame = RwCameraGetFrame(RwCameraGetCurrentCamera())
        RWASSERT(bumpFrame)

    # Get light vector
    RwD3D8GetTransform(D3DTS_WORLD, objToWorld)

    RwMatrixInvert(worldToObj, objToWorld)

    light = FrameGetFirstLight(bumpFrame)

    if light != None and (RpLightGetType(light) == rpLIGHTDIRECTIONAL or RpLightGetType(light) == rpLIGHTSPOT or RpLightGetType(light) == rpLIGHTSPOTSOFT):
        lightAt: "RwV3d" = None
        lightAtInv: "RwV3d" = None

        lightAt = RwMatrixGetAt(RwFrameGetLTM(bumpFrame))

        lightAtInv.x = - (lightAt.x)
        lightAtInv.y = - (lightAt.y)
        lightAtInv.z = - (lightAt.z)

        RwV3dTransformVector(lightPosObj, lightAtInv, worldToObj)
    else:
        lightPos: "RwV3d" = None

        lightPos = RwMatrixGetPos(RwFrameGetLTM(bumpFrame))

        RwV3dTransformPoint(lightPosObj, lightPos, worldToObj)

    # Calculates the texture coords offset
    texCoordsOffset = 3

    if instancedData.vertexShader & D3DFVF_NORMAL:
        texCoordsOffset += 3

    if instancedData.vertexShader & D3DFVF_DIFFUSE:
        texCoordsOffset += 1

    # Get pointer to the verter information
    if SUCCEEDED(IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, instancedData.numVertices * instancedData.stride, (RwUInt8 **)&lockedVB, D3DLOCK_NOSYSLOCK)):
        # Process vertex
        if instancedData.indexBuffer:
            processedFlags: "RwUInt8" = None
            maxIndex: "RwInt32" = None
            inds: "RxVertexIndex" = None

            processedFlags = RwMalloc(instancedData.numVertices, rwID_MATERIALEFFECTSPLUGIN | rwMEMHINTDUR_FUNCTION)
            memset(processedFlags, 0, instancedData.numVertices)

            maxIndex = instancedData.numIndices

            # Get pointer to the index information
            IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, instancedData.numIndices * len(RwUInt16), (RwUInt8 **)&inds, D3DLOCK_NOSYSLOCK)

            for i in range(0, maxIndex):
                if processedFlags[inds[i]] == False:
                    vert1 = None
                    vert2 = None
                    vert3 = None
                    RwV3d b, t, n, temp1, temp2, l
                    unused: "RwReal" = None

                    if instancedData.primType == D3DPT_TRIANGLELIST:
                        vert1 = lockedVB + ((inds[i] * instancedData.stride) / len(RwReal))
                        vert2 = lockedVB + ((inds[((i/3)*3) + (i+1)%3] * instancedData.stride) / len(RwReal))
                        vert3 = lockedVB + ((inds[((i/3)*3) + (i+2)%3] * instancedData.stride) / len(RwReal))
                    elif instancedData.primType == D3DPT_TRIANGLESTRIP:
                        RwInt32 i1, i2, i3
                        i1 = i
                        if i < 2:
                            if i%2:
                                i2 = i + 2
                                i3 = i + 1
                            else:
                                i2 = i + 1
                                i3 = i + 2
                        else:
                            if i%2:
                                i2 = i - 1
                                i3 = i - 2
                            else:
                                i2 = i - 2
                                i3 = i - 1
                        vert1 = lockedVB + ((inds[i1] * instancedData.stride) / len(RwReal))
                        vert2 = lockedVB + ((inds[i2] * instancedData.stride) / len(RwReal))
                        vert3 = lockedVB + ((inds[i3] * instancedData.stride) / len(RwReal))

                    if instancedData.vertexShader & D3DFVF_NORMAL:
                        n.x = vert1[3]
                        n.y = vert1[4]
                        n.z = vert1[5]
                    else:
                        n.x = 0
                        n.y = 0
                        n.z = 0

                    RwV3dSub(l, lightPosObj, vert1)
                    _rwV3dNormalizeMacro(unused, l, l)

                    # Check to see whether the light is behind the triangle
                    if 1:
                        /* RwV3dDotProduct(l, n) > 0.0) */
                        shift: "RwV2d" = None
                        currentBumpVertex: "RxD3D8BumpMapVertex" = None

                        # A nice little algorithm to find the tangent vector
                        RwV3dSub(temp1, vert2, vert1)
                        RwV3dSub(temp2, vert3, vert1)

                        RwV3dScale(temp1, temp1, vert3[texCoordsOffset+1] - vert1[texCoordsOffset+1])
                        RwV3dScale(temp2, temp2, vert2[texCoordsOffset+1] - vert1[texCoordsOffset+1])

                        RwV3dSub(t, temp1, temp2)
                        _rwV3dNormalizeMacro(unused, t, t)
                        RwV3dCrossProduct(b, t, n)

                        #
                        # So now that we have b, t and n, we have the tangent
                        # space coordinate system axes.
                        shift.x = RwV3dDotProduct(t, l)
                        shift.y = RwV3dDotProduct(b, l)

                        currentBumpVertex = &(bumpVertex[inds[i]])

                        currentBumpVertex.position.x = vert1[0]
                        currentBumpVertex.position.y = vert1[1]
                        currentBumpVertex.position.z = vert1[2]

                        if instancedData.vertexShader & D3DFVF_NORMAL:
                            currentBumpVertex.normal.x = vert1[3]
                            currentBumpVertex.normal.y = vert1[4]
                            currentBumpVertex.normal.z = vert1[5]

                            if instancedData.vertexShader & D3DFVF_DIFFUSE:
                                currentBumpVertex.color = *(vert1+6)
                            else:
                                currentBumpVertex.color = 0xffffffff
                        else:
                            currentBumpVertex.normal.x = 0
                            currentBumpVertex.normal.y = 0
                            currentBumpVertex.normal.z = 0

                            if instancedData.vertexShader & D3DFVF_DIFFUSE:
                                currentBumpVertex.color = *(vert1+3)
                            else:
                                currentBumpVertex.color = 0xffffffff

                        currentBumpVertex.texcoords1.u = vert1[texCoordsOffset]
                        currentBumpVertex.texcoords1.v = vert1[texCoordsOffset+1]

                        currentBumpVertex.texcoords2.u = vert1[texCoordsOffset] - (shift.x * factor)
                        currentBumpVertex.texcoords2.v = vert1[texCoordsOffset+1] - (shift.y * factor)

                    processedFlags[inds[i]] = True

            IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

            RwFree(processedFlags)
        else:
            numVerts = instancedData.numVertices

            for i in range(0, numVerts):
                vert1 = None
                vert2 = None
                vert3 = None
                RwV3d b, t, n, temp1, temp2, l
                unused: "RwReal" = None

                if instancedData.primType == D3DPT_TRIANGLELIST:
                    vert1 = lockedVB + ((i * instancedData.stride) / len(RwReal))
                    vert2 = lockedVB + (((((i/3)*3) + (i+1)%3) * instancedData.stride) / len(RwReal))
                    vert3 = lockedVB + (((((i/3)*3) + (i+2)%3) * instancedData.stride) / len(RwReal))
                elif instancedData.primType == D3DPT_TRIANGLESTRIP:
                    RwInt32 i1, i2, i3
                    i1 = i
                    if i < 2:
                        if i%2:
                            i2 = i + 2
                            i3 = i + 1
                        else:
                            i2 = i + 1
                            i3 = i + 2
                    else:
                        if i%2:
                            i2 = i - 1
                            i3 = i - 2
                        else:
                            i2 = i - 2
                            i3 = i - 1
                    vert1 = lockedVB + ((i1 * instancedData.stride) / len(RwReal))
                    vert2 = lockedVB + ((i2 * instancedData.stride) / len(RwReal))
                    vert3 = lockedVB + ((i3 * instancedData.stride) / len(RwReal))

                if instancedData.vertexShader & D3DFVF_NORMAL:
                    n.x = vert1[3]
                    n.y = vert1[4]
                    n.z = vert1[5]
                else:
                    n.x = 0
                    n.y = 0
                    n.z = 0

                RwV3dSub(l, lightPosObj, vert1)
                _rwV3dNormalizeMacro(unused, l, l)

                # Check to see whether the light is behind the triangle
                if 1:
                    /* RwV3dDotProduct(l, n) > 0.0) */
                    shift: "RwV2d" = None
                    currentBumpVertex: "RxD3D8BumpMapVertex" = None

                    # A nice little algorithm to find the tangent vector
                    RwV3dSub(temp1, vert2, vert1)
                    RwV3dSub(temp2, vert3, vert1)

                    RwV3dScale(temp1, temp1, vert3[texCoordsOffset+1] - vert1[texCoordsOffset+1])
                    RwV3dScale(temp2, temp2, vert2[texCoordsOffset+1] - vert1[texCoordsOffset+1])

                    RwV3dSub(t, temp1, temp2)
                    _rwV3dNormalizeMacro(unused, t, t)
                    RwV3dCrossProduct(b, t, n)

                    #
                    # So now that we have b, t and n, we have the tangent
                    # space coordinate system axes.
                    shift.x = RwV3dDotProduct(t, l)
                    shift.y = RwV3dDotProduct(b, l)

                    currentBumpVertex = &(bumpVertex[i])

                    currentBumpVertex.position.x = vert1[0]
                    currentBumpVertex.position.y = vert1[1]
                    currentBumpVertex.position.z = vert1[2]

                    if instancedData.vertexShader & D3DFVF_NORMAL:
                        currentBumpVertex.normal.x = vert1[3]
                        currentBumpVertex.normal.y = vert1[4]
                        currentBumpVertex.normal.z = vert1[5]

                        if instancedData.vertexShader & D3DFVF_DIFFUSE:
                            currentBumpVertex.color = *(vert1+6)
                        else:
                            currentBumpVertex.color = 0xffffffff
                    else:
                        currentBumpVertex.normal.x = 0
                        currentBumpVertex.normal.y = 0
                        currentBumpVertex.normal.z = 0

                        if instancedData.vertexShader & D3DFVF_DIFFUSE:
                            currentBumpVertex.color = *(vert1+3)
                        else:
                            currentBumpVertex.color = 0xffffffff

                    currentBumpVertex.texcoords1.u = vert1[texCoordsOffset]
                    currentBumpVertex.texcoords1.v = vert1[texCoordsOffset+1]

                    currentBumpVertex.texcoords2.u = vert1[texCoordsOffset] - (shift.x * factor)
                    currentBumpVertex.texcoords2.v = vert1[texCoordsOffset+1] - (shift.y * factor)

        IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

    RWRETURN(True)


#
# ApplyEnvMapTextureMatrix
#
RwBool: "static" = None
def ApplyEnvMapTextureMatrix(texture, stage, frame):
    static const RwMatrix texMat =

    RWFUNCTION(RWSTRING("ApplyEnvMapTextureMatrix"))
    RWASSERT(texture)

    RwD3D8SetTexture(texture, stage)

    # Check cube textures
    if _rwD3D8RasterIsCubeRaster(RwTextureGetRaster(texture)):
        camMtx: "RwMatrix" = None
        invMtx: "RwMatrix" = None

        RwD3D8SetTextureStageState(stage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT3)
        RwD3D8SetTextureStageState(stage, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACEREFLECTIONVECTOR)

        # Transform the refelctions back into world space
        camMtx = RwFrameGetLTM(RwCameraGetFrame(RwCameraGetCurrentCamera()))

        invMtx.right.x = -camMtx.right.x
        invMtx.right.y = -camMtx.right.y
        invMtx.right.z = -camMtx.right.z

        invMtx.up.x = camMtx.up.x
        invMtx.up.y = camMtx.up.y
        invMtx.up.z = camMtx.up.z

        invMtx.at.x = camMtx.at.x
        invMtx.at.y = camMtx.at.y
        invMtx.at.z = camMtx.at.z

        invMtx.pos.x = 0.0
        invMtx.pos.y = 0.0
        invMtx.pos.z = 0.0

        invMtx.flags = 0
        invMtx.pad1 = 0
        invMtx.pad2 = 0
        *((RwReal *)&(invMtx.pad3)) = 1.0

        RwD3D8SetTransform(D3DTS_TEXTURE0 + stage, (const D3DMATRIX *)&invMtx)
    else:
        # Generate spheremap texture coords from the position
        RwD3D8SetTextureStageState(stage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)
        RwD3D8SetTextureStageState(stage, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACENORMAL)

        if frame:
            camMtx: "RwMatrix" = None
            envMtx: "RwMatrix" = None
            invMtx: "RwMatrix" = None
            tmpMtx: "RwMatrix" = None
            result: "RwMatrix" = None

            # Transform the normals back into world space
            camMtx = RwFrameGetLTM(RwCameraGetFrame(RwCameraGetCurrentCamera()))

            # Transfrom the normals by the inverse of the env maps frame
            envMtx = RwFrameGetLTM(frame)

            RwMatrixInvert(invMtx, envMtx)

            RwMatrixMultiply(tmpMtx, invMtx, camMtx)

            tmpMtx.right.x = -tmpMtx.right.x
            tmpMtx.right.y = -tmpMtx.right.y
            tmpMtx.right.z = -tmpMtx.right.z

            tmpMtx.flags = 0

            tmpMtx.pos.x = 0.0
            tmpMtx.pos.y = 0.0
            tmpMtx.pos.z = 0.0

            RwMatrixMultiply(result, tmpMtx, texMat)

            RwD3D8SetTransform(D3DTS_TEXTURE0 + stage, result)
        else:
            RwD3D8SetTransform(D3DTS_TEXTURE0 + stage, texMat)

    RWRETURN(True)

#
# ApplyAnimTextureMatrix
#
void: "static" = None
def ApplyAnimTextureMatrix(stage, matrix):
    static RwMatrix texMat =

    RWFUNCTION(RWSTRING("ApplyEnvMapTextureMatrix"))

    if matrix != None and False == rwMatrixTestFlags(matrix, rwMATRIXINTERNALIDENTITY):
        RwD3D8SetTextureStageState(stage, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

        texMat.right.x = matrix.right.x
        texMat.right.y = matrix.right.y

        texMat.up.x = matrix.up.x
        texMat.up.y = matrix.up.y

        texMat.at.x = matrix.pos.x
        texMat.at.y = matrix.pos.y

        RwD3D8SetTransform(D3DTS_TEXTURE0 + stage, texMat)

    RWRETURNVOID()

#
# _rpMatFXD3D8AtomicMatFXDefaultRender
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rpMatFXD3D8AtomicMatFXDefaultRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture)
    uvAnim = None

    RWFUNCTION(RWSTRING("_rpMatFXD3D8AtomicMatFXDefaultRender"))

    if flags & (rxGEOMETRY_TEXTURED|rpGEOMETRYTEXTURED2):
        matFXData: "rpMatFXMaterialData" = None

        RwD3D8SetTexture(baseTexture, 0)

        matFXData = *MATFXMATERIALGETCONSTDATA(instancedData.material)

        if matFXData != None and matFXData.flags == rpMATFXEFFECTUVTRANSFORM:
            uvAnim = MATFXD3D8UVANIMGETDATA(instancedData.material)

            ApplyAnimTextureMatrix(0, uvAnim.baseTransform)
    else:
        RwD3D8SetTexture(None, 0)

    if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
        if not _rwD3D8RenderStateIsVertexAlphaEnable():
            _rwD3D8RenderStateVertexAlphaEnable(True)
    else:
        if _rwD3D8RenderStateIsVertexAlphaEnable():
            _rwD3D8RenderStateVertexAlphaEnable(False)

    if instancedData.vertexAlpha:
        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
    else:
        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

    #
    # Set the default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(instancedData.vertexShader)

    #
    # Set the stream source
    RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

    #
    # Draw the geometry
    if instancedData.indexBuffer != None:
        # Set Indices
        RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

        # Draw the indexed primitive
        RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
    else:
        RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

    if uvAnim != None:
        RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RWRETURNVOID()

#
# _rpMatFXD3D8AtomicMatFXRenderBlack
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rpMatFXD3D8AtomicMatFXRenderBlack(RxD3D8InstanceData *instancedData)
    RWFUNCTION(RWSTRING("_rpMatFXD3D8AtomicMatFXRenderBlack"))

    if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
        if not _rwD3D8RenderStateIsVertexAlphaEnable():
            _rwD3D8RenderStateVertexAlphaEnable(True)
    else:
        if _rwD3D8RenderStateIsVertexAlphaEnable():
            _rwD3D8RenderStateVertexAlphaEnable(False)

    if instancedData.vertexAlpha:
        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
    else:
        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

    #
    # Set the default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(instancedData.vertexShader)

    #
    # Set the stream source
    RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

    #
    # Draw the geometry
    if instancedData.indexBuffer != None:
        # Set Indices
        RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

        # Draw the indexed primitive
        RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
    else:
        RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

    RWRETURNVOID()

#
# _rpMatFXD3D8AtomicMatFXDualPassRender
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rpMatFXD3D8AtomicMatFXDualPassRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *dualPassTexture)
    RWFUNCTION(RWSTRING("_rpMatFXD3D8AtomicMatFXDualPassRender"))

    if dualPassTexture:
        dualData: "MatFXDualData" = None
        uvAnim = None

        needSecondPass = True

        if (*MATFXMATERIALGETCONSTDATA(instancedData.material)).flags != rpMATFXEFFECTDUALUVTRANSFORM:
            dualData = MATFXD3D8DUALGETDATA(instancedData.material)
        else:
            dualData = MATFXD3D8DUALUVANIMGETDUALDATA(instancedData.material)

            uvAnim = MATFXD3D8UVANIMGETDATA(instancedData.material)

        if flags & (rxGEOMETRY_TEXTURED|rpGEOMETRYTEXTURED2):
            RwD3D8SetTexture(baseTexture, 0)
        else:
            RwD3D8SetTexture(None, 0)

        if uvAnim != None:
            ApplyAnimTextureMatrix(0, uvAnim.baseTransform)

        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        if instancedData.vertexAlpha:
            RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

        # Check for some blend modes optimizations
        if baseTexture and (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) != 0 and (RwRasterGetFormat(RwTextureGetRaster(dualPassTexture)) & rwRASTERFORMATPAL8) != 0 and baseTexture != dualPassTexture:
            # #if defined(RWDEBUG)  (preprocessor? i barely know her)
            done = False

            if not done:
                buff = [None] * 256  # was RwChar[256]

                rwsprintf(buff, "\n" "\tD3D8 is unable to use more than one palettized texture at a time.\n" "\tMulti-texture is not available, using multi-pass.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, dualPassTexture.name)

                RwDebugSendMessage(rwDEBUGMESSAGE, "MatFX plugin (Dual)", buff)

                done = True
            # #endif
        elif VideoCardSupportsMultitexture:
            if (dualData.srcBlendMode == rwBLENDDESTCOLOR and dualData.dstBlendMode == rwBLENDZERO) or (dualData.srcBlendMode == rwBLENDZERO and dualData.dstBlendMode == rwBLENDSRCCOLOR):
                if baseTexture != None:
                    RwD3D8SetTexture(dualPassTexture, 1)

                    # Some old cards with 3 stages need the diffuse in the last one
                    if VideoCardMaxTextureBlendStages == 3:
                        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        if _rwD3D8TextureHasAlpha(dualPassTexture):
                            if _rwD3D8TextureHasAlpha(baseTexture):
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                                RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                RwD3D8SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    else:
                        # This could fail in very old cards
                        if _rwD3D8TextureHasAlpha(dualPassTexture):
                            if _rwD3D8TextureHasAlpha(baseTexture):
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                            else:
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                else:
                    RwD3D8SetTexture(dualPassTexture, 0)

                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                needSecondPass = False
            elif dualData.srcBlendMode == rwBLENDSRCALPHA and dualData.dstBlendMode == rwBLENDINVSRCALPHA:
                if baseTexture != None:
                    if VideoCardMaxTextureBlendStages >= 3:
                        RwD3D8SetTexture(dualPassTexture, 1)

                        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_BLENDTEXTUREALPHA)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        if _rwD3D8TextureHasAlpha(baseTexture):
                            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_BLENDTEXTUREALPHA)
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                        needSecondPass = False
                else:
                    RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

                    RwD3D8SetTexture(dualPassTexture, 0)

                    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_BLENDTEXTUREALPHA)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                    RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                    needSecondPass = False
            elif dualData.srcBlendMode == rwBLENDDESTCOLOR and dualData.dstBlendMode == rwBLENDSRCCOLOR:
                if VideoCardSupportsModulate2X:
                    if baseTexture != None:
                        RwD3D8SetTexture(dualPassTexture, 1)

                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        # Some old cards with 3 stages need the diffuse in the last one
                        if VideoCardMaxTextureBlendStages == 3:
                            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

                            RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
                            RwD3D8SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                            RwD3D8SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

                            if _rwD3D8TextureHasAlpha(dualPassTexture):
                                if _rwD3D8TextureHasAlpha(baseTexture):
                                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                                    RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                    RwD3D8SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                        else:
                            # This could fail in very old cards
                            if _rwD3D8TextureHasAlpha(dualPassTexture):
                                if _rwD3D8TextureHasAlpha(baseTexture):
                                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                                else:
                                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                    else:
                        RwD3D8SetTexture(dualPassTexture, 0)

                        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)

                        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                    if NeedToValidateModulate2X:
                        numPass = 0

                        _rwD3D8RenderStateFlushCache()

                        if FAILED(IDirect3DDevice8_ValidateDevice(_RwD3DDevice, (DWORD *)&numPass)) or numPass != 1:
                            VideoCardSupportsModulate2X = False

                            RwD3D8SetTexture(baseTexture, 0)

                            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                            RwD3D8SetTexture(None, 1)

                            RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                        else:
                            needSecondPass = False

                        NeedToValidateModulate2X = False
                    else:
                        needSecondPass = False
            elif dualData.srcBlendMode == rwBLENDONE and dualData.dstBlendMode == rwBLENDONE:
                if baseTexture != None:
                    if VideoCardSupportsMultiplyAdd:
                        RwD3D8SetTexture(dualPassTexture, 1)

                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MULTIPLYADD)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG0, D3DTA_CURRENT)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                        if _rwD3D8TextureHasAlpha(dualPassTexture):
                            if _rwD3D8TextureHasAlpha(baseTexture):
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                            else:
                                RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                        needSecondPass = False
                else:
                    RwD3D8SetTexture(dualPassTexture, 0)

                    RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_ADD)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                    needSecondPass = False
            elif dualData.srcBlendMode == rwBLENDZERO and dualData.dstBlendMode == rwBLENDSRCALPHA:
                if baseTexture != None:
                    RwD3D8SetTexture(dualPassTexture, 1)

                    # Some old cards with 3 stages need the diffuse in the last one
                    if VideoCardMaxTextureBlendStages == 3:
                        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE | D3DTA_ALPHAREPLICATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                        RwD3D8SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        if _rwD3D8TextureHasAlpha(baseTexture):
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    else:
                        # This could fail in very old cards
                        RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE | D3DTA_ALPHAREPLICATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                        if _rwD3D8TextureHasAlpha(baseTexture):
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                else:
                    RwD3D8SetTexture(dualPassTexture, 0)

                    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE | D3DTA_ALPHAREPLICATE)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

                needSecondPass = False

            if not needSecondPass:
                if (flags & rpGEOMETRYTEXTURED2) == 0:
                    RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

                if uvAnim != None:
                    ApplyAnimTextureMatrix(1, uvAnim.dualTransform)

        #
        # Set the default Pixel shader
        RwD3D8SetPixelShader(0)

        #
        # Vertex shader
        RwD3D8SetVertexShader(instancedData.vertexShader)

        #
        # Set the stream source
        RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

        #
        # Draw the geometry
        if instancedData.indexBuffer != None:
            # Set Indices
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        #
        # Draw second pass
        if needSecondPass:
            RwBlendFunction srcBlend, destBlend
            zWriteEnable: "RwBool" = None
            fogEnabled: "RwBool" = None
            fogColor: "RwUInt32" = None

            RwD3D8SetTexture(dualPassTexture, 0)

            if uvAnim != None:
                ApplyAnimTextureMatrix(0, uvAnim.dualTransform)

            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)

            # Remove alpha test for some combos
            if (dualData.srcBlendMode == rwBLENDDESTCOLOR and dualData.dstBlendMode == rwBLENDZERO) or (dualData.srcBlendMode == rwBLENDZERO and dualData.dstBlendMode == rwBLENDSRCCOLOR) or (dualData.srcBlendMode == rwBLENDDESTCOLOR and dualData.dstBlendMode == rwBLENDSRCCOLOR):
                RwD3D8SetRenderState(D3DRS_ALPHATESTENABLE, False)

            #
            # Set appropiate blending mode
            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

            _rwD3D8RenderStateSrcBlend(dualData.srcBlendMode)
            _rwD3D8RenderStateDestBlend(dualData.dstBlendMode)

            RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

            RwD3D8GetRenderState(D3DRS_FOGENABLE, (void *)&fogEnabled)
            if fogEnabled:
                RwD3D8GetRenderState(D3DRS_FOGCOLOR, (void *)&fogColor)

                if dualData.dstBlendMode == rwBLENDONE:
                    RwD3D8SetRenderState(D3DRS_FOGCOLOR, 0)
                elif dualData.srcBlendMode == rwBLENDDESTCOLOR or dualData.dstBlendMode == rwBLENDSRCCOLOR:
                    RwD3D8SetRenderState(D3DRS_FOGCOLOR, 0xffffffff)

            if flags & rpGEOMETRYTEXTURED2:
                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

            if instancedData.indexBuffer != None:
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
            else:
                RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, fogColor)

            if flags & rpGEOMETRYTEXTURED2:
                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

            _rwD3D8RenderStateVertexAlphaEnable(False)

            RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)
        else:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

            RwD3D8SetTexture(None, 1)

            RwD3D8SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D8SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            if (flags & rpGEOMETRYTEXTURED2) == 0:
                RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

        if uvAnim != None:
            RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
            RwD3D8SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
    else:
        _rpMatFXD3D8AtomicMatFXDefaultRender(instancedData, flags, baseTexture)

    RWRETURNVOID()

#
# _rpMatFXD3D8AtomicMatFXEnvRender
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rpMatFXD3D8AtomicMatFXEnvRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwUInt32 pass, RwTexture *baseTexture, RwTexture *envMapTexture)
    envMapData: "MatFXEnvMapData" = None
    shinny: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpMatFXD3D8AtomicMatFXEnvRender"))

    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, pass)

    shinny = (RwFastRealToUInt32(envMapData.coef * 255) & 0xFF)

    if shinny and envMapTexture:
        useEnvMapPixelShader = False
        useMultitexture = False
        hasBaseTexture = False

        # Vertex alpha
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        if instancedData.vertexAlpha:
            RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

        if pass == rpSECONDPASS:
            # Set the base texture
            if flags & (rxGEOMETRY_TEXTURED|rpGEOMETRYTEXTURED2) and baseTexture:
                RwD3D8SetTexture(baseTexture, 0)

                hasBaseTexture = True
            else:
                RwD3D8SetTexture(None, 0)

            # Choose code path
            if not hasBaseTexture or (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) == 0 or (RwRasterGetFormat(RwTextureGetRaster(envMapTexture)) & rwRASTERFORMATPAL8) == 0 or baseTexture == envMapTexture:
                if envMapData.useFrameBufferAlpha or not ( instancedData.vertexAlpha or 0xFF != instancedData.material.color.alpha or (hasBaseTexture and _rwD3D8TextureHasAlpha(baseTexture)) ):
                    if _rwD3D8TextureHasAlpha(envMapTexture):
                        if EnvMapPixelShader:
                            useEnvMapPixelShader = True
                    elif VideoCardSupportsMultiplyAdd:
                        useMultitexture = True
                    elif shinny == 0xFF:
                        #
                        # Some video cards with 3 stages
                        # need the diffuse in the last one
                        if not hasBaseTexture or VideoCardSupportsDiffuseInStage0 or NeedToValidateDiffuseInStage0:
                            useMultitexture = True
            else:
                # #if defined(RWDEBUG)
                done = False

                if not done:
                    buff = [None] * 256  # was RwChar[256]

                    rwsprintf(buff, "\n" "\tD3D8 is unable to use more than one palettized texture at a time.\n" "\tMulti-texture is not available, using multi-pass.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, envMapTexture.name)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "MatFX plugin (EnvMap)", buff)

                    done = True
                # #endif

            #
            # Set the default Pixel shader
            if not useEnvMapPixelShader:
                RwD3D8SetPixelShader(0)

            #
            # Vertex shader
            RwD3D8SetVertexShader(instancedData.vertexShader)

            #
            # Set the stream source
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            #
            # Draw the geometry if dual pass
            if instancedData.indexBuffer != None:
                # Set the index buffer
                RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

                # Draw the indexed primitive
                if not useEnvMapPixelShader and not useMultitexture:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
            else:
                if not useEnvMapPixelShader and not useMultitexture:
                    RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        #
        # Add envmap scaled by coef
        if useEnvMapPixelShader:
            coef = envMapData.coef
            # #if (defined(__VECTORC__))
            ShinyFloats = [None] * 4  # was RwReal[4]
            ShinyFloats[0] = coef
            ShinyFloats[1] = coef
            ShinyFloats[2] = coef
            ShinyFloats[3] = coef
            # #else /* (defined(__VECTORC__)) */
            ShinyFloats = [coef, coef, coef, coef]
            # #endif /* (defined(__VECTORC__)) */

            RwD3D8SetPixelShaderConstant(0, ShinyFloats, 1)

            if hasBaseTexture:
                ApplyEnvMapTextureMatrix(envMapTexture, 1, envMapData.frame)

                # Set pixel shader
                RwD3D8SetPixelShader(EnvMapPixelShader)

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

                RwD3D8SetTexture(None, 1)

                RwD3D8SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            else:
                ApplyEnvMapTextureMatrix(envMapTexture, 0, envMapData.frame)

                # Set pixel shader
                RwD3D8SetPixelShader(EnvMapNoBaseTexturePixelShader)

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

                RwD3D8SetTexture(None, 0)

                RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
        elif useMultitexture:
            if shinny != 0xFF or hasBaseTexture:
                ApplyEnvMapTextureMatrix(envMapTexture, 1, envMapData.frame)

                if shinny != 0xFF:
                    # Set the shinny factor and the correct texture stages
                    shinny = ((shinny << 24) | (shinny << 16) | (shinny << 8) | shinny)

                    RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, shinny)

                    RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MULTIPLYADD)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG0, D3DTA_CURRENT)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)
                else:
                    RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_ADD)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

                    if NeedToValidateDiffuseInStage0:
                        numPass = 0

                        _rwD3D8RenderStateFlushCache()

                        if FAILED(IDirect3DDevice8_ValidateDevice(_RwD3DDevice, (DWORD *)&numPass)) or numPass != 1:
                            VideoCardSupportsDiffuseInStage0 = False
                        else:
                            VideoCardSupportsDiffuseInStage0 = True

                        NeedToValidateDiffuseInStage0 = False

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

                RwD3D8SetTexture(None, 1)

                RwD3D8SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            else:
                ApplyEnvMapTextureMatrix(envMapTexture, 0, envMapData.frame)

                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

                RwD3D8SetTexture(None, 0)

                RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
        else:
            RwBlendFunction srcBlend, destBlend
            lighting: "RwBool" = None
            zWriteEnable: "RwBool" = None
            fogEnabled: "RwBool" = None
            fogColor: "RwUInt32" = None

            ApplyEnvMapTextureMatrix(envMapTexture, 0, envMapData.frame)

            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)

            # Set needed blending modes for envmap
            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

            _rwD3D8RenderStateSrcBlend(rwBLENDSRCALPHA)
            _rwD3D8RenderStateDestBlend(rwBLENDONE)

            # Set the shinnyness
            shinny = ((shinny << 24) | (shinny << 16) | (shinny << 8) | shinny)

            if shinny<0xFFFFFFFF:
                RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, shinny)

                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
            else:
                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

            RwD3D8GetRenderState(D3DRS_LIGHTING, (void *)&lighting)
            RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
            RwD3D8GetRenderState(D3DRS_FOGENABLE, (void *)&fogEnabled)

            RwD3D8SetRenderState(D3DRS_LIGHTING, False)
            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

            if fogEnabled:
                RwD3D8GetRenderState(D3DRS_FOGCOLOR, (void *)&fogColor)
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, 0)

            if instancedData.indexBuffer != None:
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
            else:
                RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, fogColor)

            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)
            RwD3D8SetRenderState(D3DRS_LIGHTING, lighting)

            if shinny<0xFFFFFFFF:
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
            else:
                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)

            _rwD3D8RenderStateVertexAlphaEnable(False)

            RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
            RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_PASSTHRU)
    else:
        if pass == rpSECONDPASS:
            _rpMatFXD3D8AtomicMatFXDefaultRender(instancedData, flags, baseTexture)

    RWRETURNVOID()

#
# _rpMatFXD3D8AtomicMatFXBumpMapRender
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rpMatFXD3D8AtomicMatFXBumpMapRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *bumpTexture, RwTexture *envMapTexture)
    RWFUNCTION(RWSTRING("_rpMatFXD3D8AtomicMatFXBumpMapRender"))

    if bumpTexture == None:
        if baseTexture != None and _rwD3D8TextureHasAlpha(baseTexture):
            bumpTexture = baseTexture

    #
    # Draw Bump Map
    if bumpTexture:
        vbBumpMapOffset: "RwUInt32" = None
        vertexBufferBumpMap: "LPDIRECT3DVERTEXBUFFER8" = None
        bufferMem: "RxD3D8BumpMapVertex" = None

        # Fill Vertex Buffer
        if RwD3D8DynamicVertexBufferLock(len(RxD3D8BumpMapVertex), instancedData.numVertices, (void**)&vertexBufferBumpMap, (void**)&bufferMem, vbBumpMapOffset):
            zWriteEnable: "RwBool" = None

            CalculatePerturbedUVs(instancedData, bufferMem)

            RwD3D8DynamicVertexBufferUnlock(vertexBufferBumpMap)

            #
            # Set base textures
            RwD3D8SetTexture(bumpTexture, 0)

            #
            # Vertex shader
            RwD3D8SetVertexShader(BUMPMAP_FVF)

            #
            # Set the stream source
            RwD3D8SetStreamSource(0, vertexBufferBumpMap, len(RxD3D8BumpMapVertex))

            #
            # Set Indices
            if instancedData.indexBuffer != None:
                RwD3D8SetIndices(instancedData.indexBuffer, vbBumpMapOffset)

            #
            # Draw effect
            if (envMapTexture and BumpEnvMapPixelShader) or BumpMapPixelShader:
                alphaBlend: "RwBool" = None
                alphaTest: "RwBool" = None

                _rwD3D8RenderStateVertexAlphaEnable(False)

                RwD3D8SetTexture(bumpTexture, 1)

                # We need to force it due to alpha texture
                RwD3D8GetRenderState(D3DRS_ALPHABLENDENABLE, alphaBlend)
                RwD3D8GetRenderState(D3DRS_ALPHATESTENABLE, alphaTest)

                RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, False)
                RwD3D8SetRenderState(D3DRS_ALPHATESTENABLE, False)

                #
                # Pixel shader
                if envMapTexture and BumpEnvMapPixelShader:
                    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, rpTHIRDPASS)

                    shinny = (RwFastRealToUInt32(envMapData.coef * 255) & 0xFF)

                    if shinny:
                        coef = envMapData.coef
                        # #if (defined(__VECTORC__))
                        ShinyFloats = [None] * 4  # was RwReal[4]
                        ShinyFloats[0] = coef
                        ShinyFloats[1] = coef
                        ShinyFloats[2] = coef
                        ShinyFloats[3] = coef
                        # #else /* (defined(__VECTORC__)) */
                        ShinyFloats = [coef, coef, coef, coef]
                        # #endif /* (defined(__VECTORC__)) */

                        ApplyEnvMapTextureMatrix(envMapTexture, 2, envMapData.frame)

                        # Set pixel shader
                        if envMapData.useFrameBufferAlpha:
                            if _rwD3D8TextureHasAlpha(envMapTexture):
                                RwD3D8SetPixelShader(BumpModulatedEnvMapPixelShader)
                            else:
                                RwD3D8SetPixelShader(BumpModulatedEnvMapNoAlphaPixelShader)
                        else:
                            RwD3D8SetPixelShader(BumpEnvMapPixelShader)

                        RwD3D8SetPixelShaderConstant(0, ShinyFloats, 1)

                        if instancedData.indexBuffer != None:
                            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                        else:
                            RwD3D8DrawPrimitive(instancedData.primType, vbBumpMapOffset, instancedData.numVertices)

                        RwD3D8SetTexture(None, 2)

                        RwD3D8SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)
                        RwD3D8SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, 2)
                    else:
                        RwD3D8SetPixelShader(BumpMapPixelShader)

                        if instancedData.indexBuffer != None:
                            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                        else:
                            RwD3D8DrawPrimitive(instancedData.primType, vbBumpMapOffset, instancedData.numVertices)
                else:
                    RwD3D8SetPixelShader(BumpMapPixelShader)

                    if instancedData.indexBuffer != None:
                        RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                    else:
                        RwD3D8DrawPrimitive(instancedData.primType, vbBumpMapOffset, instancedData.numVertices)

                #
                # Restore default values
                RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, alphaBlend)
                RwD3D8SetRenderState(D3DRS_ALPHATESTENABLE, alphaTest)

                RwD3D8SetTexture(None, 1)
            else:
                RwBlendFunction srcBlend, destBlend

                #
                # Set the default Pixel shader
                RwD3D8SetPixelShader(0)

                #
                # First pass
                if not _rwD3D8RenderStateIsVertexAlphaEnable():
                    _rwD3D8RenderStateVertexAlphaEnable(True)

                RwD3D8SetRenderState(D3DRS_ALPHATESTENABLE, False)

                RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
                RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

                _rwD3D8RenderStateSrcBlend(rwBLENDINVSRCALPHA)
                _rwD3D8RenderStateDestBlend(rwBLENDZERO)

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, vbBumpMapOffset, instancedData.numVertices)

                RwD3D8SetRenderState(D3DRS_ALPHATESTENABLE, True)

                #
                # Second pass
                _rwD3D8RenderStateSrcBlend(rwBLENDSRCALPHA)
                _rwD3D8RenderStateDestBlend(rwBLENDONE)

                RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
                RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

                if instancedData.indexBuffer != None:
                    RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
                else:
                    RwD3D8DrawPrimitive(instancedData.primType, vbBumpMapOffset, instancedData.numVertices)

                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

                RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

                # Set standar blending mode
                _rwD3D8RenderStateVertexAlphaEnable(False)

                RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
                RwRenderStateSet(rwRENDERSTATEDESTBLEND, destBlend)

            if envMapTexture and not BumpEnvMapPixelShader:
                _rpMatFXD3D8AtomicMatFXEnvRender(instancedData, flags, rpTHIRDPASS, baseTexture, envMapTexture)
    else:
        _rpMatFXD3D8AtomicMatFXDefaultRender(instancedData, flags, baseTexture)

    RWRETURNVOID()

#
# _rwD3D8AtomicMatFXRenderCallback
#
# Purpose:
#
# On entry:
#
# On exit:
void
_rwD3D8AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    effectType: "RpMatFXMaterialFlags" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    forceBlack: "RwBool" = None

    matFXData: "rpMatFXMaterialData" = None
    bumpmap: "MatFXBumpMapData" = None
    envMapData: "MatFXEnvMapData" = None
    dualData: "MatFXDualData" = None

    RWFUNCTION(RWSTRING("_rwD3D8AtomicMatFXRenderCallback"))

    if flags & rxGEOMETRY_PRELIT:
        # Emmisive color from the vertex colors
        RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
        RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
    else:
        # Emmisive color from material, set to black in the submit node
        RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
        RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)

    # Enable clipping
    if type == rpATOMIC:
        atomic: "RpAtomic" = None
        cam: "RwCamera" = None
        boundingSphere: "RwSphere" = None

        atomic = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        boundingSphere = RpAtomicGetWorldBoundingSphere(atomic)

        if RwD3D8CameraIsSphereFullyInsideFrustum(cam, boundingSphere):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)
    else:
        worldSector: "RpWorldSector" = None
        cam: "RwCamera" = None

        worldSector = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        if RwD3D8CameraIsBBoxFullyInsideFrustum(cam, RpWorldSectorGetTightBBox(worldSector)):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)

    # Get lighting state
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting or (flags & rxGEOMETRY_PRELIT) != 0:
        forceBlack = False
    else:
        forceBlack = True

        RwD3D8SetTexture(None, 0)

        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)

        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        if not forceBlack:
            if lighting:
                RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

            #
            # Render
            matFXData = *MATFXMATERIALGETCONSTDATA(instancedData.material)
            if None == matFXData:
                # This material hasn't been set up for MatFX so we
                # treat it as is it were set to rpMATFXEFFECTNULL
                effectType = rpMATFXEFFECTNULL
            else:
                effectType = matFXData.flags

            match effectType:
                case rpMATFXEFFECTBUMPMAP:
                    bumpmap = MATFXD3D8BUMPMAPGETDATA(instancedData.material)

                    _rpMatFXD3D8AtomicMatFXBumpMapRender(instancedData, flags, instancedData.material.texture, bumpmap.texture, None)
                break

                case rpMATFXEFFECTENVMAP:
                    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, rpSECONDPASS)

                    _rpMatFXD3D8AtomicMatFXEnvRender(instancedData, flags, rpSECONDPASS, instancedData.material.texture, envMapData.texture)
                break

                case rpMATFXEFFECTBUMPENVMAP:
                    bumpmap = MATFXD3D8BUMPMAPGETDATA(instancedData.material)
                    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, rpTHIRDPASS)

                    _rpMatFXD3D8AtomicMatFXBumpMapRender(instancedData, flags, instancedData.material.texture, bumpmap.texture, envMapData.texture)
                break

                case rpMATFXEFFECTDUAL:
                    dualData = MATFXD3D8DUALGETDATA(instancedData.material)

                    _rpMatFXD3D8AtomicMatFXDualPassRender(instancedData, flags, instancedData.material.texture, dualData.texture)
                break

                case rpMATFXEFFECTDUALUVTRANSFORM:
                    dualData = MATFXD3D8DUALUVANIMGETDUALDATA(instancedData.material)

                    _rpMatFXD3D8AtomicMatFXDualPassRender(instancedData, flags, instancedData.material.texture, dualData.texture)
                break

                case rpMATFXEFFECTUVTRANSFORM:
                    case _:
                        _rpMatFXD3D8AtomicMatFXDefaultRender(instancedData, flags, instancedData.material.texture)
                break
        else:
            _rpMatFXD3D8AtomicMatFXRenderBlack(instancedData)

        # Move onto the next instancedData
        instancedData += 1

    if forceBlack:
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

#
# _rwD3D8MaterialMatFXHasBumpMap
# Purpose:
# On entry:
# On exit:   TRUE if the material has bumpmap info
RwBool
_rwD3D8MaterialMatFXHasBumpMap(const RpMaterial *material)
    matFXData: "rpMatFXMaterialData" = None

    RWFUNCTION(RWSTRING("_rwD3D8MaterialMatFXHasBumpMap"))

    matFXData = *MATFXMATERIALGETCONSTDATA(material)
    if None != matFXData:
        effectType = matFXData.flags

        RWRETURN(effectType == rpMATFXEFFECTBUMPMAP or effectType == rpMATFXEFFECTBUMPENVMAP)

    RWRETURN(False)

# --- Create and destroy pipelines ------------------------------------------

#
# AtomicMatFxPipelineCreate
#
# Purpose:
#
# On entry:
#
# On exit:
static RxPipeline *
def AtomicMatFxPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("AtomicMatFxPipelineCreate"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_MATERIALEFFECTSPLUGIN
        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()

            #
            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            #
            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

#
# rpWorldSectorMatFxPipelineCreate
#
# Purpose:
#
# On entry:
#
# On exit:
static RxPipeline *
def WorldSectorMatFxPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("WorldSectorMatFxPipelineCreate"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_MATERIALEFFECTSPLUGIN

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D8WorldSectorAllInOne()

            #
            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            #
            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

RwBool
_rpMatFXPipelinesCreate(void)
    instanceNode: "RxNodeDefinition" = None
    node: "RxPipelineNode" = None

    RWFUNCTION(RWSTRING("_rpMatFXPipelinesCreate"))

    MatFXAtomicPipe = AtomicMatFxPipelineCreate()
    RWASSERT(None != MatFXAtomicPipe)

    #
    # Get the instance node definition
    instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()
    RWASSERT(None != instanceNode)

    #
    # Set the pipeline specific data
    node = RxPipelineFindNodeByName(MatFXAtomicPipe, instanceNode.name, None, None)
    RWASSERT(None != node)

    #
    # Set the MatFX render callback
    RxD3D8AllInOneSetRenderCallBack(node, _rwD3D8AtomicMatFXRenderCallback)

    #
    # And likewise for world sectors:
    MatFXWorldSectorPipe = WorldSectorMatFxPipelineCreate()
    RWASSERT(None != MatFXWorldSectorPipe)

    instanceNode = RxNodeDefinitionGetD3D8WorldSectorAllInOne()
    RWASSERT(None != instanceNode)

    node = RxPipelineFindNodeByName(MatFXWorldSectorPipe, instanceNode.name, None, None)
    RWASSERT(None != node)

    RxD3D8AllInOneSetRenderCallBack(node, _rwD3D8AtomicMatFXRenderCallback)

    #
    # Get some video card capabilities
    VideoCardMaxTextureBlendStages = (RwD3D8GetCaps()).MaxTextureBlendStages

    if VideoCardMaxTextureBlendStages >= 2:
        VideoCardSupportsMultitexture = ((RwD3D8GetCaps()).MaxSimultaneousTextures >= 2)
        VideoCardSupportsMultiplyAdd = ((RwD3D8GetCaps()).TextureOpCaps & D3DTEXOPCAPS_MULTIPLYADD)
        VideoCardSupportsModulate2X = ((RwD3D8GetCaps()).TextureOpCaps & D3DTEXOPCAPS_MODULATE2X)
    else:
        VideoCardSupportsMultitexture = False
        VideoCardSupportsMultiplyAdd = False
        VideoCardSupportsModulate2X = False
        VideoCardSupportsDiffuseInStage0 = False

        NeedToValidateModulate2X = False
        NeedToValidateDiffuseInStage0 = False

    #
    # Try to create the pixel shaders
    if ((RwD3D8GetCaps()).PixelShaderVersion & 0xffff) >= 0x0100:
        RwD3D8CreatePixelShader(dwBumpMapPShaderPixelShader, BumpMapPixelShader)

        RwD3D8CreatePixelShader(dwEnvMapPShaderPixelShader, EnvMapPixelShader)

        RwD3D8CreatePixelShader(dwEnvMapNoBaseTexturePShaderPixelShader, EnvMapNoBaseTexturePixelShader)

        RwD3D8CreatePixelShader(dwBumpEnvMapPShaderPixelShader, BumpEnvMapPixelShader)

        RwD3D8CreatePixelShader(dwBumpModulatedEnvMapPShaderPixelShader, BumpModulatedEnvMapPixelShader)

        RwD3D8CreatePixelShader(dwBumpModulatedEnvMapNoAlphaPShaderPixelShader, BumpModulatedEnvMapNoAlphaPixelShader)
    else:
        BumpMapPixelShader = 0

        EnvMapPixelShader = 0
        EnvMapNoBaseTexturePixelShader = 0

        BumpEnvMapPixelShader = 0

        BumpModulatedEnvMapPixelShader = 0
        BumpModulatedEnvMapNoAlphaPixelShader = 0

    # #if defined(RWDEBUG)
    if BumpMapPixelShader and EnvMapPixelShader and EnvMapNoBaseTexturePixelShader and BumpEnvMapPixelShader and BumpModulatedEnvMapPixelShader and BumpModulatedEnvMapNoAlphaPixelShader:
        RwDebugSendMessage(rwDEBUGMESSAGE, "MatFX plugin", "Device supports pixel shaders and using them.")
    else:
        RwDebugSendMessage(rwDEBUGMESSAGE, "MatFX plugin", "Device doesn't support pixel shaders, using fixed function pipeline.")
    # #endif

    RWRETURN(True)

RwBool
_rpMatFXPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpMatFXPipelinesDestroy"))

    if MatFXAtomicPipe:
        RxPipelineDestroy(MatFXAtomicPipe)
        MatFXAtomicPipe = None

    if MatFXWorldSectorPipe:
        RxPipelineDestroy(MatFXWorldSectorPipe)
        MatFXWorldSectorPipe = None

    if BumpMapPixelShader:
        RwD3D8DeletePixelShader(BumpMapPixelShader)
        BumpMapPixelShader = 0

    if EnvMapPixelShader:
        RwD3D8DeletePixelShader(EnvMapPixelShader)
        EnvMapPixelShader = 0

    if EnvMapNoBaseTexturePixelShader:
        RwD3D8DeletePixelShader(EnvMapNoBaseTexturePixelShader)
        EnvMapNoBaseTexturePixelShader = 0

    if BumpEnvMapPixelShader:
        RwD3D8DeletePixelShader(BumpEnvMapPixelShader)
        BumpEnvMapPixelShader = 0

    if BumpModulatedEnvMapPixelShader:
        RwD3D8DeletePixelShader(BumpModulatedEnvMapPixelShader)
        BumpModulatedEnvMapPixelShader = 0

    if BumpModulatedEnvMapNoAlphaPixelShader:
        RwD3D8DeletePixelShader(BumpModulatedEnvMapNoAlphaPixelShader)
        BumpModulatedEnvMapNoAlphaPixelShader = 0

    RWRETURN(True)

# --- Attach pipelines ------------------------------------------------------
RpAtomic *
_rpMatFXPipelineAtomicSetup(RpAtomic *atomic)
    RWFUNCTION(RWSTRING("_rpMatFXPipelineAtomicSetup"))
    RWASSERT(atomic)

    RpAtomicSetPipeline(atomic, MatFXAtomicPipe)

    RWRETURN(atomic)

RpWorldSector *
_rpMatFXPipelineWorldSectorSetup(RpWorldSector *worldSector)
    RWFUNCTION(RWSTRING("_rpMatFXPipelineWorldSectorSetup"))
    RWASSERT(worldSector)

    RpWorldSectorSetPipeline(worldSector, MatFXWorldSectorPipe)

    RWRETURN(worldSector)

# --- Upload texture --------------------------------------------------------

# --- Device data fucntions -------------------------------------------------
RwBool
_rpMatFXSetupDualRenderState(MatFXDualData *dualData __RWUNUSEDRELEASE__, RwRenderState nState __RWUNUSED__ )
    RWFUNCTION(RWSTRING("_rpMatFXSetupDualRenderState"))
    RWASSERT(dualData)
    RWRETURN(True)

RwTexture *
_rpMatFXSetupBumpMapTexture(const RwTexture *baseTexture, const RwTexture *effectTexture)
    texture = None

    RWFUNCTION(RWSTRING("_rpMatFXSetupBumpMapTexture"))

    if effectTexture != None:
        usingCompressed = False

        # We can NOT manipulate compressed textures
        if baseTexture != None:
            RWASSERT(RwTextureGetRaster(baseTexture) != None)
            if RwD3D8RasterIsCompressed(RwTextureGetRaster(baseTexture)):
                usingCompressed = True
            else:
                RWASSERT(RwTextureGetRaster(effectTexture) != None)
                if RwD3D8RasterIsCompressed(RwTextureGetRaster(effectTexture)):
                    usingCompressed = True
        else:
            RWASSERT(RwTextureGetRaster(effectTexture) != None)
            if RwD3D8RasterIsCompressed(RwTextureGetRaster(effectTexture)):
                usingCompressed = True

        if usingCompressed:
            # #if defined(RWDEBUG)
            buff = [None] * 256  # was RwChar[256]

            if baseTexture != None:
                rwsprintf(buff, "\n" "\tThis effect does not support compressed textures.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, effectTexture.name)
            else:
                rwsprintf(buff, "\n" "\tThis effect does not support compressed textures.\n" "\tCheck texture '%s'.", effectTexture.name)

            RwDebugSendMessage(rwDEBUGERROR, "MatFX plugin (BumpMap)", buff)
            # #endif
        else:
            texture = _rpMatFXTextureMaskCreate(baseTexture, effectTexture)
    else:
        texture = baseTexture

    RWRETURN(texture)

#
# \ingroup rpmatfxd3d8
# \ref RpMatFXGetD3D8Pipeline
#
# Returns one of the \ref rpmatfx internal D3D8 specific pipelines.
#
# The \ref rpmatfx plugin must be attached before using this function.
#
# \param d3d8Pipeline Type of the requested pipeline.
#
# \return The \ref RxPipeline requested from the plugin, or
# NULL if the pipeline wasn't constructed.
RxPipeline *
def RpMatFXGetD3D8Pipeline(d3d8Pipeline):
    pipeline: "RxPipeline" = None

    RWAPIFUNCTION(RWSTRING("RpMatFXGetD3D8Pipeline"))
    RWASSERT(0 < MatFXInfo.Module.numInstances)
    RWASSERT(rpNAMATFXD3D8PIPELINE < d3d8Pipeline)
    RWASSERT(rpMATFXD3D8PIPELINEMAX > d3d8Pipeline)

    match d3d8Pipeline:
        case rpMATFXD3D8ATOMICPIPELINE:
            pipeline = MatFXAtomicPipe
        break
        case rpMATFXD3D8WORLDSECTORPIPELINE:
            pipeline = MatFXWorldSectorPipe
        break
        case _:
            pipeline = None
        break

    RWRETURN(pipeline)
