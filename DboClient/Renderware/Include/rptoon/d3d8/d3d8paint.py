# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d8/d3d8paint.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d8/d3d8paint.c` (1572 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)
from toon import *  # noqa: F403 (it is fine)
from edgerender import *  # noqa: F403 (it is fine)
from brutesilhouette import *  # noqa: F403 (it is fine)
from crease import *  # noqa: F403 (it is fine)

from d3d8toon import *  # noqa: F403 (it is fine)

static
from toonsilhouettevertexshader import *  # noqa: F403 (it is fine)

# #define TRYBACKFACEEXTRUDE
RENDERLINES = True


# #if (defined(__GNUC__) && defined(__cplusplus))  (preprocessor? i barely know her)
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
{ { { (_XX), (_XY), (_XZ), (_XW) }, \
\
# #endif /* (defined(__GNUC__) && defined(__cplusplus)) */


# #if (!defined(D3DMatrixInitMacro))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
(_XX), (_XY), (_XZ), (_XW), \
(_YX), (_YY), (_YZ), (_YW), \
(_ZX), (_ZY), (_ZZ), (_ZW), \
(_WX), (_WY), (_WZ), (_WW) \
# #endif /* (!defined(D3DMatrixInitMacro)) */

D3D8ToonAtomicPipeline = None,
*D3D8ToonSectorPipeline = None
AtomicRenderPipeline = None

static D3DMATRIX D3D8CameraSpaceLightmatrix =
def D3DMatrixInitMacro(f, f, f, f, f, f, f, f, f, f, f, f, f, f, f, f): ...

VideoCardSupportsMultitexture = True

FastSilhouetteVertexShader = 0

static const RwUInt32 FastSilhouetteVertexDecl[] =
    D3DVSD_STREAM( 0 ),
    D3DVSD_REG( 0, D3DVSDT_FLOAT3 ),
    D3DVSD_REG( 1, D3DVSDT_FLOAT3 ),
    def D3DVSD_END():
        pass  # TODO(snake): port the rest of this

    #
    # \ingroup rptoond3d8
    # \page rptoond3d8optimized Optimized Silhouette Rendering
    #
    # We provide two toon silhouette rendering solutions for this platform.
    # The generic version supports a large number of features.
    # Many of these features have been removed in the optimized version and,
    # as a result, a great deal of extra optimisations can be made.
    # The features not supported in the optimized version are:
    # \li Crease edges.
    # \li Per vertex thickness.
    # \li An ink per edge.
    #
    # This is the limitation for the supported features:
    # \li The model \e does need average normals.
    #

    #
    # FindFirstGlobalLight
    static RpLight *
def FindFirstGlobalLight():
    RwLLLink *cur, *end
    world: "RpWorld" = None

    RWFUNCTION(RWSTRING("FindFirstGlobalLight"))

    world = RWSRCGLOBAL(curWorld)

    cur = rwLinkListGetFirstLLLink(world.directionalLightList)
    end = rwLinkListGetTerminator(world.directionalLightList)
    while cur != end:
        light: "RpLight" = None

        light = rwLLLinkGetData(cur, RpLight, inWorld)

        # NB light may actually be a dummyTie from a enclosing ForAll
        if light and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
            match RpLightGetType(light):
                case rpLIGHTAMBIENT:
                    # nothing
                    break

                case rpLIGHTDIRECTIONAL:
                    RWRETURN(light)
                break

                case _:
                    RWASSERT(0); /* unsupported light type */

        # Next
        cur = rwLLLinkGetNext(cur)
    /* while */

    RWRETURN(0)

void: "static" = None
def UpdateCameraSpaceLightMatrix():
    RWFUNCTION(RWSTRING("UpdateCameraSpaceLightMatrix"))

    if None != RWSRCGLOBAL(curWorld):
        dirLight = FindFirstGlobalLight()
        #RWASSERT((dirLight != 0) && "No directional light found");
        if dirLight:
            # Set the lights direction, in D3D's "camera space" to match D3DTSS_TCI_CAMERASPACENORMAL
            RwV3d *at, transLight
            inverseCamLTM: "RwMatrix" = None
            camera: "RwCamera" = None
            cameraFrame: "RwFrame" = None

            camera = RwCameraGetCurrentCamera()
            RWASSERT(0 != camera)

            cameraFrame = RwCameraGetFrame(camera)
            RWASSERT(0 != cameraFrame)

            at = RwMatrixGetAt(RwFrameGetLTM(RpLightGetFrame(dirLight)))

            RwMatrixInvert(inverseCamLTM, RwFrameGetLTM(cameraFrame))

            RwV3dTransformVector ( transLight, at, inverseCamLTM )

            D3D8CameraSpaceLightmatrix._11 = transLight.x
            D3D8CameraSpaceLightmatrix._21 = -transLight.y
            D3D8CameraSpaceLightmatrix._31 = -transLight.z
    /* if world */

    RWRETURNVOID()

void: "static" = None
def FlatRender(mesh, flags, __RWUNUSED__):
    RWFUNCTION(RWSTRING("FlatRender"))

    # use the material color or not depending on the flags
    if flags & rxGEOMETRY_MODULATE:
        # modulate against material color
        color = &mesh.material.color
        matColor: "D3DCOLOR" = None

        matColor = ((color.alpha) << 24) |
        ((color.red) << 16) |
        ((color.green) << 8) |
        color.blue

        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, matColor )
    else:
        # just modulate against opaque white (does nothing)
        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff )

    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) != 0 and mesh.material.texture != None:
        RwD3D8SetTexture(mesh.material.texture, 0)

        # use ordinary UV set for texture 0
        RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0 )

        # blend material color with texture color
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
    else:
        RwD3D8SetTexture(None, 0)

        # just pick up material color
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    if mesh.indexBuffer != None:
        RwD3D8SetIndices(mesh.indexBuffer, mesh.baseIndex)

        # Draw the indexed primitive
        RwD3D8DrawIndexedPrimitive(mesh.primType, 0, mesh.numVertices, 0, mesh.numIndices)
    else:
        RwD3D8DrawPrimitive(mesh.primType, mesh.baseIndex, mesh.numVertices)

    RWRETURNVOID()

