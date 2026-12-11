# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmap/d3d9/normmapd3d9skin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpnormmap/d3d9/normmapd3d9skin.c` (911 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# normmapd3d9skin.c
#

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpnormmap import *  # noqa: F403 (it is fine)
from normmap import *  # noqa: F403 (it is fine)
from normmapd3d9 import *  # noqa: F403 (it is fine)

from ...skin2.d3d9.skind3d9 import *  # noqa: F403 (it is fine)

# --- Global ---

# --- Local Variables ---

NormalMapAtomicPipeline = None
NormalMapAtomicSkinPipeline = None

#
#
void
def RpNormMapAtomicInitialize(atomic, pipeline):
    RWAPIFUNCTION(RWSTRING("RpNormMapAtomicInitialize"))
    RWASSERT(atomic != None)

    if NormalMapSupported:
        geometry: "RpGeometry" = None
        flags: "RpD3D9GeometryUsageFlag" = None

        geometry = RpAtomicGetGeometry(atomic)

        flags = RpD3D9GeometryGetUsageFlags(geometry)

        flags |= rpD3D9GEOMETRYUSAGE_CREATETANGENTS

        RpD3D9GeometrySetUsageFlags(geometry, flags)

    if pipeline == rpNORMMAPATOMICSKINNEDPIPELINE:
        RpAtomicSetPipeline(atomic, NormalMapAtomicSkinPipeline)
    else:
        RWASSERT(pipeline == rpNORMMAPATOMICSTATICPIPELINE)

        RpAtomicSetPipeline(atomic, NormalMapAtomicPipeline)

    RWRETURNVOID()

#
# _rpSkinD3D9EnumerateLights
static RwV4d *
def NormalMapSkinEnumerateLights(object, type, shaderConstantPtr, desc):
    atomic: "RpAtomic" = None

    RWFUNCTION(RWSTRING("NormalMapSkinEnumerateLights"))
    RWASSERT(type == rpATOMIC)

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    atomic = object

    NormalMapMainLight = _rpNormMapMainLightActive

    if _rpNormMapAmbientLightActive != None:
        color: "RwRGBAReal" = None

        color = RpLightGetColor(_rpNormMapAmbientLightActive)

        # Accumulate ambient light color
        NormalMapAmbientColor.red = color.red
        NormalMapAmbientColor.green = color.green
        NormalMapAmbientColor.blue = color.blue
    else:
        NormalMapAmbientColor.red = 0.0
        NormalMapAmbientColor.green = 0.0
        NormalMapAmbientColor.blue = 0.0

    NormalMapAmbientColor.alpha = 0.0

    desc.numDirectionalLights = 0
    desc.numPointLights = 0
    desc.numSpotLights = 0

    if None != RWSRCGLOBAL(curWorld) and (_rpNormMapMainLightActive == None or _rpNormMapAmbientLightActive == None):
        world: "RpWorld" = None
        const RwLLLink *cur, *end

        #
        # Global lights, (Directional & Ambient)
        world = RWSRCGLOBAL(curWorld)

        cur = rwLinkListGetFirstLLLink(world.directionalLightList)
        end = rwLinkListGetTerminator(world.directionalLightList)
        while cur != end:
            light: "RpLight" = None

            light = rwLLLinkGetData(cur, RpLight, inWorld)

            # NB light may actually be a dummyTie from a enclosing ForAll
            if light and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
                if RpLightGetType(light) == rpLIGHTDIRECTIONAL:
                    # We are just using one of them !!!
                    if NormalMapMainLight == None:
                        NormalMapMainLight = light
                else:
                    if _rpNormMapAmbientLightActive == None:
                        color: "RwRGBAReal" = None

                        color = RpLightGetColor(light)

                        # Accumulate ambient light color
                        NormalMapAmbientColor.red += color.red
                        NormalMapAmbientColor.green += color.green
                        NormalMapAmbientColor.blue += color.blue

            # Next
            cur = rwLLLinkGetNext(cur)

        #
        # Local Lights, (Point, Soft & Soft spot)
        if NormalMapMainLight == None:
            # Increase the marker !
            RWSRCGLOBAL(lightFrame)++

            # For all sectors that this atomic lies in, apply all lights within
            cur = rwLinkListGetFirstLLLink(atomic.llWorldSectorsInAtomic)
            end = rwLinkListGetTerminator(atomic.llWorldSectorsInAtomic)
            while cur != end:
                tpTie = rwLLLinkGetData(cur, RpTie, lWorldSectorInAtomic)
                const RwLLLink *curLight, *endLight

                # Lights in the sector
                curLight = rwLinkListGetFirstLLLink(tpTie.worldSector.lightsInWorldSector)
                endLight = rwLinkListGetTerminator(tpTie.worldSector.lightsInWorldSector)

                while curLight != endLight:
                    lightTie: "RpLightTie" = None

                    lightTie = rwLLLinkGetData(curLight, RpLightTie, lightInWorldSector)

                    # NB lightTie may actually be a dummyTie from a enclosing ForAll

                    # Check to see if the light has already been applied and is set to
                    # light atomics
                    if lightTie.light and (lightTie.light.lightFrame != RWSRCGLOBAL(lightFrame)) and (rwObjectTestFlags(lightTie.light, rpLIGHTLIGHTATOMICS)):
                        matrixLight: "RwMatrix" = None
                        pos: "RwV3d" = None
                        sphere: "RwSphere" = None
                        distanceVector: "RwV3d" = None
                        distanceSquare: "RwReal" = None
                        distanceCollision: "RwReal" = None

                        # don't light this atomic with the same light again!
                        lightTie.light.lightFrame = RWSRCGLOBAL(lightFrame)

                        # Does the light intersect the atomics bounding sphere
                        matrixLight = RwFrameGetLTM(RpLightGetFrame(lightTie.light))

                        pos = &(matrixLight.pos)

                        sphere = RpAtomicGetWorldBoundingSphere(atomic)

                        RwV3dSub(distanceVector, &(sphere.center), pos)

                        distanceSquare = RwV3dDotProduct(distanceVector, distanceVector)

                        distanceCollision = (sphere.radius + RpLightGetRadius(lightTie.light))

                        if distanceSquare < (distanceCollision * distanceCollision):
                            # We are just using one of them !!!
                            NormalMapMainLight = lightTie.light
                            break

                    # Next
                    curLight = rwLLLinkGetNext(curLight)

                # Next one
                cur = rwLLLinkGetNext(cur)

    # Ambient light, not used
    shaderConstantPtr.x = NormalMapAmbientColor.red
    shaderConstantPtr.y = NormalMapAmbientColor.green
    shaderConstantPtr.z = NormalMapAmbientColor.blue
    shaderConstantPtr.w = 1.0
    shaderConstantPtr += 1

    if NormalMapMainLight != None:
        frame: "RwFrame" = None
        ltm: "RwMatrix" = None
        matrixLight: "RwMatrix" = None
        color: "RwRGBAReal" = None

        frame = RpAtomicGetFrame(atomic)
        ltm = RwFrameGetLTM(frame)

        matrixLight = RwFrameGetLTM(RpLightGetFrame(NormalMapMainLight))

        if RpLightGetType(NormalMapMainLight) == rpLIGHTDIRECTIONAL:
            dirLight: "RwV3d" = None
            matrixObjectNoScale: "RwMatrix" = None
            matrixObjectNoScaleInverted: "RwMatrix" = None
            dirLightObjectSpace: "RwV3d" = None
            unused: "RwReal" = None

            if rwMatrixTestFlags(ltm, rwMATRIXTYPEORTHONORMAL) != rwMATRIXTYPEORTHONORMAL:
                RwMatrixOrthoNormalize(matrixObjectNoScale, ltm)
                RwMatrixInvert(matrixObjectNoScaleInverted, matrixObjectNoScale)
            else:
                RwMatrixInvert(matrixObjectNoScaleInverted, ltm)

            # Get light dir
            dirLight = &(matrixLight.at)

            RwV3dTransformVector(dirLightObjectSpace, dirLight, matrixObjectNoScaleInverted)

            shaderConstantPtr.x = -(dirLightObjectSpace.x)
            shaderConstantPtr.y = -(dirLightObjectSpace.y)
            shaderConstantPtr.z = -(dirLightObjectSpace.z)

            _rwV3dNormalizeMacro(unused, shaderConstantPtr, shaderConstantPtr)

            shaderConstantPtr.w = 0.5

            shaderConstantPtr += 1

            # Set the light color
            color = RpLightGetColor(NormalMapMainLight)
            shaderConstantPtr.x = color.red
            shaderConstantPtr.y = color.green
            shaderConstantPtr.z = color.blue
            shaderConstantPtr.w = 1.
            shaderConstantPtr += 1

            desc.numDirectionalLights = 1
        elif RpLightGetType(NormalMapMainLight) == rpLIGHTPOINT:
            matrixObjectInverted: "RwMatrix" = None
            radiusLight: "RwReal" = None
            posLight: "RwV3d" = None

            RwMatrixInvert(matrixObjectInverted, ltm)

            # Get light radius
            if rwMatrixTestFlags(ltm, rwMATRIXTYPEORTHONORMAL) != rwMATRIXTYPEORTHONORMAL:
                radiousLocal: "RwV3d" = None
                lengthLocal: "RwReal" = None

                radiousLocal.x = 0.57735026918962576450914878050196
                radiousLocal.y = 0.57735026918962576450914878050196
                radiousLocal.z = 0.57735026918962576450914878050196

                RwV3dTransformVector( radiousLocal, radiousLocal, matrixObjectInverted )

                lengthLocal = RwV3dLength(radiousLocal)

                radiusLight = RpLightGetRadius(NormalMapMainLight)
                shaderConstantPtr.x = -(lengthLocal / radiusLight)
            else:
                radiusLight = RpLightGetRadius(NormalMapMainLight)
                shaderConstantPtr.x = -(1. / radiusLight)
            shaderConstantPtr.y = 1.0
            shaderConstantPtr.z = 0.5
            shaderConstantPtr.w = 0.0
            shaderConstantPtr += 1

            # Get light dir
            posLight = &(matrixLight.pos)

            RwV3dTransformPoint(shaderConstantPtr, posLight, matrixObjectInverted)
            shaderConstantPtr.w = 0.0
            shaderConstantPtr += 1

            # Set the light color
            color = RpLightGetColor(NormalMapMainLight)
            shaderConstantPtr.x = color.red
            shaderConstantPtr.y = color.green
            shaderConstantPtr.z = color.blue
            shaderConstantPtr.w = 1.
            shaderConstantPtr += 1

            desc.numPointLights = 1
        elif RpLightGetType(NormalMapMainLight) == rpLIGHTSPOT or RpLightGetType(NormalMapMainLight) == rpLIGHTSPOTSOFT:
            matrixObjectInverted: "RwMatrix" = None
            radiusLight: "RwReal" = None
            posLight: "RwV3d" = None

            RwMatrixInvert(matrixObjectInverted, ltm)

            # Get light radius
            if rwMatrixTestFlags(ltm, rwMATRIXTYPEORTHONORMAL) != rwMATRIXTYPEORTHONORMAL:
                radiousLocal: "RwV3d" = None
                lengthLocal: "RwReal" = None

                radiousLocal.x = 0.57735026918962576450914878050196
                radiousLocal.y = 0.57735026918962576450914878050196
                radiousLocal.z = 0.57735026918962576450914878050196

                RwV3dTransformVector( radiousLocal, radiousLocal, matrixObjectInverted )

                lengthLocal = RwV3dLength(radiousLocal)

                radiusLight = RpLightGetRadius(NormalMapMainLight)
                shaderConstantPtr.x = -(lengthLocal / radiusLight)
            else:
                radiusLight = RpLightGetRadius(NormalMapMainLight)
                shaderConstantPtr.x = -(1. / radiusLight)
            shaderConstantPtr.y = 1.0
            shaderConstantPtr.z = 0.5
            shaderConstantPtr.w = 0.0
            shaderConstantPtr += 1

            # Get light dir
            posLight = &(matrixLight.pos)

            RwV3dTransformPoint(shaderConstantPtr, posLight, matrixObjectInverted)
            shaderConstantPtr.w = 0.0
            shaderConstantPtr += 1

            # Set the light color
            color = RpLightGetColor(NormalMapMainLight)
            shaderConstantPtr.x = color.red
            shaderConstantPtr.y = color.green
            shaderConstantPtr.z = color.blue
            shaderConstantPtr.w = 1.
            shaderConstantPtr += 1

            desc.numSpotLights = 1

    RWRETURN(shaderConstantPtr)

#
# NormalMapSkinGetMaterialShaderCallBack
static void *
def NormalMapSkinGetMaterialShaderCallBack(material, desc, dispatch):
    RWFUNCTION(RWSTRING("NormalMapSkinGetMaterialShaderCallBack"))
    RWASSERT(material != None)
    RWASSERT(desc != None)
    RWASSERT(dispatch != None)

    desc.effect = 0

    if desc.normals and desc.numTexCoords > 0 and (desc.numDirectionalLights or desc.numPointLights or desc.numSpotLights):
        normalmapext: "NormalMapExt" = None

        normalmapext = CONSTMATERIALGETNORMALMAP(material)

        if normalmapext.envMap != None:
            desc.effect = rwD3D9VERTEXSHADEREFFECT_NORMALENVMAP
        else:
            desc.effect = rwD3D9VERTEXSHADEREFFECT_NORMALMAP

    RWRETURN(_rpD3D9GetVertexShader(desc, dispatch))

#
#
void: "static" = None
def NormalMapSkinRenderCallBack(resEntryHeader, instancedMesh, desc, dispatch):
    normalmapext: "NormalMapExt" = None

    surfProp: "RwSurfaceProperties" = None
    materialcolor: "RwRGBA" = None

    RWFUNCTION(RWSTRING("NormalMapSkinRenderCallBack"))

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:  #validation check
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        RWRETURNVOID()
    #<@

    surfProp = instancedMesh.material.surfaceProps
    materialcolor = instancedMesh.material.color

    normalmapext = CONSTMATERIALGETNORMALMAP(instancedMesh.material)

    # Set lights colors
    if NormalMapMainLight != None:
        constantsPS: "NormalMapPixelShaderConstants" = None

        color: "RwRGBAReal" = None

        if normalmapext.envMap != None:
            result: "D3DMATRIX" = None

            if desc.prelit:
                if instancedMesh.material.texture != None:
                    if normalmapext.modulateEnvMap:
                        RwD3D9SetPixelShader(NormalMapEnvMapMetalPrelitPixelShader)
                    else:
                        RwD3D9SetPixelShader(NormalMapEnvMapPrelitPixelShader)
                else:
                    RwD3D9SetPixelShader(NormalMapEnvMapPrelitNoTexturePixelShader)

                RwD3D9SetRenderState(D3DRS_SPECULARENABLE, True)
            else:
                if instancedMesh.material.texture != None:
                    if normalmapext.modulateEnvMap:
                        RwD3D9SetPixelShader(NormalMapEnvMapMetalPixelShader)
                    else:
                        RwD3D9SetPixelShader(NormalMapEnvMapPixelShader)
                else:
                    RwD3D9SetPixelShader(NormalMapEnvMapNoTexturePixelShader)

            RwD3D9SetSamplerState(2, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP)
            RwD3D9SetSamplerState(2, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP)

            # Set envmap matrix
            if normalmapext.envmapFrame != None:
                envMtx: "RwMatrix" = None
                invMtx: "RwMatrix" = None
                tmpMtx: "RwMatrix" = None

                # Transfrom the normals by the inverse of the env maps frame
                envMtx = RwFrameGetLTM(normalmapext.envmapFrame)

                RwMatrixInvert(invMtx, envMtx)

                RwMatrixMultiply(tmpMtx, invMtx, NormalMapEnvMapTexMat)

                _rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix(result, tmpMtx)
            else:
                _rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix(result, NormalMapEnvMapTexMat)

            # pack relevant 2 rows into constant registers
            RwD3D9SetVertexShaderConstant(dispatch.offsetEffect, result, 2)
        else:
            if desc.prelit:
                if instancedMesh.material.texture != None:
                    RwD3D9SetPixelShader(NormalMapPrelitPixelShader)
                else:
                    RwD3D9SetPixelShader(NormalMapPrelitNoTexturePixelShader)
            else:
                if instancedMesh.material.texture != None:
                    RwD3D9SetPixelShader(NormalMapPixelShader)
                else:
                    RwD3D9SetPixelShader(NormalMapNoTexturePixelShader)

        color = RpLightGetColor(NormalMapMainLight)

        if desc.modulateMaterial and *((materialcolor)) != 0xffffffff:
            diffusseCoef = (surfProp.diffuse) / 255.
            ambientCoef = (surfProp.ambient) / 255.

            constantsPS.colorDirLight.x = (color.red) * (materialcolor.red) * diffusseCoef
            constantsPS.colorDirLight.y = (color.green) * (materialcolor.green) * diffusseCoef
            constantsPS.colorDirLight.z = (color.blue) * (materialcolor.blue) * diffusseCoef
            constantsPS.colorDirLight.w = (materialcolor.alpha) / 255.

            constantsPS.colorAmbientLight.x = (NormalMapAmbientColor.red) * (materialcolor.red) * ambientCoef
            constantsPS.colorAmbientLight.y = (NormalMapAmbientColor.green) * (materialcolor.green) * ambientCoef
            constantsPS.colorAmbientLight.z = (NormalMapAmbientColor.blue) * (materialcolor.blue) * ambientCoef
            constantsPS.colorAmbientLight.w = normalmapext.shininess
        else:
            constantsPS.colorDirLight.x = (color.red) * (surfProp.diffuse)
            constantsPS.colorDirLight.y = (color.green) * (surfProp.diffuse)
            constantsPS.colorDirLight.z = (color.blue) * (surfProp.diffuse)
            constantsPS.colorDirLight.w = 1.0

            constantsPS.colorAmbientLight.x = (NormalMapAmbientColor.red) * (surfProp.ambient)
            constantsPS.colorAmbientLight.y = (NormalMapAmbientColor.green) * (surfProp.ambient)
            constantsPS.colorAmbientLight.z = (NormalMapAmbientColor.blue) * (surfProp.ambient)
            constantsPS.colorAmbientLight.w = normalmapext.shininess

        RwD3D9SetPixelShaderConstant(0, constantsPS, len(constantsPS) / len(RwV4d))

        # Set textures
        RwD3D9SetTexture(normalmapext.normalMap, 0)

        RwD3D9SetTexture(instancedMesh.material.texture, 1)

        RwD3D9SetTexture(None, 2)

        if normalmapext.envMap != None:
            RwD3D9SetTexture(normalmapext.envMap, 3)
        else:
            RwD3D9SetTexture(None, 3)
    else:
        tFactor: "RwUInt32" = None

        if desc.modulateMaterial and *((materialcolor)) != 0xffffffff:
            tFactor = RwFastRealToUInt32((NormalMapAmbientColor.red) * (materialcolor.red) * surfProp.ambient) << 16
            tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.green) * (materialcolor.green) * surfProp.ambient) << 8
            tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.blue) * (materialcolor.blue) * surfProp.ambient) << 0
            tFactor |= (materialcolor.alpha) << 24
        else:
            ambientCoef = (surfProp.ambient * 255.)

            tFactor = RwFastRealToUInt32((NormalMapAmbientColor.red) * ambientCoef) << 16
            tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.green) * ambientCoef) << 8
            tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.blue) * ambientCoef) << 0
            tFactor |= (0xff) << 24

        RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor)

        if instancedMesh.material.texture != None and instancedMesh.material.texture.raster != None:
            if _rwD3D9TextureHasAlpha(instancedMesh.material.texture) or (tFactor & 0x00ffffff) != 0:
                RwD3D9SetTexture(instancedMesh.material.texture, 0)

                RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
            else:
                RwD3D9SetTexture(None, 0)

                RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
        else:
            RwD3D9SetTexture(None, 0)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    #
    # Vertex shader
    RwD3D9SetVertexShader(instancedMesh.vertexShader)

    #
    # Render
    if resEntryHeader.indexBuffer != None:
        RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedMesh.baseIndex, 0, instancedMesh.numVertices, instancedMesh.startIndex, instancedMesh.numPrimitives)
    else:
        RwD3D9DrawPrimitive(resEntryHeader.primType, instancedMesh.baseIndex, instancedMesh.numPrimitives)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    #
    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    RwD3D9SetTexture(None, 1)

    RwD3D9SetTexture(None, 2)

    RwD3D9SetTexture(None, 3)

    RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)

    RWRETURNVOID()

#
#
static RxPipeline *
def NormalMapCreateAtomicSkinPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("NormalMapCreateAtomicSkinPipeline"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        # Identify the pipeline with it's plugin and id.
        pipe.pluginId = rwPLUGIN_ID
        pipe.pluginData = rpNORMMAPATOMICSKINNEDPIPELINE

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None
            node: "RxPipelineNode" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D9SkinAtomicAllInOne()

            #
            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            #
            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            #
            # Set the pipeline specific data
            if NormalMapSupported:
                node = RxPipelineFindNodeByName(pipe, instanceNode.name, None, None)

                #
                # Set the lighting callback
                _rxD3D9SkinVertexShaderSetLightingCallBack(node, NormalMapSkinEnumerateLights)

                #
                # Set the GetMaterialShader callback
                _rxD3D9SkinVertexShaderSetGetMaterialShaderCallBack(node, NormalMapSkinGetMaterialShaderCallBack)

                #
                # Set the render callback
                _rxD3D9SkinVertexShaderSetMeshRenderCallBack(node, NormalMapSkinRenderCallBack)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

#
#
RwBool
def NormalMapCreatePipelines():
    RWFUNCTION(RWSTRING("NormalMapCreatePipelines"))

    #
    # Create a new atomic pipeline
    NormalMapAtomicPipeline = NormalMapCreateAtomicPipeline()
    if NormalMapAtomicPipeline == None:
        RWRETURN(False)

    #
    # Create a new skin atomic pipeline
    NormalMapAtomicSkinPipeline = NormalMapCreateAtomicSkinPipeline()
    if NormalMapAtomicSkinPipeline == None:
        RWRETURN(False)

    #
    # Create a new world sector pipeline
    _rpNormMapWorldSectorPipeline = NormalMapCreateWorldSectorPipeline()
    if _rpNormMapWorldSectorPipeline == None:
        RWRETURN(False)

    RWRETURN(True)

#
#
void
def NormalMapDestroyPipelines():
    RWFUNCTION(RWSTRING("NormalMapDestroyPipelines"))

    if _rpNormMapWorldSectorPipeline != None:
        RxPipelineDestroy(_rpNormMapWorldSectorPipeline)
        _rpNormMapWorldSectorPipeline = None

    if NormalMapAtomicSkinPipeline != None:
        RxPipelineDestroy(NormalMapAtomicSkinPipeline)
        NormalMapAtomicSkinPipeline = None

    if NormalMapAtomicPipeline != None:
        RxPipelineDestroy(NormalMapAtomicPipeline)
        NormalMapAtomicPipeline = None

    RWRETURNVOID()

#
#
RxPipeline *
def RpNormMapGetAtomicPipeline(pipeline):
    RWAPIFUNCTION(RWSTRING("RpNormMapGetAtomicPipeline"))

    if pipeline == rpNORMMAPATOMICSKINNEDPIPELINE:
        RWRETURN(NormalMapAtomicSkinPipeline)
    else:
        RWRETURN(NormalMapAtomicPipeline)
