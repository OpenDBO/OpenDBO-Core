# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/bageomet.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/bageomet.c` (3506 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rpmorphtarget
# \page rpmorphtargetoverview RpMorphTarget Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h
# \li \b Libraries: rwcore, rpworld
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach
#
# \subsection morphtargetoverview Overview
#
# This object defines a keyframe for animation. When a model with multiple
# keyframe animation is loaded or created, the keyframes are stored in Morph
# Targets. During playback, RenderWare Graphics will morph the 3D model geometry over
# time from one Morph Target to the next, until the last in the sequence has
# been reached, at which point the cycle is reset. (An optional callback function
# can be triggered at this point.)
#
# When animating between Morph Targets, RenderWare creates an interpolated model,
# the data for which lives in an RpInterpolator object. If the animation cycle is
# exactly on a Morph Target, the data from that object is simply copied to an
# RpInterpolator object. All Geometry objects have at least one RpInterpolator object,
# regardless of whether any animation data exists.
#


#
# \ingroup rpgeometry
# \page rpgeometryoverview RpGeometry Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h
# \li \b Libraries: rwcore, rpworld
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach
#
# \subsection geometryoverview Overview
#
# This object is the primary container object for dynamic model data.
#
# The data itself is stored as lists of Triangles (RpTriangle) stored in a
# Morph Target (RpMorphTarget). Each such Triangle object also contains a
# reference to a Material (RpMaterial) object, which defines that triangle's appearance.
#
# During scene generation process, RenderWare Graphics will use the Geometry data to
# generate Mesh (RpMesh) data for rendering. A Geometry object cannot be directly
# liked to a Frame as there is no storage for these. Instead, you should create an
# Atomic with a reference the Geometry, then link that Atomic to a Frame.
#
# Further information is available in the \e Dynamic \e Models chapter of the User Guide.
#


#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
from baclump import *  # noqa: F403 (it is fine)
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)
from bameshop import *  # noqa: F403 (it is fine)
from baworld import *  # noqa: F403 (it is fine)
from bageomet import *  # noqa: F403 (it is fine)

from bapipew import *  # noqa: F403 (it is fine)

#
# Local Types

# Binary Representation

_rpTriangle = struct _rpTriangle
@dataclass  # was a struct
class _rpTriangle:
    self.vertex01: "RwUInt32" = None
    /* V0 index in top 16 bits, V1 index in bottom 16 bits */
    self.vertex2Mat: "RwUInt32" = None
    /* V2 index in top 16 bits, Material index in bottom 16 bit */
UINT32PACK = lambda H,L: (((H) & 0xffff)<<16)|((L) & 0xffff)

_rpMorphTarget = struct _rpMorphTarget
@dataclass  # was a struct
class _rpMorphTarget:
    self.boundingSphere: "RwSphere" = None
    self.pointsPresent: "RwBool" = None
    self.normalsPresent: "RwBool" = None

#
# Local (Static) Prototypes

#
# Local Defines

RWSTREAMTYPE = lambda _type: None
( ( rwNASTREAM == (_type) ) ? "rwNASTREAM" : \ ( ( rwSTREAMFILE == (_type) ) ? "rwSTREAMFILE" : \ ( ( rwSTREAMFILENAME == (_type) ) ? "rwSTREAMFILENAME" : \ ( ( rwSTREAMMEMORY == (_type) ) ? "rwSTREAMMEMORY" : "Unknown" ) \ ) ) )

RPGEOMETRYGLOBAL = lambda var: (RWPLUGINOFFSET(rpGeometryGlobals, RwEngineInstance, geometryModule.globalsOffset).var)

#
# Geometry format specifier (for RpGeometryCreate):-
#
# 0x00nn00gg
# nn = num tex coords
# gg = flags
#
# A gap is left for possible extension of the 8-bit flags field to
# 16-bit. See also bageomet.h: rpGEOMETRYTEXCOORDSETS(_num)
#
# To determine number of texture coordinate sets, the 'num tex coords'
# field takes precedence, but if zero, we use the backward compatibility
# flags.
GeometryFormatGetFlagsMacro = lambda _fmt: ((_fmt) & rpGEOMETRYFLAGSMASK)

GeometryFormatGetNumTexCoordSetsMacro = lambda _fmt: None
(((_fmt) & 0xff0000) ? (((_fmt) & 0xff0000)>>16) : \ (((_fmt) & rpGEOMETRYTEXTURED2) ? 2 : \ (((_fmt) & rpGEOMETRYTEXTURED) ? 1 : 0)))


#
# Globals (across program)

#
# Local (static) Globals

static RwPluginRegistry geometryTKList =
{ len(RpGeometry),
len(RpGeometry),
0,
0,
None,
None }
geometryModule: "RwModuleInfo" = None

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Slave functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

RwBool: "static" = None
def GeometryAnnihilate(geometry):
    RWFUNCTION(RWSTRING("GeometryAnnihilate"))
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(geometry.refCount <= 0)

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( geometry )
    #@} DDonSS

    # Temporarily bump up reference count to avoid assertion failures
    geometry += 1.refCount

    RWASSERT(geometry.refCount > 0)

    # Lock it so it can be destroyed
    RpGeometryLock(geometry, (rpGEOMETRYLOCKALL))

    # DeInitialize the plugin memory
    rwPluginRegistryDeInitObject(geometryTKList, geometry)

    # destroy morphTargets
    if geometry.morphTarget:
        RwFree(geometry.morphTarget)
        geometry.morphTarget = None

    _rpMaterialListDeinitialize(geometry.matList)

    # Reinstate reference count
    geometry -= 1.refCount
    RWASSERT(geometry.refCount <= 0)

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Unlock
    CS_GEOMETRY_UNLOCK( geometry )

    # Geometry Delete Lock
    CS_GEOMETRY_DELLOCK( geometry )
    #@} DDonSS

    RwFree(geometry)

    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Opening and closing
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rpGeometryOpen
#
# On entry   :
# On exit    : FALSE on failure

void *
_rpGeometryOpen(void *instance, RwInt32 offset, RwInt32 __RWUNUSED__ size)
    RWFUNCTION(RWSTRING("_rpGeometryOpen"))

    # Grab the global data offset (same for all instances)
    geometryModule.globalsOffset = offset

    # One more module instance
    geometryModule += 1.numInstances

    # Success
    RWRETURN(instance)

#
# _rpGeometryClose
#
# On entry   :
# On exit    : FALSE on failure

void *
_rpGeometryClose(void *instance, RwInt32 __RWUNUSED__ offset, RwInt32 __RWUNUSED__ size)
    RWFUNCTION(RWSTRING("_rpGeometryClose"))

    # One less module instance
    geometryModule -= 1.numInstances

    # Success
    RWRETURN(instance)

RwPluginRegEntry *
_rpGeometryGetTKListFirstRegEntry(void)
    RWFUNCTION(RWSTRING("_rpGeometryGetTKListFirstRegEntry"))

    RWRETURN(geometryTKList.firstRegEntry)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Geometry functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpgeometry
# \ref RpGeometryTransform is used to apply the specified transformation
# matrix to the given geometry. The transformation is applied equally to all
# morph targets defined in the geometry and for each morph target transforms both
# the vertex positions and vertex normals. All morph target bounding spheres are
# also recalculated.
#
# Note that the transformation modifies the morph target data
# and is permanent. Note also that geometry locking and unlocking is performed,
# as appropriate, before and after applying the transformation.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
# \param matrix  Pointer to the matrix describing the transformation.
#
# \return Returns pointer to the geometry if successsful or NULL if there
# is an error.
#
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpGeometryCreate
# \see RpMorphTarget
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryGetTriangles
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryTransform(geometry, matrix):
    RwInt32 i, j

    RWAPIFUNCTION(RWSTRING("RpGeometryTransform"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWASSERT(matrix)

    # Lock it so that it can be updated -
    # this will do the state counter thing too
    if RpGeometryLock(geometry, (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)):
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Lock
        CS_GEOMETRY_LOCK( geometry )
        #@} DDonSS

        for i in range(0, geometry.numMorphTargets):
            morphTarget = &geometry.morphTarget[i]

            normals = morphTarget.normals
            vpVert = morphTarget.verts

            # Transform it verts to possibly normals too
            RwV3dTransformPoints(vpVert, vpVert, geometry.numVertices, matrix)
            if normals:
                RwV3dTransformVectors(normals, normals, geometry.numVertices, matrix)

                # And normalise the normals
                j = geometry.numVertices
                while j -= 1:
                    _rwV3dNormalize(normals, normals)
                    normals += 1

            # Set the radius
            RpMorphTargetCalcBoundingSphere(morphTarget, morphTarget.boundingSphere)

        # Can put it back into a device dependent form
        if not RpGeometryUnlock(geometry):
            #@{ 20050513 DDonSS : Threadsafe
            # Geometry Unlock
            CS_GEOMETRY_UNLOCK( geometry )
            #@} DDonSS

            RpGeometryDestroy(geometry)
            RWRETURN(None)

        RWASSERT(geometry)
        RWASSERTISTYPE(geometry, rpGEOMETRY)
        RWASSERT(0 < geometry.refCount)

        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( geometry )
        #@} DDonSS

        RWRETURN(geometry)

    # Lock failure
    RWRETURN(None)

#
# \ingroup rpgeometry
# \ref RpGeometryCreateSpace is used to create an empty geometry
# containing no vertices or polygons and one morph target with a bounding
# sphere of the specified radius, centered at the origin.
#
# Note that the returned geometry is unlocked.
#
# This function is typically used to create 'invisible' surfaces for use
# in collision simulations.
#
# The world plugin must be attached before using this function.
#
# \param radius  A RwReal value equal to the radius of the geometry's bounding sphere.
#
# \return Returns pointer to the geometry if successful or NULL if there
# is an error.
#
# \see RpGeometryCreate
# \see RpGeometryDestroy
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryCreateSpace(radius):
    geometry: "RpGeometry" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryCreateSpace"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(radius >= (0.0))

    geometry = RpGeometryCreate(0, 0, 0)
    if geometry:
        morphTarget = &geometry.morphTarget[0]

        morphTarget.boundingSphere.center.x = (0.0)
        morphTarget.boundingSphere.center.y = (0.0)
        morphTarget.boundingSphere.center.z = (0.0)
        morphTarget.boundingSphere.radius = radius

    if not RpGeometryUnlock(geometry):
        RpGeometryDestroy(geometry)
        RWRETURN(None)

    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(geometry.refCount)

    RWRETURN(geometry)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Geometry Building functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))  (preprocessor? i barely know her)