void: "static" = None
def FlatClose():
    RWFUNCTION(RWSTRING("FlatClose"))

    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

void: "static" = None
def ToonShadeRender(mesh, flags, paint):
    baseTexture: "RwTexture" = None

    #
    # Load up the gradient texture w/ transform to do a dot product of light direction with normals,
    # texture addressing mode will perform the clamping for us.
    # In the case where there's no light set, this matrix will pick a texel with uv coordinate (0,0)
    # which should be the darkest shade for that texture.

    RWFUNCTION(RWSTRING("ToonShadeRender"))

    # use the base texture or not depending on the flags
    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) != 0:
        baseTexture = mesh.material.texture
    else:
        baseTexture = None

    # use the material color or not depending on the flags
    if flags & rxGEOMETRY_MODULATE:
        # modulate against material color
        color = &mesh.material.color
        matColor: "D3DCOLOR" = None

        matColor = ((color.alpha) << 24) |
        ((color.red) << 16) |
        ((color.green) << 8) |
        color.blue

        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, matColor )
    else:
        # just modulate against opaque white (does nothing)
        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff )

    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACENORMAL )
    RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2 )
    RwD3D8SetTransform( D3DTS_TEXTURE0 + 0, D3D8CameraSpaceLightmatrix )

    RwD3D8SetTexture(paint.gradient, 0)

    # blend material color with shade color
    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # it also has a base texture
    if baseTexture:
        if VideoCardSupportsMultitexture:
            RwD3D8SetTexture(baseTexture, 1)

            RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0 )

            RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D8SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
    else:
        RwD3D8SetTexture(None, 1)

    if mesh.indexBuffer != None:
        RwD3D8SetIndices(mesh.indexBuffer, mesh.baseIndex)

        # Draw the indexed primitive
        RwD3D8DrawIndexedPrimitive(mesh.primType, 0, mesh.numVertices, 0, mesh.numIndices)
    else:
        RwD3D8DrawPrimitive(mesh.primType, mesh.baseIndex, mesh.numVertices)

    if not VideoCardSupportsMultitexture and baseTexture:
        RwBlendFunction srcBlend, destBlend
        zWriteEnable: "RwBool" = None

        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

        RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
        RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

        RwD3D8SetTexture(baseTexture, 0)

        RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
        RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

        _rwD3D8RenderStateVertexAlphaEnable(True)
        _rwD3D8RenderStateSrcBlend(rwBLENDZERO)
        _rwD3D8RenderStateDestBlend(rwBLENDSRCCOLOR)

        if mesh.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(mesh.primType, 0, mesh.numVertices, 0, mesh.numIndices)
        else:
            RwD3D8DrawPrimitive(mesh.primType, mesh.baseIndex, mesh.numVertices)

        _rwD3D8RenderStateVertexAlphaEnable(False)
        _rwD3D8RenderStateSrcBlend(srcBlend)
        _rwD3D8RenderStateDestBlend(destBlend)

        RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

    RWRETURNVOID()

void: "static" = None
def ToonShadeClose():
    RWFUNCTION(RWSTRING("ToonShadeClose"))

    # turn off uv generation
    RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE )

    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

    RwD3D8SetTexture(None, 1)

    RwD3D8SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

    RWRETURNVOID()

# typedef void (*PaintRender)(const RxD3D8InstanceData *mesh, RwUInt32 flags, const RpToonPaint *paint)

# typedef void (*PaintClose)(void)

static const PaintRender _paintRender[RPTOON_PAINTTYPE_COUNT] =
    FlatRender,
    ToonShadeRender

static const PaintClose _paintClose[RPTOON_PAINTTYPE_COUNT] =
    FlatClose,
    ToonShadeClose

_rpToonD3D8TempVertexPositions = 0


void: "static" = None
_rpToonD3D8UpdateVertexInfoFromVertexBuffer( RpToonGeo *toonGeo, RwResEntry *repEntry )
    #
    # The D3D8 Atomic pipe has just done some skinning/morphing into a vertex buffer.
    # Lock it, and copy it into a format the line renders like.
    # Yes, I know this is crap.
    # Remove it at the first opportunity, e.g. with a vertex shader line renderer,
    # or even by splitting the positions & normals into separate streams of RwV3ds
    # (probably would make the behaviour of the skinner/morpher more write combining cache friendly as a bonus.)
    # or meddle with the line render code to take a stream of positions & normals with a stride
    # (will be a nuisance and possibly slow as well.)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None

    RWFUNCTION( RWSTRING( "_rpToonD3D8UpdateVertexInfoFromVertexBuffer" ) )

    resEntryHeader = (repEntry + 1)
    numMeshes = resEntryHeader.numMeshes
    instancedData = (resEntryHeader + 1)
    while numMeshes -= 1:
        if instancedData.numVertices:
            stride: "RwInt32" = None
            vertexData: "RwUInt8" = None
            position: "RwV3d" = None
            normal: "RwV3d" = None

            stride = instancedData.stride

            position = _rpToonD3D8TempVertexPositions[instancedData.minVert]

            normal = toonGeo.extrusionVertexNormals[instancedData.minVert]

            if SUCCEEDED(IDirect3DVertexBuffer8_Lock( instancedData.vertexBuffer, instancedData.baseIndex * instancedData.stride, instancedData.numVertices * instancedData.stride, vertexData, D3DLOCK_NOSYSLOCK)):
                data: "RwUInt8" = None
                numVertices: "RwUInt32" = None

                data = vertexData
                numVertices = instancedData.numVertices

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *position = *(data)
                    *normal = *((data) + 1)
                    data += stride
                    position += 1
                    normal += 1
                while numVertices -= 1:

                    # Unlock the vertex buffer
                    IDirect3DVertexBuffer8_Unlock( instancedData.vertexBuffer)

        instancedData += 1

    RWRETURNVOID()

#
# D3D8MatrixTranspose
void: "static" = None
def D3D8MatrixTranspose(dstMat, srcmat):
    RWFUNCTION(RWSTRING("D3D8MatrixTranspose"))
    RWASSERT(dstMat != None)
    RWASSERT(srcmat != None)

    # Multiply out right
    dstMat.m[0][0] = srcmat.m[0][0]
    dstMat.m[1][0] = srcmat.m[0][1]
    dstMat.m[2][0] = srcmat.m[0][2]
    dstMat.m[3][0] = srcmat.m[0][3]

    # Then up
    dstMat.m[0][1] = srcmat.m[1][0]
    dstMat.m[1][1] = srcmat.m[1][1]
    dstMat.m[2][1] = srcmat.m[1][2]
    dstMat.m[3][1] = srcmat.m[1][3]

    # Then at
    dstMat.m[0][2] = srcmat.m[2][0]
    dstMat.m[1][2] = srcmat.m[2][1]
    dstMat.m[2][2] = srcmat.m[2][2]
    dstMat.m[3][2] = srcmat.m[2][3]

    # Then pos
    dstMat.m[0][3] = srcmat.m[3][0]
    dstMat.m[1][3] = srcmat.m[3][1]
    dstMat.m[2][3] = srcmat.m[3][2]
    dstMat.m[3][3] = srcmat.m[3][3]

    # And that's all folks
    RWRETURNVOID()

#
# GetProjectionTransposedMatrix
#
void: "static" = None
def GetProjectionTransposedMatrix(projectionMatrix):
    projection: "D3DMATRIX" = None

    RWFUNCTION(RWSTRING("GetProjectionTransposedMatrix"))

    RwD3D8GetTransform(D3DTS_PROJECTION, projection)

    D3D8MatrixTranspose(projectionMatrix, projection)

    RWRETURNVOID()

#
# GetWorldViewTransposedMatrix
#
void: "static" = None
def GetWorldViewTransposedMatrix(worldViewMatrix, transform):
    view: "D3DMATRIX" = None

    RWFUNCTION(RWSTRING("GetWorldViewTransposedMatrix"))

    RwD3D8GetTransform(D3DTS_VIEW, view)

    if transform != None:
        worldView: "D3DMATRIX" = None

        RwMatrixMultiply((RwMatrix *)&worldView, transform, (const RwMatrix *)&view)

        worldView._14 = 0.0
        worldView._24 = 0.0
        worldView._34 = 0.0
        worldView._44 = 1.0

        D3D8MatrixTranspose(worldViewMatrix, worldView)
    else:
        D3D8MatrixTranspose(worldViewMatrix, view)

    RWRETURNVOID()

