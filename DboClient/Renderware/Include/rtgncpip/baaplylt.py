# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/baaplylt.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/baaplylt.c` (798 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# If this file is used outside of the core RW SDK,
# the following things need to be defined
# #if (!defined(RWASSERT))  (preprocessor? i barely know her)
RWASSERT = lambda _assertval: /* No op */
# #endif
# #if (!defined(RWFUNCTION))
RWFUNCTION = lambda _rwfunctionstring: /* No op */
# #endif
# #if (!defined(RWRETURN))
RWRETURN = lambda _rwreturnval: return(_rwreturnval)
# #endif
# #if (!defined(RWRETURNVOID))
RWRETURNVOID = lambda : return
# #endif

# These are used by specular lighting,
# sorry I have to leave them in here... IDBS
# I'll make it neater when I have time.
# #if (!defined(FALLOFFAMBIENT))
FALLOFFAMBIENT = lambda : /* No op */
# #endif
# #if (!defined(FALLOFFDIRECTIONAL))
FALLOFFDIRECTIONAL = lambda : /* No op */
# #endif
# #if (!defined(FALLOFFPOINT))
FALLOFFPOINT = lambda : /* No op */
# #endif
# #if (!defined(FALLOFFSPOT))
FALLOFFSPOT = lambda : /* No op */
# #endif
# #if (!defined(FALLOFFSOFTSPOT))
FALLOFFSOFTSPOT = lambda : /* No op */
# #endif

#
# _rwApplyAmbientLight
#
# On entry   : Instanced data
# : Light
# : Optional inverse object matrix
# : (to transform light to object space)
# : Inverse scale of object
# : Surface properties of the light
# On exit    :

void: "static" = None
_rwApplyAmbientLight(VERTSARG, const void *voidLight, const RwMatrix * inverseMat __RWUNUSED__, RwReal invScale __RWUNUSED__, const RwSurfaceProperties * surfaceProps)
    CAMVERTDECL
    NUMVERTDECL
    light = voidLight
    scale: "RwReal" = None
    vertToLight: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rwApplyAmbientLight"))
    RWASSERT(light)
    RWASSERT(surfaceProps)

    CAMVERTINIT()
    NUMVERTINIT()

    # No directional component:
    # (this is used in CAMVERTADDRGBA in a specular lighting node)
    vertToLight.x = 0
    vertToLight.y = 0
    vertToLight.z = 0

    # rpLIGHTAMBIENT - Constant illumination on all vertices
    if rwObjectTestPrivateFlags(light, rpLIGHTPRIVATENOCHROMA):
        scale = 255.0 * light.color.red * surfaceProps.ambient

        # Ambient light affects all vertices the same
        while numVert -= 1:
            lum = scale

            # #undef  FALLOFFCALC
            FALLOFFCALC = FALLOFFAMBIENT
            CAMVERTADDRGBA(1, 1, 1, 0)
            CAMVERTINC()
    else:
        pass  # TODO(snake): port the rest of this
        # perform for coloured lights
    if True:  # scoped block (python does not have those, so here is an if)
        scale = 255.0 * surfaceProps.ambient

        # Ambient light affects all vertices the same
        while numVert -= 1:
            lum = scale

            # #undef  FALLOFFCALC
            FALLOFFCALC = FALLOFFAMBIENT
            CAMVERTADDRGBA(light.color.red, light.color.green, light.color.blue, 0)
            CAMVERTINC()
    RWRETURNVOID()

#
# _rwApplyDirectionalLight
#
# On entry   : Instanced data
# : Light
# : Optional inverse object matrix
# : (to transform light to object space)
# : Inverse scale of object
# : Surface properties of the light
# On exit    :