#
# \ingroup rpmorphtarget
# \ref RpMorphTargetSetBoundingSphere is used to modify the specified
# morph target's bounding sphere. This function is typically used in conjunction
# with \ref RpMorphTargetCalcBoundingSphere to calculate and store the center
# and radius of a sphere enclosing all the vertices in the given morph target.
# This bounding sphere is used in collision and pick testing; therefore, if
# the given sphere has not been calculated using \ref RpMorphTargetCalcBoundingSphere
# incorrect results will occur.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param morphTarget  Pointer to the morph target.
# \param boundingSphere  Pointer to a RwSphere value describing the new bounding sphere.
#
# \return Returns pointer to the morph target if successful or NULL if there is
# an error.
#
# \see RpMorphTargetCalcBoundingSphere
# \see RpmorphTargetGetBoundingSphere
# \see RpWorldPluginAttach
#
RpMorphTarget *
def RpMorphTargetSetBoundingSphere(morphTarget, boundingSphere):
    RWAPIFUNCTION(RWSTRING("RpMorphTargetSetBoundingSphere"))

    RWASSERT(geometryModule.numInstances)
    RWASSERT(morphTarget)
    RWASSERT(boundingSphere)
    RWASSERT(boundingSphere.radius >= (0.0))

    RWRETURN(RpMorphTargetSetBoundingSphereMacro(morphTarget, boundingSphere))