#
# _rpToonD3D8RenderExtrudedSilhouette
#
void: "static" = None
_rpToonD3D8RenderExtrudedSilhouette(RpToonGeo *toonGeo, RwResEntry *repEntry, RwMatrix *ltmMatrix)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    mesh: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    matrixConstants = [None] * 8  # was RwV4d[8]
    lastInk = None
    oldCullMode: "RwCullMode" = None
    oldZFunc: "RwUInt32" = None
    inkColor: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpToonD3D8RenderExtrudedSilhouette"))

    GetProjectionTransposedMatrix(matrixConstants + 0)
    GetWorldViewTransposedMatrix(matrixConstants + 4, ltmMatrix)

    RwD3D8SetVertexShaderConstant(0, matrixConstants, 7)

    RwD3D8GetRenderState(D3DRS_ZFUNC, oldZFunc)
    RwD3D8SetRenderState(D3DRS_ZFUNC, D3DCMP_LESS)

    RwRenderStateGet(rwRENDERSTATECULLMODE, (void*)&oldCullMode)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLFRONT)

    # Disable vertex alpha blending
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    # Remove any texture
    RwD3D8SetTexture(None, 0)

    # Set color ops
    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # Set vertex shader
    RwD3D8SetVertexShader(FastSilhouetteVertexShader)

    # Disable any pixel shader
    RwD3D8SetPixelShader(0)

    # render each mesh
    resEntryHeader = (repEntry + 1)
    numMeshes = resEntryHeader.numMeshes
    mesh = (resEntryHeader + 1)
    while numMeshes -= 1:
        toonMat: "RpToonMaterial" = None
        currentInk = None

        toonMat = *RPTOONMATERIALGETCONSTDATA(mesh.material)

        if toonMat:
            currentInk = toonGeo.inks[toonMat.silhouetteInkID]
        else:
            currentInk = toonGeo.inks[toonGeo.edgeInkIDs[0].inkId[RPTOON_INKTYPE_SILHOUETTE]]

        if currentInk != None and currentInk.farScale_factor != 0.0:
            if lastInk != currentInk:
                lastInk = currentInk

                inkColor = ((currentInk.color.alpha) << 24) |
                ((currentInk.color.red) << 16) |
                ((currentInk.color.green) << 8) |
                currentInk.color.blue

                RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, inkColor)

                matrixConstants[7].x = (currentInk.farScale_factor) *
                (currentInk.perspectiveScale_b)

                matrixConstants[7].y = (currentInk.farScale_factor) *
                ((currentInk.perspectiveScale_a) - (currentInk.perspectiveScale_b) * (currentInk.perspectiveScale_zMin))

                matrixConstants[7].z = 0.0
                matrixConstants[7].w = 1.0

                RwD3D8SetVertexShaderConstant(7, matrixConstants + 7, 1)

            RwD3D8SetStreamSource(0, mesh.vertexBuffer, mesh.stride)

            if mesh.indexBuffer != None:
                RwD3D8SetIndices(mesh.indexBuffer, mesh.baseIndex)

                # Draw the indexed primitive
                RwD3D8DrawIndexedPrimitive(mesh.primType, 0, mesh.numVertices, 0, mesh.numIndices)
            else:
                RwD3D8DrawPrimitive(mesh.primType, mesh.baseIndex, mesh.numVertices)

        mesh += 1

    RwRenderStateSet(rwRENDERSTATECULLMODE, oldCullMode)

    RwD3D8SetRenderState(D3DRS_ZFUNC, oldZFunc)

    RWRETURNVOID()

void
_rpToonD3D8RenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    mesh: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    toonGeo: "RpToonGeo" = None
    cam: "RwCamera" = None
    lastPaintType = RPTOON_PAINTTYPE_COUNT

    RWFUNCTION(RWSTRING("_rpToonD3D8RenderCallback"))

    # Get current camera
    cam = RwCameraGetCurrentCamera()
    RWASSERT(cam)

    # grab the toon geometry info because it stores paint info we need
    if type == rpATOMIC:
        atomic = object
        g: "RpGeometry" = None

        g = RpAtomicGetGeometry(atomic)
        RWASSERT((g != None) and "atomic can't have null geometry!")

        toonGeo = RpToonGeometryGetToonGeo(g)
        RWASSERT((toonGeo != None) and "atomic can't have null toon geometry!")

        # Check clipping
        if RwD3D8CameraIsSphereFullyInsideFrustum(cam, RpAtomicGetWorldBoundingSphere(atomic)):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)
    else:
        sector = object

        RWASSERT(sector != None)

        toonGeo = RpToonWorldSectorGetToonGeo(sector)
        RWASSERT((toonGeo != None) and "sector can't have null toon geometry!")

        # Check clipping
        if RwD3D8CameraIsBBoxFullyInsideFrustum(cam, RpWorldSectorGetTightBBox(sector)):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)

    RWASSERT((toonGeo.paint != 0) and "must have a paint!")

    # Update camera space light matrix if needed
    if flags & rxGEOMETRY_LIGHT:
        UpdateCameraSpaceLightMatrix()

    # Default pixel shader
    RwD3D8SetPixelShader(0)

    # render each mesh
    resEntryHeader = (repEntry + 1)
    numMeshes = resEntryHeader.numMeshes
    mesh = (resEntryHeader + 1)
    while numMeshes -= 1:
        thePaint: "RpToonPaint" = None
        thePaintType: "RpToonPaintType" = None

        toonMat = *RPTOONMATERIALGETCONSTDATA( mesh.material )

        if mesh.vertexAlpha or (0xFF != mesh.material.color.alpha):
            _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D8RenderStateVertexAlphaEnable(False)

        # use the toon material paint override if there is one

        if toonMat and toonMat.overrideGeometryPaint and toonMat.paint:
            thePaint = toonMat.paint
        # otherwise use the geometry paint
        else:
            thePaint = toonGeo.paint

        #
        # Probably just the vertex format unless the user set a programmable one,
        # in which case there's a bunch of FFP material renderstate setting which is going to waste
        RwD3D8SetVertexShader(mesh.vertexShader)

        RwD3D8SetStreamSource(0, mesh.vertexBuffer, mesh.stride)

        # use the paint's paint type unless lightings turned off, in which case force flat
        thePaintType = thePaint.type

        if (flags & rxGEOMETRY_LIGHT) == 0 or (thePaintType == RPTOON_PAINTTYPE_TOONSHADE and thePaint.gradient == 0):
            thePaintType = RPTOON_PAINTTYPE_FLAT

        if lastPaintType != thePaintType:
            if lastPaintType != RPTOON_PAINTTYPE_COUNT:
                (_paintClose[lastPaintType])()

            lastPaintType = thePaintType

        (_paintRender[thePaintType])(mesh, flags, thePaint)

        mesh += 1

    if lastPaintType != RPTOON_PAINTTYPE_COUNT:
        (_paintClose[lastPaintType])()

    # #ifdef TRYBACKFACEEXTRUDE
    _rpToonD3D8BackfaceExtrudeRender(repEntry,object,type,flags,toonGeo)
    # #endif

    RWRETURNVOID()

static RxPipeline *
_rpToonAtomicPipelineCreate(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicPipelineCreate"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TOONPLUGIN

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

static RxPipeline *
_rpToonSectorPipelineCreate(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpToonSectorPipelineCreate"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TOONPLUGIN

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
_rpToonPipelinesCreate(void)
    instanceNode: "RxNodeDefinition" = None
    node: "RxPipelineNode" = None
    d3dCaps: "D3DCAPS8" = None

    RWFUNCTION(RWSTRING("_rpToonPipelinesCreate"))

    #
    # Create a new atomic pipeline
    D3D8ToonAtomicPipeline = _rpToonAtomicPipelineCreate()
    if not D3D8ToonAtomicPipeline:
        RWRETURN(False)

    instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()
    RWASSERT(None != instanceNode)

    node = RxPipelineFindNodeByName(D3D8ToonAtomicPipeline, instanceNode.name, None, None)
    RWASSERT(None != node)

    #
    # Set the Tooning object pipeline
    #   _rxD3D8AllInOneSetInstanceCallBack(node, _rpToonD3D8InstanceCallback);

    #
    # Morph targets will completely destroy our Toonning instance data if we don't overload this!!!
    #   _rxD3D8AllInOneSetReinstanceCallBack(node, _rpToonD3D8ReInstanceCallback);

    # Set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D8AllInOneSetLightingCallBack(node, 0)

    RxD3D8AllInOneSetRenderCallBack(node, _rpToonD3D8RenderCallback)

    #
    # Get the default object pipeline
    AtomicRenderPipeline = RxD3D8AllInOneGetRenderCallBack(node)


    #
    # Create a new world sector pipeline:
    D3D8ToonSectorPipeline = _rpToonSectorPipelineCreate()
    RWASSERT(None != D3D8ToonSectorPipeline)

    instanceNode = RxNodeDefinitionGetD3D8WorldSectorAllInOne()
    RWASSERT(None != instanceNode)

    node = RxPipelineFindNodeByName(D3D8ToonSectorPipeline, instanceNode.name, None, None)
    RWASSERT(None != node)

    RxD3D8AllInOneSetRenderCallBack(node, _rpToonD3D8RenderCallback)

    RxD3D8AllInOneSetLightingCallBack(node, 0)


    #
    # Initialize edge renderer
    _rpToonEdgeRenderInit()
    _rpToonBruteSilhouetteInit()

    _rpToonD3D8TempVertexPositions = RwMalloc(len(RwV3d) * RPTOON_MAX_VERTICES, rwID_TOONPLUGIN | rwMEMHINTDUR_GLOBAL)
    if not _rpToonD3D8TempVertexPositions:
        RWRETURN(False)

    # #ifdef TRYBACKFACEEXTRUDE
    _rpToonD3D8BackfaceExtrudeInit()
    # #endif

    # Get video card info
    d3dCaps = RwD3D8GetCaps()

    VideoCardSupportsMultitexture = (d3dCaps.MaxSimultaneousTextures > 1)

    if (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101:
        RwD3D8CreateVertexShader(FastSilhouetteVertexDecl, dwToonSilhouetteVertexShader, FastSilhouetteVertexShader, 0)

    RWRETURN(True)

RwBool
_rpToonPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpToonPipelinesDestroy"))

    if FastSilhouetteVertexShader != 0:
        RwD3D8DeleteVertexShader(FastSilhouetteVertexShader)

        FastSilhouetteVertexShader = 0

    RxPipelineDestroy(D3D8ToonAtomicPipeline)
    D3D8ToonAtomicPipeline = None

    RxPipelineDestroy(D3D8ToonSectorPipeline)
    D3D8ToonSectorPipeline = None

    RwFree(_rpToonD3D8TempVertexPositions)

    _rpToonBruteSilhouetteClean()
    _rpToonEdgeRenderClean()

    # #ifdef TRYBACKFACEEXTRUDE
    _rpToonD3D8BackfaceExtrudeDestroy()
    # #endif

    RWRETURN(True)

RxPipeline *
_rpToonD3D8GetPipeline( void )
    RWFUNCTION(RWSTRING("_rpToonD3D8GetPipeline"))
    RWRETURN(D3D8ToonAtomicPipeline)

RwBool: "static" = None
def IsMorphing(g):
    RWFUNCTION( RWSTRING( "IsMorphing" ) )

    RWRETURN( RpGeometryGetNumMorphTargets(g) > 1 )

static RpAtomic *
def ToonAtomicRender(atomic):
    toonGeo: "RpToonGeo" = None
    verts = 0, *normals = 0
    faceNormalsInvalid = False
    g: "RpGeometry" = None
    lineTransform: "RwMatrix" = None

    RWFUNCTION(RWSTRING("ToonAtomicRender"))

    g = RpAtomicGetGeometry(atomic)

    toonGeo = RpToonGeometryGetToonGeo(g)

    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defAtomicRenderCallback))(atomic)

    normals = toonGeo.extrusionVertexNormals

    if IsMorphing(g) or toonGeo.isSkinned:
        repEntry: "RwResEntry" = None

        #
        # If the mesh was dynamic, update some info for the line renderers.
        # now this is gonna be ugly and inefficient, but we can be clever later....
        RWASSERT( (rpGEOMETRYNORMALS & RpGeometryGetFlags(g)) and "skinned/morphed geometry must have normals for silhouette rendering")

        # If the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if g.numMorphTargets != 1:
            repEntry = atomic.repEntry
        else:
            repEntry = g.repEntry

        #
        # If the mesh was dynamic, update some info for the line renderers.
        # now this is gonna be ugly and inefficient, but we can be clever later....
        RWASSERT( (rpGEOMETRYNORMALS & RpGeometryGetFlags(g)) and "skinned/morphed geometry must have normals for silhouette rendering")

        _rpToonD3D8UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry)

        faceNormalsInvalid = True

        verts = _rpToonD3D8TempVertexPositions
    else:
        # just static data?
        morph: "RpMorphTarget" = None
        morph = RpGeometryGetMorphTarget(g,0)
        RWASSERT(morph != 0)
        verts = RpMorphTargetGetVertices( morph )

        # maybe dmorph or some other thing going on in the render callback chain
        if toonGeo.vertexPositionsDirty:
            faceNormalsInvalid = True

            if RpMorphTargetGetVertexNormals( morph ):
                normals = RpMorphTargetGetVertexNormals( morph )

            toonGeo.vertexPositionsDirty = False

    _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic )

    # need to transform stuff into world space
    lineTransform = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    # #ifdef RENDERLINES
    # edge detection & render
    if True:  # scoped block (python does not have those, so here is an if)
        ssp: "ScreenSpaceProjection" = None

        GetScreenSpaceProjection(ssp, lineTransform)

        _rpToonEdgeRenderPushState()
        _rpToonBruteSilhouetteRender( toonGeo, verts, normals, faceNormalsInvalid, lineTransform, ssp )
        _rpToonCreaseRender( toonGeo, verts, ssp )
        _rpToonEdgeRenderPopState()
    # #endif

    RWRETURN(atomic)

#
# \ingroup rptoond3d8
# \ref RpD3D8ToonFastSilhouetteAtomicRenderCallback is the render callback that needs
# to be set in order to enable the optimized silhouette rendering on an atomic.
#
# \param atomic Pointer to the \ref RpAtomic to be rendered.
#
# \return Returns a pointer to the atomic if successful or NULL if there is an error.
#
# \see RpAtomicSetRenderCallBack
# \see RpD3D8ToonFastSilhouetteWorldSectorRenderCallback
RpAtomic *
def RpD3D8ToonFastSilhouetteAtomicRenderCallback(atomic):
    toonGeo: "RpToonGeo" = None
    g: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpD3D8ToonFastSilhouetteAtomicRenderCallback"))

    g = RpAtomicGetGeometry(atomic)

    toonGeo = RpToonGeometryGetToonGeo(g)

    # cell shade set up paint render with custom pipeline
    AtomicDefaultRenderCallBack(atomic)

    # #ifdef RENDERLINES
    if FastSilhouetteVertexShader:
        repEntry: "RwResEntry" = None
        ltmMatrix: "RwMatrix" = None

        # If the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if g.numMorphTargets != 1:
            repEntry = atomic.repEntry
        else:
            repEntry = g.repEntry

        ltmMatrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

        RwD3D8SetRenderState(D3DRS_CLIPPING, True)

        _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic)

        _rpToonD3D8RenderExtrudedSilhouette(toonGeo, repEntry, ltmMatrix)
    else:
        verts = 0, *normals = 0
        faceNormalsInvalid = False
        lineTransform: "RwMatrix" = None

        normals = toonGeo.extrusionVertexNormals

        if IsMorphing(g) or toonGeo.isSkinned:
            repEntry: "RwResEntry" = None

            #
            # If the mesh was dynamic, update some info for the line renderers.
            # now this is gonna be ugly and inefficient, but we can be clever later....
            RWASSERT( (rpGEOMETRYNORMALS & RpGeometryGetFlags(g)) and "skinned/morphed geometry must have normals for silhouette rendering")

            # If the geometry has more than one morph target the resEntry in the
            # atomic is used else the resEntry in the geometry
            if g.numMorphTargets != 1:
                repEntry = atomic.repEntry
            else:
                repEntry = g.repEntry

            #
            # If the mesh was dynamic, update some info for the line renderers.
            # now this is gonna be ugly and inefficient, but we can be clever later....
            RWASSERT( (rpGEOMETRYNORMALS & RpGeometryGetFlags(g)) and "skinned/morphed geometry must have normals for silhouette rendering")

            _rpToonD3D8UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry)

            faceNormalsInvalid = True

            verts = _rpToonD3D8TempVertexPositions
        else:
            # just static data?
            morph: "RpMorphTarget" = None
            morph = RpGeometryGetMorphTarget(g,0)
            RWASSERT(morph != 0)
            verts = RpMorphTargetGetVertices( morph )

            # maybe dmorph or some other thing going on in the render callback chain
            if toonGeo.vertexPositionsDirty:
                faceNormalsInvalid = True

                if RpMorphTargetGetVertexNormals( morph ):
                    normals = RpMorphTargetGetVertexNormals( morph )

                toonGeo.vertexPositionsDirty = False

        _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic )

        # need to transform stuff into world space
        lineTransform = RwFrameGetLTM(RpAtomicGetFrame(atomic))

        # edge detection & render
        if True:  # scoped block (python does not have those, so here is an if)
            ssp: "ScreenSpaceProjection" = None

            GetScreenSpaceProjection(ssp, lineTransform)

            _rpToonEdgeRenderPushState()
            _rpToonBruteSilhouetteRender( toonGeo, verts, normals, faceNormalsInvalid, lineTransform, ssp )
            _rpToonEdgeRenderPopState()
    # #endif

    RWRETURN(atomic)

void
_rpToonAtomicChainAtomicRenderCallback(RpAtomic *atomic)
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicChainAtomicRenderCallback"))

    RWASSERT(atomic)

    #
    # Don't chain umpteem million times even if the stupid skinning streaming
    # code calls us umpteem million times.
    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))

    RWASSERT(toonGeo)

    if RpAtomicGetRenderCallBack(atomic) != ToonAtomicRender:
        if RpAtomicGetRenderCallBack(atomic) != RpD3D8ToonFastSilhouetteAtomicRenderCallback:
            toonGeo.defAtomicRenderCallback = RpAtomicGetRenderCallBack(atomic)
        else:
            toonGeo.defAtomicRenderCallback = AtomicDefaultRenderCallBack

        toonGeo.defSectorRenderCallback = None

        RpAtomicSetRenderCallBack(atomic, ToonAtomicRender)

    RWRETURNVOID()

void
_rpToonAtomicChainSkinnedAtomicRenderCallback(RpAtomic *atomic)
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicChainSkinnedAtomicRenderCallback"))

    toonGeo = RpToonGeometryGetToonGeo(RpAtomicGetGeometry(atomic))

    RWASSERT(toonGeo)

    toonGeo.isSkinned = True

    _rpToonAtomicChainAtomicRenderCallback(atomic)

    RWRETURNVOID()

RwBool
_rpToonAtomicPipelinesAttach(RpAtomic *atomic)
    pipeline: "RxPipeline" = None
    success: "RpAtomic" = None

    RWFUNCTION(RWSTRING("_rpToonAtomicPipelinesAttach"))

    pipeline = D3D8ToonAtomicPipeline
    RWASSERT(None != pipeline)

    success = RpAtomicSetPipeline(atomic, pipeline)

    _rpToonAtomicChainAtomicRenderCallback(atomic)

    RWRETURN(success!=0)

static RpWorldSector *
def ToonSectorRender(sector):
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("ToonSectorRender"))

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defSectorRenderCallback))(sector)

    # sector might be a space filling one
    if toonGeo.numVerts:
        # edge detection & render
        RWASSERT(sector.vertices and "sector has no vertices!")

        _rpToonUpdateWorldPerspectiveScale(toonGeo)

        # #ifdef RENDERLINES
        if True:  # scoped block (python does not have those, so here is an if)
            ssp: "ScreenSpaceProjection" = None

            GetScreenSpaceProjection(ssp, None)

            _rpToonEdgeRenderPushState()
            _rpToonBruteSilhouetteRender( toonGeo, sector.vertices, toonGeo.extrusionVertexNormals, False, None, ssp )
            _rpToonCreaseRender( toonGeo, sector.vertices, ssp )
            _rpToonEdgeRenderPopState()
        # #endif

    RWRETURN(sector)

#
# \ingroup rptoond3d8
# \ref RpD3D8ToonFastSilhouetteWorldSectorRenderCallback is the render callback that needs
# to be set in order to enable the optimized silhouette rendering on a world sector.
#
# \param sector Pointer to the \ref RpWorldSector to be rendered.
#
# \return Returns a pointer to the world sector if successful or NULL if there is an error.
#
# \see RpWorldSetSectorRenderCallBack
# \see RpD3D8ToonFastSilhouetteAtomicRenderCallback
RpWorldSector *
def RpD3D8ToonFastSilhouetteWorldSectorRenderCallback(sector):
    toonGeo: "RpToonGeo" = None

    RWAPIFUNCTION(RWSTRING("RpD3D8ToonFastSilhouetteWorldSectorRenderCallback"))

    # cell shade set up paint render with custom pipeline
    _rpSectorDefaultRenderCallBack(sector)

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    # sector might be a space filling one
    # #ifdef RENDERLINES
    if toonGeo.numVerts:
        # edge detection & render
        RWASSERT(sector.vertices and "sector has no vertices!")

        _rpToonUpdateWorldPerspectiveScale(toonGeo)

        if FastSilhouetteVertexShader:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)

            _rpToonD3D8RenderExtrudedSilhouette(toonGeo, sector.repEntry, None)
        else:
            ssp: "ScreenSpaceProjection" = None

            GetScreenSpaceProjection(ssp, None)

            _rpToonEdgeRenderPushState()
            _rpToonBruteSilhouetteRender( toonGeo, sector.vertices, toonGeo.extrusionVertexNormals, False, None, ssp )
            _rpToonEdgeRenderPopState()
    # #endif

    RWRETURN(sector)

RwBool
_rpToonSectorPipelinesAttach(RpWorldSector *sector)
    pipeline: "RxPipeline" = None
    success: "RpWorldSector" = None
    world: "RpWorld" = None
    toonGeo: "RpToonGeo" = None
    lastWorld = 0
    defSectorRenderCallback = 0

    RWFUNCTION(RWSTRING("_rpToonSectorPipelinesAttach"))

    pipeline = D3D8ToonSectorPipeline
    RWASSERT(None != pipeline)

    RWASSERT(sector != None)

    success = RpWorldSectorSetPipeline(sector, pipeline)

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    world = RpWorldSectorGetWorld(sector)
    RWASSERT(world != None)

    if not lastWorld:
        lastWorld = world
        defSectorRenderCallback = RpWorldGetSectorRenderCallBack(world)

    RWASSERT((lastWorld == world) and "multiple worlds TODO")

    # if (ToonSectorRender != RpWorldGetSectorRenderCallBack(world))
    if True:  # scoped block (python does not have those, so here is an if)
        toonGeo.defSectorRenderCallback = defSectorRenderCallback; /* RpWorldGetSectorRenderCallBack(world); */

        RpWorldSetSectorRenderCallBack(world, ToonSectorRender)

    toonGeo.defAtomicRenderCallback = None

    RWRETURN(success!=0)
