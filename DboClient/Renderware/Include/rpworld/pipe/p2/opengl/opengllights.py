# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/opengl/opengllights.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/opengl/opengllights.c` (1061 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  opengllights.c
#
# Purpose: OpenGL Lighting
#

# =====================================================================
# Includes
# =====================================================================
from baworld import *  # noqa: F403 (it is fine)
from opengllights import *  # noqa: F403 (it is fine)
from openglpipe import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================
COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0 / 255.0 */

RAD_2_DEG = 57.295779513082320876798154814105

OPENGLLIGHTDATAFROMLIGHT = lambda _light: None
( (_light) + rpOpenGLLightOffset )

OPENGLLIGHTDATAFROMCONSTLIGHT = lambda _light: None
( (_light) + rpOpenGLLightOffset )

openglEnableLightMacro = lambda _idx: None
def RwOpenGLEnable(_idx):

    openglDisableLightMacro = lambda _idx: None
    def RwOpenGLDisable(_idx):

        # #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))  (preprocessor? i barely know her)
        openglEnableLight = openglEnableLightMacro
        openglDisableLight = openglDisableLightMacro
        # #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


        # =====================================================================
        # Module specific type definitions
        # =====================================================================
        _rpOpenGLLightData = struct _rpOpenGLLightData
@dataclass  # was a struct
class _rpOpenGLLightData:
    self.softSpotExponent: "RwReal" = None

    self.attenuationParams: "RpOpenGLLightAttentuation" = None


# =====================================================================
# Static variables
# =====================================================================
#
# \ingroup worldextensionsenhancementsopengl
# \page worldextenhancementsopengloverview Overview
#
# The functions in this section allow you to enhance the
# performance of render pipelines by making use of
# a cache, which is managed by RenderWare Graphics for OpenGL.
#
# These functions manage lighting aspects of rendering, such as material
# properties, and normal normalization.
#

rpOpenGLLightOffset: "RwInt32" = None

openglLightsMaxLights: "RwUInt32" = None

openglUseAmbientLight: "RwBool" = None

openglPrevNumLightsApplied: "RwUInt32" = None

openglNumLightsApplied: "RwUInt32" = None

openglOpaqueBlack = [ 0.0, 0.0, 0.0, 1.0 ]

openglOpaqueWhite = [ 1.0, 1.0, 1.0, 1.0 ]

openglAmbientLight: "RwRGBAReal" = None


# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================
static void *
openglLightConstructor( void *object, RwInt32 offsetInObject, RwInt32 sizeInObject )

static void *
openglLightCopy( void *dstObject, const void *srcObject, RwInt32 offsetInObject, RwInt32 sizeInObject )

static void *
openglLightDestructor( void *object, RwInt32 offsetInObject, RwInt32 sizeInObject )

void: "static" = None
openglApplyDirectionalLight( const RpLight *light, const RwUInt32 lightIdx )

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
void: "static" = None
openglEnableLight( const RwInt32 lightIdx )

void: "static" = None
openglDisableLight( const RwInt32 lightIdx )
# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */



# =====================================================================
# Global function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: _rpOpenGLLightPluginAttach
#
# Purpose : Attach the OpenGL lighting plugin.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successfully attached the plugin, FALSE if not.
# ---------------------------------------------------------------------
RwBool
_rpOpenGLLightPluginAttach( void )
    RWFUNCTION( RWSTRING( "_rpOpenGLLightPluginAttach" ) )

    rpOpenGLLightOffset = RpLightRegisterPlugin( len(_rpOpenGLLightData), rwID_LIGHTMODULE, openglLightConstructor, openglLightDestructor, openglLightCopy )

    if rpOpenGLLightOffset < 0:
        RWRETURN( False )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsOpen
#
# Purpose : Open the OpenGL lights module.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successfully opened the module, FALSE if not.
# ---------------------------------------------------------------------
RwBool
_rwOpenGLLightsOpen( void )
    RWFUNCTION( RWSTRING( "_rwOpenGLLightsOpen" ) )

    glGetIntegerv( GL_MAX_LIGHTS, (GLint *)&openglLightsMaxLights )

    openglPrevNumLightsApplied = 0

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsClose
#
# Purpose : Close the OpenGL lights module.
#
# On entry: Nothing.
#
# On exit : RwBool, TRUE if successfully opened the module, FALSE if not.
# ---------------------------------------------------------------------
RwBool
_rwOpenGLLightsClose( void )
    RWFUNCTION( RWSTRING( "_rwOpenGLLightsClose" ) )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsEnable
#
# Purpose :
#
# On entry: enableLighting - Constant RwBool, containing TRUE to enable
# lighting, FALSE to disable.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void
_rwOpenGLLightsEnable( const RwBool enableLighting )
    idx: "RwUInt32" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLLightsEnable" ) )

    if False != enableLighting:
        if False != openglUseAmbientLight:
            # material ambient modulates with this
            glLightModelfv( GL_LIGHT_MODEL_AMBIENT, (GLfloat *)&openglOpaqueWhite )
        else:
            glLightModelfv( GL_LIGHT_MODEL_AMBIENT, (GLfloat *)&openglOpaqueBlack )

        RwOpenGLEnable( rwGL_LIGHTING )
    else:
        RwOpenGLDisable( rwGL_LIGHTING )

    # disable all unapplied lights that were enabled last time
    for idx in range(openglNumLightsApplied, openglPrevNumLightsApplied):
        openglDisableLight( idx )

    openglPrevNumLightsApplied = openglNumLightsApplied

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsGlobalLightsEnable
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rwOpenGLLightsGlobalLightsEnable(const RpLightFlag lightFlags, const RwBool initDirectionalLights)
    lightingEnabled: "RwBool" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLLightsGlobalLightsEnable" ) )

    # assume lighting isn't enabled
    lightingEnabled = False

    # initialize the ambient light
    openglUseAmbientLight = False
    openglAmbientLight.red = 0.0
    openglAmbientLight.green = 0.0
    openglAmbientLight.blue = 0.0
    openglAmbientLight.alpha = 1.0

    openglNumLightsApplied = 0

    if initDirectionalLights:
        world: "RpWorld" = None

        curDirLight: "RwLLLink" = None

        endDirLight: "RwLLLink" = None


        world = RWSRCGLOBAL(curWorld)
        RWASSERT( None != world )

        curDirLight = rwLinkListGetFirstLLLink( &(world.directionalLightList) )
        endDirLight = rwLinkListGetTerminator( &(world.directionalLightList) )

        while curDirLight != endDirLight:
            light: "RpLight" = None


            light = rwLLLinkGetData( curDirLight, RpLight, inWorld )

            # light may actually be a dummyTie from an enclosing ForAll
            if (None != light) and (0 != rwObjectTestFlags(light, lightFlags)):
                if rpLIGHTDIRECTIONAL == RpLightGetType(light):
                    # directional light
                    if openglNumLightsApplied < openglLightsMaxLights:
                        openglApplyDirectionalLight( light, openglNumLightsApplied )

                        openglNumLightsApplied += 1
                    # #if defined(RWDEBUG)
                    else:
                        RWMESSAGE( (RWSTRING( "Requests for more lights than the maximum allowed (%d) causes the extra lights to be ignored. "), openglLightsMaxLights ) )
                    # #endif /* defined(RWDEBUG) */
                else:
                    ambLightColor: "RwRGBAReal" = None


                    # ambient light
                    ambLightColor = RpLightGetColor( light )

                    # accumulate ambient light color - not alpha
                    openglAmbientLight.red += ambLightColor.red
                    openglAmbientLight.green += ambLightColor.green
                    openglAmbientLight.blue += ambLightColor.blue

                    openglUseAmbientLight = True

                lightingEnabled = True

            # next RpLight
            curDirLight = rwLLLinkGetNext( curDirLight )

    RWRETURN( lightingEnabled )


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsLocalLightEnable
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rwOpenGLLightsLocalLightEnable( const RpLight * const localLight )
    lightRadius: "RwReal" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLLightsLocalLightEnable" ) )

    RWASSERT( None != localLight )

    if openglNumLightsApplied >= openglLightsMaxLights:
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING( "Requests for more lights than the maximum allowed (%d) causes the extra lights to be ignored. "), openglLightsMaxLights ) )
        # #endif /* defined(RWDEBUG) */

        RWRETURN( True )

    lightRadius = RpLightGetRadius( localLight )

    # no sense in using a light with zero radius
    if 0.0 != lightRadius:
        glLightIdx = GL_LIGHT0 + openglNumLightsApplied

        invLightRadius = 1.0 / lightRadius

        lightColor: "RwRGBAReal" = None

        lightFrame: "RwFrame" = None

        lightLTM: "RwMatrix" = None

        lightLTMPos: "RwV3d" = None

        lightPos = [None] * 4  # was GLfloat[4]

        lightData: "_rpOpenGLLightData" = None

        attenuationParams: "RpOpenGLLightAttentuation" = None


        # set the light's color
        lightColor = RpLightGetColor( localLight )
        RWASSERT( None != lightColor )
        glLightfv( glLightIdx, GL_DIFFUSE, lightColor )

        # light's position
        lightFrame = RpLightGetFrame( localLight )
        RWASSERT( None != lightFrame )

        lightLTM = RwFrameGetLTM( lightFrame )
        RWASSERT( None != lightLTM )

        lightLTMPos = RwMatrixGetPos( lightLTM )
        RWASSERT( None != lightLTMPos )

        lightPos[0] = lightLTMPos.x
        lightPos[1] = lightLTMPos.y
        lightPos[2] = lightLTMPos.z
        lightPos[3] = 1.0
        glLightfv( glLightIdx, GL_POSITION, lightPos )

        # attenuation parameters
        lightData = OPENGLLIGHTDATAFROMCONSTLIGHT( localLight )
        RWASSERT( None != lightData )

        attenuationParams.constant = lightData.attenuationParams.constant
        attenuationParams.linear = lightData.attenuationParams.linear * invLightRadius
        attenuationParams.quadratic = lightData.attenuationParams.quadratic * invLightRadius * invLightRadius

        glLightf( glLightIdx, GL_CONSTANT_ATTENUATION, attenuationParams.constant )
        glLightf( glLightIdx, GL_LINEAR_ATTENUATION, attenuationParams.linear )
        glLightf( glLightIdx, GL_QUADRATIC_ATTENUATION, attenuationParams.quadratic )

        match RpLightGetType(localLight):
            case rpLIGHTPOINT:
                # reset the cutoff
                glLightf( glLightIdx, GL_SPOT_CUTOFF, 180.0 )
            break

            case rpLIGHTSPOT:
                lightLTMAt: "RwV3d" = None

                lightSpotDir = [None] * 3  # was GLfloat[3]


                lightLTMAt = RwMatrixGetAt( lightLTM )
                RWASSERT( None != lightLTMAt )

                lightSpotDir[0] = lightLTMAt.x
                lightSpotDir[1] = lightLTMAt.y
                lightSpotDir[2] = lightLTMAt.z

                glLightfv( glLightIdx, GL_SPOT_DIRECTION, lightSpotDir )

                glLightf( glLightIdx, GL_SPOT_CUTOFF, (RpLightGetConeAngle(localLight) * RAD_2_DEG) )

                glLightf( glLightIdx, GL_SPOT_EXPONENT, 0.0 )
            break

            case rpLIGHTSPOTSOFT:
                lightLTMAt: "RwV3d" = None

                lightSpotDir = [None] * 3  # was GLfloat[3]


                lightLTMAt = RwMatrixGetAt( lightLTM )
                RWASSERT( None != lightLTMAt )

                lightSpotDir[0] = lightLTMAt.x
                lightSpotDir[1] = lightLTMAt.y
                lightSpotDir[2] = lightLTMAt.z

                glLightfv( glLightIdx, GL_SPOT_DIRECTION, lightSpotDir )

                glLightf( glLightIdx, GL_SPOT_CUTOFF, (RpLightGetConeAngle(localLight) * RAD_2_DEG) )

                glLightf( glLightIdx, GL_SPOT_EXPONENT, lightData.softSpotExponent )
            break

            case _:
                RWRETURN( False )

        openglEnableLight( openglNumLightsApplied )
        openglNumLightsApplied += 1

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsAddAmbientLight
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rwOpenGLLightsAddAmbientLight(const RpLight * const ambLight)
    ambLightColor: "RwRGBAReal" = None


    RWFUNCTION(RWSTRING("_rwOpenGLLightsAddAmbientLight"))

    RWASSERT(ambLight)

    # ambient light
    ambLightColor = RpLightGetColor(ambLight)

    # accumulate ambient light color - not alpha
    openglAmbientLight.red += ambLightColor.red
    openglAmbientLight.green += ambLightColor.green
    openglAmbientLight.blue += ambLightColor.blue

    openglUseAmbientLight = True

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: _rwOpenGLLightsAddDirectionalLight
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void
_rwOpenGLLightsAddDirectionalLight(const RpLight * const dirLight)
    RWFUNCTION(RWSTRING("_rwOpenGLLightsAddDirectionalLight"))

    RWASSERT(dirLight)

    openglApplyDirectionalLight(dirLight,openglNumLightsApplied)
    openglNumLightsApplied += 1

    RWRETURNVOID()


#
# \ingroup worldextensionsenhancementsopengl
# \ref RpOpenGLWorldSetMaterialProperties is used to set the OpenGL material
# properties from an \ref RpMaterial. This function should only be called
# when lighting is enabled.
#
# The \c GL_COLOR_MATERIAL state is enabled if prelit geometry is detected.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param materialVoid Constant void pointer to an \ref RpMaterial.
#
# \param flags Constant \ref RwUInt32 containing geometry or world flags.
# Only \ref rxGEOMETRY_MODULATE and \ref rxGEOMETRY_PRELIT are
# of interest to this function.
#
void
def RpOpenGLWorldSetMaterialProperties(materialVoid, flags):
    material: "RpMaterial" = None

    diffuse = [None] * 4  # was GLfloat[4]

    ambient = [None] * 4  # was GLfloat[4]

    matSurfaceProps: "RwSurfaceProperties" = None

    matColor: "RwRGBA" = None


    RWAPIFUNCTION( RWSTRING( "RpOpenGLWorldSetMaterialProperties" ) )

    RWASSERT( None != materialVoid )
    RWASSERT( False != RwOpenGLIsEnabled( rwGL_LIGHTING ) )

    material = materialVoid

    matSurfaceProps = RpMaterialGetSurfaceProperties( material )
    RWASSERT( None != matSurfaceProps )

    matColor = RpMaterialGetColor( material )
    RWASSERT( None != matColor )

    if (0 != (flags & rxGEOMETRY_MODULATE)) and (0xFFFFFFFF != *(matColor)):
        diffuseScale: "RwReal" = None

        ambientScale: "RwReal" = None


        # modulate and the material color isn't white
        diffuseScale = matSurfaceProps.diffuse * COLORSCALAR

        diffuse[0] = matColor.red * diffuseScale
        diffuse[1] = matColor.green * diffuseScale
        diffuse[2] = matColor.blue * diffuseScale
        diffuse[3] = matColor.alpha * COLORSCALAR

        ambientScale = matSurfaceProps.ambient * COLORSCALAR

        ambient[0] = matColor.red * ambientScale *
        openglAmbientLight.red
        ambient[1] = matColor.green * ambientScale *
        openglAmbientLight.green
        ambient[2] = matColor.blue * ambientScale *
        openglAmbientLight.blue
        ambient[3] = matColor.alpha * COLORSCALAR
    else:
        # don't modulate
        diffuse[0] = diffuse[1] = diffuse[2] = matSurfaceProps.diffuse
        diffuse[3] = 1.0

        if 1.0 != matSurfaceProps.ambient:
            ambient[0] = matSurfaceProps.ambient *
            openglAmbientLight.red
            ambient[1] = matSurfaceProps.ambient *
            openglAmbientLight.green
            ambient[2] = matSurfaceProps.ambient *
            openglAmbientLight.blue
        else:
            ambient[0] = openglAmbientLight.red
            ambient[1] = openglAmbientLight.green
            ambient[2] = openglAmbientLight.blue

        ambient[3] = 1.0

    glMaterialfv( GL_FRONT, GL_DIFFUSE, diffuse )
    glMaterialfv( GL_FRONT, GL_AMBIENT, ambient )

    # prelit and lit geometry
    if 0 != (flags & rxGEOMETRY_PRELIT):
        RwOpenGLEnable( rwGL_COLOR_MATERIAL )
        glColorMaterial( GL_FRONT, GL_EMISSION )
    else:
        RwOpenGLDisable( rwGL_COLOR_MATERIAL )
        glMaterialfv( GL_FRONT, GL_EMISSION, openglOpaqueBlack )

    RWRETURNVOID()


#
# \ingroup rplightopengl
# \ref RpOpenGLLightSetAttenuationParams sets the attenuation model of the
# supplied \ref RpLight. The default model specifies constant, linear and quadratic
# attenuation coefficients to be 1, 0, 5 respectively.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param voidLight Constant void pointer referring to the \ref RpLight to set the
# attenutation parameters of.
#
# \param params Pointer to constant \ref RpOpenGLLightAttentuation containing
# the attenuation parameters to use.
#
# \see \ref RpOpenGLLightAttentuation
# \see RpOpenGLLightGetAttenuationParams
# \see RpOpenGLLightGetSoftSpotExponent
# \see RpOpenGLLightSetSoftSpotExponent
#
void
def RpOpenGLLightSetAttenuationParams(voidLight, params):
    light: "RpLight" = None

    lightData: "_rpOpenGLLightData" = None


    RWAPIFUNCTION( RWSTRING( "RpOpenGLLightSetAttenuationParams" ) )

    RWASSERT( None != voidLight )
    RWASSERT( None != params )

    light = voidLight

    lightData = OPENGLLIGHTDATAFROMLIGHT( light )
    RWASSERT( None != lightData )

    lightData.attenuationParams = *params

    RWRETURNVOID()


#
# \ingroup rplightopengl
# \ref RpOpenGLLightGetAttenuationParams gets the attenuation model of the
# supplied \ref RpLight.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param voidLight Constant void pointer referring to a constant \ref RpLight
# to get the attenutation parameters of.
#
# \return RpOpenGLLightAttentuation containing the attenuation parameters
# of the \ref RpLight.
#
# \see \ref RpOpenGLLightAttentuation
# \see RpOpenGLLightSetAttenuationParams
# \see RpOpenGLLightGetSoftSpotExponent
# \see RpOpenGLLightSetSoftSpotExponent
#
RpOpenGLLightAttentuation
def RpOpenGLLightGetAttenuationParams(voidLight):
    light: "RpLight" = None

    lightData: "_rpOpenGLLightData" = None


    RWAPIFUNCTION( RWSTRING( "RpOpenGLLightGetAttenuationParams" ) )

    RWASSERT( None != voidLight )

    light = voidLight

    lightData = OPENGLLIGHTDATAFROMCONSTLIGHT( light )
    RWASSERT( None != lightData )

    RWRETURN( lightData.attenuationParams )


#
# \ingroup rplightopengl
# \ref RpOpenGLLightSetSoftSpotExponent sets the exponent for the supplied
# soft spot \ref RpLight. This function has no effect on other types
# of light.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param voidLight Constant void pointer to the soft spot \ref RpLight to
# set the exponent of.
#
# \param exponent Constant \ref RwReal containing the exponent value.
#
# \see RpOpenGLLightGetSoftSpotExponent
#
void
def RpOpenGLLightSetSoftSpotExponent(voidLight, exponent):
    light: "RpLight" = None

    lightData: "_rpOpenGLLightData" = None


    RWAPIFUNCTION( RWSTRING( "RpOpenGLLightSetSoftSpotExponent" ) )

    RWASSERT( None != voidLight )

    light = voidLight

    # early out
    if rpLIGHTSPOTSOFT != RpLightGetType(light):
        RWRETURNVOID()

    lightData = OPENGLLIGHTDATAFROMLIGHT( light )
    RWASSERT( None != lightData )

    lightData.softSpotExponent = exponent

    RWRETURNVOID()


#
# \ingroup rplightopengl
# \ref RpOpenGLLightGetSoftSpotExponent gets the exponent for the supplied
# soft spot \ref RpLight. This function returns 0.0 for other types
# of light.
#
# The \ref rpworldsub plugin must be attached before using this function.
#
# \param voidLight Constant void pointer referring to the constant soft
# spot \ref RpLight to get the exponent of.
#
# \return \ref RwReal containing the exponent of the soft spot \ref RpLight.
#
# \see RpOpenGLLightSetSoftSpotExponent
#
RwReal
def RpOpenGLLightGetSoftSpotExponent(voidLight):
    light: "RpLight" = None

    lightData: "_rpOpenGLLightData" = None


    RWAPIFUNCTION( RWSTRING( "RpOpenGLLightGetSoftSpotExponent" ) )

    RWASSERT( None != voidLight )

    light = voidLight

    # early out
    if rpLIGHTSPOTSOFT != RpLightGetType(light):
        RWRETURN( 0.0 )

    lightData = OPENGLLIGHTDATAFROMCONSTLIGHT( light )
    RWASSERT( None != lightData )

    RWRETURN( lightData.softSpotExponent )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function: openglLightConstructor
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static void *
openglLightConstructor( void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "openglLightConstructor" ) )

    if None != object:
        lightData: "_rpOpenGLLightData" = None


        lightData = OPENGLLIGHTDATAFROMLIGHT( object )
        RWASSERT( None != lightData )

        # default attenuation
        lightData.attenuationParams.constant = 1.0
        lightData.attenuationParams.linear = 0.0
        lightData.attenuationParams.quadratic = 5.0

        # soft spot light
        lightData.softSpotExponent = 5.0

        RWRETURN( object )

    RWRETURN( None )