#
# \ingroup rpmorphtarget
# \ref RpMorphTargetGetBoundingSphere is used to get the bounding sphere
# from a morph target.  The bounding sphere is a sphere that encloses all the
# vertices in the given morph target.  This bounding sphere is used in collision
# and pick testing.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param morphTarget  Pointer to the morph target.
#
# \return Returns pointer to a RwSphere value if successful or NULL if
# there is an error.
#
# \see RpMorphTargetCalcBoundingSphere
# \see RpMorphTargetSetBoundingSphere
# \see RpWorldPluginAttach
#
RwSphere *
def RpMorphTargetGetBoundingSphere(morphTarget):
    RWAPIFUNCTION(RWSTRING("RpMorphTargetGetBoundingSphere"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(morphTarget)

    RWRETURN(RpMorphTargetGetBoundingSphereMacro(morphTarget))

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# \ingroup rpmorphtarget
# \ref RpMorphTargetCalcBoundingSphere is used to calculate the specified
# morph target's optimal bounding sphere. The bounding sphere is used in collision
# and picking tests at the atomic and clump level. Note that this function
# does not modify the center and radius of the bounding sphere. Use the
# API function \ref RpMorphTargetSetBoundingSphere to change the morph target's
# actual bounding sphere.
#
# The world plugin must be attached before using this function.
#
# \param morphTarget  Pointer to the morph target.
# \param boundingSphere  Pointer to a RwSphere value that will receive the bounding sphere.
#
# \return Returns pointer to the morph target if successful or NULL if there is
# an error.
#
# \see RpMorphTargetSetBoundingSphere
# \see RpMorphTargetGetBoundingSphere
# \see RpWorldPluginAttach
#
const RpMorphTarget *
def RpMorphTargetCalcBoundingSphere(morphTarget, boundingSphere):
    geometry: "RpGeometry" = None
    vert: "RwV3d" = None
    numVerts: "RwInt32" = None
    sphere: "RwSphere" = None
    sphere_radius = (0)
    boundBox: "RwBBox" = None

    RWAPIFUNCTION(RWSTRING("RpMorphTargetCalcBoundingSphere"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(morphTarget)
    RWASSERT(boundingSphere)

    geometry = morphTarget.parentGeom
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    # Find the median (sort of) by doing a bounding box,
    # then using the center of the box.
    numVerts = geometry.numVertices
    RwBBoxCalculate(boundBox, morphTarget.verts, numVerts)
    RwV3dAdd(sphere.center, boundBox.inf, boundBox.sup)
    RwV3dScale(sphere.center, sphere.center, (0.5))

    vert = morphTarget.verts

    # Find the radius (we do this in square space
    while numVerts -= 1:
        nDist: "RwReal" = None
        vTmp: "RwV3d" = None

        RwV3dSub(vTmp, vert, sphere.center)
        nDist = RwV3dDotProduct(vTmp, vTmp)

        if nDist > sphere_radius:
            sphere_radius = nDist

        vert += 1

    # Now do the root
    if sphere_radius > (0):
        rwSqrt(sphere_radius, sphere_radius)

    # Add 0.1% for numerical inaccuracy
    sphere.radius = sphere_radius * ((1.001))

    # Save off result
    (*boundingSphere) = sphere

    RWRETURN(morphTarget)

#
# \ingroup rpgeometry
# \ref RpGeometryAddMorphTargets is used to add N new morph target to the
# specified geometry. Space is allocated for the morph targets vertices (and
# vertex normals if the geometry requires them) but their values are
# completely undefined.
#
# The new morph targets bounding spheres are also undefined. The spheres
# must be determined and set using \ref RpMorphTargetCalcBoundingSphere and
# \ref RpMorphTargetSetBoundingSphere before they are used.
#
# All morph targets in the geometry have the same number of vertices and
# triangle topology (vertex connectivity).
#
# The world plugin must be attached before using this function.
#
# \note All calls to \ref RpGeometryAddMorphTarget or
# \ref RpGeometryAddMorphTargets invalidate any pointers to morph
# targets returned by earlier calls to \ref RpGeometryGetMorphTarget.
#
# \param geometry  Pointer to the geometry.
# \param mtcount   RwInt32 count of how many new morph targets.
#
# \return Returns a RwInt32 value equal to the morph target's index (first morph
# target has index 0) or -1 if there is an error.
#
# \see RpGeometryCreate
# \see RpGeometryGetMorphTarget
# \see RpGeometryGetNumVertices
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryRemoveMorphTarget
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryAddMorphTargets(geometry, mtcount):
    RwInt32 i, nReturn
    RwUInt32 mtsize,bytes
    morphTarget: "RpMorphTarget" = None
    vertexData: "RwV3d" = None
    RWAPIFUNCTION(RWSTRING("RpGeometryAddMorphTargets"))

    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(mtcount > 0)

    if rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry):
        mtsize = len(RpMorphTarget)
    else:
        mtsize = len(RpMorphTarget) + len(RwV3d) * geometry.numVertices

        if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
            mtsize += len(RwV3d) * geometry.numVertices

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( geometry )
    #@} DDonSS

    bytes = mtsize * (geometry.numMorphTargets + mtcount)

    # Is it a realloc or a first time alloc?
    if geometry.morphTarget:
        RwUInt8 *src,*dst
        len: "RwInt32" = None

        morphTarget = RwRealloc(geometry.morphTarget, bytes, rwID_GEOMETRY | rwMEMHINTDUR_EVENT)
        if not morphTarget:
            # 2006. 3. 6. Nonstopdj
            # add geometry lock
            #@{ 20050513 DDonSS : Threadsafe
            # Geometry Unlock
            CS_GEOMETRY_UNLOCK( geometry )
            #@} DDonSS

            # Failed to allocate memory for the new morph target array
            RWERROR((E_RW_NOMEM, (bytes)))
            RWRETURN(-1)

        # we want the MorphTarget structures at the beginning so we need to
        # open a gap for mtcount MorphTargets
        src = morphTarget + (mtsize * geometry.numMorphTargets) - 1
        dst = src + (len(RpMorphTarget) * mtcount)
        len = (mtsize * geometry.numMorphTargets) - (len(RpMorphTarget) * geometry.numMorphTargets)
        while len -= 1:
            *dst -= 1 = *src -= 1
    else:
        morphTarget = RwMalloc(bytes, rwID_GEOMETRY | rwMEMHINTDUR_EVENT)
        if not morphTarget:
            # Failed to allocate memory for the new morph target array

            #@{ 20050513 DDonSS : Threadsafe
            # Geometry Unlock
            CS_GEOMETRY_UNLOCK( geometry )
            #@} DDonSS

            RWERROR((E_RW_NOMEM, (bytes)))
            RWRETURN(-1)

    # Add the extra frames
    geometry.numMorphTargets += mtcount

    # Memory allocation is successful, so install
    geometry.morphTarget = morphTarget

    # setup ALL pointers
    vertexData = (morphTarget + (len(RpMorphTarget) * geometry.numMorphTargets))

    for i in range(0, geometry.numMorphTargets):
        aMorph = &geometry.morphTarget[i]

        aMorph.verts = None
        aMorph.normals = None

        if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
            if geometry.numVertices:
                aMorph.verts = vertexData
                vertexData += geometry.numVertices

                if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                    aMorph.normals = vertexData
                    vertexData += geometry.numVertices

    # just initialize new ones
    for i in range(geometry.numMorphTargets-mtcount, geometry.numMorphTargets):
        aMorph = &geometry.morphTarget[i]

        # Initialize
        aMorph.boundingSphere.center.x = (0)
        aMorph.boundingSphere.center.y = (0)
        aMorph.boundingSphere.center.z = (0)
        aMorph.boundingSphere.radius = (0)
        aMorph.parentGeom = geometry

    # Done

    nReturn = geometry.numMorphTargets - mtcount

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Unlock
    CS_GEOMETRY_UNLOCK( geometry )
    #@} DDonSS

    RWRETURN( nReturn )

#
# \ingroup rpgeometry
# \ref RpGeometryAddMorphTarget is used to add a new morph target to the
# specified geometry. Space is allocated for the morph target's vertices
# (and vertex normals if the geometry requires them) but their values are
# completely undefined.
#
# The new morph target's bounding sphere is also undefined. The sphere
# must be determined and set using \ref RpMorphTargetCalcBoundingSphere
# and \ref RpMorphTargetSetBoundingSphere before it is used.
#
# All morph targets in the geometry have the same number of vertices and
# triangle topology (vertex connectivity).
#
# The world plugin must be attached before using this function.
#
# \note All calls to \ref RpGeometryAddMorphTarget or
# \ref RpGeometryAddMorphTargets invalidate any pointers to morph
# targets returned by earlier calls to \ref RpGeometryGetMorphTarget.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a RwInt32 value equal to the morph target's index (first morph
# target has index 0) or -1 if there is an error.
#
# \see RpGeometryCreate
# \see RpGeometryGetMorphTarget
# \see RpGeometryGetNumVertices
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryRemoveMorphTarget
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryAddMorphTarget(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryAddMorphTarget"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryAddMorphTargets(geometry, 1))

#
# \ingroup rpgeometry
# \ref RpGeometryRemoveMorphTarget is used to destroy the morph target
# with the specified index in the given geometry.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the morph targets.
# \param morphTargetIndex  A RwInt32 value specifying the index of the morph target
# (first morph target has index 0).
#
# \return Returns pointer to the geometry if successful, or FALSE if
# there is an error.
#
# \see RpGeometryAddMorphTarget
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryRemoveMorphTarget(geometry, morphTargetIndex):
    RwInt32 i,numMorphs
    RwUInt32 mtsize,bytes
    morphTarget: "RpMorphTarget" = None
    vertexData: "RwV3d" = None
    RwUInt8 *srcData,*dstData

    RWAPIFUNCTION(RWSTRING("RpGeometryRemoveMorphTarget"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(morphTargetIndex >= 0)
    RWASSERT(morphTargetIndex < geometry.numMorphTargets)

    mtsize = len(RpMorphTarget) + len(RwV3d) * geometry.numVertices
    if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
        mtsize += len(RwV3d) * geometry.numVertices

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( geometry )
    #@} DDonSS

    bytes = mtsize * (geometry.numMorphTargets - 1)

    morphTarget = RwMalloc(bytes, rwID_GEOMETRY | rwMEMHINTDUR_EVENT)
    if not morphTarget:
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( geometry )
        #@} DDonSS

        # Failed to allocate memory for the new morph target array
        RWERROR((E_RW_NOMEM, (bytes)))
        RWRETURN(None)

    # copy across headers
    numMorphs = 0
    for i in range(0, geometry.numMorphTargets):
        if i != morphTargetIndex:
            morphTarget[numMorphs] = geometry.morphTarget[i]
            numMorphs += 1

    # copy across vertexData
    srcData = geometry.morphTarget + (len(RpMorphTarget) * geometry.numMorphTargets)
    dstData = morphTarget + (len(RpMorphTarget) * numMorphs)
    for i in range(0, geometry.numMorphTargets):
        if i != morphTargetIndex:
            memcpy(dstData, srcData, mtsize - len(RpMorphTarget))
            dstData += mtsize - len(RpMorphTarget)

        srcData += mtsize - len(RpMorphTarget)

    RwFree(geometry.morphTarget)
    geometry.morphTarget = morphTarget
    geometry -= 1.numMorphTargets

    # setup ALL pointers
    vertexData = (morphTarget + (len(RpMorphTarget) * geometry.numMorphTargets))
    for i in range(0, geometry.numMorphTargets):
        aMorph = &geometry.morphTarget[i]

        aMorph.verts = None
        aMorph.normals = None
        if geometry.numVertices:
            aMorph.verts = vertexData
            vertexData += geometry.numVertices
            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                aMorph.normals = vertexData
                vertexData += geometry.numVertices

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Unlock
    CS_GEOMETRY_UNLOCK( geometry )
    #@} DDonSS

    RWRETURN(geometry)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpgeometry
# \ref RpGeometryGetNumMorphTargets is used to determine the number of
# morph targets defined in the specified geometry. All geometries have at least
# one morph target allocated to them at creation time (though it may not
# necessarily be initialized).
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a RwInt32 value equal to the number of morph targets if
# successful or -1 if there is an error.
#
# \see RpGeometryGetMorphTarget
# \see RpGeometryAddMorphTarget
# \see RpGeometryGetNumVertices
# \see RpGeometryGetNumTriangles
# \see RpGeometryRemoveMorphTarget
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetNumMorphTargets(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetNumMorphTargets"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetNumMorphTargetsMacro(geometry))

#
# \ingroup rpgeometry
# \ref RpGeometryGetMorphTarget is used to retrieve the morph target
# with the specified index from the given geometry.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \note All calls to \ref RpGeometryAddMorphTarget or
# \ref RpGeometryAddMorphTargets invalidate any pointers to morph
# targets returned by earlier calls to \ref RpGeometryGetMorphTarget.
#
# \param geometry  Pointer to the geometry containing the morph targets.
# \param morphTargetIndex  A RwInt32 value equal to the index of the morph
# target (first morph target has index 0).
#
# \return Returns pointer to the morph target if successful or NULL
# if there is an error or if the morph target does not exist.
#
# \see RpGeometryAddMorphTarget
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryGetNumVertices
# \see RpGeometryGetNumMorphTargets
# \see RpGeometryRemoveMorphTarget
# \see RpWorldPluginAttach
#
RpMorphTarget *
def RpGeometryGetMorphTarget(geometry, morphTargetIndex):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetMorphTarget"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(morphTargetIndex >= 0)
    RWASSERT(morphTargetIndex < geometry.numMorphTargets)

    # Success
    RWRETURN(RpGeometryGetMorphTargetMacro(geometry, morphTargetIndex))

#
# \ingroup rpgeometry
# \ref RpGeometryGetPreLightColors is used to retrieve the array of
# pre-lighting colors from the specified geometry. The array only exists if
# the geometry has been created using the rpGEOMETRYPRELIT flag. The
# pre-lighting colors reside within the geometry's topology, at one color per
# vertex, and are therefore shared between all morph targets. Use this function
# to initialize or redefine the pre-lighting colors.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the pre-lighting colors.
#
# \return Returns pointer to an array of RwRGBA values if successful or NULL
# if there is an error.
#
# \see RpGeometryCreate
# \see RpGeometryGetFlags
# \see RpGeometryGetNumVertices
# \see RpGeometryGetVertexTexCoords
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpWorldPluginAttach
#
RwRGBA *
def RpGeometryGetPreLightColors(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetPreLightColors"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetPreLightColorsMacro(geometry))

#
# \ingroup rpgeometry
# \ref RpGeometryGetVertexTexCoords is used to retrieve a particular set
# of vertex texture coordinates, if any exist in the specified geometry.
# The number of sets available may be determined using
# \ref RpGeometryGetNumTexCoordSets, and is fixed when the geometry
# is created (see \ref RpGeometryCreate).
#
# Vertex texture coordinates reside within the geometry's topology, with
# each set having a (u,v) coordinate pair per vertex, and are therefore shared
# between all morph targets. Use this function to initialize or redefine the
# vertex texture coordinates.
#
# There is a one-to-one correspondence between the vertex texture coordinates
# array and the vertex list array defined in the morph targets.
#
# The geometry must be locked before modifying the vertex texture coordinates.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the vertex texture coordinates.
# \param uvIndex   The index of the desired texture coordinate set.
#
# \return Returns a pointer to an array of RwTexCoords if successful or NULL
# if the specified texture coordinate set does not exist.
#
# \see RpGeometryGetFlags
# \see RpGeometryGetNumVertices
# \see RpGeometryGetPreLightColors
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryGetTriangles
# \see RpGeometryCreate
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpWorldPluginAttach
#
# To set the vertex texture coordinates of a geometry consisting of two
# triangles sharing an edge (4 vertices, 4 (u,v) pairs): |
# \verbatim
# RpGeometry *geometry;
# RwTexCoords *texCoord;
#
# texCoord = RpGeometryGetVertexTexCoords(geometry, rwTEXTURECOORDINATEINDEX0);
#
# texCoord[0].u = (RwReal)(0.0); texCoord[0].v = (RwReal)(0.0);
# texCoord[1].u = (RwReal)(1.0); texCoord[1].v = (RwReal)(0.0);
# texCoord[2].u = (RwReal)(0.0); texCoord[2].v = (RwReal)(1.0);
# texCoord[3].u = (RwReal)(1.0); texCoord[3].v = (RwReal)(1.0);
# \endverbatim
RwTexCoords *
def RpGeometryGetVertexTexCoords(geometry, uvIndex):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetVertexTexCoords"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(0 < uvIndex)
    RWASSERT(rwMAXTEXTURECOORDS > (uvIndex - 1))

    # Note that index starts at 1 for the first set
    RWRETURN(RpGeometryGetVertexTexCoordsMacro(geometry, uvIndex))

#
# \ingroup rpgeometry
# \ref RpGeometryGetNumTexCoordSets is used to determine the number of
# sets of texture coordinates in the specified geometry. Each set has
# one texture coordinate per vertex.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a RwInt32 value equal to the number of texture coordinate
# sets.
#
# \see RpGeometryGetNumVertices
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetNumMorphTargets
# \see RpGeometryGetVertexTexCoords
# \see RpGeometryGetMorphTarget
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetNumTexCoordSets(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetNumTexCoordSets"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetNumTexCoordSetsMacro(geometry))

#
# \ingroup rpgeometry
# \ref RpGeometryGetNumVertices is used to determine the number of
# vertices defining the specified geometry. All morph targets have the same
# number of vertices.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a RwInt32 value equal to the number of vertices if successful
# or -1 if there is an error.
#
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetNumMorphTargets
# \see RpGeometryGetMorphTarget
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetNumVertices(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetNumVertices"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetNumVerticesMacro(geometry))

#
# \ingroup rpmorphtarget
# \ref RpMorphTargetGetVertices is used to retrieve the array of vertex
# positions from the specified morph target. Use this function to initialize or
# redefine the morph target's vertex list.
#
# The geometry must be locked before the vertex data can be modified.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param morphTarget  Pointer to the morph target containing the vertex array.
#
# \return Returns a pointer to an array of RwV3d values if successful or
# NULL if there is an error.
#
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryGetNumVertices
# \see RpGeometryGetMorphTarget
# \see RpGeometryCreate
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpWorldPluginAttach
#
RwV3d *
def RpMorphTargetGetVertices(morphTarget):
    RWAPIFUNCTION(RWSTRING("RpMorphTargetGetVertices"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(morphTarget)

    RWRETURN(RpMorphTargetGetVerticesMacro(morphTarget))

#
# \ingroup rpmorphtarget
# \ref RpMorphTargetGetVertexNormals is used to retrieve the array of
# vertex normals from the specified morph target. The array only exists if
# the morph target's geometry has been created using the rpGEOMETRYNORMALS
# flag. Use this function to initialize or redefine the morph target's
# vertex normal list. There is a one-to-one correspondence between the
# vertex list array and the vertex normal array.
#
# The geometry must be locked before the vertex normal data can be modified.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param morphTarget  Pointer to the morph target containing the vertex normal array.
#
# \return Returns a pointer to an array of RwV3d values if successful or
# NULL if there is an error.
#
# \see RpMorphTargetGetVertices
# \see RpGeometryGetNumVertices
# \see RpGeometryGetMorphTarget
# \see RpGeometryCreate
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpWorldPluginAttach
#
RwV3d *
def RpMorphTargetGetVertexNormals(morphTarget):
    RWAPIFUNCTION(RWSTRING("RpMorphTargetGetVertexNormals"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(morphTarget)

    RWRETURN(RpMorphTargetGetVertexNormalsMacro(morphTarget))

#
# \ingroup rpgeometry
# \ref RpGeometryGetTriangles is used to retrieve the array of triangles
# from the specified geometry. The triangles define the geometry's topology
# (vertex connectivity) and material properties, which are shared between each
# morph target. Hence, all morph targets have the same number of triangles.
# The material associated with each triangle can be used to define the
# geometry's color, opacity and texture. Use this function prior to
# initializing or redefining the geometry's topology and material properties.
#
# The geometry must be locked before modifying the geometry's topology and
# material data.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry that contains the triangles.
#
# \return Returns pointer to an array of RpTriangle values if successful
# or NULL if there is an error.
#
# \see RpGeometryTriangleSetVertexIndices
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryGetNumVertices
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetPreLightColors
# \see RpMorphTargetGetVertices
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryCreate
# \see RpGeometryLock
# \see RpGeometryUnlock
# \see RpMaterialCreate
# \see RpWorldPluginAttach
#
# To set the topology and material properties of a geometry consisting
# of two triangles sharing an edge (4 vertices):
# \verbatim
# RpGeometry *geometry;
# RpTriangle *tlist;
# RpMaterial *red, *white;
#
# tlist = RpGeometryGetTriangles(geometry);
#
# // First triangle...
# RpGeometryTriangleSetVertexIndices(geometry, &tlist[0], 0, 1, 2 );
# RpGeometryTriangleSetMaterial(geometry, &tlist[0], red );
#
# // Second triangle...
# RpGeometryTriangleSetVertexIndices(geometry, &tlist[1], 0, 2, 3 );
# RpGeometryTriangleSetMaterial(geometry, &tlist[1], white );
# \endverbatim
#
RpTriangle *
def RpGeometryGetTriangles(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetTriangles"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetTrianglesMacro(geometry))

#
# \ingroup rpgeometry
# \ref RpGeometryGetNumTriangles is used to retrieve the number of
# triangles defining the specified geometry. The triangles define the
# geometry's topology (vertex connectivity) and material properties which
# are shared between each morph target. Hence, all morph targets have the same
# number of triangles.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a RwInt32 value equal to the number of triangles if
# successful or -1 if there is an error.
#
# \see RpGeometryGetNumVertices
# \see RpGeometryGetNumMorphTargets
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetNumTriangles(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetNumTriangles"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetNumTrianglesMacro(geometry))

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Accessing Geometry
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpgeometry
# \ref RpGeometryGetMaterial is used to retrieve the material with the
# given index from the specified geometry's material list.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
# \param matNum  A RwInt32 value equal to the index of the material.
#
# \return Returns pointer to the material if successful or NULL if there
# is an error.
#
# \see RpGeometryTriangleGetMaterial
# \see RpGeometryGetNumMaterials
# \see RpGeometryForAllMaterials
# \see RpMaterialCreate
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RpMaterial *
def RpGeometryGetMaterial(geometry, matNum):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetMaterial"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT((matNum >= 0) and (matNum < geometry.matList.numMaterials))

    RWRETURN(RpGeometryGetMaterialMacro(geometry, matNum))

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# \ingroup rpgeometry
# \ref RpGeometryTriangleSetVertexIndices is used to define the specified
# triangle in the given geometry according to the given vertex indices.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the triangles.
# \param triangle  Pointer to the triangle.
# \param vert1  A RwUInt32 value specifying the index of the first vertex.
# \param vert2  A RwUInt32 value specifying the index of the second vertex.
# \param vert3  A RwUInt32 value specifying the index of the third vertex.
#
# \return Returns pointer to the geometry if successful or NULL if there
# is an error.
#
# \see RpGeometryTriangleGetVertexIndices
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetNumVertices
# \see RpGeometryGetMaterial
# \see RpGeometryTriangleGetMaterial
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
const RpGeometry *
def RpGeometryTriangleSetVertexIndices(geometry, triangle, vert1, vert2, vert3):
    RWAPIFUNCTION(RWSTRING("RpGeometryTriangleSetVertexIndices"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(triangle)
    # ASSERT(triangle is part of this geometry)
    RWASSERT( /* (vert1 >= 0) and */ (vert1 < geometry.numVertices))
    RWASSERT( /* (vert2 >= 0) and */ (vert2 < geometry.numVertices))
    RWASSERT( /* (vert3 >= 0) and */ (vert3 < geometry.numVertices))

    triangle.vertIndex[0] = vert1
    triangle.vertIndex[1] = vert2
    triangle.vertIndex[2] = vert3

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryTriangleSetMaterial is used to associate the specified
# material with the given triangle in the given geometry. The geometry's material
# list is modified accordingly and the material's reference count incremented.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the triangles.
# \param triangle  Pointer to the triangle.
# \param material  Pointer to the material.
#
# \return Returns pointer to the geometry if successful or NULL if
# there is an error.
#
# \see RpGeometryTriangleGetMaterial
# \see RpGeometryGetNumMaterials
# \see RpGeometryForAllMaterials
# \see RpGeometryGetMaterial
# \see RpMaterialCreate
# \see RpGeometryTriangleGetVertexIndices
# \see RpGeometryTriangleSetVertexIndices
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryTriangleSetMaterial(geometry, triangle, material):
    RWAPIFUNCTION(RWSTRING("RpGeometryTriangleSetMaterial"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(triangle)
    # ASSERT(triangle is part of this geometry)

    if material:
        i: "RwInt32" = None

        i = _rpMaterialListFindMaterialIndex(geometry.matList, material)
        if i < 0:
            i = _rpMaterialListAppendMaterial(geometry.matList, material)
            if i < 0:
                # failed to AppendMaterial
                RWRETURN(None)

        # Now shove it in the poly
        triangle.matIndex = i
    else:
        # Removing the material
        triangle.matIndex = 0xFFFF

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryTriangleGetVertexIndices is used to retrieve the vertex
# indices that define the given triangle in the specified geometry. Specify
# NULL for those vertex indices not required.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the triangles.
# \param triangle  Pointer to the triangle.
# \param vert1  Pointer to a RwUInt16 value which will receive the first vertex index.
# \param vert2  Pointer to a RwUInt16 value which will receive the second vertex index.
# \param vert3  Pointer to a RwUInt16 value which will receive the third vertex index.
#
# \return Returns pointer to the geometry if successful or NULL if there
# is an error.
#
# \see RpGeometryTriangleSetVertexIndices
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetNumVertices
# \see RpGeometryGetMaterial
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
const RpGeometry *
def RpGeometryTriangleGetVertexIndices(geometry, triangle, vert1, vert2, vert3):
    RWAPIFUNCTION(RWSTRING("RpGeometryTriangleGetVertexIndices"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(triangle)

    if vert1:
        *vert1 = triangle.vertIndex[0]
    if vert2:
        *vert2 = triangle.vertIndex[1]
    if vert3:
        *vert3 = triangle.vertIndex[2]

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryTriangleGetMaterial is used to retrieve the material
# associated with the specified triangle in the given geometry.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the triangles.
# \param triangle  Pointer to the triangle.
#
# \return Returns pointer to the material if successsful or NULL if
# there is an error.
#
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryGetMaterial
# \see RpGeometryGetNumMaterials
# \see RpGeometryForAllMaterials
# \see RpMaterialCreate
# \see RpGeometryTriangleGetVertexIndices
# \see RpGeometryTriangleSetVertexIndices
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#
RpMaterial *
def RpGeometryTriangleGetMaterial(geometry, triangle):
    RWAPIFUNCTION(RWSTRING("RpGeometryTriangleGetMaterial"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(triangle)
    # ASSERT(triangle is part of this geometry)

    if triangle.matIndex == 0xFFFF:
        RWRETURN(None)
    else:
        materialRet: "RpMaterial" = None

        materialRet =
        RpGeometryGetMaterial(geometry, triangle.matIndex)
        RWRETURN(materialRet)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpgeometry
# \ref RpGeometryGetNumMaterials is used to retrieve the number of different
# materials in use by all polygons in the specified geometry.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry
#
# \return Returns a RwInt32 value equal to the number of materials if
# successful or -1 if there is an error.
#
# \see RpGeometryTriangleGetMaterial
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryGetMaterial
# \see RpGeometryForAllMaterials
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetNumMaterials(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetNumMaterials"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetNumMaterialsMacro(geometry))

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

#
# \ingroup rpgeometry
# \ref RpGeometryForAllMaterials is used to apply the given callback
# function to all materials referenced by polygons in the specified geometry.
# The format of the callback function is:
#
# RpMaterial * (*RpMaterialCallBack)(RpMaterial *material, void *data)
#
# where data is a user-supplied data pointer to pass to the callback function.
#
# Note that if any invocation of the callback function returns a failure status
# the iteration is terminated. However, \ref RpGeometryForAllMaterials will still
# return successfully.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the materials.
# \param fpCallBack  Pointer to the callback function to apply to each material.
# \param pData  Pointer to user-supplied data to pass to callback function.
#
# \return Returns pointer to the geometry if successful or NULL if there
# is an error.
#
# \see RpGeometryGetNumMaterials
# \see RpGeometryTriangleGetMaterial
# \see RpGeometryTriangleSetMaterial
# \see RpGeometryGetMaterial
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryForAllMaterials(geometry, fpCallBack, pData):
    numMaterials: "RwInt32" = None
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryForAllMaterials"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(fpCallBack)

    numMaterials = RpGeometryGetNumMaterials(geometry)
    for i in range(0, numMaterials):
        material: "RpMaterial" = None

        material = RpGeometryGetMaterial(geometry, i)
        if not fpCallBack(material, pData):
            # Early out
            RWRETURN(geometry)

    # All ok
    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryLock is used to lock the specified geometry so an
# application can access it's internal data structures. This function
# prepares the geometry for unlocking after its data has been modified so that
# a geometry's meshes can be rebuilt. (Meshes are used to group polygons with
# the same material, enabling efficient rendering.) A newly created geometry
# is already locked.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
# \param lockMode  A bit-field specifying which of the geometry's data to lock;
# use bitwise OR to specify more than one (bit-field type \ref RpGeometryLockMode):
#
# \return Returns pointer to the geometry if successful or NULL if there
# is an error.
#
# \see RpGeometryUnlock
# \see RpGeometryCreate
# \see RpGeometryForAllMeshes
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryLock(geometry, lockMode):
    RWAPIFUNCTION(RWSTRING("RpGeometryLock"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(not (lockMode & ~(rpGEOMETRYLOCKALL)))

    # Serial number (for re-instancing)
    geometry.lockedSinceLastInst |= lockMode

    if lockMode & rpGEOMETRYLOCKPOLYGONS:
        # If we're changing the polygons, then we need to recreate the mesh
        if geometry.mesh:
            _rpMeshDestroy(geometry.mesh)
            geometry.mesh = None

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryUnlock is used to unlock the specified geometry. This
# function is typically used to release the geometry's data structures
# after modification so that a geometry's meshes can be rebuilt from the new
# data. (Meshes are used to group polygons with the same material, enabling
# efficient rendering.)
#
# Newly created geometry is always locked and should be unlocked before it
# can be used in any rendering.
#
# Note all triangles in a geometry must have a material assigned to them
# before it can be unlocked.
#
# Note that the bounding sphere on each morph target will need recalculating
# if the geometry's vertex data has changed; \ref RpGeometryUnlock does not do
# this for you.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns pointer to the geometry if successful or NULL if there
# an error,
#
# \see RpGeometryLock
# \see RpGeometryCreate
# \see RpGeometryForAllMeshes
# \see RpMorphTargetCalcBoundingSphere
# \see RpMorphTargetSetBoundingSphere
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryUnlock(geometry):
    textureArray: "RwTexture" = None
    rasterArray: "RwRaster" = None
    pipelineArray: "RxPipeline" = None
    numTex = 0
    numRas = 0
    numPip = 0

    RWAPIFUNCTION(RWSTRING("RpGeometryUnlock"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    if not geometry.mesh:
        buildMesh: "RpBuildMesh" = None

        # Provide a useful hint as to size
        buildMesh = _rpBuildMeshCreate(geometry.numTriangles)
        if buildMesh:
            newMesh: "RpMeshHeader" = None
            i: "RwInt32" = None
            RwInt32 numMaterials =
            RpGeometryGetNumMaterials(geometry)

            if 0 < numMaterials:
                textureArray = RwMalloc(len(RwTexture *) * numMaterials, rwID_TEXTURE | rwMEMHINTDUR_FUNCTION)
                rasterArray = RwMalloc(len(RwRaster *) * numMaterials, rwID_GEOMETRYMODULE | rwMEMHINTDUR_FUNCTION)
                pipelineArray = RwMalloc(len(RxPipeline *) * numMaterials, rwID_GEOMETRYMODULE | rwMEMHINTDUR_FUNCTION)

                for i in range(0, geometry.numTriangles):
                    triangle = &geometry.triangles[i]
                    material: "RpMaterial" = None
                    RwUInt16 texIndex, rasIndex, pipIndex
                    pipeline = None
                    texture = None
                    raster = None

                    RWASSERTM(triangle.matIndex != 0xFFFF, (RWSTRING("All triangles in a geometry must have ") RWSTRING("materials assigned to unlock the geometry")))

                    material =
                    _rpMaterialListGetMaterial(geometry.matList, triangle.matIndex)

                    texture = RpMaterialGetTexture(material)
                    for texIndex in range(0, numTex):
                        if textureArray[texIndex] == texture:
                            # Found texture break out the loop
                            break
                    # Was the texture found, if not add it
                    if texIndex == numTex:
                        textureArray[texIndex] = texture
                        numTex += 1
                    if texture:
                        raster = RwTextureGetRaster(texture)

                    for rasIndex in range(0, numRas):
                        if rasterArray[rasIndex] == raster:
                            # Found raster break out the loop
                            break
                    # Was the raster found, if not add it
                    if rasIndex == numRas:
                        rasterArray[rasIndex] = raster
                        numRas += 1

                    RpMaterialGetPipeline(material, pipeline)
                    for pipIndex in range(0, numPip):
                        if pipelineArray[pipIndex] == pipeline:
                            # Found pipeline break out the loop
                            break
                    # Was the pipeline found, if not add it
                    if pipIndex == numPip:
                        pipelineArray[pipIndex] = pipeline
                        numPip += 1

                    _rpBuildMeshAddTriangle(buildMesh, material, triangle.vertIndex[0], triangle.vertIndex[1], triangle.vertIndex[2], triangle.matIndex, texIndex, rasIndex, pipIndex)

                RwFree(textureArray)
                RwFree(rasterArray)
                RwFree(pipelineArray)
            else:
                # If there are no materials there must also be no triangles
                RWASSERTM(0 == geometry.numTriangles, (RWSTRING("All triangles in a geometry must have ") RWSTRING("materials assigned to unlock the geometry")))

            # TODO: If we are to support other primitive types
            # for export and unlocking/mesh-rebuilding then we
            # need to add more geometry flags and upgrade the
            # _meshOptimise func and add appropriate stuff to
            # the exporters.
            if rpGEOMETRYTRISTRIP & RpGeometryGetFlags(geometry):
                newMesh =
                _rpMeshOptimise(buildMesh, rpMESHHEADERTRISTRIP)
            else:
                newMesh = _rpMeshOptimise(buildMesh, 0)

            if newMesh:
                geometry.mesh = newMesh
                RWRETURN(geometry)

            # Failed to optimise mesh
            _rpBuildMeshDestroy(buildMesh)
            RWRETURN(None)

        # Couldn't create mesh
        RWRETURN(None)

    # Polygons are not locked, but that's OK
    RWRETURN(geometry)

#. 2006. 1. 16. Nonstopdj
#. Geometry Critical Section external Lock/UnLock
void
def RpGeometryCSLock(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryCSLock"))
    RWASSERT(geometry)

    CS_GEOMETRY_LOCK(geometry)

void
def RpGeometryCSUnLock(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryCSUnLock"))
    RWASSERT(geometry)

    CS_GEOMETRY_UNLOCK(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryForAllMeshes is used to apply the given callback
# function to all meshes in the given geometry.  The format of the callback
# function is:
#
# RpMesh *(*RpMeshCallBack)(RpMesh *mesh, RpMeshHeader *meshHeader, void *data);
#
# where data is a user-supplied data pointer to pass to the callback function.
#
# If any invocation of the callback function returns a failure status the
# iteration is terminated.  However \ref RpGeometryForAllMeshes will still
# return successfully.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry containing the mesh.
# \param fpCallBack  Pointer to the callback function to apply to each mesh.
# \param pData  Pointer to the user-supplied data to pass to callback function.
#
# \return Returns pointer to the geometry if successful or NULL if there is an
# error or if the geometry does not have any mesh information.
#
# \see RpGeometryCreate
# \see RpGeometryUnlock
# \see RpGeometryLock
# \see RpGeometryForAllMeshes
# \see RpWorldPluginAttach
#
const RpGeometry *
def RpGeometryForAllMeshes(geometry, fpCallBack, pData):
    RWAPIFUNCTION(RWSTRING("RpGeometryForAllMeshes"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(fpCallBack)

    if geometry.mesh:
        if _rpMeshHeaderForAllMeshes (geometry.mesh, fpCallBack, pData):
            RWRETURN(geometry)

    # No mesh info, or callback function failed
    RWRETURN(None)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Creation/Destruction
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# \ingroup rpgeometry
# \ref RpGeometryCreate is used to create a new geometry according to
# the specified number of vertices and triangles and the specified format.
# The geometry is created with one morph target. Arrays are allocated
# for the vertex and triangle lists as well as for the vertex normals,
# pre-light colors and texture coordinates if any of these are required
# according to the format. All arrays are undefined and must be initialized
# before the geometry is unlocked, including the material properties defined
# in the triangle list.
#
# The format is specified by combining \ref RpGeometryFlag flags using
# an OR operation. The rpGEOMETRYTEXTURED and rpGEOMETRYTEXTURED2
# flags specify that either a single or double set of texture coordinates
# are required. Alternatively, the rpGEOMETRYTEXCOORDSETS(n) macro may be
# used to explicitly set the number of sets required up to
# rwMAXTEXTURECOORDS (restricted to 8). In this case, the
# backward compatibility flags (rpGEOMETRYTEXTURED and rpGEOMETRYTEXTURED2)
# are set internally to reflect the status, rpGEOMETRYTEXTURED2 indicating
# that 2 or more sets are present. For example:
#
# \verbatim
# geom1 = RpGeometryCreate(numVerts, numTris, rpGEOMETRYTRISTRIP | rpGEOMETRYTEXTURED | rpGEOMETRYNORMALS | rpGEOMETRYLIGHT);
#
# geom2 = RpGeometryCreate(numVerts, numTris, rpGEOMETRYTRISTRIP | rpGEOMETRYTEXCOORDSETS(2) | rpGEOMETRYNORMALS | rpGEOMETRYLIGHT);
#
# \endverbatim
#
# Note that the geometry is created with a reference count of one. Hence, it
# is the responsiblity of the application to destroy the geometry if it is
# no longer required.
#
# The newly created geometry is in a locked state and must be unlocked if it
# is to be used in any rendering.
#
# The world plugin must be attached before using this function.
#
# \param numVerts      A RwInt32 value equal to the number of vertices
# (maximum allowable is 65535).
# \param numTriangles  A RwInt32 value equal to the number of triangles.
# \param format        A 32-bit unsigned integer bit-field specifying the
# geometry's format. This should consist of an OR
# combined list of flags of type \ref RpGeometryFlag.
#
# \return Returns pointer to the geometry if successful or NULL if there is
# an error.
#
# \see RpGeometryDestroy
# \see RpGeometryAddMorphTarget
# \see RpMorphTargetGetVertices
# \see RpGeometryGetNumVertices
# \see RpGeometryGetTriangles
# \see RpGeometryGetNumTriangles
# \see RpGeometryGetNumTexCoordSets
# \see RpMorphTargetGetVertexNormals
# \see RpGeometryGetPreLightColors
# \see RpGeometryGetVertexTexCoords
# \see RpAtomicSetGeometry
# \see RpWorldPluginAttach
#
RpGeometry *
def RpGeometryCreate(numVerts, numTriangles, format):
    geometry: "RpGeometry" = None
    goffset: "RwUInt8" = None
    gsize: "RwUInt32" = None
    numTexCoordSets: "RwUInt32" = None
    flags: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryCreate"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(numVerts >= 0)
    RWASSERT(numVerts < 65536)
    RWASSERT(numTriangles >= 0)

    if (numVerts < 0) or (numVerts >= 65536) or (numTriangles < 0):
        if numVerts < 0:
            RwDebugSendMessage(rwDEBUGERROR, "RpGeometryCreate", "You cannot construct an RpGeometry with a negative number of vertices.")
        elif numVerts >= 65536:
            RWERROR((E_RP_WORLD_TOOMANYVERTICES))
        if numTriangles < 0:
            RwDebugSendMessage(rwDEBUGERROR, "RpGeometryCreate", "You cannot construct an RpGeometry with a negative number of triangles.")
        RWRETURN(None)

    flags = GeometryFormatGetFlagsMacro(format)
    gsize = geometryTKList.sizeOfStruct

    # How many texture coordinate sets?
    numTexCoordSets = GeometryFormatGetNumTexCoordSetsMacro(format)
    RWASSERT(numTexCoordSets <= rwMAXTEXTURECOORDS)

    # Make sure backward compatibility flags are set correctly
    flags = (flags & ~(rpGEOMETRYTEXTURED | rpGEOMETRYTEXTURED2))
    | ((numTexCoordSets == 1) ? rpGEOMETRYTEXTURED : ((numTexCoordSets > 1) ? rpGEOMETRYTEXTURED2 : 0))

    if not (rpGEOMETRYNATIVE & format):
        if flags & rpGEOMETRYPRELIT:
            gsize += len(RwRGBA) * numVerts

        if numTexCoordSets > 0:
            # Include space for tex coords
            gsize += len(RwTexCoords) * numVerts * numTexCoordSets

        gsize += len(RpTriangle) * numTriangles

    geometry = RwMalloc(gsize, rwID_GEOMETRY | rwMEMHINTDUR_EVENT)
    if not geometry:
        RWRETURN(None)

    #@{ 20050513 DDonSS : Threadsafe
    # Initialize Geometry Lock
    CS_GEOMETRY_INITLOCK( geometry )
    #@} DDonSS

    # Set up the material list
    if not _rpMaterialListInitialize(geometry.matList):
        # Failed to initialise the geometry list
        RWRETURN(None)

    # Allocate initial array of morph targets (0)
    geometry.morphTarget = None

    # Set up key frames
    geometry.numMorphTargets = 0

    # Set up type
    rwObjectInitialize(geometry, rpGEOMETRY, 0)

    # Set the instancing information
    geometry.repEntry = None

    # Nothing locked since last time
    geometry.lockedSinceLastInst = 0

    # Initialise ref count
    geometry.refCount = 1

    # Set up the device information -> its locked!
    geometry.mesh = None

    # Set up texture coords
    geometry.numTexCoordSets = numTexCoordSets
    memset(geometry.texCoords, 0, rwMAXTEXTURECOORDS * len(RwTexCoords *))

    geometry.preLitLum = None

    # Set up the triangles
    geometry.triangles = None
    geometry.numTriangles = numTriangles

    # Set the geometries flags
    RpGeometrySetFlags(geometry, flags | (rpGEOMETRYNATIVEFLAGSMASK & format))
    geometry.numVertices = numVerts

    if not (rpGEOMETRYNATIVE & format):
        # step past structure to allocate arrays
        goffset = geometry + geometryTKList.sizeOfStruct

        # Create prelight values if necessary
        if (flags & rpGEOMETRYPRELIT) and numVerts:
            geometry.preLitLum = goffset
            goffset += len(RwRGBA) * numVerts

        # Create texture coordinates if necessary - in the right place
        if numTexCoordSets > 0 and numVerts:
            i: "RwUInt32" = None

            for i in range(0, numTexCoordSets):
                geometry.texCoords[i] = goffset
                goffset += len(RwTexCoords) * numVerts

        # Set up the triangles
        if numTriangles:
            i: "RwInt32" = None

            geometry.triangles = goffset
            goffset += len(RpTriangle) * numTriangles

            # Setup all of the materials
            for i in range(0, numTriangles):
                geometry.triangles[i].matIndex = 0xFFFF

    # Allocate one key frame, because geometry is useless without it
    if RpGeometryAddMorphTarget(geometry) < 0:
        _rpMaterialListDeinitialize(geometry.matList)
        RwFree(geometry)
        RWRETURN(None)

    # Initialize the plugin memory
    rwPluginRegistryInitObject(geometryTKList, geometry)

    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    # All done
    RWRETURN(geometry)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Geometry operations based on clumps
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpgeometry
# \ref RpGeometryAddRef is used to increment the reference count of the
# specified geometry. Use this function to indicate that a new object depends
# on the geometry's existence. This ensures that the geometry is not
# lost when other objects that use this geometry are destroyed.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns pointer to the geometry if successful or NULL if there is
# an error.
#
# \see RpGeometryDestroy
# \see RpWorldPluginAttach
RpGeometry *
def RpGeometryAddRef(geometry):
    RWFUNCTION(RWSTRING("RpGeometryAddRef"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( geometry )
    #@} DDonSS

    geometry += 1.refCount

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Unlock
    CS_GEOMETRY_UNLOCK( geometry )
    #@} DDonSS

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryDestroy is used to destroy the specified geometry and
# any resources associated with it. Only
# geometries whose reference count is zero are actually removed from the
# system. Reference counts greater than one indicate that this particular
# geometry is still being used by other atomics; in this situation, this
# function will only decrement the geometry's reference count. It is the
# application's responsibility to destroy the geometry if it is no longer
# required and it is not referenced by any atomics. This does not apply if
# the geometry was acquired by reading an atomic from a binary stream:
# destroying the atomic will also destroy the geometry it references.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RpGeometryCreate
# \see RpGeometryRemoveMorphTarget
# \see RpWorldPluginAttach
#
RwBool
def RpGeometryDestroy(geometry):
    result = True

    RWAPIFUNCTION(RWSTRING("RpGeometryDestroy"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( geometry )
    #@} DDonSS

    # Do we  actually need to blow it away  ?
    if (geometry.refCount - 1) <= 0:
        # Blow away it's instance copy if it has one
        if geometry.repEntry:
            RwResourcesFreeResEntry(geometry.repEntry)

            geometry.repEntry = None  # 2005.4.2 gemani

        # RWCRTCHECKMEMORY();
        #
        # Don't decrement the refCount until after the resource
        # entry has been destroyed as we many need to call API
        # geometry functions.
        geometry -= 1.refCount
        # RWCRTCHECKMEMORY();

        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( geometry )
        #@} DDonSS

        result = GeometryAnnihilate(geometry)
    else:
        # RWCRTCHECKMEMORY();
        geometry -= 1.refCount
        # RWCRTCHECKMEMORY();

        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( geometry )
        #@} DDonSS

    RWRETURN(result)

#
# \ingroup rpgeometry
# \ref RpGeometryRegisterPlugin is used to register a plugin and
# reserve some space within a geometry. This must happen after the engine
# has been initialized but before the engine is opened.
#
# The world plugin must be attached before using this function.
#
# \param size  A RwInt32 value equal to the size of the memory block to reserve.
# \param pluginID  A RwInt32 value equal to the plugin ID (must be unique; used
# to identify binary chunks).
# \param constructCB  Constructor for the plugin data block.
# \param destructCB  Destructor for the plugin data block.
# \param copyCB  Copy constructor for the plugin data block.
#
# \return Returns the byte offset within the geometry of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RpGeometryRegisterPluginStream
# \see RpGeometrySetStreamAlwaysCallBack
# \see RpGeometryGetPluginOffset
# \see RpGeometryValidatePlugins
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryRegisterPlugin(size, pluginID, constructCB, destructCB, copyCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryRegisterPlugin"))
    RWASSERT(not geometryModule.numInstances)
    RWASSERT(size >= 0)

    # Everything's cool, so pass it on
    plug = rwPluginRegistryAddPlugin(geometryTKList, size, pluginID, constructCB, destructCB, copyCB)

    RWRETURN(plug)

#
# \ingroup rpgeometry
# \ref RpGeometryRegisterPluginStream is used to associate a set of
# binary stream functionality with a previously registered plugin.
#
# The world plugin must be attached before using this function.
#
# \param pluginID  A RwInt32 value equal to the plugin ID (must be unique; used
# to identify binary chunks).
# \param readCB  Callback used when a chunk is read that is identified as being for
# this plugin.  If the plugin does not wish to read chunks it should
# skip bytes in the stream in this callback.
# \param writeCB  Callback used when a chunk should be written out for this plugin.
# \param getSizeCB  Callback used to determine the binary stream size required for this
# plugin (return negative to suppress chunk writing).
#
# \return Returns the byte offset within the geometry of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RpGeometrySetStreamAlwaysCallBack
# \see RpGeometryRegisterPlugin
# \see RpGeometryGetPluginOffset
# \see RpGeometryValidatePlugins
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryRegisterPluginStream(pluginID, readCB, writeCB, getSizeCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryRegisterPluginStream"))
    RWASSERT(readCB)
    RWASSERT(writeCB)
    RWASSERT(getSizeCB)

    # Everything's cool, so pass it on

    plug = rwPluginRegistryAddPluginStream(geometryTKList, pluginID, readCB, writeCB, getSizeCB)

    RWRETURN(plug)

#
# \ingroup rpgeometry
# \ref RpGeometrySetStreamAlwaysCallBack is used to associate a
# binary stream callback with a previously registered plugin. This callback
# is called for all plugins after stream data reading has completed.
#
# The world plugin must be attached before using this function.
#
# \param pluginID  A RwInt32 value equal to the plugin ID (must be unique; used
# to identify binary chunks).
# \param alwaysCB  Callback used when object base and plugin data reading is complete.
#
# \return Returns the byte offset within the geometry of memory reserved
# for this plugin or a negative value if there is an error.
#
# \see RpGeometryRegisterPluginStream
# \see RpGeometryRegisterPlugin
# \see RpGeometryGetPluginOffset
# \see RpGeometryValidatePlugins
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometrySetStreamAlwaysCallBack(pluginID, alwaysCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometrySetStreamAlwaysCallBack"))
    RWASSERT(alwaysCB)

    # Everything's cool, so pass it on

    plug = rwPluginRegistryAddPluginStreamAlwaysCB(geometryTKList, pluginID, alwaysCB)

    RWRETURN(plug)

#
# \ingroup rpgeometry
# \ref RpGeometryGetPluginOffset is used to get the offset of a previously
# registered plugin.
#
# The world plugin must be attached before using this function.
#
# \param pluginID  A RwUInt32 value equal to the plugin ID.
#
# \return Returns the data block offset if successful or -1 if the plugin
# is not registered.
#
# \see RpGeometryRegisterPlugin
# \see RpGeometryRegisterPluginStream
# \see RpGeometrySetStreamAlwaysCallBack
# \see RpGeometryValidatePlugins
# \see RpWorldPluginAttach
#
RwInt32
def RpGeometryGetPluginOffset(pluginID):
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryGetPluginOffset"))

    offset = rwPluginRegistryGetPluginOffset(geometryTKList, pluginID)

    RWRETURN(offset)

#
# \ingroup rpgeometry
# \ref RpGeometryValidatePlugins is used to validate the plugin memory
# allocated within the specified geometry. This function is useful for
# determining where memory trampling may be occuring within an application.
#
# This function only returns a meaningful response under a debug library.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry to validate.
#
# \return Returns TRUE is the geometry data is valid or FALSE if there is an
# error or if the geometry data has become corrupt.
#
# \see RpGeometryRegisterPlugin
# \see RpGeometryRegisterPluginStream
# \see RpGeometrySetStreamAlwaysCallBack
# \see RpWorldPluginAttach
#
RwBool
def RpGeometryValidatePlugins(__RWUNUSEDRELEASE__):
    valid = True

    RWAPIFUNCTION(RWSTRING("RpGeometryValidatePlugins"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    # #ifdef RWDEBUG
    valid = rwPluginRegistryValidateObject(geometryTKList, geometry)
    # #endif /* RWDEBUG */

    RWRETURN(valid)

RwInt32: "static" = None
def GeometryStreamGetSizeActual(geometry):
    size: "RwInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("GeometryStreamGetSizeActual"))
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    size = len(_rpGeometry)

    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        if geometry.numVertices:
            # Information in geometry
            if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
                # Pre light colors
                size += len(RwRGBA) * geometry.numVertices

            # Vertex texture coordinates
            size += len(RwTexCoords) * geometry.numVertices
            * geometry.numTexCoordSets

            # Triangles
            size += len(_rpTriangle) * geometry.numTriangles

        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Lock
        CS_GEOMETRY_LOCK( ( geometry ) )
        #@} DDonSS

        # Key frames
        for i in range(0, geometry.numMorphTargets):
            size += len(_rpMorphTarget)

            if geometry.morphTarget[i].verts:
                size += len(RwV3d) * geometry.numVertices

            if geometry.morphTarget[i].normals:
                size += len(RwV3d) * geometry.numVertices
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( ( geometry ) )
        #@} DDonSS
    else:
        # Can only have 1 morph target with NATIVE data, at the moment
        size += len(_rpMorphTarget)

    RWRETURN(size)

#
#
# Binary Format Functions

#
# \ingroup rpgeometry
# \ref RpGeometryStreamGetSize is used to determine the size in bytes of
# the binary representation of the specified geometry. This is used in the
# binary chunk header to indicate the size of the geometry chunk. The size
# does not include the size of the chunk header.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry whose binary size is required.
#
# \return Returns the chunk size of the geometry if successful or zero if
# there is an error.
#
# \see RpGeometryStreamRead
# \see RpGeometryStreamWrite
# \see RpWorldPluginAttach
#
RwUInt32
def RpGeometryStreamGetSize(geometry):
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryStreamGetSize"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    # Get size of geometry without the extension data
    size = GeometryStreamGetSizeActual(geometry) +
    rwCHUNKHEADERSIZE

    # Material size
    size += _rpMaterialListStreamGetSize(geometry.matList) +
    rwCHUNKHEADERSIZE

    # Add on size of the geometry extension chunks
    size += rwPluginRegistryGetSize(geometryTKList, geometry) +
    rwCHUNKHEADERSIZE

    RWRETURN(size)

#
# \ingroup rpgeometry
# \ref RpGeometryStreamWrite is used to write the specified geometry to
# the given binary stream. The stream must have been opened prior to this
# function call.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
# \param stream  Pointer to the binary stream.
#
# \return Returns pointer to the geometry if successful or NULL if there is
# an error.
#
# \see RpGeometryStreamGetSize
# \see RpGeometryStreamRead
# \see RwStreamOpen
# \see RwStreamClose
# \see RpWorldPluginAttach
#
const RpGeometry *
def RpGeometryStreamWrite(geometry, stream):
    geom: "_rpGeometry" = None
    i: "RwInt32" = None
    flags: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryStreamWrite"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)
    RWASSERT(stream)

    # #if (defined(RWDEBUG))
    # For PowerPipe we have to do more work. We need to get vertices
    # sorted by material and duplicated at material boundaries (see
    # _rpGeometrySortByMaterial() above). Inform the app if this has
    # not been done

    if geometry.matList.numMaterials > 1:
        result: "RwBool" = None

        if RpGeometryIsCorrectlySorted(geometry, result) == None:
            # Out of memory most probably
            RWRETURN(None)

        if result == False:
            RWERROR((E_RX_MESHES_RANGES_OVERLAP, stream, RWSTREAMTYPE(stream.type)))
            # the write MUST fail here
            # to maintain orthogonality of function
            RWRETURN(None)
    # #endif /* (defined(RWDEBUG)) */

    # This writes a chunk header for the geometry
    # without the extension chunks
    if not RwStreamWriteChunkHeader(stream, rwID_GEOMETRY, RpGeometryStreamGetSize(geometry)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, GeometryStreamGetSizeActual(geometry)):
        RWRETURN(None)

    flags = RpGeometryGetFlags(geometry)

    # Verify texture flags
    RWASSERT((geometry.numTexCoordSets == 1) == ((flags & rpWORLDTEXTURED) > 0))
    RWASSERT((geometry.numTexCoordSets > 1) == ((flags & rpWORLDTEXTURED2) > 0))

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Lock
    CS_GEOMETRY_LOCK( ( geometry ) )
    #@} DDonSS

    geom.format = flags | rpGEOMETRYTEXCOORDSETS(geometry.numTexCoordSets)
    geom.numTriangles = geometry.numTriangles
    geom.numVertices = geometry.numVertices
    geom.numMorphTargets = geometry.numMorphTargets

    # Verify texture flags
    RWASSERT((geometry.numTexCoordSets == 1) == ((geom.format & rpWORLDTEXTURED) > 0))
    RWASSERT((geometry.numTexCoordSets > 1) == ((geom.format & rpWORLDTEXTURED2) > 0))

    RwMemLittleEndian32(geom, len(geom))

    if not RwStreamWrite(stream, geom, len(geom)):
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( geometry )
        #@} DDonSS

        RWRETURN(None)

    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        if geometry.numVertices:
            # Save off pre lighting information
            if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
                # Save off pre light colours - these are chars, so no conversion needed
                if not RwStreamWrite(stream, geometry.preLitLum, len(RwRGBA) * geometry.numVertices):
                    #@{ 20050513 DDonSS : Threadsafe
                    # Geometry Unlock
                    CS_GEOMETRY_UNLOCK( ( geometry ) )
                    #@} DDonSS

                    RWRETURN(None)

            # Save off texture coordinate info
            if geometry.numTexCoordSets > 0:
                const RwUInt32 sizeTC =
                len(RwTexCoords) * geometry.numVertices

                # Save off vertex texture coordinates - reals
                for i in range(0, geometry.numTexCoordSets):
                    RWASSERT(geometry.texCoords[i])

                    if not RwStreamWriteReal( stream, geometry.texCoords[i], sizeTC):
                        #@{ 20050513 DDonSS : Threadsafe
                        # Geometry Unlock
                        CS_GEOMETRY_UNLOCK( ( geometry ) )
                        #@} DDonSS

                        RWRETURN(None)

            # Save off triangles
            if geometry.numTriangles:
                tri: "_rpTriangle" = None
                numTris: "RwInt32" = None
                srceTri: "RpTriangle" = None

                # Save off the triangle information
                srceTri = geometry.triangles
                numTris = geometry.numTriangles
                while numTris -= 1:
                    # Fill it
                    tri.vertex01 = UINT32PACK(srceTri.vertIndex[0],srceTri.vertIndex[1])
                    tri.vertex2Mat = UINT32PACK(srceTri.vertIndex[2],srceTri.matIndex)
                    srceTri += 1

                    # Convert it
                    RwMemLittleEndian32(tri, len(tri))

                    # Write it
                    if not RwStreamWrite(stream, tri, len(tri)):
                        #@{ 20050513 DDonSS : Threadsafe
                        # Geometry Unlock
                        CS_GEOMETRY_UNLOCK( ( geometry ) )
                        #@} DDonSS

                        RWRETURN(None)

    # Key frames
    for i in range(0, geometry.numMorphTargets):
        kf: "_rpMorphTarget" = None

        # Fill it
        kf.boundingSphere = ((geometry.morphTarget)[i]).boundingSphere

        if rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry):
            kf.pointsPresent = False
            kf.normalsPresent = False
        else:
            kf.pointsPresent = (geometry.morphTarget[i].verts != None)
            kf.normalsPresent = (geometry.morphTarget[i].normals != None)

        # Convert it
        RwMemRealToFloat32(kf.boundingSphere, len(kf.boundingSphere))
        RwMemLittleEndian32(kf, len(kf))

        # Write it
        if not RwStreamWrite(stream, kf, len(kf)):
            #@{ 20050513 DDonSS : Threadsafe
            # Geometry Unlock
            CS_GEOMETRY_UNLOCK( ( geometry ) )
            #@} DDonSS

            RWRETURN(None)

        if kf.pointsPresent:
            if not RwStreamWriteReal(stream, (geometry.morphTarget)[i].verts, len(RwV3d) * geometry.numVertices):
                #@{ 20050513 DDonSS : Threadsafe
                # Geometry Unlock
                CS_GEOMETRY_UNLOCK( ( geometry ) )
                #@} DDonSS

                RWRETURN(None)

        if kf.normalsPresent:
            if not RwStreamWriteReal(stream, (geometry.morphTarget)[i].normals, len(RwV3d) * geometry.numVertices):
                #@{ 20050513 DDonSS : Threadsafe
                # Geometry Unlock
                CS_GEOMETRY_UNLOCK( ( geometry ) )
                #@} DDonSS

                RWRETURN(None)

    # Save off materials
    if not _rpMaterialListStreamWrite(geometry.matList, stream):
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( ( geometry ) )
        #@} DDonSS
        RWRETURN(None)

    # GEOMETRY EXTENSION DATA
    if not rwPluginRegistryWriteDataChunks(geometryTKList, stream, geometry):
        #@{ 20050513 DDonSS : Threadsafe
        # Geometry Unlock
        CS_GEOMETRY_UNLOCK( ( geometry ) )
        #@} DDonSS

        # Failed to write extension data
        RWRETURN(None)

    #@{ 20050513 DDonSS : Threadsafe
    # Geometry Unlock
    CS_GEOMETRY_UNLOCK( ( geometry ) )
    #@} DDonSS

    RWRETURN(geometry)

#
# \ingroup rpgeometry
# \ref RpGeometryStreamRead is used to read a geometry from the specified
# binary stream. Prior to this function call a binary geometry chunk must
# have been found in the stream.
#
# The world plugin must be attached before using this function.
#
# The sequence to locate and read a geometry from a binary stream connected
# to a disk file is as follows:
# \code
# RwStream *stream;
# RpGeometry *NewGeometry;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_GEOMETRY, NULL, NULL) )
# {
# NewGeometry = RpGeometryStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  Pointer to the binary stream.
#
# \return Returns pointer to the geometry if successful or NULL if there is
# an error.
#
# \see RpGeometryStreamGetSize
# \see RpGeometryStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
# \see RpWorldPluginAttach
RpGeometry *
def RpGeometryStreamRead(stream):
    geometry: "RpGeometry" = None
    geom: "_rpGeometry" = None
    version: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryStreamRead"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, None, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    if RwStreamRead(stream, geom, len(geom)) != len(geom):
        RWRETURN(None)

    RwMemNative32(geom, len(geom))

    # RpGeometryCreate will take care of the format
    geometry =
    RpGeometryCreate(geom.numVertices, geom.numTriangles, geom.format)

    if not geometry:
        RWRETURN(None)

    # Add sufficient morph targets for the geometry to fill in
    if geom.numMorphTargets > 1:
        if RpGeometryAddMorphTargets(geometry, geom.numMorphTargets-1) < 0:
            RpGeometryDestroy(geometry)
            RWRETURN(None)

    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        if geometry.numVertices:
            # Read prelighting information
            if geom.format & rpGEOMETRYPRELIT:
                sizeLum = geometry.numVertices * len(RwRGBA)

                # No conversion needed - it's made of chars
                if RwStreamRead(stream, geometry.preLitLum, sizeLum) != sizeLum:
                    # Failed, so tidy up
                    RpGeometryDestroy(geometry)
                    RWRETURN(None)

            # Read texture coordinate information
            if geometry.numTexCoordSets > 0:
                i: "RwInt32" = None
                sizeTC = geometry.numVertices *
                len(RwTexCoords)

                # Read vertex texture coordinates - reals, remember
                for i in range(0, geometry.numTexCoordSets):
                    RWASSERT(geometry.texCoords[i])

                    if not RwStreamReadReal(stream, geometry.texCoords[i], sizeTC):
                        # Failed, so tidy up
                        RpGeometryDestroy(geometry)
                        RWRETURN(None)

            # Read in the triangles
            if geometry.numTriangles:
                destTri: "RpTriangle" = None
                numTris: "RwInt32" = None
                size: "RwUInt32" = None

                # Load the triangle information
                numTris = geometry.numTriangles
                destTri = geometry.triangles

                size = numTris * len(_rpTriangle)
                if RwStreamRead(stream, destTri, size) != size:
                    RpGeometryDestroy(geometry)

                    RWRETURN(None)
                RwMemNative32(destTri, size)

                # These are unpacked "in-place" into RwUInt16 fields
                while numTris -= 1:
                    RwUInt16 hi,lo
                    srceTri: "_rpTriangle" = None

                    srceTri = destTri

                    hi = (srceTri.vertex01 >> 16) & 0xFFFF
                    lo = (srceTri.vertex01) & 0xFFFF
                    destTri.vertIndex[0] = hi
                    destTri.vertIndex[1] = lo

                    hi = (srceTri.vertex2Mat >> 16) & 0xFFFF
                    lo = (srceTri.vertex2Mat) & 0xFFFF
                    destTri.vertIndex[2] = hi
                    destTri.matIndex = lo

                    destTri += 1

    # Morph targets
    if True:  # scoped block (python does not have those, so here is an if)
        i: "RwInt32" = None

        for i in range(0, geometry.numMorphTargets):
            kf: "_rpMorphTarget" = None
            morphTarget = RpGeometryGetMorphTarget(geometry, i)

            if RwStreamRead(stream, kf, len(kf)) != len(kf):
                RpGeometryDestroy(geometry)
                RWRETURN(None)

            RwMemNative32(kf, len(kf))
            RwMemFloat32ToReal(kf.boundingSphere.center, len(kf.boundingSphere.center))
            RwMemFloat32ToReal(kf.boundingSphere.radius, len(kf.boundingSphere.radius))

            RpMorphTargetSetBoundingSphere(morphTarget, kf.boundingSphere)

            # Optimised for reading morph target vertices and normals
            # at the same time
            if kf.pointsPresent and kf.normalsPresent:
                RWASSERT((morphTarget.normals - morphTarget.verts) == geometry.numVertices)

                if not RwStreamReadReal(stream, morphTarget.verts, len(RwV3d) * 2 * geometry.numVertices):
                    RpGeometryDestroy(geometry)
                    RWRETURN(None)
            else:
                if kf.pointsPresent:
                    if not RwStreamReadReal(stream, morphTarget.verts, len(RwV3d) * geometry.numVertices):
                        RpGeometryDestroy(geometry)
                        RWRETURN(None)
                if kf.normalsPresent:
                    if not RwStreamReadReal(stream, morphTarget.normals, len(RwV3d) * geometry.numVertices):
                        RpGeometryDestroy(geometry)
                        RWRETURN(None)

    if not RwStreamFindChunk(stream, rwID_MATLIST, None, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RpGeometryDestroy(geometry)
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    if not _rpMaterialListStreamRead(stream, geometry.matList):
        RpGeometryDestroy(geometry)
        RWRETURN(None)

    # #if defined(RWDEBUG)
    if not (rpGEOMETRYNATIVE & RpGeometryGetFlags(geometry)):
        i: "RwInt32" = None
        matIndex: "RwInt16" = None

        for i in range(0, geometry.numTriangles):
            matIndex = (geometry.triangles)[i].matIndex
            RWASSERT(matIndex < geometry.matList.numMaterials)
    # #endif /* RWDEBUG */

    # Read the plugin data whilst the geometry is locked
    if not rwPluginRegistryReadDataChunks(geometryTKList, stream, geometry):
        RpGeometryDestroy(geometry)
        RWRETURN(None)

    # Release it so that it can be tailored
    if not RpGeometryUnlock(geometry):
        RpGeometryDestroy(geometry)
        RWRETURN(None)

    # #if ( defined(RWDEBUG) )
    # Is this geometry arranged ok?
    if True:  # scoped block (python does not have those, so here is an if)
        result: "RwBool" = None

        RpGeometryIsCorrectlySorted(geometry, result)

        if result == False:
            # Some meshes' ranges overlap - PL2 doesn't like this
            RWERROR((E_RX_MESHES_RANGES_OVERLAP, stream, RWSTREAMTYPE(stream.type)))
    # #endif /* ( defined(RWDEBUG) ) */

    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(geometry)

#
# $ref _rpGeometryChunkInfoRead _rpGeometryChunkInfoRead extracts
# Chunk Info data from a RenderWare stream. The data is converted
# from its original format and inserted into an RpGeometryChunkInfo
# structure. A pointer to this structure is returned on success.
#
# $param stream  Pointer to the stream from which to read the chunk info.
# $param geometryChunkInfo  Pointer to an RpGeometryChunkInfo object.
# $param bytesRead  Pointer to a RwInt32 which will be used to return the
# number of bytes read.
#
# $return Returns pointer to RpGeometryChunkInfo if successful or NULL
# if there is an error
#
# $see RpGeometryStreamRead
#
RpGeometryChunkInfo *
_rpGeometryChunkInfoRead(RwStream * stream, RpGeometryChunkInfo * geometryChunkInfo, RwInt32 * bytesRead)
    RwUInt32 size, readSize, version

    RWFUNCTION(RWSTRING("_rpGeometryChunkInfoRead"))
    RWASSERT(stream)
    RWASSERT(geometryChunkInfo)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    RWASSERT(size >= len(RpGeometryChunkInfo))
    memset(geometryChunkInfo, 0, len(RpGeometryChunkInfo))
    readSize = len(RpGeometryChunkInfo)

    if RwStreamRead(stream, geometryChunkInfo, readSize) != readSize:
        RWRETURN(None)

    # Move on to known place
    RwStreamSkip(stream, size - readSize)

    # Include chunk header in bytes read
    *bytesRead = size + (len(RwInt32) * 3)

    RwMemNative32(geometryChunkInfo, readSize)

    RWRETURN(geometryChunkInfo)

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# \ingroup rpgeometry
# \ref RpGeometryGetFlags is used to retrieve the property flags
# associated with the specified geometry. For a list for property flags,
# see \ref RpGeometryFlag.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
#
# \return Returns a 32-bit integer bit-field whose value is the bit-wise OR of
# \ref RpGeometryFlag values if successful or zero if there is
# an error or if the geometry's flags are zero.
#
# \see RpGeometrySetFlags
# \see RpGeometryCreate
# \see RpMeshSetTriStripMethod
# \see RpWorldPluginAttach
#

RwUInt32
def RpGeometryGetFlags(geometry):
    RWAPIFUNCTION(RWSTRING("RpGeometryGetFlags"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometryGetFlagsMacro(geometry))

#
# \ingroup rpgeometry
# \ref RpGeometrySetFlags is used to modify the property flags for the
# given geometry. For a list for property flags, see \ref RpGeometryFlag.
#
# Note that the new flag settings will completely replace the existing ones.
# Developers can logically OR (or add) flags together to combine them.
#
# Note that this function is used for debug purposes only and, for
# efficiency, is available as a macro for final release versions of an
# application.
#
# The world plugin must be attached before using this function.
#
# \param geometry  Pointer to the geometry.
# \param flags  A 32-bit integer bit-field specifying the geometry's properties.
#
# \return Returns pointer to the geometry if successful or NULL if there is
# an error.
#
# \see RpGeometryGetFlags
# \see RpGeometryCreate
# \see RpWorldPluginAttach
#

RpGeometry *
def RpGeometrySetFlags(geometry, flags):
    RWAPIFUNCTION(RWSTRING("RpGeometrySetFlags"))
    RWASSERT(geometryModule.numInstances)
    RWASSERT(geometry)
    RWASSERTISTYPE(geometry, rpGEOMETRY)
    RWASSERT(0 < geometry.refCount)

    RWRETURN(RpGeometrySetFlagsMacro(geometry, flags))

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */
