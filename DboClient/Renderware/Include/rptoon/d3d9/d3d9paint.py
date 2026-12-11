# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d9/d3d9paint.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d9/d3d9paint.c` (1984 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rplodatm import *  # noqa: F403 (it is fine)

from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)
from toon import *  # noqa: F403 (it is fine)
from edgerender import *  # noqa: F403 (it is fine)
from brutesilhouette import *  # noqa: F403 (it is fine)
from crease import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)
from d3d9toon import *  # noqa: F403 (it is fine)

from toonpixelshader import *  # noqa: F403 (it is fine)
from toonpixelshadernobase import *  # noqa: F403 (it is fine)
from toonpixelshadernocolor import *  # noqa: F403 (it is fine)
from toonpixelshadernobasenocolor import *  # noqa: F403 (it is fine)

from toonsilhouettevertexshader import *  # noqa: F403 (it is fine)

COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

RENDERLINES = True

def RpSkinD3DAtomicOnlyVertexUpdate(atomic) -> "RwBool": ...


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

# typedef void (*PaintRender)(const RxD3D9ResEntryHeader  *resEntryHeader, const RxD3D9InstanceData *mesh, RwUInt32 flags, const RpToonPaint *paint)

# typedef void (*PaintClose)(void)

D3D9ToonAtomicPipeline = None,
*D3D9ToonSectorPipeline = None

static D3DMATRIX D3D9CameraSpaceLightmatrix =
def D3DMatrixInitMacro(f, f, f, f, f, f, f, f, f, f, f, f, f, f, f, f): ...

static D3DMATRIX D3D9IdentyMatrix =
def D3DMatrixInitMacro(f, f, f, f, f, f, f, f, f, f, f, f, f, f, f, f): ...

VideoCardSupportsMultitexture = True

_rpToonD3D9TempVertexPositions = None

D3D9ToonPixelShader = None
D3D9ToonPixelShaderNoBase = None
D3D9ToonPixelShaderNoColor = None
D3D9ToonPixelShaderNoBaseNoColor = None

FastSilhouetteVertexShader = None

#
# \ingroup rptoond3d9
# \page rptoond3d9optimized Optimized Silhouette Rendering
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

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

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
            camera: "RwCamera" = None
            cameraFrame: "RwFrame" = None
            lightFrame: "RwFrame" = None
            inverseCamLTM: "RwMatrix" = None
            RwV3d *at, transLight

            camera = RwCameraGetCurrentCamera()
            RWASSERT(0 != camera)

            cameraFrame = RwCameraGetFrame(camera)
            RWASSERT(0 != cameraFrame)

            lightFrame = RpLightGetFrame(dirLight)


            RwMatrixInvert(inverseCamLTM, RwFrameGetLTM(cameraFrame))

            at = RwMatrixGetAt(RwFrameGetLTM(lightFrame))

            RwV3dTransformVector ( transLight, at, inverseCamLTM )

            D3D9CameraSpaceLightmatrix._11 = transLight.x
            D3D9CameraSpaceLightmatrix._21 = -transLight.y
            D3D9CameraSpaceLightmatrix._31 = -transLight.z
    /* if world */

    RWRETURNVOID()

void: "static" = None
def FlatRender(resEntryHeader, mesh, flags, __RWUNUSED__):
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

        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, matColor )
    else:
        # just modulate against opaque white (does nothing)
        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff )

    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) != 0 and mesh.material.texture != None:
        RwD3D9SetTexture(mesh.material.texture, 0)

        # use ordinary UV set for texture 0
        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0 )

        # blend material color with texture color
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)
    else:
        RwD3D9SetTexture(None, 0)

        # just pick up material color
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    if resEntryHeader.indexBuffer != None:
        # Draw the indexed primitive
        RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, mesh.baseIndex, 0, mesh.numVertices, mesh.startIndex, mesh.numPrimitives)
    else:
        RwD3D9DrawPrimitive(resEntryHeader.primType, mesh.baseIndex, mesh.numPrimitives)

    RWRETURNVOID()

void: "static" = None
def FlatClose():
    RWFUNCTION(RWSTRING("FlatClose"))

    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

void: "static" = None
def ToonShadeRender(resEntryHeader, mesh, flags, paint):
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

        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, matColor )
    else:
        # just modulate against opaque white (does nothing)
        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff )

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACENORMAL )
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2 )
    RwD3D9SetTransform( D3DTS_TEXTURE0 + 0, D3D9CameraSpaceLightmatrix )

    RwD3D9SetTexture(paint.gradient, 0)

    # blend material color with shade color
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # it also has a base texture
    if baseTexture:
        if VideoCardSupportsMultitexture:
            RwD3D9SetTexture(baseTexture, 1)

            RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0 )

            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
    else:
        RwD3D9SetTexture(None, 1)

    if resEntryHeader.indexBuffer != None:
        # Draw the indexed primitive
        RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, mesh.baseIndex, 0, mesh.numVertices, mesh.startIndex, mesh.numPrimitives)
    else:
        RwD3D9DrawPrimitive(resEntryHeader.primType, mesh.baseIndex, mesh.numPrimitives)

    if not VideoCardSupportsMultitexture and baseTexture:
        RwBlendFunction srcBlend, destBlend
        zWriteEnable: "RwBool" = None

        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

        RwD3D9GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, False)

        RwD3D9SetTexture(baseTexture, 0)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
        RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

        _rwD3D9RenderStateVertexAlphaEnable(True)
        _rwD3D9RenderStateSrcBlend(rwBLENDZERO)
        _rwD3D9RenderStateDestBlend(rwBLENDSRCCOLOR)

        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, mesh.baseIndex, 0, mesh.numVertices, mesh.startIndex, mesh.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, mesh.baseIndex, mesh.numPrimitives)

        _rwD3D9RenderStateVertexAlphaEnable(False)
        _rwD3D9RenderStateSrcBlend(srcBlend)
        _rwD3D9RenderStateDestBlend(destBlend)

        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

    RWRETURNVOID()

void: "static" = None
def ToonShadeClose():
    RWFUNCTION(RWSTRING("ToonShadeClose"))

    # turn off uv generation
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE )

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

    RwD3D9SetTexture(None, 1)
    RwD3D9SetTexture(None, 2)
    RwD3D9SetTexture(None, 3)
    RwD3D9SetTexture(None, 4)
    RwD3D9SetTexture(None, 5)
    RwD3D9SetTexture(None, 6)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(2, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(3, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(3, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(3, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(4, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(4, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(4, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(5, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(5, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(5, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTextureStageState(6, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(6, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(6, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    RwD3D9SetTransform(D3DTS_TEXTURE3, D3D9IdentyMatrix)
    RwD3D9SetTransform(D3DTS_TEXTURE4, D3D9IdentyMatrix)
    RwD3D9SetTransform(D3DTS_TEXTURE5, D3D9IdentyMatrix)
    RwD3D9SetTransform(D3DTS_TEXTURE6, D3D9IdentyMatrix)

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xFFFFFFFF)
    RwD3D9SetRenderState(D3DRS_ALPHATESTENABLE, False)
    RwD3D9SetRenderState(D3DRS_ALPHAREF, 0)
    RwD3D9SetRenderState(D3DRS_ALPHAFUNC, D3DCMP_ALWAYS)

    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    RWRETURNVOID()

void: "static" = None
def ToonShadePSRender(resEntryHeader, mesh, flags, paint):
    static RwV4d psConstants[2] =

    color = &mesh.material.color

    #
    # Load up the gradient texture w/ transform to do a dot product of light direction with normals,
    # texture addressing mode will perform the clamping for us.
    # In the case where there's no light set, this matrix will pick a texel with uv coordinate (0,0)
    # which should be the darkest shade for that texture.

    RWFUNCTION(RWSTRING("ToonShadePSRender"))

    RwD3D9SetTexture(paint.gradient, 0)

    psConstants[0].x = D3D9CameraSpaceLightmatrix._11
    psConstants[0].y = D3D9CameraSpaceLightmatrix._21
    psConstants[0].z = D3D9CameraSpaceLightmatrix._31

    # use the base texture or not depending on the flags
    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) != 0 and mesh.material.texture != None:
        RwD3D9SetTexture(mesh.material.texture, 1)

        RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

        # use the material color or not depending on the flags
        if (flags & rxGEOMETRY_MODULATE) != 0 and *(color) != 0xffffffff:
            psConstants[1].x = COLORSCALAR * (color.red)
            psConstants[1].y = COLORSCALAR * (color.green)
            psConstants[1].z = COLORSCALAR * (color.blue)
            psConstants[1].w = COLORSCALAR * (color.alpha)

            RwD3D9SetPixelShader(D3D9ToonPixelShader)

            RwD3D9SetPixelShaderConstant(0, psConstants, 2)
        else:
            RwD3D9SetPixelShader(D3D9ToonPixelShaderNoColor)

            RwD3D9SetPixelShaderConstant(0, psConstants, 1)
    else:
        RwD3D9SetTexture(None, 1)

        RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

        # use the material color or not depending on the flags
        if (flags & rxGEOMETRY_MODULATE) != 0 and *(color) != 0xffffffff:
            psConstants[1].x = COLORSCALAR * (color.red)
            psConstants[1].y = COLORSCALAR * (color.green)
            psConstants[1].z = COLORSCALAR * (color.blue)
            psConstants[1].w = COLORSCALAR * (color.alpha)

            RwD3D9SetPixelShader(D3D9ToonPixelShaderNoBase)

            RwD3D9SetPixelShaderConstant(0, psConstants, 2)
        else:
            RwD3D9SetPixelShader(D3D9ToonPixelShaderNoBaseNoColor)

            RwD3D9SetPixelShaderConstant(0, psConstants, 1)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, D3DTSS_TCI_CAMERASPACENORMAL)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    if resEntryHeader.indexBuffer != None:
        # Draw the indexed primitive
        RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, mesh.baseIndex, 0, mesh.numVertices, mesh.startIndex, mesh.numPrimitives)
    else:
        RwD3D9DrawPrimitive(resEntryHeader.primType, mesh.baseIndex, mesh.numPrimitives)

    RWRETURNVOID()

void: "static" = None
def ToonShadePSClose():
    RWFUNCTION(RWSTRING("ToonShadePSClose"))

    # turn off uv generation
    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE )

    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
    RwD3D9SetTexture(None, 1)

    RwD3D9SetPixelShader(None)

    RWRETURNVOID()

static PaintRender _paintRender[RPTOON_PAINTTYPE_COUNT] =
    FlatRender,
    ToonShadeRender

static PaintClose _paintClose[RPTOON_PAINTTYPE_COUNT] =
    FlatClose,
    ToonShadeClose

void: "static" = None
_rpToonD3D9UpdateVertexInfoFromVertexBuffer( RpToonGeo *toonGeo, RwResEntry *repEntry )
    #
    # The D3D9 Atomic pipe has just done some skinning/morphing into a vertex buffer.
    # Lock it, and copy it into a format the line renders like.
    # Yes, I know this is crap.
    # Remove it at the first opportunity, e.g. with a vertex shader line renderer,
    # or even by splitting the positions & normals into separate streams of RwV3ds
    # (probably would make the behaviour of the skinner/morpher more write combining cache friendly as a bonus.)
    # or meddle with the line render code to take a stream of positions & normals with a stride
    # (will be a nuisance and possibly slow as well.)
    resEntryHeader: "RxD3D9ResEntryHeader" = None

    RWFUNCTION( RWSTRING( "_rpToonD3D9UpdateVertexInfoFromVertexBuffer" ) )

    resEntryHeader = (repEntry + 1)

    if resEntryHeader.totalNumVertex:
        vertexStream: "RxD3D9VertexStream" = None
        stride: "RwInt32" = None
        vertexData: "RwUInt8" = None
        position: "RwV3d" = None
        normal: "RwV3d" = None

        # I suppose positions are always in the first stream
        vertexStream = &(resEntryHeader.vertexStream[0])

        stride = vertexStream.stride

        if SUCCEEDED(IDirect3DVertexBuffer9_Lock( (vertexStream.vertexBuffer), vertexStream.offset, (resEntryHeader.totalNumVertex) * stride, vertexData, D3DLOCK_NOSYSLOCK)):
            declaration = [None] * 18  # was D3DVERTEXELEMENT9[18]
            RwUInt32 positionType, positionOffset
            RwUInt32 normalType, normalOffset
            RwUInt32 numVertices, n
            data: "RwUInt8" = None

            if _rpToonD3D9TempVertexPositions == None:
                _rpToonD3D9TempVertexPositions = RwMalloc(len(RwV3d) * RPTOON_MAX_VERTICES, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
                RWASSERT((_rpToonD3D9TempVertexPositions != None) and "RwMalloc failed")

            position = _rpToonD3D9TempVertexPositions
            normal = toonGeo.extrusionVertexNormals

            # Calculates the texture coords offset
            IDirect3DVertexDeclaration9_GetDeclaration( resEntryHeader.vertexDeclaration, declaration, n)

            RWASSERT(n < 18)

            # Find positions and offsets
            n = 0
            while declaration[n].Usage != D3DDECLUSAGE_POSITION or declaration[n].UsageIndex != 0:
                n += 1

            RWASSERT(n < 18)

            positionType = declaration[n].Type
            positionOffset = declaration[n].Offset

            # normals
            n = 0
            while (declaration[n].Usage != D3DDECLUSAGE_NORMAL or declaration[n].UsageIndex != 0) and declaration[n].Type != D3DDECLTYPE_UNUSED:
                n += 1

            RWASSERT(n < 18)

            if declaration[n].Type != D3DDECLTYPE_UNUSED:
                normalType = declaration[n].Type
                normalOffset = declaration[n].Offset
            else:
                normal = None

            data = vertexData
            numVertices = resEntryHeader.totalNumVertex

            if positionType == D3DDECLTYPE_FLOAT3:
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *position = *((data + positionOffset))

                    data += stride
                    position += 1
                while numVertices -= 1:
                    pass  # TODO(snake): port the rest of this
                else:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        _rpD3D9VertexDeclarationUnInstV3d(positionType, position, data + positionOffset)

                        data += stride
                        position += 1
                    while numVertices -= 1:
                        pass  # TODO(snake): port the rest of this

                if normal != None:
                    data = vertexData
                    numVertices = resEntryHeader.totalNumVertex

                    if normalType == D3DDECLTYPE_FLOAT3:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            *normal = *((data + normalOffset))

                            data += stride
                            normal += 1
                        while numVertices -= 1:
                            pass  # TODO(snake): port the rest of this
                        else:
                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                _rpD3D9VertexDeclarationUnInstV3d(normalType, normal, data + normalOffset)

                                data += stride
                                normal += 1
                            while numVertices -= 1:
                                pass  # TODO(snake): port the rest of this

                # Unlock the vertex buffer
                IDirect3DVertexBuffer9_Unlock((vertexStream.vertexBuffer))

    RWRETURNVOID()

void: "static" = None
_rpToonD3D9RenderExtrudedSilhouette(RpToonGeo *toonGeo, RwResEntry *repEntry, RwMatrix *ltmMatrix)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    mesh: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    matrixConstants = [None] * 8  # was RwV4d[8]
    lastInk = None
    oldCullMode: "RwCullMode" = None
    oldZFunc: "RwUInt32" = None
    inkColor: "RwUInt32" = None
    bAlphaBlend: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpToonD3D9RenderExtrudedSilhouette"))

    _rwD3D9VSSetActiveWorldMatrix(ltmMatrix)

    _rwD3D9VSGetProjectionTransposedMatrix(matrixConstants + 0)
    _rwD3D9VSGetWorldViewTransposedMatrix(matrixConstants + 4)

    RwD3D9SetVertexShaderConstant(0, matrixConstants, 7)

    RwD3D9GetRenderState(D3DRS_ZFUNC, oldZFunc)
    RwD3D9SetRenderState(D3DRS_ZFUNC, D3DCMP_LESS)

    RwRenderStateGet(rwRENDERSTATECULLMODE, (void*)&oldCullMode)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLFRONT)

    # Disable vertex alpha blending
    RwRenderStateGet(rwRENDERSTATEVERTEXALPHAENABLE, (void *)&bAlphaBlend)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

    # Remove any texture
    RwD3D9SetTexture(None, 0)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    # Set color ops
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # render each mesh
    resEntryHeader = (repEntry + 1)

    # Set indices
    RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Vertex buffers
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    # Vertex declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # Set vertex shader
    RwD3D9SetVertexShader(FastSilhouetteVertexShader)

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

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, inkColor)

                matrixConstants[7].x = (currentInk.farScale_factor) *
                (currentInk.perspectiveScale_b)

                matrixConstants[7].y = (currentInk.farScale_factor) *
                ((currentInk.perspectiveScale_a) - (currentInk.perspectiveScale_b) * (currentInk.perspectiveScale_zMin))

                matrixConstants[7].z = 0.0
                matrixConstants[7].w = 1.0

                RwD3D9SetVertexShaderConstant(7, matrixConstants + 7, 1)

            if resEntryHeader.indexBuffer != None:
                # Draw the indexed primitive
                RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, mesh.baseIndex, 0, mesh.numVertices, mesh.startIndex, mesh.numPrimitives)
            else:
                RwD3D9DrawPrimitive(resEntryHeader.primType, mesh.baseIndex, mesh.numPrimitives)

        mesh += 1

    RwRenderStateSet(rwRENDERSTATECULLMODE, oldCullMode)

    #. 2006. 5. 23. nonstopdj
    #. alpha blend state retore.
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, bAlphaBlend)

    RwD3D9SetRenderState(D3DRS_ZFUNC, oldZFunc)

    RWRETURNVOID()

void
_rpToonD3D9RenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    #const RxD3D9ResEntryHeader  *resEntryHeader;
    #const RxD3D9InstanceData    *mesh;
    #RwInt32                 numMeshes;
    toonGeo: "RpToonGeo" = None
    cam: "RwCamera" = None
    lastPaintType = RPTOON_PAINTTYPE_COUNT

    RWFUNCTION(RWSTRING("_rpToonD3D9RenderCallback"))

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

        if toonGeo == None:
            _rxD3D9DefaultRenderCallback(repEntry, object, type, flags)
            RWRETURNVOID()

        # Check clipping
        if RwD3D9CameraIsSphereFullyInsideFrustum(cam, RpAtomicGetWorldBoundingSphere(atomic)):
            RwD3D9SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D9SetRenderState(D3DRS_CLIPPING, True)
    else:
        sector = object

        RWASSERT(sector != None)

        toonGeo = RpToonWorldSectorGetToonGeo(sector)
        RWASSERT((toonGeo != None) and "sector can't have null toon geometry!")

        # Check clipping
        if RwD3D9CameraIsBBoxFullyInsideFrustum(cam, RpWorldSectorGetTightBBox(sector)):
            RwD3D9SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    #. 2006. 5. 12. nonstopdj
    #RWASSERT((toonGeo->paint != 0) && "must have a paint!");

    #/* Update camera space light matrix if needed */
    #if (flags & rxGEOMETRY_LIGHT)
    #{
    #    UpdateCameraSpaceLightMatrix();
    #}

    #/* Default pixel shader */
    #RwD3D9SetPixelShader(NULL);

    #/* Set shared index buffer */
    #resEntryHeader = (const RxD3D9ResEntryHeader *)(repEntry + 1);

    #RwD3D9SetIndices(resEntryHeader->indexBuffer);

    #/* Vertex buffers */
    #_rwD3D9SetStreams(resEntryHeader->vertexStream,
    #                  resEntryHeader->useOffsets);

    #/* Vertex declaration */
    #RwD3D9SetVertexDeclaration(resEntryHeader->vertexDeclaration);

    #/* render each mesh */
    #numMeshes = resEntryHeader->numMeshes;
    #mesh = (const RxD3D9InstanceData *)(resEntryHeader + 1);
    #while (numMeshes--)
    #{
    #    RpToonPaint     *thePaint;
    #    RpToonPaintType thePaintType;

    #    const RpToonMaterial *toonMat = *RPTOONMATERIALGETCONSTDATA( mesh->material );

    #    if (mesh->vertexAlpha ||
    #       (0xFF != mesh->material->color.alpha))
    #    {
    #       _rwD3D9RenderStateVertexAlphaEnable(TRUE);
    #    }
    #    else
    #    {
    #       _rwD3D9RenderStateVertexAlphaEnable(FALSE);
    #    }

    #    /* use the toon material paint override if there is one */

    #    if (toonMat && toonMat->overrideGeometryPaint && toonMat->paint)
    #    {
    #       thePaint = toonMat->paint;
    #    }
    #    /* otherwise use the geometry paint */
    #    else
    #    {
    #       thePaint = toonGeo->paint;
    #    }

    #    /* Vertex shader */
    #    RwD3D9SetVertexShader(mesh->vertexShader);

    #    /* use the paint's paint type unless lightings turned off, in which case force flat */

    #    thePaintType = thePaint->type;

    #    if ( (flags & rxGEOMETRY_LIGHT) == 0 ||
    #         (thePaintType == RPTOON_PAINTTYPE_TOONSHADE &&
    #          thePaint->gradient == 0) )
    #    {
    #        thePaintType = RPTOON_PAINTTYPE_FLAT;
    #    }

    #    if (lastPaintType != thePaintType)
    #    {
    #        if (lastPaintType != RPTOON_PAINTTYPE_COUNT)
    #        {
    #            (_paintClose[lastPaintType])();
    #        }

    #        lastPaintType = thePaintType;
    #    }

    #    (_paintRender[thePaintType])(resEntryHeader, mesh, flags, thePaint);

    #    mesh++;
    #}

    #if (lastPaintType != RPTOON_PAINTTYPE_COUNT)
    #{
    #    (_paintClose[lastPaintType])();
    #}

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
            instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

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
            instanceNode = RxNodeDefinitionGetD3D9WorldSectorAllInOne()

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
    d3dCaps: "D3DCAPS9" = None

    RWFUNCTION(RWSTRING("_rpToonPipelinesCreate"))

    #
    # Create a new atomic pipeline
    D3D9ToonAtomicPipeline = _rpToonAtomicPipelineCreate()
    if not D3D9ToonAtomicPipeline:
        RWRETURN(False)

    instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()
    RWASSERT(None != instanceNode)

    node = RxPipelineFindNodeByName(D3D9ToonAtomicPipeline, instanceNode.name, None, None)
    RWASSERT(None != node)

    # Set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(node, None)

    RxD3D9AllInOneSetRenderCallBack(node, _rpToonD3D9RenderCallback)


    #
    # Create a new world sector pipeline:
    D3D9ToonSectorPipeline = _rpToonSectorPipelineCreate()
    RWASSERT(None != D3D9ToonSectorPipeline)

    instanceNode = RxNodeDefinitionGetD3D9WorldSectorAllInOne()
    RWASSERT(None != instanceNode)

    node = RxPipelineFindNodeByName(D3D9ToonSectorPipeline, instanceNode.name, None, None)
    RWASSERT(None != node)

    # Set Lighting callback - just turn it off for now to prevent hw lighting being set up
    RxD3D9AllInOneSetLightingCallBack(node, None)

    RxD3D9AllInOneSetRenderCallBack(node, _rpToonD3D9RenderCallback)


    #
    # Initialize edge renderer
    _rpToonEdgeRenderInit()
    _rpToonBruteSilhouetteInit()

    # Get video card info
    d3dCaps = RwD3D9GetCaps()

    VideoCardSupportsMultitexture =
    (d3dCaps.MaxSimultaneousTextures > 1)

    if (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101:
        RwD3D9CreateVertexShader(dwToonSilhouetteVertexShader, FastSilhouetteVertexShader)

    if (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0200:
        RwDebugSendMessage(rwDEBUGMESSAGE, "Toon plugin", "Device supports pixel shaders version 2_0 and using them to normalize the normal per pixel.")

        RwD3D9CreatePixelShader(dwToonPixelShader, D3D9ToonPixelShader)

        RwD3D9CreatePixelShader(dwToonPixelShaderNoBase, D3D9ToonPixelShaderNoBase)

        RwD3D9CreatePixelShader(dwToonPixelShaderNoColor, D3D9ToonPixelShaderNoColor)

        RwD3D9CreatePixelShader(dwToonPixelShaderNoBaseNoColor, D3D9ToonPixelShaderNoBaseNoColor)

        _paintRender[RPTOON_PAINTTYPE_TOONSHADE] = ToonShadePSRender

        _paintClose[RPTOON_PAINTTYPE_TOONSHADE] = ToonShadePSClose

    RWRETURN(True)

RwBool
_rpToonPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpToonPipelinesDestroy"))

    if D3D9ToonPixelShaderNoBaseNoColor != None:
        RwD3D9DeletePixelShader(D3D9ToonPixelShaderNoBaseNoColor)
        D3D9ToonPixelShaderNoBaseNoColor = None

    if D3D9ToonPixelShaderNoColor != None:
        RwD3D9DeletePixelShader(D3D9ToonPixelShaderNoColor)
        D3D9ToonPixelShaderNoColor = None

    if D3D9ToonPixelShaderNoBase != None:
        RwD3D9DeletePixelShader(D3D9ToonPixelShaderNoBase)
        D3D9ToonPixelShaderNoBase = None

    if D3D9ToonPixelShader != None:
        RwD3D9DeletePixelShader(D3D9ToonPixelShader)
        D3D9ToonPixelShader = None

    if FastSilhouetteVertexShader != None:
        RwD3D9DeleteVertexShader(FastSilhouetteVertexShader)
        FastSilhouetteVertexShader = None

    RxPipelineDestroy(D3D9ToonAtomicPipeline)
    D3D9ToonAtomicPipeline = None

    RxPipelineDestroy(D3D9ToonSectorPipeline)
    D3D9ToonSectorPipeline = None

    if _rpToonD3D9TempVertexPositions != None:
        RwFree(_rpToonD3D9TempVertexPositions)
        _rpToonD3D9TempVertexPositions = None

    _rpToonBruteSilhouetteClean()
    _rpToonEdgeRenderClean()

    RWRETURN(True)

RxPipeline *
_rpToonD3D9GetPipeline( void )
    RWFUNCTION(RWSTRING("_rpToonD3D9GetPipeline"))
    RWRETURN(D3D9ToonAtomicPipeline)

RwBool: "static" = None
def IsMorphing(g):
    RWFUNCTION( RWSTRING( "IsMorphing" ) )

    RWRETURN( RpGeometryGetNumMorphTargets(g) > 1 )


RpAtomic *
def RpToonAtomicRender(atomic):
    toonGeo: "RpToonGeo" = None
    verts = 0, *normals = 0
    faceNormalsInvalid = False
    g: "RpGeometry" = None
    lineTransform: "RwMatrix" = None

    RWFUNCTION(RWSTRING("ToonAtomicRender"))

    g = RpAtomicGetGeometry(atomic)

    toonGeo = RpToonGeometryGetToonGeo(g)

    RpSkinD3DAtomicOnlyVertexUpdate(atomic)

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

        # normals are copied over toonGeo->extrusionVertexNormals!
        _rpToonD3D9UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry)

        faceNormalsInvalid = True

        verts = _rpToonD3D9TempVertexPositions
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


static RpAtomic *
def ToonAtomicRender(atomic):
    toonGeo: "RpToonGeo" = None
    verts = 0, *normals = 0
    faceNormalsInvalid = False
    g: "RpGeometry" = None
    lineTransform: "RwMatrix" = None
    #RwUInt32 specialRenderingFlag;
    #RpAtomicCallBackRender	pFunc;

    RWFUNCTION(RWSTRING("ToonAtomicRender"))

    g = RpAtomicGetGeometry(atomic)

    toonGeo = RpToonGeometryGetToonGeo(g)

    #. 2006. 5. 23. nonstopdj
    #. we need not defatomicRenderCallback.
    RpSkinD3DAtomicOnlyVertexUpdate(atomic)
    # cell shade set up paint render with custom pipeline
    (*(toonGeo.defAtomicRenderCallback))(atomic)

    # edge detection & render
    if FastSilhouetteVertexShader != None:
        repEntry: "RwResEntry" = None
        ltmMatrix: "RwMatrix" = None

        # If the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if g.numMorphTargets != 1:
            repEntry = atomic.repEntry
        else:
            repEntry = g.repEntry

        if not repEntry or IsBadReadPtr(repEntry, len(RwResEntry)):
            RWRETURN(atomic)

        ltmMatrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

        RwD3D9SetRenderState(D3DRS_CLIPPING, True)

        _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic)

        _rpToonD3D9RenderExtrudedSilhouette(toonGeo, repEntry, ltmMatrix)
    else:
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

            if not repEntry or IsBadReadPtr(repEntry, len(RwResEntry)):
                RWRETURN(atomic)

            # normals are copied over toonGeo->extrusionVertexNormals!
            _rpToonD3D9UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry)

            faceNormalsInvalid = True

            verts = _rpToonD3D9TempVertexPositions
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
            _rpToonBruteSilhouetteRenderOptimized(toonGeo, verts, normals, faceNormalsInvalid, lineTransform, ssp)
            _rpToonEdgeRenderPopState()

    #   normals = toonGeo->extrusionVertexNormals;

    #if (IsMorphing(g) || toonGeo->isSkinned)
    #{
    #	RwResEntry *repEntry;

    #	/*
    #	If the mesh was dynamic, update some info for the line renderers.
    #	now this is gonna be ugly and inefficient, but we can be clever later....
    #	*/
    #	RWASSERT( (rpGEOMETRYNORMALS & RpGeometryGetFlags(g)) && "skinned/morphed geometry must have normals for silhouette rendering");

    #	/* If the geometry has more than one morph target the resEntry in the
    #	* atomic is used else the resEntry in the geometry */
    #	if (g->numMorphTargets != 1)
    #	{
    #		repEntry = atomic->repEntry;
    #	}
    #	else
    #	{
    #		repEntry = g->repEntry;
    #	}

    #	/* normals are copied over toonGeo->extrusionVertexNormals! */
    #	_rpToonD3D9UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry);

    #	faceNormalsInvalid = TRUE;

    #	verts = _rpToonD3D9TempVertexPositions;
    #}
    #else
    #{
    #	/* just static data? */
    #	RpMorphTarget *morph;
    #	morph = RpGeometryGetMorphTarget(g,0);
    #	RWASSERT(morph != 0);
    #	verts = RpMorphTargetGetVertices( morph );

    #	/* maybe dmorph or some other thing going on in the render callback chain */
    #	if (toonGeo->vertexPositionsDirty)
    #	{
    #		faceNormalsInvalid = TRUE;

    #		if (RpMorphTargetGetVertexNormals( morph ))
    #		{
    #			normals = RpMorphTargetGetVertexNormals( morph );
    #		}

    #		toonGeo->vertexPositionsDirty = FALSE;
    #	}
    #}

    #_rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic );

    #/* need to transform stuff into world space */
    #lineTransform = RwFrameGetLTM(RpAtomicGetFrame(atomic));

    #/* edge detection & render */
    #{
    #	ScreenSpaceProjection   ssp;

    #	GetScreenSpaceProjection(&ssp, lineTransform);

    #	_rpToonEdgeRenderPushState();
    #	_rpToonBruteSilhouetteRenderOptimized(toonGeo, verts, normals, faceNormalsInvalid, lineTransform, &ssp);
    #	_rpToonEdgeRenderPopState();
    #}

    RWRETURN(atomic)

#
# \ingroup rptoond3d9
# \ref RpD3D9ToonFastSilhouetteAtomicRenderCallback is the render callback that needs
# to be set in order to enable the optimized silhouette rendering on an atomic.
#
# \param atomic Pointer to the \ref RpAtomic to be rendered.
#
# \return Returns a pointer to the atomic if successful or NULL if there is an error.
#
# \see RpAtomicSetRenderCallBack
# \see RpD3D9ToonFastSilhouetteWorldSectorRenderCallback
RpAtomic *
def RpD3D9ToonFastSilhouetteAtomicRenderCallback(atomic):
    toonGeo: "RpToonGeo" = None
    verts = 0, *normals = 0
    faceNormalsInvalid = False
    g: "RpGeometry" = None
    lineTransform: "RwMatrix" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9ToonFastSilhouetteAtomicRenderCallback"))

    g = RpAtomicGetGeometry(atomic)

    toonGeo = RpToonGeometryGetToonGeo(g)

    # cell shade set up paint render with custom pipeline
    AtomicDefaultRenderCallBack(atomic)

    # edge detection & render
    if FastSilhouetteVertexShader != None:
        repEntry: "RwResEntry" = None
        ltmMatrix: "RwMatrix" = None

        # If the geometry has more than one morph target the resEntry in the
        # atomic is used else the resEntry in the geometry
        if g.numMorphTargets != 1:
            repEntry = atomic.repEntry
        else:
            repEntry = g.repEntry

        ltmMatrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

        RwD3D9SetRenderState(D3DRS_CLIPPING, True)

        _rpToonUpdateAtomicPerspectiveScale(toonGeo, atomic)

        _rpToonD3D9RenderExtrudedSilhouette(toonGeo, repEntry, ltmMatrix)
    else:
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

            # normals are copied over toonGeo->extrusionVertexNormals!
            _rpToonD3D9UpdateVertexInfoFromVertexBuffer(toonGeo, repEntry)

            faceNormalsInvalid = True

            verts = _rpToonD3D9TempVertexPositions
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
            _rpToonBruteSilhouetteRenderOptimized(toonGeo, verts, normals, faceNormalsInvalid, lineTransform, ssp)
            _rpToonEdgeRenderPopState()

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
        if RpAtomicGetRenderCallBack(atomic) != RpD3D9ToonFastSilhouetteAtomicRenderCallback:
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

    pipeline = D3D9ToonAtomicPipeline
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
# \ingroup rptoond3d9
# \ref RpD3D9ToonFastSilhouetteWorldSectorRenderCallback is the render callback that needs
# to be set in order to enable the optimized silhouette rendering on a world sector.
#
# \param sector Pointer to the \ref RpWorldSector to be rendered.
#
# \return Returns a pointer to the world sector if successful or NULL if there is an error.
#
# \see RpWorldSetSectorRenderCallBack
# \see RpD3D9ToonFastSilhouetteAtomicRenderCallback
RpWorldSector *
def RpD3D9ToonFastSilhouetteWorldSectorRenderCallback(sector):
    toonGeo: "RpToonGeo" = None

    RWAPIFUNCTION(RWSTRING("RpD3D9ToonFastSilhouetteWorldSectorRenderCallback"))

    # cell shade set up paint render with custom pipeline
    _rpSectorDefaultRenderCallBack(sector)

    toonGeo = RpToonWorldSectorGetToonGeo(sector)

    # sector might be a space filling one
    # #ifdef RENDERLINES
    if toonGeo.numVerts:
        # edge detection & render
        RWASSERT(sector.vertices and "sector has no vertices!")

        _rpToonUpdateWorldPerspectiveScale(toonGeo)

        if FastSilhouetteVertexShader != None:
            RwD3D9SetRenderState(D3DRS_CLIPPING, True)

            _rpToonD3D9RenderExtrudedSilhouette(toonGeo, sector.repEntry, None)
        else:
            ssp: "ScreenSpaceProjection" = None

            GetScreenSpaceProjection(ssp, None)

            _rpToonEdgeRenderPushState()
            _rpToonBruteSilhouetteRenderOptimized(toonGeo, sector.vertices, toonGeo.extrusionVertexNormals, False, None, ssp)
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

    pipeline = D3D9ToonSectorPipeline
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
