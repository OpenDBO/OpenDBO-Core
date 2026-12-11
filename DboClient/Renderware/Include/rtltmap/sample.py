# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/sample.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/sample.c` (2545 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   sample.c                                                   -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)

from image import *  # noqa: F403 (it is fine)
from sample import *  # noqa: F403 (it is fine)
from ltmapvar import *  # noqa: F403 (it is fine)
from vis import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================

# MINBARY is used to detect lightmap samples outside of polygons.
# NOTE: MINBARY being greater than zero means that in rare cases
# two triangles can think that they *both* own texels along an
# edge that they share... if they're co-planar it'll be ok.
MINBARY = (0.0001)




# Detect loops in the area light group chains
# (technique learned in my interview at nVidia! :) )
# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
LIGHTGROUPLOOPDETECT = lambda lights, err: None
MACRO_START \
{ \
RtLtMapAreaLightGroup *group1, *group2
\
_ctr = 0
\
\
group1 = group2 = (lights); \
\
while None != group1:
    \
{ \
group1 = group1.next
\
if _ctr&1:
    \
group2 = group2.next
\
if group1 == group2:
    \
{ \
RwDebugSendMessage(rwDEBUGERROR, "", \ "The current chain of area light groups contains a loop"); \
(err) = True; \
break
\
\
_ctr += 1
\
\
\
MACRO_STOP
# #else  /* (defined(RWDEBUG)) */
LIGHTGROUPLOOPDETECT = lambda lights, err: /* no op */
# #endif /* (defined(RWDEBUG)) */


# ===========================================================================
# --- Local types -----------------------------------------------------------*
# ===========================================================================



# ===========================================================================
# --- Local variables -------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- External variables ----------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================


#
# LtMapTriangleMakeSphere
RwSphere *
_rtLtMapTriangleMakeSphere(RwSphere *sphere, RwV3d *triVerts)
    temp: "RwV3d" = None
    newRad: "RwReal" = None

    RWFUNCTION(RWSTRING("_rtLtMapTriangleMakeSphere"))

    RWASSERT(None != sphere)

    # This is just a guess! I haven't proven it will bound the triangle,
    # though my intuition tells me it will and it seems to work. I
    # suspect it can be recast more simply in terms of the centroid
    RwV3dSub(&(sphere.center), &(triVerts[0]), &(triVerts[1]))
    RwV3dScale(&(sphere.center), &(sphere.center), 0.5)
    sphere.radius = RwV3dLength(&(sphere.center))
    RwV3dAdd(&(sphere.center), &(sphere.center), &(triVerts[1]))

    # By now, the sphere bounds the edge 0-1. Next, we expand
    # the sphere in the direction of vert 2, to contain it
    RwV3dSub(temp, &(triVerts[2]), &(sphere.center))
    newRad = RwV3dLength(temp)

    if newRad > sphere.radius:
        RwV3dNormalize(temp, temp)
        newRad = 0.5 * (sphere.radius + newRad)
        RwV3dScale(temp, temp, (newRad - sphere.radius))
        RwV3dAdd(&(sphere.center), &(sphere.center), temp)
        sphere.radius = newRad

    RWRETURN(sphere)

#
# LtMapAreaLightMeshSphereSectorCB
static RpWorldSector *
def LtMapAreaLightMeshSphereSectorCB(sphere, sector, data):
    RWFUNCTION(RWSTRING("LtMapAreaLightMeshSphereSectorCB"))

    if RpPVSWorldSectorVisible(sector):
        # As soon as we can see a sector that the area light mesh's
        # sphere overlaps with, we have to assume the light is visible
        *data = True

    RWRETURN(sector)


#
# LtMapLightAreaLightCB
static LtMapSamplePoint *
def LtMapLightAreaLightCB(sp):
    lights: "RtLtMapAreaLightGroup" = None
    meshList: "RwSList" = None
    RwInt32 i, j
    k: "RwUInt32" = None

    RWFUNCTION(RWSTRING("LtMapLightAreaLightCB"))

    lights = rtLtMapGlobals.areaLights
    while None != lights:
        meshList = lights.meshes
        if None == meshList:
            RWRETURN(sp)

        for i in range(0, rwSListGetNumEntries(meshList)):
            lightMesh: "LtMapAreaLightMesh" = None
            matData: "LtMapMaterialData" = None
            lightColour: "RwRGBAReal" = None

            lightMesh = rwSListGetEntry(meshList, i)

            # Is this area light mesh culled from
            # the current world object/triangle?
            if lightMesh.flags:
                continue

            matData = RPLTMAPMATERIALGETDATA(lightMesh.material)

            for j in range(0, rwSListGetNumEntries(lightMesh.triangles)):
                triangle: "LtMapAreaLight" = None

                triangle = rwSListGetEntry(lightMesh.triangles, j)

                # Is this area light triangle culled from
                # the current world object/triangle?
                if triangle.flags:
                    continue

                # Area lighting works in the 0-255 range, deliberately.
                # (the RpLight version, below, works in the 0-1 range).
                # We scale here by the area represented by each sample
                lightColour.red = triangle.areaPerSample * matData.areaLightColour.red
                lightColour.green = triangle.areaPerSample * matData.areaLightColour.green
                lightColour.blue = triangle.areaPerSample * matData.areaLightColour.blue

                for k in range(0, triangle.numSamples):
                    RwV3d delta, *light
                    sampleNormDotProd: "RwReal" = None
                    lightNormDotProd: "RwReal" = None
                    result = [1, 1, 1, 1]
                    visible: "RwBool" = None

                    light = triangle.lights[k]

                    RwV3dSub(delta, light, sp.pos)

                    # TODO[5][AAH]: THESE TWO TESTS COULD BE CONTINGENT ON AN EN-MASSE FLAG WHICH SAYS THAT
                    # THE TRIANGLE CROSSES THE BETWEEN THE LIGHT'S HALF-SPACES OR VICE VERSA
                    # Facing light source? (yeah, this must be done per-sample :o/ )
                    sampleNormDotProd = RwV3dDotProduct(delta, sp.normal)
                    if sampleNormDotProd <= 0.0:
                        continue

                    # In front of light source? (yeah, this must be done
                    # per-light-sample too :o/ )
                    lightNormDotProd = RwV3dDotProduct(delta, &(triangle.plane.normal))
                    if lightNormDotProd > 0.0:
                        continue

                    visible = rtLtMapGlobals.visCallBack(rtLtMapGlobals.lightWorld, result, sp.pos, light, None)
                    if False != visible:
                        RwReal invRadius, atten

                        # Take into account global and per-material falloff
                        # modifiers.
                        # We square them given falloff is (1 / R^2)
                        atten = _rpLtMapGlobals.areaLightRadius * matData.areaLightRadius
                        atten *= atten

                        # (1 / R^2) falloff law
                        invRadius = 1.0 / RwV3dLength(delta)
                        atten *= invRadius * invRadius

                        # Attenuate for incidence angle
                        atten *= invRadius * sampleNormDotProd

                        # Attentuate for area light emission angle
                        # TODO[3][AAH]: IT'S NOT YET FULLY DECIDED WHETHER THIS ATTENTUATION
                        # IS CORRECT OR LOOKS GOOD. IT WORKS WELL FOR SMALL
                        # OVERHEAD LIGHTS THAT OUGHT TO SHINE DOWN MAINLY.
                        # RADIOSITY USES DOUBLE-COS-ATTENTUATION, THOUGH PERHAPS
                        # ONLY BECAUSE THAT'S ALL ABOUT REFLECTION... ?

                        atten *= -invRadius * lightNormDotProd

                        # Add the new contribution
                        sp.color.red += lightColour.red * atten * result.red
                        sp.color.green += lightColour.green * atten * result.green
                        sp.color.blue += lightColour.blue * atten * result.blue
                        # We don't care about alpha, it's used for flagging
                        # lightmap texels as 'initialized'

                    /* Did the visibility test succeed? */
                /* For all triangle samples */
            /* For all lightMesh triangles */
        /* For all area light meshes */
        lights = lights.next
    /* For all area light groups */

    RWRETURN(sp)


#
# LtMapLightCB
static RpLight *
def LtMapLightCB(sp, light):
    RWFUNCTION(RWSTRING("LtMapLightCB"))

    # TODO[5]: POINT, SPOT AND SOFTSPOT SHARE THE SAME CODE UP UNTIL
    # VISIBILITY IS DETERMINED TO BE TRUE (THEN THE
    # ATTENTUATION CALCULATION DIFFERS), SO SHARE THIS CODE!

    if RpLightGetType(light) == rpLIGHTPOINT:
        lightPos = RwMatrixGetPos(RwFrameGetLTM(RpLightGetFrame(light)))
        radius = RpLightGetRadius(light)
        delta: "RwV3d" = None

        # Are we within the light's ROI?
        RwV3dSub(delta, lightPos, sp.pos)
        if RwV3dDotProduct(delta, delta) < radius * radius:
            dotProd: "RwReal" = None

            # Is the surface facing the light source?
            dotProd = RwV3dDotProduct(delta, sp.normal)
            if dotProd > 0.0:
                result = [1, 1, 1, 1]
                visible: "RwBool" = None

                visible = rtLtMapGlobals.visCallBack( rtLtMapGlobals.lightWorld, result, sp.pos, lightPos, light)

                if False != visible:
                    # RpLight lighting works in the 0-1 range, deliberately.
                    # (the area light version, above, works in the 0-255
                    # range)
                    lightColour = RpLightGetColor(light)
                    RwReal length, atten

                    # Attenuate for distance
                    # TODO[5]: DIVISION BY radius SHOULD BE SHARED OVER MANY SAMPLES FOR THIS
                    # LIGHT-SOURCE
                    # TODO[5]: length AND (1 / length) SHOULD BE GOT FROM rwSqrtInvSqrt()
                    length = RwV3dLength(delta)
                    atten = 1.0 - (length / radius)

                    # Attenuate for angle of incidence
                    atten *= dotProd / length

                    # Add the new contribution
                    sp.color.red += lightColour.red * atten * result.red
                    sp.color.green += lightColour.green * atten * result.green
                    sp.color.blue += lightColour.blue * atten * result.blue
                    # We don't care about alpha, it's used for flagging
                    # lightmap texels as 'initialized'
    elif RpLightGetType(light) == rpLIGHTAMBIENT:
        # RpLight lighting works in the 0-1 range, deliberately.
        # (the area light version, above, works in the 0-255 range)
        RwRGBARealAdd(sp.color, sp.color, RpLightGetColor(light))
    elif RpLightGetType(light) == rpLIGHTDIRECTIONAL:
        RwV3d lightPos, *direction
        RwReal dotProd, radius
        box: "RwBBox" = None

        # We push the light outside the world so that in doing a line
        # test to it we can be sure there's nothing between the sample
        # and "infinity" (which is where the light's *meant* to be)
        box = RpWorldGetBBox(rtLtMapGlobals.lightWorld)
        radius = RwRealAbs(box.sup.x - box.inf.x) +
        RwRealAbs(box.sup.y - box.inf.y) +
        RwRealAbs(box.sup.z - box.inf.z)
        direction = RwMatrixGetAt(RwFrameGetLTM(RpLightGetFrame(light)))
        RwV3dScale(lightPos, direction, -radius)
        RwV3dAdd(lightPos, lightPos, sp.pos)

        # Is the surface facing the light source?
        dotProd = RwV3dDotProduct(direction, sp.normal)
        if dotProd < 0.0:
            result = [1, 1, 1, 1]
            visible: "RwBool" = None

            visible = rtLtMapGlobals.visCallBack( rtLtMapGlobals.lightWorld, result, sp.pos, lightPos, light)

            if False != visible:
                # RpLight lighting works in the 0-1 range, deliberately.
                # (the area light version, above, works in the 0-255
                # range)
                lightColor = RpLightGetColor(light)
                atten: "RwReal" = None

                # Attenuate for angle of incidence
                atten = -dotProd

                # Add the new contribution
                sp.color.red += atten * lightColor.red * result.red
                sp.color.green += atten * lightColor.green * result.green
                sp.color.blue += atten * lightColor.blue * result.blue
                # We don't care about alpha, it's used for flagging lightmap
                # texels as 'initialized'
    elif RpLightGetType(light) == rpLIGHTSPOT:
        lightPos = RwMatrixGetPos(RwFrameGetLTM(RpLightGetFrame(light)))
        lightAt = RwMatrixGetAt( RwFrameGetLTM(RpLightGetFrame(light)))
        radius = RpLightGetRadius(light)
        delta: "RwV3d" = None

        # Are we within the light's ROI?
        RwV3dSub(delta, lightPos, sp.pos)
        if RwV3dDotProduct(delta, delta) < radius*radius:
            dotProd: "RwReal" = None

            # Is the surface facing the light source?
            dotProd = RwV3dDotProduct(delta, sp.normal)
            if dotProd > 0.0:
                result = [1, 1, 1, 1]
                visible: "RwBool" = None

                visible = rtLtMapGlobals.visCallBack( rtLtMapGlobals.lightWorld, result, sp.pos, lightPos, light)

                if False != visible:
                    # RpLight lighting works in the 0-1 range, deliberately.
                    # (the area light version, above, works in the 0-255
                    # range)
                    lightColour = RpLightGetColor(light)
                    RwReal length, maxDist, projDist, atten

                    # Work out if the sample is inside the spotlight's cone
                    # (we handily already have the trig done for us!),
                    # allowing for cone angles up to 180 degrees (a point
                    # light in effect).
                    length = RwV3dLength(delta)

                    # Note the "minus" - that's why the test is "<"
                    maxDist = length * light.minusCosAngle
                    projDist = RwV3dDotProduct(delta, lightAt)

                    if projDist < maxDist:
                        # Attenuate for distance
                        # TODO[5]: DIVISION BY radius SHOULD BE SHARED OVER MANY SAMPLES FOR THIS
                        # LIGHT-SOURCE
                        # TODO[5]: length AND (1 / length) SHOULD BE GOT FROM rwSqrtInvSqrt()
                        atten = 1.0 - (length / radius)

                        # Attenuate for angle of incidence
                        atten *= dotProd / length

                        # Add the new contribution
                        sp.color.red += lightColour.red * atten * result.red
                        sp.color.green += lightColour.green * atten * result.green
                        sp.color.blue += lightColour.blue * atten * result.blue
                        # We don't care about alpha, it's used for flagging
                        # lightmap texels as 'initialized'
    elif RpLightGetType(light) == rpLIGHTSPOTSOFT:
        lightPos = RwMatrixGetPos(RwFrameGetLTM(RpLightGetFrame(light)))
        lightAt = RwMatrixGetAt( RwFrameGetLTM(RpLightGetFrame(light)))
        radius = RpLightGetRadius(light)
        delta: "RwV3d" = None

        # Are we within the light's ROI?
        RwV3dSub(delta, lightPos, sp.pos)
        if RwV3dDotProduct(delta, delta) < radius*radius:
            dotProd: "RwReal" = None

            # Is the surface facing the light source?
            dotProd = RwV3dDotProduct(delta, sp.normal)
            if dotProd > 0.0:
                result = [1, 1, 1, 1]
                visible: "RwBool" = None

                visible = rtLtMapGlobals.visCallBack( rtLtMapGlobals.lightWorld, result, sp.pos, lightPos, light)
                if False != visible:
                    # RpLight lighting works in the 0-1 range, deliberately.
                    # (the area light version, above, works in the 0-255
                    # range)
                    lightColour = RpLightGetColor(light)
                    RwReal length, maxDist, projDist, normalize, atten

                    # Work out if the sample is inside the spotlight's cone
                    # (we handily already have the trig done for us!),
                    # allowing for cone angles up to 180 degrees (a point
                    # light in effect).
                    length = RwV3dLength(delta)

                    # Note the "minus" - that's why the test is "<"
                    maxDist = length * light.minusCosAngle
                    projDist = RwV3dDotProduct(delta, lightAt)

                    if projDist < maxDist:
                        # Attenuate for distance
                        # TODO[5]: DIVISION BY radius SHOULD BE SHARED OVER MANY SAMPLES FOR THIS
                        # LIGHT-SOURCE
                        # TODO[5]: length AND (1 / length) SHOULD BE GOT FROM rwSqrtInvSqrt()
                        atten = 1.0 - (length / radius)

                        # Attenuate for spotlight falloff (quadratic falloff
                        # across the cone, kinda), note that "+ maxDist" is
                        # really "- maxDist" since we used *minus*CosAngle.
                        # Hence falloff is zero at the centre of the cone and
                        # complete at the boundary of the cone
                        normalize = (length + maxDist)

                        # TODO[5]: IF YOU ADD 0.0001F TO NORMALIZE, YOU CAN AVOID THE TEST BELOW
                        # (YOU STILL GET ZERO WHEN YOU SHOULD AND THE COLOUR ERROR IS TINY
                        # IN ALL OTHER CASES)
                        RWASSERT(normalize >= 0.0)

                        if normalize > 0.0:
                            normalize = (length + projDist) / normalize
                            atten *= (1.0 - normalize * normalize)

                        # Attenuate for angle of incidence
                        atten *= dotProd / length

                        # Add the new contribution
                        sp.color.red += lightColour.red * atten * result.red
                        sp.color.green += lightColour.green * atten * result.green
                        sp.color.blue += lightColour.blue * atten * result.blue
                        # We don't care about alpha, it's used for flagging
                        # lightmap texels as 'initialized'
    # #ifdef RWDEBUG
    else:
        first = True
        if False != first:
            RwDebugSendMessage(rwDEBUGMESSAGE, "LtMapLightCB", "Unrecognised light type encountered during illumination")
    # #endif /* RWDEBUG */

    RWRETURN(light)


#
# LtMapClearALTriFlags
void: "static" = None
def LtMapClearALTriFlags():
    lightGroup: "RtLtMapAreaLightGroup" = None
    lightMesh: "LtMapAreaLightMesh" = None
    lights: "RwSList" = None
    light: "LtMapAreaLight" = None
    RwInt32 i, j

    RWFUNCTION(RWSTRING("LtMapClearALTriFlags"))

    # This function clears cull-w.r.t-world-triangle flags,
    # so that they don't erroneously propogate to vertex-lighting
    # from the last triangle of the object if we're doing both
    # lightmap and vertex lighting.

    lightGroup = rtLtMapGlobals.areaLights
    while None != lightGroup:
        for i in range(0, rwSListGetNumEntries(lightGroup.meshes)):
            lightMesh = rwSListGetEntry(lightGroup.meshes, i)
            lights = lightMesh.triangles
            for j in range(0, rwSListGetNumEntries(lights)):
                light = rwSListGetEntry(lights, j)
                light.flags &= ~rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY
            /* For all light triangles in mesh */
        /* For all light meshes */
        lightGroup = lightGroup.next
    /* Got area lights? (iterate over all groups in the chain) */

    RWRETURNVOID()


# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================


#
# LtMapBackFaceCullALMeshWRTObject
void: "static" = None
def LtMapBackFaceCullALMeshWRTObject(world, objSphere):
    lightGroup: "RtLtMapAreaLightGroup" = None
    lightMesh: "LtMapAreaLightMesh" = None
    usePVS = False
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("LtMapBackFaceCullALMeshWRTObject"))

    RWASSERT(None != world)
    usePVS = RpPVSQuery(world)

    lightGroup = rtLtMapGlobals.areaLights
    while None != lightGroup:
        if False != usePVS:
            nonBleedingConstVector = objSphere.center
            # Put the PVS view position in the middle of the current sector
            # (currently, from-regions are sectors... if from-regions get
            # smaller then this code will break :o/ )
            RpPVSSetViewPosition(world, nonBleedingConstVector)

        for i in range(0, rwSListGetNumEntries(lightGroup.meshes)):
            radSquared: "RwReal" = None
            delta: "RwV3d" = None

            lightMesh = rwSListGetEntry(lightGroup.meshes, i)

            # Does this mesh's ROI sphere overlap with this sector?
            # TODO[5][AAH]: THIS IS JUST A FIRST APPROXIMATION (TURNS THE BBOX INTO A
            # SPHERE), IMPROVE IT (WORTH IT?) Alex Fry's MAIL OF FRIDAY
            # 22/02/02 CONTAINS SECTOR/FRUSTUM TEST CODE
            radSquared = objSphere.radius + lightMesh.ROI
            radSquared *= radSquared
            RwV3dSub(delta, objSphere.center, lightMesh.sphere.center)
            if RwV3dDotProduct(delta, delta) < radSquared:
                # Yes we're in the lightmesh's ROI

                # See if the area light mesh's BOUNDING sphere
                # overlaps with any *visible* sectors...
                if False != usePVS:
                    visible = False
                    sphere: "RpIntersection" = None

                    if False != usePVS:
                        sphere.type = rpINTERSECTSPHERE
                        sphere.t.sphere = lightMesh.sphere

                        # TODO[5][AAH]: A BOUNDING *BOX* TEST WOULD BE QUICKER I THINK
                        RpWorldForAllWorldSectorIntersections(world, sphere, LtMapAreaLightMeshSphereSectorCB, (void *)&visible)

                    if False == visible:
                        # It's PVS-culled, yay
                        lightMesh.flags |= rtLTMAPALMESHVIS_OBJ_NONVIS
                    else:
                        # For potentially-visible area light meshes, we MUST
                        # clear the flag to keep it updated to refer to the
                        # CURRENT sector
                        lightMesh.flags &= ~rtLTMAPALMESHVIS_OBJ_NONVIS
                else:
                    # For potentially-visible area light meshes, we MUST
                    # clear the flag to keep it updated to refer to the
                    # CURRENT sector
                    lightMesh.flags &= ~rtLTMAPALMESHVIS_OBJ_NONVIS
            else:
                # The area light's ROI sphere doesn't overlap
                # this sector, ergo it's culled.
                lightMesh.flags |= rtLTMAPALMESHVIS_OBJ_NONVIS
        /* For all light meshes */
        lightGroup = lightGroup.next
    /* Got area lights? (iterate over all groups in the chain) */

    RWRETURNVOID()

#
# LtMapBackFaceCullALTriWRTWorldPoly


void: "static" = None
def LtMapBackFaceCullALTriWRTWorldPoly(triPlane, triSphere):
    lightGroup: "RtLtMapAreaLightGroup" = None
    lightMesh: "LtMapAreaLightMesh" = None
    lights: "RwSList" = None
    light: "LtMapAreaLight" = None
    lightPlane: "RwPlane" = None
    lightNormal: "RwV3d" = None
    RwInt32 i, j

    RWFUNCTION(RWSTRING("LtMapBackFaceCullALTriWRTWorldPoly"))

    RWASSERT(None != triPlane)
    RWASSERT(None != triSphere)

    lightGroup = rtLtMapGlobals.areaLights
    while None != lightGroup:
        for i in range(0, rwSListGetNumEntries(lightGroup.meshes)):
            delta: "RwV3d" = None
            radius: "RwReal" = None

            lightMesh = rwSListGetEntry(lightGroup.meshes, i)

            # Is this area light mesh culled from
            # the current world object/triangle?
            if lightMesh.flags:
                continue

            # TODO[5][AAH]: ADD MESH BACK-SPACE-CULLING! (IS THE MESH'S SPHERE ENTIRELY
            # BEHIND THE TRIANGLE'S PLANE?)

            # TODO[5][AAH]: MODIFIED-BY-ANGLE ROI TESTS USING THE CURRENT WORLD
            # TRIANGLE'S NORMAL
            # TODO[5][AAH]: (THESE THREE TESTS CAN PROBABLY BE COMBINED SOMEWHAT)

            lights = lightMesh.triangles

            # is triSphere outside ROI?
            RwV3dSub(delta, triSphere.center, lightMesh.sphere.center)
            radius = triSphere.radius + lightMesh.ROI
            if RwV3dDotProduct(delta, delta) > radius * radius:
                # mark all as culled
                for j in range(0, rwSListGetNumEntries(lights)):
                    light = rwSListGetEntry(lights, j)
                    light.flags |= rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY
            else:
                for j in range(0, rwSListGetNumEntries(lights)):
                    light = rwSListGetEntry(lights, j)
                    lightPlane = &(light.plane)
                    lightNormal = &(light.plane.normal)

                    # triSphere in front of lightPlane?
                    if RwV3dDotProduct(lightNormal, triSphere.center) + triSphere.radius - lightPlane.distance > 0:
                        triNormal = &(triPlane.normal)

                        # lightPlane in front of world polygon
                        if RwV3dDotProduct(triNormal, light.sphere.center) + light.sphere.radius - triPlane.distance > 0:
                            # For potentially-visible area lights, we MUST
                            # clear the flag to keep it updated to refer to
                            # the CURRENT triangle
                            light.flags &= ~rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY
                        else:
                            # The area light triangle is BEHIND the
                            # world polygon, therefore it's culled
                            light.flags |= rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY
                    else:
                        # The world polygon is BEHIND the area
                        # light, therefore it's culled
                        light.flags |= rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY
            /* For all light triangles in mesh */
        /* For all light meshes */
        lightGroup = lightGroup.next
    /* Got area lights? (iterate over all groups in the chain) */

    RWRETURNVOID()


# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

static RpLight *
def LtMapGatherLightCB(light, data):
    RWFUNCTION(RWSTRING("LtMapGatherLightCB"))

    if (light.lightFrame != RWSRCGLOBAL(lightFrame)) and (RpLightGetFlags(light) & rtLtMapGlobals.lightObjectFlag):
        list = data
        *rwSListGetNewEntry(list,
        rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT) = light
        light.lightFrame = RWSRCGLOBAL(lightFrame)
    RWRETURN(light)

static RpWorldSector *
def LtMapWorldSectorGatherLightCB(sector, data):
    RWFUNCTION(RWSTRING("LtMapWorldSectorGatherLightCB"))

    RpWorldSectorForAllLights(sector, LtMapGatherLightCB, data)

    RWRETURN(sector)




# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================


RwBool: "static" = None
def LtMapObjectForAllSamples(session, sampleData, lightingData, compressedNormals):
    triangles: "RpTriangle" = None
    image = None
    worldPos: "RwV3d" = None
    normals: "RwV3d" = None
    triBary: "RwV3d" = None
    results: "RwRGBA" = None
    material: "RpMaterial" = None
    hasLightMap: "RwBool" = None
    width = 0, height = 0, arraySize = 0
    RwUInt32 numSamples, numTriangles
    RwUInt32 i, j, k
    result = True
    worldData: "LtMapWorldData" = None

    RWFUNCTION(RWSTRING("LtMapObjectForAllSamples"))

    worldData = RPLTMAPWORLDGETDATA(sampleData.world)

    # Flag area light meshes which are not visible from this object
    LtMapBackFaceCullALMeshWRTObject(sampleData.world, sampleData.bSphere)

    if None != sampleData.objectData.lightMap:
        RWASSERT(sampleData.objectData.numSamples > 0)

        # Reuse/update the pixels in the image associated with
        # the object's lightmap (may be partially lit already)

        # To do proper incremental lighting, you need the alpha channel
        # of the lightmap-parallel RwImages, so when lightmaps are loaded
        # from disk, you don't have this info. Hence we clear the lightmap
        # here in this case. In subsequent re-lights, the lighting values
        # will get overwritten as you'd expect, with no extraneous
        # clearing

        # TODO[6][ACT]: SHOULD USE _RpLMRGBRenderTriangle() HERE TO ONLY CLEAR TEXELS
        # WRITTEN TO BY *THIS* OBJECT (REMEMBER, OBJECTS MAY SHARE
        # LIGHTMAPS!) (MADE OBSOLETE BY THE BELOW)

        # TODO[6][ACT]: YOU COULD PUT IN A HUGE AMOUNT OF EFFORT AND "WORK OUT" THE
        # ALPHA CHANNEL... SO YOU COPY THE RASTER'S RGB INTO THE
        # LIGHTMAP (UNDOING DARKMAPPING) AND THEN MAYBE CALL
        # LtMapWorldObjectForAllSamples()
        # FROM INSIDE ITSELF HERE, W/ A NEW BOOL PARAMETER TO SAY "ONLY
        # WRITE TO THE ALPHA CHANNEL, DON'T BOTHER CALLING THE LIGHTING
        # CALLBACKS", SO THAT THE CORRECT ALPHA VALUES GET SET UP
        # (DON'T FORGET, YOU'D HAVE TO CACHE, MODIFY (TO ENSURE ALL THE
        # IMAGE GETS INITIALISED) AND RESTORE currentSamples, ETC)

        image = session.lightMapImg

        width = RwImageGetWidth(image)
        height = RwImageGetHeight(image)

    else:
        RWASSERT(None == sampleData.objectData.lightMap)
        RWASSERT( 0 == sampleData.objectData.numSamples)

    numTriangles = sampleData.numTriangles

    arraySize = (width * height) / 2

    # Ensure we have enough room to light all the object's
    # vertices in one go, if we're doing vertex lighting
    if (sampleData.objectData.flags & rtLTMAPOBJECTVERTEXLIGHT) and (arraySize < sampleData.numVertices):
        arraySize = sampleData.numVertices
        # There's never any need to alloc more samples than we'll do per
        # slice


    # This function should never have been called if none
    # of this object's samples needed to be processed!
    RWASSERT(arraySize > 0)

    worldPos = RwMalloc(arraySize * len(RwV3d), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    if None == worldPos:
        return False

    normals = RwMalloc(arraySize * len(RwV3d), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    if None == normals:
        RwFree(worldPos)
        return False

    triBary = RwMalloc(arraySize * len(RwV3d), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    if None == triBary:
        RwFree(worldPos)
        RwFree(normals)
        return False

    results = RwMalloc(arraySize * len(RwRGBA), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    if None == results:
        RwFree(worldPos)
        RwFree(normals)
        RwFree(triBary)
        return False

    triangles = sampleData.triangles
    for i in range(0, sampleData.numTriangles):
        # For each triangle, generate world-space positions of lightmap
        # texels
        RwV3d triVerts[3], triNormals[3], edge[2]
        triPlane: "RwPlane" = None
        vScreen = [None] * 3  # was RwV2d[3]
        length: "RwReal" = None
        matIndex: "RwUInt16" = None
        vertIndex = [None] * 3  # was RwInt32[3]
        triSphere: "RwSphere" = None
        RwV3d *pos, bias
        scalar: "RwReal" = None

        if True == compressedNormals:
            for j in range(0, 3):
                packedNormal: "RpVertexNormal" = None

                vertIndex[j] = triangles.vertIndex[j]
                if None != sampleData.texCoords:
                    vScreen[j].x = width * sampleData.texCoords[vertIndex[j]].u
                    vScreen[j].y = height * sampleData.texCoords[vertIndex[j]].v

                triVerts[j] = sampleData.vertices[vertIndex[j]]
                if None != sampleData.packedNormals:
                    packedNormal = sampleData.packedNormals[vertIndex[j]]
                RPV3DFROMVERTEXNORMAL(triNormals[j], packedNormal)
            matIndex = triangles.matIndex
            triangles += 1
        else:
            for j in range(0, 3):
                vertIndex[j] = triangles.vertIndex[j]
                if None != sampleData.texCoords:
                    vScreen[j].x = width * sampleData.texCoords[vertIndex[j]].u
                    vScreen[j].y = height * sampleData.texCoords[vertIndex[j]].v

                triVerts[j] = sampleData.vertices[vertIndex[j]]
                if None != sampleData.normals:
                    triNormals[j] = sampleData.normals[vertIndex[j]]
            matIndex = triangles.matIndex
            triangles += 1

        # Transform the verts/normals into world-space
        if None != sampleData.matrix:
            RwV3dTransformPoints(triVerts, triVerts, 3, sampleData.matrix)
            RwV3dTransformVectors(triNormals, triNormals, 3, sampleData.matrix)

        # Create a sphere bounding the current world triangle
        _rtLtMapTriangleMakeSphere(triSphere, triVerts)

        # Frustum-test the triangle
        if None != lightingData.camera:
            testFrustum = rwSPHEREINSIDE

            testFrustum = RwCameraFrustumTestSphere(lightingData.camera, triSphere)
            if rwSPHEREOUTSIDE == testFrustum:
                continue

        material = rpMaterialListGetMaterial(sampleData.matList, sampleData.matListWindowBase + matIndex)
        hasLightMap = RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALLIGHTMAP

        #
        # Do any vertex lighting first.
        if (sampleData.objectData.flags & rtLTMAPOBJECTVERTEXLIGHT) or (RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALVERTEXLIGHT):
            RWASSERT(None != sampleData.preLights)

            if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALAREALIGHT:
                maxCol: "RwReal" = None
                acolor: "RwRGBAReal" = None
                fillColor: "RwRGBA" = None

                # In this case, display area emitter colours
                matData = RPLTMAPMATERIALGETDATA(material)
                RwRGBARealFromRwRGBA(acolor, matData.areaLightColour)
                maxCol = _rpLtMapGlobals.areaLightRadius * matData.areaLightRadius
                if maxCol < 1:
                    maxCol = 1
                RwRGBARealScale(acolor, acolor, maxCol)

                maxCol = acolor.red
                if acolor.green > maxCol:
                    maxCol = acolor.green
                if acolor.blue > maxCol:
                    maxCol = acolor.blue
                if maxCol > 1:
                    RwRGBARealScale(acolor, acolor, 1.0/maxCol)

                RwRGBAFromRwRGBAReal(fillColor, acolor)
                for j in range(0, 3):
                    results[j] = fillColor
            else:
                for j in range(0, 3):
                    worldPos[j] = triVerts[j]
                    normals[j] = triNormals[j]

                # NOTE: we set the triBary array to NULL, since we are
                # sampling at vertices, not inside triangles
                if not lightingData.sampleCB(results, worldPos, None, 3, sampleData.lights, sampleData.numLights, normals):
                    result = False

                    i = sampleData.numTriangles + 1

                    break

            # Write back RGBA into the vertex prelights (protect alpha)
            for j in range(0, 3):
                results[j].alpha = sampleData.preLights[vertIndex[j]].alpha
                sampleData.preLights[vertIndex[j]] = results[j]

        #
        # The following is lightmap generation. So continue only if there
        # are lightmaps.
        if None == sampleData.objectData.lightMap:
            if None != lightingData.progressCB:
                progress: "RwReal" = None

                progress = (session.numTriNVert + i) * session.invTotalTriNVert

                # TODO[6][AAB]: PASS SECTOR/ATOMIC POINTER TO THE PROGRESSCB SO PEOPLE CAN WORK OUT WHERE THEY ARE
                if not lightingData.progressCB(rtLTMAPPROGRESSUPDATE, progress):
                    result = False

                    i = sampleData.numTriangles + 1

                    break
            continue

        if (vScreen[0].x == vScreen[1].x) and (vScreen[0].y == vScreen[1].y):
            continue
        if (vScreen[1].x == vScreen[2].x) and (vScreen[1].y == vScreen[2].y):
            continue

        if (vScreen[0].x == vScreen[1].x) and (vScreen[1].x == vScreen[2].x):
            continue
        if (vScreen[0].y == vScreen[1].y) and (vScreen[1].y == vScreen[2].y):
            continue

        # Generate a normal (before we flip facedness)
        RwV3dSub(&(edge[0]), triVerts[2], triVerts[1])
        RwV3dSub(&(edge[1]), triVerts[0], triVerts[1])

        RwV3dCrossProduct(triPlane.normal, edge[0], edge[1])
        length = RwV3dDotProduct(triPlane.normal, triPlane.normal)
        length *= worldData.lightMapDensity * worldData.lightMapDensity
        if material:
            density = RtLtMapMaterialGetLightMapDensityModifier(material)
            length *= density * density
        # Slivers get filled in by the 'dilate' process in RtLtMapIlluminate
        # (numerical precision makes the calculated normal unsafe here)
        # TODO[2][ABI]: BE MORE RIGOROUS -> THIS SHOULD WORK OUT FLOATING-POINT NORMAL
        # ANGLE ERROR AND REJECT ON THAT BASIS. ALSO ENSURE THAT TRIS WIDER
        # THAN 2 TEXELS ARE NEVER FLAGGED AS SLIVERS (IF THEY ARE, DILATE WILL
        # FAIL TO FILL ALL THE PIXELS, SO THE LIGHTMAP RESOLUTION IS TOO HIGH)
        if length < _rpLtMapGlobals.sliverAreaThreshold:
            continue

        # finish triPlane
        rwInvSqrt(scalar, length)
        RwV3dScale(triPlane.normal, triPlane.normal, scalar)
        triPlane.distance = RwV3dDotProduct(triPlane.normal, triVerts[0])

        # Flag area light triangles which are back-face-culled
        # w.r.t the current world triangle as non-visible
        # TODO[5][AAH]: AT LEAST SOME OF THIS EN-MASSE CULLING IS PROBABLY NOT WORTH IT
        # IF NUMSAMPLES IS LOW (E.G 1), SO TEST NUMSAMPLES HERE AND DO A
        # CUT-DOWN VERSION (CLEAR ALL RELEVANT FLAGS TO VISIBLE OR SET A MASK TO
        # SEND TO THE SAMPLECB SO WE DON'T HAVE TO RUN THROUGH ALL LIGHT-MESHES)
        LtMapBackFaceCullALTriWRTWorldPoly(triPlane, triSphere)

        # Deal without vertex normals and allow for flat-shading
        if (RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALFLATSHADE) or ((None == sampleData.normals) and (None == sampleData.packedNormals)):
            triNormals[0] = triNormals[1] = triNormals[2] = triPlane.normal
            # TODO[2][ABC]: FOR FLAT-SHADING, SHOULD WE USE THE AVERAGE OF THE THREE VERTEX
            # NORMALS? (I MEAN, IF IT'S GOT VARYING VERTEX NORMALS THEN THEY'RE
            # THERE FOR A REASON, RIGHT?)
            # SHOULD WE NOT MODIFY BACK-FACE CULLING FOR NON-ORTHOGONAL NORMALS?
            # WE'RE TRYING TO SIMULATE A CURVED SURFACE, SO A LIGHT WHICH IS BACK-FACE
            # CULLED BY THE TRIANGLE ISN'T NECESSARILY IN THE BACK-SPACE OF THE THE
            # SURFACE AT THE VERTICES.

        # We move our sample points slightly away from the surface,
        # so that collision rays cast from these points won't
        # intersect the surface due to numerical inaccuracy.

        # TODO[3][ABE][AAY]: NEED TO REASSESS WHETHER/HOW TO DO THIS SHIFTING
        # NOTE: I TRIED IT ON RAGE'S AIRPORT LEVEL AND IT CAUSED ERRORS
        # AT AIRPORT WING EDGES DUE TO SAMPLES ENDING UP ON THE WRONG SIDES
        # OF THE WING (PUSHING IN THE OPPOSITE DIRECTION WOULD CAUSE PROBLEMS
        # FOR AN INVERTED WING, THOUGH ADMITTEDLY YOU WOULDN'T SEE THAT AS
        # OBVIOUSLY).
        # PUSHING CLAMPED (OR EVEN NON-CLAMPED!) POINTS SLIGHTLY INSIDE
        # TRIANGLE BOUNDARIES MAY HELP.
        # WE MIGHT EXPOSE A VARIABLE TO DEFINE THIS SHIFT DISTANCE
        # (CAN BE ZERO OR NEGATIVE).
        RwV3dScale(bias, triPlane.normal, 0.005)
        RwV3dAdd(triVerts[0], triVerts[0], bias)
        RwV3dAdd(triVerts[1], triVerts[1], bias)
        RwV3dAdd(triVerts[2], triVerts[2], bias)

        # Flip back-facing triangles
        if ((vScreen[0].x - vScreen[1].x) * (vScreen[2].y - vScreen[1].y)) <= ((vScreen[0].y - vScreen[1].y) * (vScreen[2].x - vScreen[1].x)):
            tmp3d: "RwV3d" = None
            tmp2d: "RwV2d" = None

            tmp2d = vScreen[2]
            vScreen[2] = vScreen[1]
            vScreen[1] = tmp2d

            tmp3d = triVerts[2]
            triVerts[2] = triVerts[1]
            triVerts[1] = tmp3d

            tmp3d = triNormals[2]
            triNormals[2] = triNormals[1]
            triNormals[1] = tmp3d

        # Generate world-space positions across triangle surface
        pos = _rtLtMapLMWCRenderTriangle(worldPos, vScreen, triVerts)
        numSamples = pos - worldPos

        # NOTE: numSamples could feasibly be zero for non-slivers and non-zero
        # for slivers, it depends on sample density. Sliver-rejection is
        # about inaccurate polygon normal determination.

        # Should we start lighting samples yet?

        if numSamples > 0:
            transform: "RtBaryTransform" = None
            bary: "RtBaryV4d" = None
            area: "RwReal" = None
            success: "RwBool" = None

            # Use RtBary to convert these into barycentric coords

            # TODO[2][ACV]: SHOULD HAVE GLOBAL STATE TO TOGGLE BARYCOORD PRODUCTION OFF
            # (MAYBE IT'S SLOW -> WASTEFUL IF UNUSED)
            success = RtBaryGetTransform(transform, area, &(triVerts[0]), &(triVerts[1]), &(triVerts[2]))
            RWASSERT(False != success)

            for j in range(0, numSamples):
                RtBaryWeightsFromV3d(bary, transform, &(worldPos[j]))
                triBary[j].x = bary[0]
                triBary[j].y = bary[1]
                triBary[j].z = bary[2]

            # This code clamps greedy sample points to triangle boundaries
            # (it was put in in lieu of Rabin's G_CLAMP update to the expren
            # rasteriser but this worked and we had to ship, so...)
            #
            # The method is:
            # o if we're outside the tri then at least one barycentric coord will be negative
            # o the point will be outside the edge opposite the point for this coord
            # o to shift the point *perpendicular* to that edge, do some vector maths (project)
            # o points can be outside of more than one edge at a time, so you need
            # to deal with those cases (this time you just shift to the appropriate corner)
            #
            # Note that this still doesn't solve the case where two triangles share a
            # exclusively-greedy sample. Their respective clamped versions of this sample
            # could be pretty far apart (and on either side of a shadow :o/ ). But hey,
            # that's the price of tri-strips! :)

            for j in range(0, numSamples):
                greedy = False
                newPos: "RwV3d" = None

                for k in range(0, 3):
                    # TODO[5][ACA]: GREEDY-SAMPLE-DETECTION COULD BE OPTIMISED IF THE RASTERIZER FLAGGED
                    # THESE SAMPLES BY FILLING A BIT-FIELD (WE COULD ALSO THEN USE THAT TO FILL
                    # THE ALPHA CHANNEL AFTER THE SampleCB, SO THAT *COULD* OVERWRITE ALPHA SAFELY)
                    # ALSO, IF WE COULD FILL RESULTS[] FROM THE EXISTING IMAGE WE COULD AVOID
                    # CLAMPING/USING GREEDY SAMPLES ALREADY FILLED BY NON-GREEDY SAMPLES.
                    if rtLTMAPGETCOORD(&(triBary[j]), k) < MINBARY:
                        incWrap = [1, 2, 0]
                        RwV3d corner2ToPoint, edge2To3
                        temp: "RwReal" = None
                        RwUInt32 two, three

                        two = incWrap[k]
                        three = incWrap[two]

                        greedy = True

                        # Do some vector maths (project the point onto the edge associated
                        # with (perpendicular to) this barycentric coord), barycentric
                        # coords SUCK for moving perpendicular to triangle edges
                        RwV3dSub(edge2To3, triVerts[three], triVerts[two])
                        RwV3dSub(corner2ToPoint, worldPos[j], triVerts[two])
                        temp = RwV3dDotProduct(edge2To3, corner2ToPoint)
                        temp /= RwV3dDotProduct(edge2To3, edge2To3)
                        RwV3dScale(newPos, edge2To3, temp)
                        RwV3dAdd(newPos, newPos, triVerts[two])

                        # Deal with corner cases:
                        if temp < 0:
                            # Nearer to the second corner
                            newPos = triVerts[two]
                        else:
                            RwV3d corner3ToPoint, edge3To2

                            RwV3dSub(edge3To2, triVerts[two], triVerts[three])
                            RwV3dSub(corner3ToPoint, worldPos[j], triVerts[three])
                            temp = RwV3dDotProduct(edge3To2, corner3ToPoint)

                            if temp < 0:
                                # Nearer to the third corner
                                newPos = triVerts[three]
                        break

                if False != greedy:

                    # Calc the baryCentric coords of the new worldPos
                    RtBaryWeightsFromV3d(bary, transform, newPos)

                    worldPos[j] = newPos
                    triBary[j].x = bary[0]
                    triBary[j].y = bary[1]
                    triBary[j].z = bary[2]

                    # We now do the greedy/non-greedy alpha flagging here, when we
                    # know whether texels are greedy or not - this is so that clamped
                    # texels can't overwrite non-clamped ones. This now absolutely
                    # relies on alpha NOT being overwritten in the sampleCallBack
                    results[j].alpha = rpLTMAPGREEDILYUSEDALPHA
                else:
                    results[j].alpha = rpLTMAPUSEDALPHA

            # The hasLightMap can't really be triggered, or can it ?
            if False == hasLightMap or (RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALAREALIGHT):
                # Non-emitter, non-lightmapped objets sont noir.
                fillColor = [0, 0, 0, 0]

                if RtLtMapMaterialGetFlags(material) & rtLTMAPMATERIALAREALIGHT:
                    maxCol: "RwReal" = None
                    acolor: "RwRGBAReal" = None

                    # In this case, display area emitter colours
                    matData = RPLTMAPMATERIALGETDATA(material)
                    RwRGBARealFromRwRGBA(acolor, matData.areaLightColour)
                    maxCol = _rpLtMapGlobals.areaLightRadius * matData.areaLightRadius
                    if maxCol < 1:
                        maxCol = 1
                    RwRGBARealScale(acolor, acolor, maxCol)

                    maxCol = acolor.red
                    if acolor.green > maxCol:
                        maxCol = acolor.green
                    if acolor.blue > maxCol:
                        maxCol = acolor.blue
                    if maxCol > 1:
                        RwRGBARealScale(acolor, acolor, 1.0/maxCol)
                    RwRGBAFromRwRGBAReal(fillColor, acolor)

                for j in range(0, numSamples):
                    # NOTE: we still use the appropriate greedy/non
                    # alpha values, as calculated above
                    fillColor.alpha = results[j].alpha
                    results[j] = fillColor
            else:
                # Generate interpolated normals
                for j in range(0, numSamples):
                    RtBaryV3dFromWeights(&(normals[j]), (RwReal *)&(triBary[j]), &(triNormals[0]), &(triNormals[1]), &(triNormals[2]))
                    RwV3dNormalize(&(normals[j]), &(normals[j]))

                if not lightingData.sampleCB(results, worldPos, triBary, numSamples, sampleData.lights, sampleData.numLights, normals):
                    result = False

                    i = sampleData.numTriangles + 1

                    break

            # Write back RGBA into LM
            RWASSERT(None != image)

            _rtLtMapLMRGBRenderTriangle(image, vScreen, results)

            if None != lightingData.progressCB:
                progress: "RwReal" = None

                progress = (session.numTriNVert + i) * session.invTotalTriNVert

                # TODO[6][AAB]: PASS SECTOR/ATOMIC POINTER TO THE PROGRESSCB SO PEOPLE CAN WORK OUT WHERE THEY ARE
                if not lightingData.progressCB(rtLTMAPPROGRESSUPDATE, progress):
                    result = False

                    i = sampleData.numTriangles + 1

                    break
        /* if (startedLightingSamples) */
    /* for (triangles) */

    if True == result:
        session.numTriNVert += sampleData.numTriangles

    RwFree(results)
    RwFree(triBary)
    RwFree(normals)
    RwFree(worldPos)

    # NOTE: The lightmap raster gets updated during the dilate process

    RWRETURN(result)


#
# LtMapAtomicForAllSamples
RwBool: "static" = None
def LtMapAtomicForAllSamples(session, world, atomic, lightingData):
    LtMapObjectSampleData sampleData =
    {None, None, None, 0, None, None, None,
    0, 0, None, None, None, None, None, None, 0}
    objectData: "LtMapObjectData" = None
    geom: "RpGeometry" = None
    RwInt32 i, numSamples
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("LtMapAtomicForAllSamples"))

    RWASSERT(None != atomic)
    RWASSERT(RpAtomicGetFlags(atomic) & rpATOMICRENDER)


    # NOTE: this takes into account vertex lighting samples
    numSamples = RtLtMapAtomicGetNumSamples(atomic)
    RWASSERT(numSamples > 0)

    geom = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geom)

    objectData = RPLTMAPATOMICGETDATA(atomic)
    RWASSERT((None == objectData.lightMap) or (objectData.flags & rtLTMAPOBJECTLIGHTMAP))

    sampleData.world = world
    sampleData.objectData = objectData
    sampleData.matList = &(geom.matList)
    sampleData.numTriangles = RpGeometryGetNumTriangles(geom)
    sampleData.triangles = RpGeometryGetTriangles(geom)
    sampleData.bSphere = RpAtomicGetWorldBoundingSphere(atomic)
    sampleData.matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))
    sampleData.numVertices = RpGeometryGetNumVertices(geom)
    sampleData.vertices = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(geom, 0))
    sampleData.normals = RpMorphTargetGetVertexNormals(RpGeometryGetMorphTarget(geom, 0))
    sampleData.texCoords = RpGeometryGetVertexTexCoords(geom, 2)
    sampleData.preLights = RpGeometryGetPreLightColors(geom)

    if objectData.flags & rtLTMAPOBJECTVERTEXLIGHT:
        RWASSERT(None != sampleData.preLights)
        RWASSERT(None != sampleData.normals)

        # Get the prelights reinstanced
        geom.lockedSinceLastInst |= rpGEOMETRYLOCKPRELIGHT

    # Gather up all the RpLights affecting this object
    if RpGeometryGetFlags(geom) & rpGEOMETRYLIGHT:
        list = rwSListCreate(len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
        RWASSERT(None != list)

        RWSRCGLOBAL(lightFrame)++
        rtLtMapGlobals.lightObjectFlag = rpLIGHTLIGHTATOMICS
        RpAtomicForAllWorldSectors(atomic, LtMapWorldSectorGatherLightCB, list)
        sampleData.numLights = rwSListGetNumEntries(list)
        if sampleData.numLights > 0:
            sampleData.lights = RwMalloc(sampleData.numLights * len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
            RWASSERT(None != sampleData.lights)

            for i in range(0, sampleData.numLights):
                sampleData.lights[i] = *rwSListGetEntry(list, i)

        rwSListDestroy(list)
    else:
        sampleData.numLights = 0
        sampleData.lights = None

    result = LtMapObjectForAllSamples(session, sampleData, lightingData, False)

    if None != sampleData.lights:
        RwFree(sampleData.lights)

    RWRETURN(result)


#
# LtMapWorldSectorForAllSamples
# Returns 'count' - the number of samples processed in this sector.
# If none were lit (lighting started before or finished after this
# sector) then you get zero. This allows us to know whether the
# sector's image has been touched or not. On error you get '-1'.
RwBool: "static" = None
def LtMapWorldSectorForAllSamples(session, world, sector, lightingData):
    LtMapObjectSampleData sampleData =
    {None, None, None, 0, None, None, None,
    0, 0, None, None, None, None, None, None, 0}
    objectData: "LtMapObjectData" = None
    sectorSphere: "RwSphere" = None
    sectorSpan: "RwV3d" = None
    RwInt32 i, numSamples
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("LtMapWorldSectorForAllSamples"))

    RWASSERT(None != sector)

    numSamples = RtLtMapWorldSectorGetNumSamples(sector)
    RWASSERT(numSamples > 0)

    objectData = RPLTMAPWORLDSECTORGETDATA(sector)
    RWASSERT((None == objectData.lightMap) or (objectData.flags & rtLTMAPOBJECTLIGHTMAP))

    RWASSERT(None != sector.triangles)
    RWASSERT(None != sector.vertices)
    RWASSERT(None != sector.normals)

    sampleData.world = world
    sampleData.objectData = objectData
    sampleData.matList = &(world.matList)
    sampleData.numTriangles = sector.numTriangles
    sampleData.triangles = sector.triangles
    RwV3dAdd(sectorSphere.center, RpWorldSectorGetBBox(sector).sup, RpWorldSectorGetBBox(sector).inf)
    RwV3dScale(sectorSphere.center, sectorSphere.center, 0.5)
    RwV3dSub(sectorSpan, RpWorldSectorGetBBox(sector).sup, RpWorldSectorGetBBox(sector).inf)
    sectorSphere.radius = 0.5 * RwV3dLength(sectorSpan)
    sampleData.bSphere = sectorSphere
    sampleData.matListWindowBase = sector.matListWindowBase
    sampleData.numVertices = sector.numVertices
    sampleData.vertices = sector.vertices
    sampleData.packedNormals = sector.normals
    sampleData.texCoords = sector.texCoords[1]
    sampleData.preLights = sector.preLitLum

    if objectData.flags & rtLTMAPOBJECTVERTEXLIGHT:

        RWASSERT(None != sampleData.preLights)
        RWASSERT(None != sampleData.packedNormals)

        # Get the prelights reinstanced (bump the meshHeader serialNum,
        # since there's no 'lockedSinceLastInst for sectors)
        sector.mesh.serialNum += 1

    if RpWorldGetFlags(world) & rpWORLDLIGHT:
        list = rwSListCreate(len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
        RWASSERT(None != list)

        RWSRCGLOBAL(lightFrame)++
        rtLtMapGlobals.lightObjectFlag = rpLIGHTLIGHTWORLD
        LtMapWorldSectorGatherLightCB(sector, list)
        sampleData.numLights = rwSListGetNumEntries(list)
        if sampleData.numLights > 0:
            sampleData.lights = RwMalloc(sampleData.numLights * len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
            RWASSERT(None != sampleData.lights)

            for i in range(0, sampleData.numLights):
                sampleData.lights[i] = *rwSListGetEntry(list, i)
        rwSListDestroy(list)
    else:
        sampleData.numLights = 0
        sampleData.lights = None

    result = LtMapObjectForAllSamples(session, sampleData, lightingData, True)

    if None != sampleData.lights:
        RwFree(sampleData.lights)

    RWRETURN(result)

# ===========================================================================
# --- Toolkit Stealth API Functions -----------------------------------------*
# ===========================================================================

static RpWorldSector *
def IlluminateSamplesBoxSectorCollisCB(is, sector, data):
    RWFUNCTION(RWSTRING("IlluminateSamplesBoxSectorCollisCB"))

    rtLtMapGlobals.lightObjectFlag = rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS

    RpWorldSectorForAllLights(sector, LtMapGatherLightCB, data)

    RWRETURN(sector)

# This function (currently stealth, maybe API later) allows you to light an
# arbitrary set of (world-space) points, rather than just atomics/sectors.
RwRGBA *
_rtLtMapIlluminateSamples(RwV3d *samplePositions, RwV3d *sampleNormals, RwRGBA *results, RwUInt32 numSamples, RtLtMapLightingSession *session, RtLtMapAreaLightGroup *areaLights)
    sampleCB: "RtLtMapIlluminateSampleCallBack" = None
    lightList: "RwSList" = None
    lights = None
    numLights: "RwUInt32" = None
    bBox: "RwBBox" = None
    sphere: "RwSphere" = None
    is: "RpIntersection" = None
    vTmp: "RwV3d" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rtLtMapIlluminateSamples"))

    RWASSERT(None != samplePositions)
    RWASSERT(None != sampleNormals)
    RWASSERT(None != results)
    RWASSERT(None != session)
    RWASSERT(None != session.world)

    # Set up globals, callbacks...
    rtLtMapGlobals.lightWorld = session.world
    rtLtMapGlobals.areaLights = areaLights
    rtLtMapGlobals.visCallBack = session.visCallBack
    if None == rtLtMapGlobals.visCallBack:
        rtLtMapGlobals.visCallBack = RtLtMapDefaultVisCallBack

    sampleCB = session.sampleCallBack
    if None == session.sampleCallBack:
        sampleCB = RtLtMapDefaultSampleCallBack
    # Sod the progress CB in here...

    # Create a bounding box/sphere for the sample points
    RwBBoxInitialize(bBox, &(samplePositions[0]))
    for i in range(1, numSamples):
        RwBBoxAddPoint(bBox, &(samplePositions[i]))
    # Put a sphere around it
    RwV3dSub(vTmp, &(bBox.sup), &(bBox.inf))
    RwV3dScale(vTmp, vTmp, 0.5)
    RwV3dAdd(&(sphere.center), vTmp, &(bBox.inf))
    sphere.radius = RwV3dLength(vTmp)
    # If we only have one point, I think zero radius is OK for the sphere.

    if None != areaLights:
        # Perform per-object area light culling, as if the
        # sample points comprised an object.
        LtMapBackFaceCullALMeshWRTObject(session.world, (const RwSphere *)&sphere)

        # Need to un-flag all per-triangle culling (the
        # 'object' isn't composed of triangles).
        LtMapClearALTriFlags()

    # Gather up the RpLights affecting the sample points
    lightList = rwSListCreate(len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    RWASSERT(None != lightList)
    RWSRCGLOBAL(lightFrame)++

    # Find all sectors that the BBox intersects and
    # gather lights from each one:
    is.t.box = bBox
    is.type = rpINTERSECTBOX
    RpWorldForAllWorldSectorIntersections(session.world, is, IlluminateSamplesBoxSectorCollisCB, lightList)

    numLights = rwSListGetNumEntries(lightList)
    if numLights > 0:
        lights = RwMalloc(numLights * len(RpLight *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
        RWASSERT(None != lights)
        for i in range(0, numLights):
            lights[i] = *rwSListGetEntry(lightList, i)

    rwSListDestroy(lightList)

    results = sampleCB(results, samplePositions, None, numSamples, lights, numLights, sampleNormals)
    RWASSERT(None != results)

    if None != lights:
        RwFree(lights)

    RWRETURN(results)

# ===========================================================================
# --- Toolkit Stealth API Functions -----------------------------------------*
# ===========================================================================

#
# \ingroup rtltmap
# \ref RtLtMapDefaultSampleCallBack is the default
# \ref RtLtMapIlluminateSampleCallBack callback, called from within
# \ref RtLtMapIlluminate.
#
# This callback calculates lightmap sample values using standard
# \ref RpLight lighting equations and area lighting equations.
# The results, for a scene containing no area lights, should look
# similar to a scene, with only vertex lighting, which has been
# tesselated to the resolution of lightmaps. The main visual
# difference would be that shadows are calculated for lightmaps
# but not for vertex lighting.
#
# This function makes use of the \ref RtLtMapIlluminateVisCallBack
# passed to \ref RtLtMapIlluminate, for determining visibility
# between lightmap samples and lights. Object flags (see
# \ref RtLtMapObjectFlags) and material flags (see \ref RtLtMapMaterialFlags)
# are taken into account.
#
# See \ref RtLtMapIlluminate for further details on lighting
# calculations.
#
# The lightmap plugin must be attached before using this function.
#
# \param  results          A pointer to an array of \ref RwRGBA sample color values
# \param  samplePositions  A pointer to an array of \ref RwV3d values specifying the
# world-space positions of each of the samples in the results array
# \param  baryCoords       A pointer to an array of \ref RwV3d values specifying the
# barycentric coordinates (within the current polygon) of
# each of the samples in the results array
# \param  numSamples       The length of the results, samplePositions, baryCoords and normals arrays
# \param  lights           An array of pointers to the \ref RpLight's affecting the current object
# \param  numLights        The length of the lights array
# \param  normals          A pointer to an array of \ref RwV3d values specifying the
# unit normals of each of the samples in the results array
#
# \return  A pointer to the results array on success, otherwise NULL
#
# \see RtLtMapIlluminate
# \see RtLtMapDefaultVisCallBack
RwRGBA *
# TODO[5]: PUT ALL PARAMS IN A STRUCT SO THEY NEEDN'T COST UNLESS THEY'RE GONNA BE USED
def RtLtMapDefaultSampleCallBack(results, samplePositions, __RWUNUSED__, numSamples, lights, numLights, AAAH, HMM, SCENE, triangle, normals):
    sp: "LtMapSamplePoint" = None
    RwUInt32 i, j

    RWAPIFUNCTION(RWSTRING("RtLtMapDefaultSampleCallBack"))

    for i in range(0, numSamples):
        newPrelit = [0, 0, 0, 1]
        maxCol: "RwReal" = None

        sp.pos = &(samplePositions[i])
        sp.color = &(newPrelit)
        sp.normal = &(normals[i])

        # NOTE: Area lighting and RpLighting work differently. The former
        # is more physically correct, summing intensity and then converting
        # (logarithmically) to perceived-brightness (RGB) below. The latter
        # works directly in brightness (RGB) and should give exactly the
        # same results (bar shadowing) as dynamic vertex lighting.

        # TODO[3][ACX]: THERE IS A WAY TO MAKE AREA LIGHTS AND RPLIGHTS USE THE SAME
        # PHYSICAL SCHEME (IT COULD BE A USER OPTION). FOR EXAMPLE, TAKE
        # THE DIRECTIONAL LIGHT AND TREAT IT LIKE A UNIT AREA LIGHT,
        # PERPETUALLY ONE UNIT AWAY. POINT LIGHTS COULD BE TREATED LIKE
        # UNIT AREA LIGHT SOURCES THAT ALWAYS FACE THE TARGET AND FOR
        # WHICH DISTANCE ATTENUATION IS 0.5 AT HALF THE RpLight's RADIUS.
        # SPOTLIGHTS ARE JUST POINT LIGHTS WITH EXTRA ATTENUATIONS AND
        # AMBIENT LIGHTS ARE TRIVIAL.
        # NOTE: THE REASON I DIDN'T GO FOR THIS INITIALLY IS THAT JITTERING
        # RpLights NO LONGER PRODUCES NICE SOFT SHADOWS - ONCE THE LOG() OF
        # THE LINEAR FALLOFF IS TAKEN, IT PRODUCES HARD-EDGED SHADOWS. I DON'T
        # KNOW HOW TO FIX THIS OTHER THAN BY MAYBE USING *LOTS* OF JITTERS,
        # WITH THEIR INTENSITY EXPONENTIALLY WEIGHTED BY DISTANCE FROM THE
        # ORIGINAL POSITION/DIRECTION (BUT WITH THE SAME SUM), HENCE CHEEKILY
        # INVERTING THE LOG FUNCTION IN THE REGION OF THE SOFT SHADOW :)

        # Iterate over the area light-sources affecting this sector
        # The en-masse culling of area-lights w.r.t objects/triangles (which
        # earlies-out or sets up flags to be used in LtMapLightAreaLightCB)
        # is done in [sector|atomic]ForAllSamples(), which calls this function.
        if None != rtLtMapGlobals.areaLights:
            LtMapLightAreaLightCB(sp)

        # BTW, within the above callbacks, area lighting works in the range
        # [0, 255] and RpLight lighting works in the range [0, 1]. We take
        # this into account when summing the results below.

        # TODO[5]: working in RwRGBAReals and doing this logarithmic conversion per-sample might
        # be too slow (though this certainly isn't the bottleneck atm). If it's fast
        # enough with floats then there you are, otherwise: both lighting processes can
        # use 32-bit ints instead of RwRGBAReals... log2Col can be calc'd using "maxBit"
        # and lerp or maybe an 8-bit table and a smaller table (log2DynamicRange entries)
        # that uses the 8 top bits to lerp w/ the smaller table as a multiplier.

        # As mentioned above, we take the area lighting results and treat them
        # as light intensity. TO map to RGB (perceived brightness), we do:
        # finalCol = 255*(log2Col / 10)
        # [Max log2Col is 10, log2Col = 8 maps to 0.8, log2Col = 0 maps to 0,
        # dynamic range 1024. So, for an unit area light of colour {1,1,1} at
        # distance 1, you get no divisions due to incidence angle. You get
        # to get up to a 1/2 unit from a unit area light of colour
        # {255, 255, 255} before it will saturate.]
        # NOTE: we originally tried "finalCol = 255*((4 + log2Col) / 16)"
        # but the contrast was very low and lighting looked flat.
        # Shame, it had a 64k dynamic range.
        #
        # An alternate colour mapping is:
        # finalCol = log2Col / 16
        # [max log2Col is 16, log2Col = 8 maps to 0.5, log2Col = 0 maps to 0, dynamic range 65536]
        #
        # Another possible is mapping (quadratic in brightness) is:
        # finalCol = ((log2Col^2)/960) + (36*log2Col/960) + 128/960
        # [max log2Col is 14, log2Col = 8 maps to 0.5, log2Col = -4 maps to 0, dynamic range 262144]

        # First of all, do hue-constant clamping of the summed area-light contributions
        maxCol = newPrelit.red
        if newPrelit.green > maxCol:
            maxCol = newPrelit.green
        if newPrelit.blue > maxCol:
            maxCol = newPrelit.blue

        if maxCol <= rtLTMAPMINLIGHTSUM:
            # It's important to clamp at the lower range, because below
            # it the RwLog() below would tend to minus infinity!
            newPrelit.red = newPrelit.green = newPrelit.blue = 0
        else:
            # This logarithm converts from intensity to perceived brightness
            maxCol = (((RwLog(maxCol) * rtLTMAPRECIPLOG2)) / 10) / maxCol
            RwRGBARealScale(newPrelit, newPrelit, maxCol)
        # At this point, (non-super-saturated) colours are in
        # the range [0, 1], in order to match the RpLight range.

        # Now calculate RpLight contributions
        for j in range(0, numLights):
            LtMapLightCB(sp, lights[j])

        # Hue-constant clamping again
        maxCol = newPrelit.red
        if newPrelit.green > maxCol:
            maxCol = newPrelit.green
        if newPrelit.blue > maxCol:
            maxCol = newPrelit.blue
        if maxCol > 1:
            RwRGBARealScale(newPrelit, newPrelit, 1 / maxCol)

        # Dither (doesn't seem to make much difference).
        # Add a random number between 0 and 1 such that 0.1 has a
        # 1 in 10 chance of being rounded up to 1... kinda thing.
        newPrelit.red += (1 / 255.0) * (RpRandom() / RPRANDMAX)
        if newPrelit.red < 0:
            newPrelit.red = 0
        if newPrelit.red > 1:
            newPrelit.red = 1
        newPrelit.green += (1 / 255.0) * (RpRandom() / RPRANDMAX)
        if newPrelit.green < 0:
            newPrelit.green = 0
        if newPrelit.green > 1:
            newPrelit.green = 1
        newPrelit.blue += (1 / 255.0) * (RpRandom() / RPRANDMAX)
        if newPrelit.blue < 0:
            newPrelit.blue = 0
        if newPrelit.blue > 1:
            newPrelit.blue = 1

        # Huzzah!
        results[i].red = RwFastRealToUInt32(255 * newPrelit.red)
        results[i].green = RwFastRealToUInt32(255 * newPrelit.green)
        results[i].blue = RwFastRealToUInt32(255 * newPrelit.blue)

    RWRETURN(results)

#
# \ingroup rtltmap
# \ref RtLtMapIlluminate performs illumination of the lightmaps
# attached to objects within a specified \ref RtLtMapLightingSession.
#
# This function traverses the objects specified by the received
# \ref RtLtMapLightingSession structure. Only atomics flagged as rpATOMICRENDER
# will be used. Note that the camera member of this structure is used.
#
# Lightmaps must have been created, by \ref RtLtMapLightMapsCreate,
# for all of the sectors and atomics to be illuminated which have the
# \ref rtLTMAPOBJECTLIGHTMAP flag set. Vertex normals and prelight colors
# should be present for objects with the \ref rtLTMAPOBJECTVERTEXLIGHT flag
# set - lightmap and vertex 'sample' colors will both be calculated within
# this function. Lightmapped objects without vertex normals will be lit as
# if flat-shaded (i.e polygon normals will be used rather than interpolated
# vertex normals).
#
# The received \ref RtLtMapLightingSession can be used to cause this function to
# light only a subset, or 'slice', of the objects contained within the session.
# This may be useful to display realtime visual updates of the lighting
# calculations as they are in progress.
#
# For example, within an app displaying a lightmapped world, calling
# RtLtMapIlluminate, with the session's numObj member set to 1 and startObj
# member set to zero, will cause the first object, world sector or atomic, in
# the session to be lit and the lightmaps will appear updated onscreen. Setting
# numObj to 0 will cause all objects in the session to be processed.
#
# Note that this sort of incremental lighting updates lightmap rasters after each
# 'slice', such that the effect of moved lights will be visible in the regions
# where the light received from the light has noticeably increased or decreased.
# Internally, RwImages are used to keep track of state information such that this
# incremental lighting is possible. When lightmaps are loaded from disk, these
# images are not present, hence RtLtMapIlluminate will clear each lightmap before
# performing the first illumination 'slice' that affects it.
#
# Note also that it is important not to change the world, camera or object lists
# in the lighting session between slices, or RtLtMapIlluminate will not be able
# to correctly keep track of progress. \ref RwCameraClone may be used to create
# an unchanging clone camera for the session, such that the original camera (that
# which is actually used to render into the currently displayed framebuffer) may
# be moved around during lighting without causing problems.
#
# In addition to a set of objects to be illuminated, the \ref RtLtMapLightingSession
# structure contains three (optional) pointers to callbacks which may be used to
# overload the lighting process. The \ref RtLtMapIlluminateSampleCallBack may be
# used to completely change the calculation of lightmap or vertex prelight samples.
# The \ref RtLtMapIlluminateVisCallBack (which is called from within the default
# sample callback) may be used to alter visibility calculations (visibility being
# between lights and lightmap or vertex prelight sample points). The
# \ref RtLtMapIlluminateProgressCallBack may be used to track lighting progress.
# If any of these pointers in the lighting session are NULL, the default callback
# is used instead (note that there is no default progress callback).
#
# The default sample and vis callbacks (\ref RtLtMapDefaultSampleCallBack and
# \ref RtLtMapDefaultVisCallBack) implement lighting models for all RpLight
# types and additionally area light sources. Sets of area light source samples
# (created by \ref RtLtMapAreaLightGroupCreate) may be passed to this function,
# to be used during lighting calculations. Light gathered from area light sources
# is post-processed using a logarithmic scaling function which takes into account
# the relationship between light intensity and the eye's perception of brightness.
# This allows a high dynamic range of intensity, from 1 to 1024 (in units of the
# emitter intensity specified by \ref RtLtMapMaterialSetAreaLightColor), with 255
# mapping to 204. See \ref RtLtMapAreaLightGroupCreate for further details.
#
# Although lightmaps are illuminated for only a subset of the objects in a world,
# all of the objects in the world will be used during the lighting calculations.
# Hence a non-lightmapped atomic in the world will still cast shadows and shadows
# may be cast from out-of frustum lights, by out-of-frustum objects.
#
# The flags rpGEOMETRYLIGHT and rpWORLDLIGHT are respected during lighting. Only
# the lightmaps of atomics and sectors which are flagged as being lit will be
# affected by \ref RpLight's during the lighting calculations. Similarly, only
# \ref RpLight's flagged with rpLIGHTLIGHTATOMICS will affect the lightmaps of
# atomics and only those flagged with rpLIGHTLIGHTWORLD will affect the lightmaps
# of world sectors.
#
# RtLtMapIlluminate creates collision data for atomics and world sectors if it
# is not present already (see \ref RpCollisionGeometryBuildData). If this data
# cannot be built then lighting calculations will proceed much more slowly.
#
# The lightmaps can be sampled at a higher resolution and sampled down
# to a lower resolution for display for better results. The sampling
# resolution can be increased by setting the superSample parameter > 1. This
# sets the sampling resolution as a scale relative to the lightmap's
# size.
#
# The lightmap plugin must be attached before using this function.
#
# \param  session  A pointer to an \ref RtLtMapLightingSession structure specifying the
# set of objects to be lit
# \param  lights   An (optional) pointer to an \ref RtLtMapAreaLightGroup (potentially
# chained to other such structures), containing area lights to use in
# this illumination
# \param  superSample  A \ref RwUInt32 specifying the sampling resolution
# per lightmap texels
#
# \return  A RwInt32 value representing the number of objects processed
# on success, otherwise '-1'.
#
# \see RtLtMapLightingSessionInitialize
# \see RtLtMapLightMapsCreate
# \see RtLtMapLightMapsClear
# \see RtLtMapImagesPurge
# \see RtLtMapAreaLightGroupCreate
# \see RtLtMapMaterialSetAreaLightColor
# \see RtLtMapGetSliverAreaThreshold
# \see RtLtMapSetSliverAreaThreshold
RwInt32
def RtLtMapIlluminate(session, lights, superSample):
    lightingData: "LtMapLightingData" = None
    sessionInfo: "LtMapSessionInfo" = None
    objectData: "LtMapObjectData" = None
    touched: "RwTexture" = None
    touchedSampleMap: "rpLtMapSampleMap" = None
    RwUInt32 numTouched, iwidth
    err = False, result
    RwInt32 i, j, startObj, endObj, numObj, count

    RWAPIFUNCTION(RWSTRING("RtLtMapIlluminate"))

    RWASSERT(None != session)

    # This is required to do collisions during lighting
    RWASSERT(None != session.world)

    LtMapCollisionInitCache()

    # Make sure the camera (if given) corresponds to this world
    # (otherwise you'll end up with a list of sectors from the
    # wrong world, since it uses RwCameraForAllWorldSectorInFrustum)
    if None != session.camera:
        RWASSERT(session.world == RwCameraGetWorld(session.camera))

    RWASSERT(session.lightMapImg == None)
    RWASSERT(session.lightMap == None)
    RWASSERT(session.sampleMap == None)

    result = True

    session.superSample = superSample
    iwidth = 0

    # Check that the chain of lightgroups doesn't contain a loop
    LIGHTGROUPLOOPDETECT(lights, err)
    if False != err:
        RWRETURN(-1)

    # Okay, so we use RwImages all the way through lightmap illumination.
    # RtLtMapLightMapsClear() clears rasters and creates images
    # (critically clearing the images alpha channel to an 'unused' value).
    # This gets called from RtLtMapLightMapsCreate.
    # When each sector (or portion thereof) is illuminated, it's image is
    # modified and, at the end, its raster is set from this image.
    # The only time during illumination that images won't exist and/or
    # correspond to the rasters is if you've just loaded a world off disk
    # and have decided to do incremental lighting to modify the lightmaps
    # that you've loaded. In this case, lightmaps will be cleared per-sector,
    # so as long as you relight a whole sector you'll be ok.

    # Count up how many samples we'll be doing (-> % progress)
    RtLtMapLightingSessionGetNumSamples(session)

    # Do we actually have anything to light?
    if session.totalTriNVert == 0:
        RWRETURN(session.numObj)

    session.invTotalTriNVert = (100.0) / session.totalTriNVert
    session.numTriNVert = 0

    # Build up a struct holding data to be passed to the callbacks
    lightingData.camera = session.camera
    lightingData.sampleCB = session.sampleCallBack
    if None == lightingData.sampleCB:
        lightingData.sampleCB = RtLtMapDefaultSampleCallBack

    lightingData.progressCB = session.progressCallBack

    # We always start at the beginning and skip sectors/polys up
    # to startSample (we don't know, before rasterization, how many
    # samples each poly requires, unfortunately)
    # lightingData.currentSample = 0;

    # Set up some stuff for our default callbacks
    rtLtMapGlobals.visCallBack = session.visCallBack
    if None == rtLtMapGlobals.visCallBack:
        rtLtMapGlobals.visCallBack = RtLtMapDefaultVisCallBack
    rtLtMapGlobals.lightWorld = session.world
    rtLtMapGlobals.areaLights = lights

    # Get local lists of sectors/atomics from the session
    # (culled w.r.t the incoming camera and object lists, if present)
    _rtLtMapLightingSessionInfoCreate(sessionInfo, session, True)

    # We keep track of which lightmaps are touched during lighting
    # and so which need updating with 'dilate' below.
    numTouched = sessionInfo.numSectors + sessionInfo.numAtomics
    touched = RwMalloc(numTouched * 2 * len(RwTexture *), rwID_LTMAPPLUGIN | rwMEMHINTDUR_FUNCTION)
    RWASSERT(None != touched)

    memset(touched, None, numTouched * 2 * len(RwTexture *))
    touchedSampleMap = ((touched) + numTouched * len(RwTexture *))
    numTouched = 0

    if None != session.progressCallBack:
        session.progressCallBack(rtLTMAPPROGRESSSTART, 0.0)

        session.progressCallBack(rtLTMAPPROGRESSSTARTSLICE, 0.0)

    # Do it!

    # Number of objects processed. Can be different to the number objects
    # requested due to error or interrupt.
    count = 0

    startObj = session.startObj
    numObj = 0
    endObj = 0

    #
    # Work out how many world sectors to process.
    if startObj < sessionInfo.numSectors:
        if session.numObj == 0:
            endObj = sessionInfo.numSectors
        else:
            endObj = startObj + session.numObj

            if endObj > sessionInfo.numSectors:
                endObj = sessionInfo.numSectors

        numObj = endObj - startObj

        for i in range(startObj, endObj):
            sector: "RpWorldSector" = None

            sector = *rwSListGetEntry(sessionInfo.localSectors, i)

            # Skip space-filling sectors or those without a lightmap
            # (and without rtLTMAPOBJECTVERTEXLIGHT set)
            if RtLtMapWorldSectorGetNumSamples(sector) > 0:
                lightMap: "RwTexture" = None
                twidth: "RwUInt32" = None

                # Make sure collision data exists for the current sector
                if False == RpCollisionWorldSectorQueryData(sector):
                    RpCollisionWorldSectorBuildData(sector, None)

                objectData = RPLTMAPWORLDSECTORGETDATA(sector)
                lightMap = objectData.lightMap

                if None != lightMap:
                    twidth = RwRasterGetWidth(RwTextureGetRaster(lightMap))

                    # Create a new vismap for this texture and add it to the SList.
                    if None == objectData.sampleMap:
                        objectData.sampleMap = _rpLtMapSampleMapCreate(twidth, twidth)

                    # Check if we need to download the sample image. This is due to
                    # the texture changed between sectors.
                    if lightMap != session.lightMap:
                        #
                        # Download the image into the texture.
                        if session.lightMapImg != None:
                            _rtLtMapTextureSetFromLightMapImage(session.lightMap, session.lightMapImg, session.sampleMap)

                        # Check if we need to change the size of the sample image. Only
                        # need to check one dimension since the lightmap is square.
                        if (twidth * superSample) > iwidth:
                            # Destroy the old image.
                            if session.lightMapImg != None:
                                RwImageDestroy(session.lightMapImg)

                            # Create the new image.
                            iwidth = twidth * superSample
                            session.lightMapImg = RwImageCreate(iwidth, iwidth, 32)
                            RwImageAllocatePixels(session.lightMapImg)

                            # Should really exit and report error rather than
                            # assert.
                            RWASSERT(session.lightMapImg)

                        # Upload the texture to the sample image.
                        _rtLtMapLightMapImageSetFromTexture(lightMap, session.lightMapImg, objectData.sampleMap)

                        # Record the current active lightmap.
                        session.lightMap = lightMap
                        session.sampleMap = objectData.sampleMap

                result = LtMapWorldSectorForAllSamples(session, session.world, sector, lightingData)

                if False == result:
                    # Recieved a termination signal so stop further processing.
                    # Could be an error or an interrrupt. So we do not count
                    # this obj towards the objects processed.

                    i = endObj + 1
                else:
                    # Some samples were lit, so we'll need to update
                    # the lightmap image/raster for this sector
                    for j in range(0, numTouched):
                        if lightMap == touched[j]:
                            lightMap = None
                            break
                    if None != lightMap:
                        touched[numTouched] = lightMap
                        touchedSampleMap[numTouched] = objectData.sampleMap
                        numTouched += 1

                    count += 1
            else:
                # Still count this even if there were no samples.
                count += 1

    # Do all the atomics second (no reason)
    if (True == result) and ((session.numObj == 0) or (numObj < session.numObj)):
        startObj = session.startObj - sessionInfo.numSectors
        if startObj < 0:
            startObj = 0

        if session.numObj == 0:
            endObj = sessionInfo.numAtomics
        else:
            endObj = startObj + (session.numObj - numObj)

            if endObj > sessionInfo.numAtomics:
                endObj = sessionInfo.numAtomics

        numObj = endObj - startObj

        for i in range(startObj, endObj):
            geom: "RpGeometry" = None
            atomic: "RpAtomic" = None
            lightMap: "RwTexture" = None
            twidth: "RwUInt32" = None

            atomic = *rwSListGetEntry(sessionInfo.localAtomics, i)

            # Skip atomics without a lightmap (and without rtLTMAPOBJECTVERTEXLIGHT set)
            if (RpAtomicGetFlags(atomic) & rpATOMICRENDER) == 0 or (RtLtMapAtomicGetNumSamples(atomic) == 0):
                # Still count this even if there were no samples.
                count += 1
                continue

            # Make sure collision data exists for the current atomic
            geom = RpAtomicGetGeometry(atomic)
            if False == RpCollisionGeometryQueryData(geom):
                RpCollisionGeometryBuildData(geom, None)

            objectData = RPLTMAPATOMICGETDATA(atomic)
            lightMap = objectData.lightMap

            # Check if we need to download the sample image. This is due to
            # the texture changed between sectors.
            if lightMap != None:
                twidth = RwRasterGetWidth(RwTextureGetRaster(lightMap))

                # Create a new vismap for this texture and add it to the SList.
                if None == objectData.sampleMap:
                    objectData.sampleMap = _rpLtMapSampleMapCreate(twidth, twidth)

                if lightMap != session.lightMap:

                    #
                    # Download the image into the texture.
                    if session.lightMapImg != None:
                        _rtLtMapTextureSetFromLightMapImage(session.lightMap, session.lightMapImg, session.sampleMap)

                    # Check if we need to change the size of the sample image. Only
                    # need to check one dimension since the lightmap is square.
                    if (twidth * superSample) > iwidth:
                        # Destroy the old image.
                        if session.lightMapImg != None:
                            RwImageDestroy(session.lightMapImg)

                        # Create the new image.
                        iwidth = twidth * superSample
                        session.lightMapImg = RwImageCreate(iwidth, iwidth, 32)
                        RwImageAllocatePixels(session.lightMapImg)

                        # Should really exit and report error rather than
                        # assert.
                        RWASSERT(session.lightMapImg)

                    # Upload the texture to the sample image.
                    _rtLtMapLightMapImageSetFromTexture(lightMap, session.lightMapImg, objectData.sampleMap)

                    # Record the current active lightmap.
                    session.lightMap = lightMap
                    session.sampleMap = objectData.sampleMap

            result = LtMapAtomicForAllSamples(session, session.world, atomic, lightingData)

            if False == result:
                # Recieved a termination signal so stop further processing.
                # Could be an error or an interrrupt. So we do not count
                # this obj towards the objects processed.

                i = endObj + 1
            else:
                objectData = RPLTMAPATOMICGETDATA(atomic)
                lightMap = objectData.lightMap

                # Some samples were lit, so we need to update
                # the lightmap image/raster for this atomic
                for j in range(0, numTouched):
                    if lightMap == touched[j]:
                        lightMap = None
                        break
                if None != lightMap:
                    touched [numTouched] = lightMap
                    touchedSampleMap[numTouched] = objectData.sampleMap
                    numTouched += 1

                count += 1

    # Download the last sample image.
    if session.lightMapImg != None:
        _rtLtMapTextureSetFromLightMapImage(session.lightMap, session.lightMapImg, session.sampleMap)

    if None != session.progressCallBack:
        session.progressCallBack(rtLTMAPPROGRESSENDSLICE, 100.0)

        session.progressCallBack(rtLTMAPPROGRESSEND, 100.0)

    # Dilate texels in order to fill the texels of sliver polygons,
    # which cannot be trusted during lighting since they likely have
    # dodgy surface normals. For each uninitialised texel, we merely
    # copy the average colour of its initialised neighbours.
    for i in range(0, numTouched):
        _rtLtMapDilate(touched[i], touchedSampleMap[i])

    RwFree(touched)

    # Destroy the super sample image.
    if session.lightMapImg:
        RwImageDestroy(session.lightMapImg)
    session.lightMap = None
    session.lightMapImg = None
    session.sampleMap = None

    _rtLtMapLightingSessionInfoDestroy(sessionInfo)

    # Return the number of object done
    RWRETURN(count)