void: "static" = None
_rwApplyDirectionalLight(VERTSARG, const void *voidLight, const RwMatrix * inverseMat, RwReal invScale __RWUNUSED__, const RwSurfaceProperties * surfaceProps)
    OBJCAMVERTDECL
    NUMVERTDECL
    light = voidLight
    vertToLight: "RwV3d" = None
    scale: "RwReal" = None
    dot: "RwReal" = None
    lightFrame: "RwFrame" = None

    RWFUNCTION(RWSTRING("_rwApplyDirectionalLight"))
    RWASSERT(light)
    RWASSERT(surfaceProps)

    OBJCAMVERTINIT()
    NUMVERTINIT()

    # rpLIGHTDIRECTIONAL - Lighting scaled by dot product
    # of vertex normal and light lookAt vector.
    # This may not have a frame - we need to check
    lightFrame = RpLightGetFrame(light)
    if lightFrame:
        vertToLight = RwFrameGetLTM(lightFrame).at

        # Transform the light into object space if necessary
        if inverseMat:
            RwV3dTransformVector(vertToLight, vertToLight, inverseMat)
            _rwV3dNormalize(vertToLight, vertToLight)

        # Vert TO light
        RwV3dScale(vertToLight, vertToLight, -1)

        # Optimise for grey lights?
        if rwObjectTestPrivateFlags(light, rpLIGHTPRIVATENOCHROMA):
            # Use one of the light colour intensities as general intensity
            # light vector tests are to be identical to others
            scale = 255.0 * light.color.red * surfaceProps.diffuse

            # Loop through each of the vertices
            while numVert -= 1:
                objNormal: "RwV3d" = None

                OBJVERTGETNORMAL(objNormal)
                # Calculate angle between vertex normal and light vector
                dot = RwV3dDotProduct(vertToLight, objNormal)

                # Ensure vector is facing light,
                # don't light areas not facing

                if dot > 0.0:
                    lum = dot * scale

                    # #undef  FALLOFFCALC
                    FALLOFFCALC = FALLOFFDIRECTIONAL
                    CAMVERTADDRGBA(1, 1, 1, 0)

                # Next vertex
                OBJCAMVERTINC()
        else:
            pass  # TODO(snake): port the rest of this
            # perform for coloured lights
        if True:  # scoped block (python does not have those, so here is an if)
            scale = 255.0 * surfaceProps.diffuse

            # Loop through each of the vertices
            while numVert -= 1:
                objNormal: "RwV3d" = None

                OBJVERTGETNORMAL(objNormal)
                # Calculate angle between vertex normal and light vector
                dot = RwV3dDotProduct(vertToLight, objNormal)

                # Ensure vector is facing light,
                # don't light areas not facing

                if dot > 0.0:
                    lum = dot * scale

                    FALLOFFCALC = FALLOFFDIRECTIONAL
                    CAMVERTADDRGBA(light.color.red, light.color.green, light.color.blue, 0)

                # Next vertex
                OBJCAMVERTINC()

    RWRETURNVOID()

#
# _rwApplyPointLight
#
# On entry   : Instanced data
# : Light
# : Optional inverse object matrix
# : (to transform light to object space)
# : Inverse scale of object
# : Surface properties of the light
# On exit    :

void: "static" = None
_rwApplyPointLight(VERTSARG, const void *voidLight, const RwMatrix * inverseMat, RwReal invScale, const RwSurfaceProperties * surfaceProps)
    OBJCAMVERTDECL
    NUMVERTDECL
    light = voidLight
    RwReal scale, recipRad
    RwV3d lightPos, vertToLight
    radSquared: "RwReal" = None

    RWFUNCTION(RWSTRING("_rwApplyPointLight"))
    RWASSERT(light)
    RWASSERT(surfaceProps)

    OBJCAMVERTINIT()
    NUMVERTINIT()

    # rpLIGHTPOINT - Linear falloff with distance, scaled by
    # dot product of vertex normal and light to vertex vector.
    lightPos = RwFrameGetLTM(RpLightGetFrame(light)).pos

    if inverseMat:
        scaledRad: "RwReal" = None

        scaledRad = ((light.radius) * (invScale))
        radSquared = ((scaledRad) * (scaledRad))
        recipRad = (((1)) / (scaledRad))

        # Transform light into object space
        RwV3dTransformPoint(lightPos, lightPos, inverseMat)
    else:
        radSquared = ((light.radius) * (light.radius))
        recipRad = (((1)) / (light.radius))

    if rwObjectTestPrivateFlags(light, rpLIGHTPRIVATENOCHROMA):
        # The scale encapsulates the common elements to do
        # with light intensity and surface lighting properties
        scale =
        ((((255)) * (light.color.red))) *
        (surfaceProps.diffuse)

        while numVert -= 1:
            RwV3d objVertex, objNormal
            RwReal dot, dist2

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Discover the vector between vertex and light and it's length
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                # Ensure vertex lies within the light's radius
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)
                if dist2 < radSquared:
                    lum: "RwReal" = None
                    recipDist: "RwReal" = None
                    dist: "RwReal" = None

                    rwSqrt(dist, dist2)
                    recipDist =
                    (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                    #
                    # The following simplifies down to:
                    #
                    # -scale *
                    # (dot/dist) *
                    # (1 - dist/lightRadius)
                    #
                    # Where
                    # scale
                    # takes care of the light intensity and
                    # diffuse lighting coefficient
                    # (dot/dist)
                    # is a normalised dot product of
                    # light->vertex vector and vertex normal
                    # (1 - dist/lightRadius)
                    # is a linear falloff factor
                    lum = scale * dot * (recipDist - recipRad)

                    # Calculate the luminance at vertex
                    # #undef  FALLOFFCALC
                    FALLOFFCALC = FALLOFFPOINT
                    CAMVERTADDRGBA(1, 1, 1, 0)

            OBJCAMVERTINC()
    else:
        scale = (((255)) * (surfaceProps.diffuse))

        while numVert -= 1:
            RwV3d objVertex, objNormal
            RwReal dot, dist2

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Discover the vector between vertex and light and it's length
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)

                # Ensure vertex lies within the light's radius
                if dist2 < radSquared:
                    lum: "RwReal" = None
                    recipDist: "RwReal" = None
                    dist: "RwReal" = None

                    # Only now calculate the actual length of vector
                    rwSqrt(dist, dist2)
                    recipDist =
                    (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                    lum = scale * dot * (recipDist - recipRad)
                    # Alter the luminance according to light colour
                    FALLOFFCALC = FALLOFFPOINT
                    CAMVERTADDRGBA(light.color.red, light.color.green, light.color.blue, 0)

            # Next point
            OBJCAMVERTINC()
    RWRETURNVOID()

#
# _rwApplySpotLight
#
# On entry   : Instanced data
# : Light
# : Optional inverse object matrix
# : (to transform light to object space)
# : Inverse scale of object
# : Surface properties of the light
# On exit    :

void: "static" = None
_rwApplySpotLight(VERTSARG, const void *voidLight, const RwMatrix * inverseMat, RwReal invScale, const RwSurfaceProperties * surfaceProps)
    OBJCAMVERTDECL
    NUMVERTDECL
    light = voidLight
    recipRad: "RwReal" = None
    radSquared: "RwReal" = None
    RwV3d lightPos, at

    RWFUNCTION(RWSTRING("_rwApplySpotLight"))
    RWASSERT(light)
    RWASSERT(surfaceProps)

    OBJCAMVERTINIT()
    NUMVERTINIT()

    # rpLIGHTSPOT - Linear falloff with distance, cone to restrict
    # angle that light has effect, constant intensity across cone,
    # scaled by dot product of vertex normal and light to vertex vector.

    lightPos = RwFrameGetLTM(RpLightGetFrame(light)).pos
    at = RwFrameGetLTM(RpLightGetFrame(light)).at

    if inverseMat:
        scaledRad: "RwReal" = None

        scaledRad = ((light.radius) * (invScale))
        recipRad = (((1)) / (scaledRad))
        radSquared = ((scaledRad) * (scaledRad))

        # Transform light into object space
        # The at is required to ensure within cone
        RwV3dTransformPoint(lightPos, lightPos, inverseMat)
        RwV3dTransformVector(at, at, inverseMat)
        _rwV3dNormalize(at, at)
    else:
        recipRad = (((1)) / (light.radius))
        radSquared = ((light.radius) * (light.radius))

    if rwObjectTestPrivateFlags(light, rpLIGHTPRIVATENOCHROMA):
        RwReal scale =

        ((RwReal) 255) * (light.color.red) * (surfaceProps.diffuse)

        while numVert -= 1:
            RwV3d vertToLight, objVertex, objNormal
            dot: "RwReal" = None

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Find the squared distance from light point to vertex
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                dist2: "RwReal" = None

                # Ensure vertex lies within the light's radius
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)
                if dist2 < radSquared:
                    dist: "RwReal" = None
                    compare: "RwReal" = None
                    proj: "RwReal" = None

                    rwSqrt(dist, dist2)
                    compare = dist * light.minusCosAngle
                    proj = RwV3dDotProduct(vertToLight, at)

                    if proj < compare:
                        lum: "RwReal" = None
                        recipDist: "RwReal" = None

                        # Get the real distance from the light
                        # to the vertex (not squared)
                        recipDist =
                        (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                        # This model is the same as the point source
                        # inside the cone, zero outside the cone
                        lum = scale * dot * (recipDist - recipRad)
                        # #undef  FALLOFFCALC
                        FALLOFFCALC = FALLOFFSPOT
                        CAMVERTADDRGBA(1, 1, 1, 0)

            # Next vertex
            OBJCAMVERTINC()
    else:
        RwReal scale =

        (((255)) * (surfaceProps.diffuse))

        while numVert -= 1:
            RwV3d vertToLight, objVertex, objNormal
            dot: "RwReal" = None

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Find the squared distance from light point to vertex
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                dist2: "RwReal" = None

                # Ensure vertex lies within the light's radius
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)
                if dist2 < radSquared:
                    dist: "RwReal" = None
                    compare: "RwReal" = None
                    proj: "RwReal" = None

                    rwSqrt(dist, dist2)
                    compare = dist * light.minusCosAngle
                    proj = RwV3dDotProduct(vertToLight, at)

                    if proj < compare:
                        lum: "RwReal" = None
                        recipDist: "RwReal" = None

                        recipDist =
                        (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                        # This model is the same as the point source
                        # inside the cone, zero outside the cone
                        lum = scale * dot * (recipDist - recipRad)

                        # Introduce the light colours as a
                        # scaling factor for luminance
                        FALLOFFCALC = FALLOFFSPOT
                        CAMVERTADDRGBA(light.color.red, light.color.green, light.color.blue, 0)

            # Next
            OBJCAMVERTINC()

    RWRETURNVOID()

#
# _rwApplySpotSoftLight
#
# On entry   : Instanced data
# : Light
# : Optional inverse object matrix
# : (to transform light to object space)
# : Inverse scale of object
# : Surface properties of the light
# On exit    :

void: "static" = None
_rwApplySpotSoftLight(VERTSARG, const void *voidLight, const RwMatrix * inverseMat, RwReal invScale, const RwSurfaceProperties * surfaceProps)
    OBJCAMVERTDECL
    NUMVERTDECL
    light = voidLight
    recipRad: "RwReal" = None
    radSquared: "RwReal" = None
    RwV3d lightPos, at

    RWFUNCTION(RWSTRING("_rwApplySpotSoftLight"))
    RWASSERT(light)
    RWASSERT(surfaceProps)

    OBJCAMVERTINIT()
    NUMVERTINIT()

    # rpLIGHTSPOTSOFT - Linear falloff with distance, cone to restrict
    # angle that light has effect, falloff to edge of cone, scaled by
    # dot product of vertex normal and light to vertex vector.

    lightPos = RwFrameGetLTM(RpLightGetFrame(light)).pos
    at = RwFrameGetLTM(RpLightGetFrame(light)).at

    if inverseMat:
        scaledRad: "RwReal" = None

        scaledRad = ((light.radius) * (invScale))
        recipRad = (((1)) / (scaledRad))
        radSquared = ((scaledRad) * (scaledRad))

        # Transform light into object space
        # The at is required to ensure within cone
        RwV3dTransformPoint(lightPos, lightPos, inverseMat)
        RwV3dTransformVector(at, at, inverseMat)
        _rwV3dNormalize(at, at)
    else:
        recipRad = 1.0 / light.radius
        radSquared = light.radius * light.radius

    if rwObjectTestPrivateFlags(light, rpLIGHTPRIVATENOCHROMA):
        RwReal scale =

        ((RwReal) 255) * (light.color.red) * (surfaceProps.diffuse)

        while numVert -= 1:
            RwV3d vertToLight, objVertex, objNormal
            dot: "RwReal" = None

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Find the squared distance from light point to vertex
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                dist2: "RwReal" = None

                # Ensure vertex lies within the light's radius
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)
                if dist2 < radSquared:
                    dist: "RwReal" = None
                    compare: "RwReal" = None
                    proj: "RwReal" = None

                    rwSqrt(dist, dist2)
                    compare = dist * light.minusCosAngle
                    proj = RwV3dDotProduct(vertToLight, at)

                    if proj < compare:
                        lum: "RwReal" = None
                        recipDist: "RwReal" = None
                        normalise: "RwReal" = None

                        recipDist =
                        (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                        # This model is the same as the point source
                        # inside the cone, zero outside the cone
                        lum = scale * dot * (recipDist - recipRad)

                        # It has an extra term for quadratic falloff
                        # across the cone though
                        normalise = (dist + compare)
                        RWASSERT(normalise >= 0.0)
                        if normalise > 0.0:
                            normalise = (dist + proj) / normalise

                            normalise *= normalise
                            lum *= (((RwReal) 1) - normalise)

                        # #undef  FALLOFFCALC
                        FALLOFFCALC = FALLOFFSOFTSPOT
                        CAMVERTADDRGBA(1, 1, 1, 0)

            # Next
            OBJCAMVERTINC()

    else:
        scale = 255.0 * surfaceProps.diffuse

        while numVert -= 1:
            RwV3d vertToLight, objVertex, objNormal
            dot: "RwReal" = None

            OBJVERTGETPOS(objVertex)
            OBJVERTGETNORMAL(objNormal)

            # Find the squared distance from light point to vertex
            RwV3dSub(vertToLight, lightPos, objVertex)

            # Ensure that this vertex is facing the light source
            dot = RwV3dDotProduct(vertToLight, objNormal)
            if dot > 0.0:
                dist2: "RwReal" = None

                # Ensure vertex lies within the light's radius
                dist2 = RwV3dDotProduct(vertToLight, vertToLight)
                if dist2 < radSquared:
                    dist: "RwReal" = None
                    compare: "RwReal" = None
                    proj: "RwReal" = None

                    rwSqrt(dist, dist2)
                    compare = dist * light.minusCosAngle
                    proj = RwV3dDotProduct(vertToLight, at)

                    if proj < compare:

                        lum: "RwReal" = None
                        normalise: "RwReal" = None
                        recipDist: "RwReal" = None

                        # Get the real distance from the light
                        # to the vertex (not squared)
                        recipDist =
                        (dist > 0.0) ? (((RwReal) 1) / dist) : 0.0

                        # This model is the same as the point source
                        # inside the cone, zero outside the cone
                        lum = scale * dot * (recipDist - recipRad)

                        # It has an extra term for quadratic falloff
                        # across the cone though
                        # It has an extra term for quadratic falloff
                        # across the cone though
                        normalise = (dist + compare)
                        RWASSERT(normalise >= 0.0)
                        if normalise > 0.0:
                            normalise = (dist + proj) / normalise

                            normalise *= normalise
                            lum *= (((RwReal) 1) - normalise)

                        # Introduce the light colours as a
                        # scaling factor for luminance
                        # #undef  FALLOFFCALC
                        FALLOFFCALC = FALLOFFSOFTSPOT
                        CAMVERTADDRGBA(light.color.red, light.color.green, light.color.blue, 0)

            # Next
            OBJCAMVERTINC()

    RWRETURNVOID()
