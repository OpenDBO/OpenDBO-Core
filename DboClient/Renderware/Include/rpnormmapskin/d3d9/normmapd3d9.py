# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpnormmapskin/d3d9/normmapd3d9.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpnormmapskin/d3d9/normmapd3d9.c` (1391 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# normmapd3d9.c
#

import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpnormmap import *  # noqa: F403 (it is fine)
from normmap import *  # noqa: F403 (it is fine)
from normmapd3d9 import *  # noqa: F403 (it is fine)

from dot3 import *  # noqa: F403 (it is fine)
from dot3prelit import *  # noqa: F403 (it is fine)
from dot3notexture import *  # noqa: F403 (it is fine)
from dot3prelitnotexture import *  # noqa: F403 (it is fine)

from dot3envmap import *  # noqa: F403 (it is fine)
from dot3envmapprelit import *  # noqa: F403 (it is fine)
from dot3envmapnotexture import *  # noqa: F403 (it is fine)
from dot3envmapprelitnotexture import *  # noqa: F403 (it is fine)

from dot3envmap14 import *  # noqa: F403 (it is fine)
from dot3envmapprelit14 import *  # noqa: F403 (it is fine)
from dot3envmapnotexture14 import *  # noqa: F403 (it is fine)
from dot3envmapprelitnotexture14 import *  # noqa: F403 (it is fine)

from dot3envmapmetal import *  # noqa: F403 (it is fine)
from dot3envmapmetalprelit import *  # noqa: F403 (it is fine)
from dot3envmapmetal14 import *  # noqa: F403 (it is fine)
from dot3envmapmetalprelit14 import *  # noqa: F403 (it is fine)

RWD3D9_ALIGN16 = __declspec(align(16))

@dataclass  # was a struct
class NormalMapVertexShaderConstants:
    self.worldViewProjectionTransposed: "NormalMapMatrixTransposed" = None
    self.ambient: "RwV4d" = None
    /* Ignored */
    self.lightData0: "RwV4d" = None
    self.lightData1: "RwV4d" = None
    self.lightSpotDir: "RwV4d" = None
    self.lightAngleCoefs: "RwV4d" = None
NormalMapVertexShaderConstants = struct NormalMapVertexShaderConstants

# --- Global ---
NormalMapPixelShader = None
NormalMapPrelitPixelShader = None
NormalMapEnvMapPixelShader = None
NormalMapEnvMapPrelitPixelShader = None

NormalMapNoTexturePixelShader = None
NormalMapPrelitNoTexturePixelShader = None
NormalMapEnvMapNoTexturePixelShader = None
NormalMapEnvMapPrelitNoTexturePixelShader = None

NormalMapEnvMapMetalPixelShader = None
NormalMapEnvMapMetalPrelitPixelShader = None

NormalMapMainLight = None
NormalMapAmbientColor: "RwRGBAReal" = None

const RwMatrix NormalMapEnvMapTexMat =
    1.0, 0.0, 0.0, 0,
    0.0,-1.0, 0.0, 0,
    0.0, 0.0, 1.0, 0,
    0.0, 0.0, 0.0, 0x3f800000

NormalMapSupported = False

# --- Local Variables ---

NormalMapNumInstances = 0

#
void: "static" = None
def NormalMapAtomicLightingCallBack(object):
    atomic: "RpAtomic" = None
    flags: "RpGeometryFlag" = None

    RWFUNCTION(RWSTRING("NormalMapAtomicLightingCallBack"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    atomic = object
    flags = (RpGeometryFlag)
    RpGeometryGetFlags(RpAtomicGetGeometry(atomic))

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

    if (flags & rxGEOMETRY_LIGHT) != 0 and (None != RWSRCGLOBAL(curWorld)) and (_rpNormMapMainLightActive == None or _rpNormMapAmbientLightActive == None):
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

    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    RWRETURNVOID()

#
void: "static" = None
def NormalMapWorldSectorLightingCallBack(object):
    flags: "RpGeometryFlag" = None

    RWFUNCTION(RWSTRING("NormalMapWorldSectorLightingCallBack"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe Check
    THREADSAFE_CHECK_ISCALLEDMAIN()
    #@} DDonSS

    flags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))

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

    if (flags & rxGEOMETRY_LIGHT) != 0 and (_rpNormMapMainLightActive == None or _rpNormMapAmbientLightActive == None):
        world = RWSRCGLOBAL(curWorld)
        sector: "RpWorldSector" = None
        const RwLLLink *cur, *end

        sector = object

        #
        # Global lights, (Directional & Ambient)

        cur = rwLinkListGetFirstLLLink(world.directionalLightList)
        end = rwLinkListGetTerminator(world.directionalLightList)
        while cur != end:
            light: "RpLight" = None

            light = rwLLLinkGetData(cur, RpLight, inWorld)

            # NB light may actually be a dummyTie from a enclosing ForAll
            if light and (rwObjectTestFlags(light, rpLIGHTLIGHTWORLD)):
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
            cur = rwLinkListGetFirstLLLink(sector.lightsInWorldSector)
            end = rwLinkListGetTerminator(sector.lightsInWorldSector)
            while cur != end:
                lightTie: "RpLightTie" = None

                lightTie = rwLLLinkGetData(cur, RpLightTie, lightInWorldSector)

                # NB lightTie may actually be a dummyTie from a enclosing ForAll

                # Check to see if the light is set to light worlds
                if lightTie.light and (rwObjectTestFlags(lightTie.light, rpLIGHTLIGHTWORLD)):
                    # We are just using one of them !!!
                    NormalMapMainLight = lightTie.light
                    break

                # Next
                cur = rwLLLinkGetNext(cur)

    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    RWRETURNVOID()

#
#
void: "static" = None
def NormalMapRenderCallBack(repEntry, object, type, flags):
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None

    RWFUNCTION(RWSTRING("NormalMapRenderCallBack"))
    RWASSERT(NormalMapSupported != False)

    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:  #validation check
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( ( resEntryHeader ) )
        #@} DDonSS

        RWRETURNVOID()
    #<@

    #
    # Set Indices
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream sources
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # Shared states
    RwD3D9SetTexture(None, 2)
    RwD3D9SetSamplerState(2, D3DSAMP_ADDRESSU, D3DTADDRESS_WRAP)
    RwD3D9SetSamplerState(2, D3DSAMP_ADDRESSV, D3DTADDRESS_WRAP)

    # Check light
    if NormalMapMainLight != None:
        desc: "_rpD3D9VertexShaderDescriptor" = None
        dispatch: "_rpD3D9VertexShaderDispatchDescriptor" = None
        vertexShader: "void" = None

        normalmapext: "NormalMapExt" = None
        matrixLight: "RwMatrix" = None
        normalmapTexCoors: "RwUInt32" = None

        constantsPS: "NormalMapPixelShaderConstants" = None
        constantsVS: "NormalMapVertexShaderConstants" = None
        envMapMatrix: "NormalMapMatrixTransposed" = None

        isPrelit = ((flags & rxGEOMETRY_PRELIT) != 0)

        LastDifuse = FLT_MAX
        LastAmbient = FLT_MAX
        LastColor = 0
        LastNormalMap = None
        LastEnvMap = (RwTexture *)0xffffffff; /* to force update */
        LastEnvMapFrame = (RwFrame *)0xffffffff; /* to force update */
        lastPixelShader = None
        currentPixelShader = None
        numMeshes: "RwInt32" = None

        # Initialize descriptor
        _rxD3D9VertexShaderDefaultBeginCallBack(object, type, desc)

        # Get the tex coordinates for the normal map (the last one)
        if type == rpATOMIC:
            geom = RpAtomicGetGeometry(object)
            frame: "RwFrame" = None
            ltm: "RwMatrix" = None

            normalmapTexCoors = RpGeometryGetNumTexCoordSets(geom) - 1

            frame = RpAtomicGetFrame(object)
            ltm = RwFrameGetLTM(frame)

            _rwD3D9VSSetActiveWorldMatrix(ltm)
        else:
            world = RpWorldSectorGetWorld(object)

            normalmapTexCoors = world.numTexCoordSets - 1

            _rwD3D9VSSetActiveWorldMatrix(None)

        _rwD3D9VSGetComposedTransformMatrix(constantsVS.worldViewProjectionTransposed)

        # Get light data
        matrixLight = RwFrameGetLTM(RpLightGetFrame(NormalMapMainLight))

        if RpLightGetType(NormalMapMainLight) == rpLIGHTDIRECTIONAL:
            dirLight: "RwV3d" = None

            dirLight = &(matrixLight.at)

            if type == rpATOMIC:
                dirLightObjectSpace: "RwV3d" = None
                unused: "RwReal" = None

                _rwD3D9VSGetNormalInLocalSpace(dirLight, dirLightObjectSpace)

                constantsVS.lightData0.x = -(dirLightObjectSpace.x)
                constantsVS.lightData0.y = -(dirLightObjectSpace.y)
                constantsVS.lightData0.z = -(dirLightObjectSpace.z)

                _rwV3dNormalizeMacro(unused, (RwV3d *)&constantsVS.lightData0, (const RwV3d *)&constantsVS.lightData0)
            else:
                constantsVS.lightData0.x = -(dirLight.x)
                constantsVS.lightData0.y = -(dirLight.y)
                constantsVS.lightData0.z = -(dirLight.z)

            constantsVS.lightData0.w = 0.5

            RwD3D9SetVertexShaderConstant(0, constantsVS, 6)

            desc.numDirectionalLights = 1
        else:
            currentConstant: "RwV4d" = None
            posLight: "RwV3d" = None
            radiusLight: "RwReal" = None

            currentConstant = &(constantsVS.lightData0)
            posLight = &(matrixLight.pos)

            # Get radious
            radiusLight = RpLightGetRadius(NormalMapMainLight)

            _rwD3D9VSGetRadiusInLocalSpace(radiusLight, radiusLight)

            currentConstant.x = -(1. / radiusLight)
            currentConstant.y = 1.0
            currentConstant.z = 0.5
            currentConstant.w = 0.0
            currentConstant += 1

            # Get pos
            if type == rpATOMIC:
                _rwD3D9VSGetPointInLocalSpace(posLight, currentConstant)
            else:
                currentConstant.x = (posLight.x)
                currentConstant.y = (posLight.y)
                currentConstant.z = (posLight.z)
            currentConstant.w = 0.5
            currentConstant += 1

            if RpLightGetType(NormalMapMainLight) == rpLIGHTSPOT or RpLightGetType(NormalMapMainLight) == rpLIGHTSPOTSOFT:
                dirLight: "RwV3d" = None
                angle: "RwReal" = None
                cosangle: "RwReal" = None

                dirLight = &(matrixLight.at)

                if type == rpATOMIC:
                    dirLightObjectSpace: "RwV3d" = None
                    unused: "RwReal" = None

                    _rwD3D9VSGetNormalInLocalSpace(dirLight, dirLightObjectSpace)

                    constantsVS.lightSpotDir.x = -(dirLightObjectSpace.x)
                    constantsVS.lightSpotDir.y = -(dirLightObjectSpace.y)
                    constantsVS.lightSpotDir.z = -(dirLightObjectSpace.z)

                    _rwV3dNormalizeMacro(unused, (RwV3d *)&constantsVS.lightSpotDir, (const RwV3d *)&constantsVS.lightSpotDir)
                else:
                    constantsVS.lightSpotDir.x = -(dirLight.x)
                    constantsVS.lightSpotDir.y = -(dirLight.y)
                    constantsVS.lightSpotDir.z = -(dirLight.z)

                angle = RpLightGetConeAngle(NormalMapMainLight)

                cosangle = RwCos(angle)

                if RpLightGetType(NormalMapMainLight) == rpLIGHTSPOT or cosangle >= 0.999:
                    constantsVS.lightAngleCoefs.x = (1. / 0.001)
                    constantsVS.lightAngleCoefs.y = (-cosangle) *
                    constantsVS.lightAngleCoefs.x
                    constantsVS.lightAngleCoefs.z = 0.5
                    constantsVS.lightAngleCoefs.w = 0.0
                else:
                    constantsVS.lightAngleCoefs.x = (1. / (1. - cosangle))
                    constantsVS.lightAngleCoefs.y = (-cosangle) *
                    constantsVS.lightAngleCoefs.x
                    constantsVS.lightAngleCoefs.z = 0.5
                    constantsVS.lightAngleCoefs.w = 0.0

                RwD3D9SetVertexShaderConstant(0, constantsVS, 9)

                desc.numSpotLights = 1
            else:
                RwD3D9SetVertexShaderConstant(0, constantsVS, 7)

                desc.numPointLights = 1

        # Get the instanced data
        instancedData = (resEntryHeader + 1)

        numMeshes = resEntryHeader.numMeshes
        while numMeshes -= 1:
            surfProp: "RwSurfaceProperties" = None
            materialcolor: "RwRGBA" = None

            surfProp = instancedData.material.surfaceProps
            materialcolor = instancedData.material.color

            if instancedData.vertexAlpha or (0xFF != materialcolor.alpha):
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
            else:
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

            normalmapext = CONSTMATERIALGETNORMALMAP(instancedData.material)

            # Check pixel shader
            if normalmapext.envMap != None:
                if instancedData.material.texture != None:
                    if isPrelit:
                        if normalmapext.modulateEnvMap:
                            currentPixelShader = NormalMapEnvMapMetalPrelitPixelShader
                        else:
                            currentPixelShader = NormalMapEnvMapPrelitPixelShader

                        RwD3D9SetRenderState(D3DRS_SPECULARENABLE, True)
                    else:
                        if normalmapext.modulateEnvMap:
                            currentPixelShader = NormalMapEnvMapMetalPixelShader
                        else:
                            currentPixelShader = NormalMapEnvMapPixelShader

                        RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)
                else:
                    if isPrelit:
                        currentPixelShader = NormalMapEnvMapPrelitNoTexturePixelShader

                        RwD3D9SetRenderState(D3DRS_SPECULARENABLE, True)
                    else:
                        currentPixelShader = NormalMapEnvMapNoTexturePixelShader

                        RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)
            else:
                if instancedData.material.texture != None:
                    if isPrelit:
                        currentPixelShader = NormalMapPrelitPixelShader
                    else:
                        currentPixelShader = NormalMapPixelShader
                else:
                    if isPrelit:
                        currentPixelShader = NormalMapPrelitNoTexturePixelShader
                    else:
                        currentPixelShader = NormalMapNoTexturePixelShader

                RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)

            if lastPixelShader != currentPixelShader:
                lastPixelShader = currentPixelShader

                RwD3D9SetPixelShader(currentPixelShader)

                LastDifuse = FLT_MAX

            # Check vertex shader
            if LastEnvMap != normalmapext.envMap:
                if normalmapext.envMap != None:
                    desc.effect = rwD3D9VERTEXSHADEREFFECT_NORMALENVMAP
                else:
                    desc.effect = rwD3D9VERTEXSHADEREFFECT_NORMALMAP

                vertexShader = _rpD3D9GetVertexShader(desc, dispatch)

                RwD3D9SetVertexShader(vertexShader)

            # Set envmap matrix
            if normalmapext.envMap != None and LastEnvMapFrame != normalmapext.envmapFrame:
                LastEnvMapFrame = normalmapext.envmapFrame

                if normalmapext.envmapFrame != None:
                    envMtx: "RwMatrix" = None
                    invMtx: "RwMatrix" = None
                    tmpMtx: "RwMatrix" = None

                    # Transfrom the normals by the inverse of the env maps frame
                    envMtx = RwFrameGetLTM(normalmapext.envmapFrame)

                    if not rwMatrixTestFlags(envMtx, rwMATRIXTYPEORTHONORMAL):
                        normMtx: "RwMatrix" = None

                        RwMatrixOrthoNormalize(normMtx, envMtx)

                        RwMatrixInvert(invMtx, normMtx)
                    else:
                        RwMatrixInvert(invMtx, envMtx)

                    RwMatrixMultiply(tmpMtx, invMtx, NormalMapEnvMapTexMat)

                    _rwD3D9VSGetWorldNormalizedMultiplyTransposeMatrix(envMapMatrix, tmpMtx)
                else:
                    _rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix(envMapMatrix, NormalMapEnvMapTexMat)

                RwD3D9SetVertexShaderConstant(dispatch.offsetEffect, envMapMatrix, 2)

            # Set lights colors
            if LastDifuse != surfProp.diffuse or LastAmbient != surfProp.ambient or LastColor != *((materialcolor)):
                color = RpLightGetColor(NormalMapMainLight)

                LastDifuse = surfProp.diffuse
                LastAmbient = surfProp.ambient
                LastColor = *((materialcolor))

                if (flags & rxGEOMETRY_MODULATE) != 0 and LastColor != 0xffffffff:
                    diffusseCoef = (LastDifuse) / 255.
                    ambientCoef = (LastAmbient) / 255.

                    constantsPS.colorDirLight.x = (color.red) * (materialcolor.red) * diffusseCoef
                    constantsPS.colorDirLight.y = (color.green) * (materialcolor.green) * diffusseCoef
                    constantsPS.colorDirLight.z = (color.blue) * (materialcolor.blue) * diffusseCoef
                    constantsPS.colorDirLight.w = (materialcolor.alpha) / 255.

                    constantsPS.colorAmbientLight.x = (NormalMapAmbientColor.red) * (materialcolor.red) * ambientCoef
                    constantsPS.colorAmbientLight.y = (NormalMapAmbientColor.green) * (materialcolor.green) * ambientCoef
                    constantsPS.colorAmbientLight.z = (NormalMapAmbientColor.blue) * (materialcolor.blue) * ambientCoef
                    constantsPS.colorAmbientLight.w = normalmapext.shininess
                else:
                    constantsPS.colorDirLight.x = (color.red) * LastDifuse
                    constantsPS.colorDirLight.y = (color.green) * LastDifuse
                    constantsPS.colorDirLight.z = (color.blue) * LastDifuse
                    constantsPS.colorDirLight.w = 1.0

                    constantsPS.colorAmbientLight.x = (NormalMapAmbientColor.red) * LastAmbient
                    constantsPS.colorAmbientLight.y = (NormalMapAmbientColor.green) * LastAmbient
                    constantsPS.colorAmbientLight.z = (NormalMapAmbientColor.blue) * LastAmbient
                    constantsPS.colorAmbientLight.w = normalmapext.shininess

                RwD3D9SetPixelShaderConstant(0, constantsPS, len(constantsPS) / len(RwV4d))

            # Set textures
            if LastNormalMap != normalmapext.normalMap:
                LastNormalMap = normalmapext.normalMap

                RwD3D9SetTexture(normalmapext.normalMap, 0)

            RwD3D9SetTexture(instancedData.material.texture, 1)

            if LastEnvMap != normalmapext.envMap:
                LastEnvMap = normalmapext.envMap

                if normalmapext.envMap != None:
                    RwD3D9SetTexture(normalmapext.envMap, 3)
                else:
                    RwD3D9SetTexture(None, 3)

            #
            # Render
            if resEntryHeader.indexBuffer != None:
                RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
            else:
                RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

            # Move onto the next instancedData
            instancedData += 1

        #
        # Set the Default Pixel shader
        RwD3D9SetPixelShader(0)

        RwD3D9SetTexture(None, 1)

        RwD3D9SetTexture(None, 2)

        RwD3D9SetTexture(None, 3)

        RwD3D9SetRenderState(D3DRS_SPECULARENABLE, False)
    else:
        LastAmbient = FLT_MAX
        LastColor = 0
        tFactor = 0
        numMeshes: "RwInt32" = None

        # Get the instanced data
        instancedData = (resEntryHeader + 1)

        numMeshes = resEntryHeader.numMeshes
        while numMeshes -= 1:
            surfProp: "RwSurfaceProperties" = None
            materialcolor: "RwRGBA" = None

            if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
            else:
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

            surfProp = instancedData.material.surfaceProps
            materialcolor = instancedData.material.color

            if LastAmbient != surfProp.ambient or LastColor != *((materialcolor)):
                LastAmbient = surfProp.ambient
                LastColor = *((materialcolor))

                if (flags & rxGEOMETRY_MODULATE) != 0 and LastColor != 0xffffffff:
                    tFactor = RwFastRealToUInt32((NormalMapAmbientColor.red) * (materialcolor.red) * LastAmbient) << 16
                    tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.green) * (materialcolor.green) * LastAmbient) << 8
                    tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.blue) * (materialcolor.blue) * LastAmbient) << 0
                    tFactor |= (materialcolor.alpha) << 24
                else:
                    ambientCoef = (LastAmbient * 255.)

                    tFactor = RwFastRealToUInt32((NormalMapAmbientColor.red) * ambientCoef) << 16
                    tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.green) * ambientCoef) << 8
                    tFactor |= RwFastRealToUInt32((NormalMapAmbientColor.blue) * ambientCoef) << 0
                    tFactor |= (0xff) << 24

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor)

            if instancedData.material.texture != None and instancedData.material.texture.raster != None:
                if _rwD3D9TextureHasAlpha(instancedData.material.texture) or (tFactor & 0x00ffffff) != 0:
                    RwD3D9SetTexture(instancedData.material.texture, 0)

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
            RwD3D9SetVertexShader(instancedData.vertexShader)

            #
            # Render
            if resEntryHeader.indexBuffer != None:
                RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
            else:
                RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

            # Move onto the next instancedData
            instancedData += 1

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( ( resEntryHeader ) )
    #@} DDonSS

    RWRETURNVOID()

#
#
RxPipeline *
def NormalMapCreateAtomicPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("NormalMapCreateAtomicPipeline"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        # Identify the pipeline with it's plugin and id.
        pipe.pluginId = rwPLUGIN_ID
        pipe.pluginData = rpNORMMAPATOMICSTATICPIPELINE

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None
            node: "RxPipelineNode" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()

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
                # Set the render callback
                RxD3D9AllInOneSetRenderCallBack(node, NormalMapRenderCallBack)

                #
                # Set the lightinh callback
                RxD3D9AllInOneSetLightingCallBack(node, NormalMapAtomicLightingCallBack)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

#
#
RxPipeline *
def NormalMapCreateWorldSectorPipeline():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("NormalMapCreateWorldSectorPipeline"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        # Identify the pipeline with it's plugin and id.
        pipe.pluginId = rwPLUGIN_ID
        pipe.pluginData = 0

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None
            node: "RxPipelineNode" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D9WorldSectorAllInOne()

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
                # Set the render callback
                RxD3D9AllInOneSetRenderCallBack(node, NormalMapRenderCallBack)

                #
                # Set the lightinh callback
                RxD3D9AllInOneSetLightingCallBack(node, NormalMapWorldSectorLightingCallBack)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

#
#
void *
_rpNormMapOpen(void *instance, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpNormMapOpen"))

    if NormalMapNumInstances == 0:
        d3dCaps: "D3DCAPS9" = None

        d3dCaps = RwD3D9GetCaps()

        if (d3dCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0 and (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101 and (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0101:
            /* We require pixel shaders to remove problems with crappy video cards */
            NormalMapSupported = True
        else:
            RwDebugSendMessage(rwDEBUGMESSAGE, "Normal maps plugin", "Device does not support vertex and pixel shaders. Using default render callback.")

            NormalMapSupported = False

        if NormalMapCreatePipelines() == False:
            RWRETURN(None)

        #
        # Create the pixel shaders
        if NormalMapSupported:
            RwD3D9CreatePixelShader(dwDot3PixelShader, NormalMapPixelShader)

            RwD3D9CreatePixelShader(dwDot3prelitPixelShader, NormalMapPrelitPixelShader)

            RwD3D9CreatePixelShader(dwDot3notexturePixelShader, NormalMapNoTexturePixelShader)

            RwD3D9CreatePixelShader(dwDot3prelitnotexturePixelShader, NormalMapPrelitNoTexturePixelShader)

            if (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0104:
                RwD3D9CreatePixelShader(dwDot3envmap14PixelShader, NormalMapEnvMapPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapprelit14PixelShader, NormalMapEnvMapPrelitPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapnotexture14PixelShader, NormalMapEnvMapNoTexturePixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapprelitnotexture14PixelShader, NormalMapEnvMapPrelitNoTexturePixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapmetal14PixelShader, NormalMapEnvMapMetalPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapmetalprelit14PixelShader, NormalMapEnvMapMetalPrelitPixelShader)
            else:
                RwD3D9CreatePixelShader(dwDot3envmapPixelShader, NormalMapEnvMapPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapprelitPixelShader, NormalMapEnvMapPrelitPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapnotexturePixelShader, NormalMapEnvMapNoTexturePixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapprelitnotexturePixelShader, NormalMapEnvMapPrelitNoTexturePixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapmetalPixelShader, NormalMapEnvMapMetalPixelShader)

                RwD3D9CreatePixelShader(dwDot3envmapmetalprelitPixelShader, NormalMapEnvMapMetalPrelitPixelShader)

    NormalMapNumInstances += 1

    RWRETURN(instance)

#
#
void *
_rpNormMapClose(void *instance, RwInt32 offset __RWUNUSED__, RwInt32 size __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rpNormMapClose"))

    NormalMapNumInstances -= 1

    if NormalMapNumInstances <= 0:
        # Destroy pixel shaders
        if NormalMapEnvMapMetalPixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapMetalPixelShader)
            NormalMapEnvMapMetalPixelShader = None

        if NormalMapEnvMapMetalPrelitPixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapMetalPrelitPixelShader)
            NormalMapEnvMapMetalPrelitPixelShader = None

        if NormalMapEnvMapPrelitNoTexturePixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapPrelitNoTexturePixelShader)
            NormalMapEnvMapPrelitNoTexturePixelShader = None

        if NormalMapEnvMapNoTexturePixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapNoTexturePixelShader)
            NormalMapEnvMapNoTexturePixelShader = None

        if NormalMapPrelitNoTexturePixelShader:
            RwD3D9DeletePixelShader(NormalMapPrelitNoTexturePixelShader)
            NormalMapPrelitNoTexturePixelShader = None

        if NormalMapNoTexturePixelShader:
            RwD3D9DeletePixelShader(NormalMapNoTexturePixelShader)
            NormalMapNoTexturePixelShader = None

        if NormalMapEnvMapPrelitPixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapPrelitPixelShader)
            NormalMapEnvMapPrelitPixelShader = None

        if NormalMapEnvMapPixelShader:
            RwD3D9DeletePixelShader(NormalMapEnvMapPixelShader)
            NormalMapEnvMapPixelShader = None

        if NormalMapPrelitPixelShader:
            RwD3D9DeletePixelShader(NormalMapPrelitPixelShader)
            NormalMapPrelitPixelShader = None

        if NormalMapPixelShader:
            RwD3D9DeletePixelShader(NormalMapPixelShader)
            NormalMapPixelShader = None

        NormalMapDestroyPipelines()

    RWRETURN(instance)

#
#
static RpWorldSector *
def NormmapEnableWorldSectorCallBack(worldSector, data):
    flags: "RpD3D9WorldSectorUsageFlag" = None

    RWFUNCTION(RWSTRING("NormmapEnableWorldSectorCallBack"))
    RWASSERT(worldSector != None)

    flags = RpD3D9WorldSectorGetUsageFlags(worldSector)

    flags |= rpD3D9WORLDSECTORUSAGE_CREATETANGENTS

    RpD3D9WorldSectorSetUsageFlags(worldSector, flags)

    RWRETURN(worldSector)

#
#
void
def RpNormMapWorldEnable(world):
    worldData: "ObjectNormalMapExt" = None
    RWAPIFUNCTION(RWSTRING("RpNormMapWorldEnable"))
    RWASSERT(world != None)

    worldData = WORLDGETNORMALMAP(world)

    if worldData.enabled == False:
        if NormalMapSupported:
            RpWorldForAllWorldSectors(world, NormmapEnableWorldSectorCallBack, None)

        worldData.enabled = True

    RWRETURNVOID()