# ---------------------------------------------------------------------
# Function: openglLightCopy
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static void *
openglLightCopy( void *dstObject, const void *srcObject, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "openglLightCopy" ) )

    if (None != srcObject) and (None != dstObject):
        srcLightData: "_rpOpenGLLightData" = None

        dstLightData: "_rpOpenGLLightData" = None


        srcLightData = OPENGLLIGHTDATAFROMCONSTLIGHT( srcObject )
        RWASSERT( None != srcLightData )

        dstLightData = OPENGLLIGHTDATAFROMLIGHT(dstObject)

        *dstLightData = *srcLightData

        RWRETURN( dstObject )

    RWRETURN( None )


# ---------------------------------------------------------------------
# Function: openglLightDestructor
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
static void *
openglLightDestructor( void *object, RwInt32 offsetInObject __RWUNUSED__, RwInt32 sizeInObject __RWUNUSED__ )
    RWFUNCTION( RWSTRING( "openglLightDestructor" ) )

    RWRETURN( object )


# ---------------------------------------------------------------------
# Function: openglApplyDirectionalLight
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
void: "static" = None
openglApplyDirectionalLight( const RpLight *light, const RwUInt32 lightIdx )
    lightFrame: "RwFrame" = None

    lightLTM: "RwMatrix" = None

    lightAt: "RwV3d" = None

    lightDirection = [None] * 4  # was GLfloat[4]

    lightColor: "RwRGBAReal" = None


    RWFUNCTION( RWSTRING( "openglApplyDirectionalLight" ) )

    # set the direction of the light
    lightFrame = RpLightGetFrame( light )
    RWASSERT( None != lightFrame )

    lightLTM = RwFrameGetLTM( lightFrame )
    RWASSERT( None != lightLTM )

    lightAt = RwMatrixGetAt( lightLTM )
    RWASSERT( None != lightAt )

    lightDirection[0] = -lightAt.x
    lightDirection[1] = -lightAt.y
    lightDirection[2] = -lightAt.z
    lightDirection[3] = 0.0
    /* 0.0 = direction */

    glLightfv( GL_LIGHT0 + lightIdx, GL_POSITION, lightDirection )

    # set the color of the light
    glLightfv( GL_LIGHT0 + lightIdx, GL_AMBIENT, openglOpaqueBlack )

    lightColor = RpLightGetColor(light)
    RWASSERT( None != lightColor )
    glLightfv( GL_LIGHT0 + lightIdx, GL_DIFFUSE, lightColor )

    # reset the cutoff
    glLightf( GL_LIGHT0 + lightIdx, GL_SPOT_CUTOFF, 180.0 )

    # enable the light
    openglEnableLight( lightIdx )

    RWRETURNVOID()


# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

# ---------------------------------------------------------------------
# Function: openglEnableLight
#
# Purpose : Enable one of OpenGL's lights. The enabled status of each
# light is cached by RenderWare Graphics to avoid unnecessary
# state changes.
#
# On entry: lightIdx - Constant RwInt32 containing the index between 0
# and GL_MAX_LIGHTS of the light to enable.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglEnableLight( const RwInt32 lightIdx )
    RWFUNCTION( RWSTRING( "openglEnableLight" ) )

    RWASSERT( lightIdx >= 0 )
    RWASSERT( lightIdx < openglLightsMaxLights )

    openglEnableLightMacro( lightIdx )

    RWRETURNVOID()


# ---------------------------------------------------------------------
# Function: openglDisableLight
#
# Purpose : Disable one of OpenGL's lights. The enabled status of each
# light is cached by RenderWare Graphics to avoid unnecessary
# state changes.
#
# On entry: lightIdx - Constant RwInt32 containing the index between 0
# and GL_MAX_LIGHTS of the light to disable.
#
# On exit : Nothing.
# ---------------------------------------------------------------------
void: "static" = None
openglDisableLight( const RwInt32 lightIdx )
    RWFUNCTION( RWSTRING( "openglDisableLight" ) )

    RWASSERT( lightIdx >= 0 )
    RWASSERT( lightIdx < openglLightsMaxLights )

    openglDisableLightMacro( lightIdx )

    RWRETURNVOID()

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */
